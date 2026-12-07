#!/usr/bin/env python3
"""Scheduled source re-check (UPDATING.md section 1). Dry run: reads sources, writes a report, changes no data.

    python3 scripts/recheck_sources.py [--root .] [--limit 400] [--per-host-delay 5] [--out recheck-report.md]
                                       [--fingerprints sources/fingerprints.json] [--write-fingerprints FILE]

For every distinct http(s) URL cited anywhere under catalogue/ and sources/ (keys `url`, and `url:` in source maps):
- honours robots.txt for the URL's host with our User-Agent (a disallowed URL is reported as skipped, not fetched);
- waits --per-host-delay seconds between requests to the same host and fetches at most --limit URLs per run
  (the rest roll over: URLs are visited oldest-checked first when a fingerprint file gives a last-checked date);
- sends one GET (no retries beyond one on a network error), follows redirects, identifies itself honestly, sends no
  cookies or credentials and does not try to get past challenges, CAPTCHAs or bot blocks: a 401/403/429 or a
  challenge page is recorded as "blocked" for a person to check;
- records status, final URL and a SHA-256 of the body with whitespace collapsed, and compares it with the previous
  fingerprint (if --fingerprints exists) to flag "changed".
Exit code 0 always (findings go in the report); the workflow opens or updates one issue with the report.
"""
import argparse
import datetime as dt
import hashlib
import json
import pathlib
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

import yaml

UA = "dcforge-data-source-recheck/0.1 (+https://github.com/sinkers/dcforge-data/blob/main/UPDATING.md)"


def collect(root):
    """url -> sorted list of files citing it."""
    urls = {}

    def walk(x, f):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == "url" and isinstance(v, str) and v.startswith(("http://", "https://")) and "..." not in v:
                    urls.setdefault(v.strip(), set()).add(f)
                else:
                    walk(v, f)
        elif isinstance(x, list):
            for v in x:
                walk(v, f)
    for p in sorted(list(root.glob("catalogue/**/*.yaml")) + list(root.glob("sources/*.yaml"))):
        try:
            walk(yaml.safe_load(p.read_text()), str(p.relative_to(root)))
        except Exception:  # noqa: BLE001  (schema CI reports parse errors)
            pass
    return {u: sorted(fs) for u, fs in urls.items()}


class Robots:
    def __init__(self):
        self.cache = {}

    def allowed(self, url):
        parts = urllib.parse.urlsplit(url)
        base = f"{parts.scheme}://{parts.netloc}"
        if base not in self.cache:
            rp = urllib.robotparser.RobotFileParser()
            try:
                req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=20) as r:
                    rp.parse(r.read().decode("utf-8", "replace").splitlines())
            except urllib.error.HTTPError as e:
                rp.parse([] if e.code in (404, 410) else ["User-agent: *", "Disallow: /"])
            except Exception:  # noqa: BLE001  unreachable robots.txt: treat as no rules
                rp.parse([])
            self.cache[base] = rp
        return self.cache[base].can_fetch(UA, url)


CHALLENGE = re.compile(r"captcha|cf-chl|challenge-platform|access denied|are you a robot|enable javascript", re.I)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/pdf,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            body = r.read(20_000_000)
            ctype = r.headers.get("Content-Type", "")
            text = body.decode("utf-8", "replace") if "html" in ctype or "text" in ctype else None
            norm = re.sub(rb"\s+", b" ", body) if text is None else re.sub(r"\s+", " ", re.sub(r"<script.*?</script>", "", text, flags=re.S)).encode()
            status = "blocked" if text and CHALLENGE.search(text[:5000]) and len(text) < 20000 else "ok"
            return {"status": status, "code": r.status, "final": r.geturl(), "sha256": hashlib.sha256(norm).hexdigest()}
    except urllib.error.HTTPError as e:
        kind = "blocked" if e.code in (401, 403, 429) else "dead" if e.code in (404, 410) else "error"
        return {"status": kind, "code": e.code, "final": url}
    except Exception as e:  # noqa: BLE001
        return {"status": "error", "code": None, "final": url, "error": str(e)[:200]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--limit", type=int, default=400)
    ap.add_argument("--per-host-delay", type=float, default=5.0)
    ap.add_argument("--out", default="recheck-report.md")
    ap.add_argument("--fingerprints", default="sources/fingerprints.json")
    ap.add_argument("--write-fingerprints")
    a = ap.parse_args()
    root = pathlib.Path(a.root)
    urls = collect(root)
    fp_path = root / a.fingerprints
    prev = json.loads(fp_path.read_text()) if fp_path.exists() else {}
    order = sorted(urls, key=lambda u: (prev.get(u, {}).get("checked") or "", u))[: a.limit]
    robots, last_hit, results = Robots(), {}, {}
    today = dt.date.today().isoformat()
    for u in order:
        host = urllib.parse.urlsplit(u).netloc
        if not robots.allowed(u):
            results[u] = {"status": "robots-disallowed", "checked": today}
            continue
        wait = a.per_host_delay - (time.monotonic() - last_hit.get(host, -1e9))
        if wait > 0:
            time.sleep(wait)
        r = fetch(u)
        last_hit[host] = time.monotonic()
        if r["status"] == "error":   # one retry on a network error
            time.sleep(a.per_host_delay)
            r = fetch(u)
        r["checked"] = today
        old = prev.get(u, {}).get("sha256")
        if r.get("sha256") and old and old != r["sha256"]:
            r["status"] = "changed"
        if r["status"] == "ok" and r["final"].rstrip("/") != u.rstrip("/"):
            r["status"] = "redirected"
        results[u] = r
    groups = {}
    for u, r in results.items():
        groups.setdefault(r["status"], []).append(u)
    lines = [f"# Source re-check {today}", "",
             f"{len(urls)} cited URLs; {len(results)} checked this run (limit {a.limit}); "
             + ", ".join(f"{k}: {len(v)}" for k, v in sorted(groups.items())), "",
             "Dry run: no data was changed. For each finding, open the source, then fix the fact or its citation in a PR "
             "(UPDATING.md). `changed` means the page text differs from the last fingerprint, not that a fact changed.", ""]
    for k in ("dead", "changed", "redirected", "blocked", "robots-disallowed", "error"):
        if groups.get(k):
            lines += [f"## {k} ({len(groups[k])})", ""]
            for u in sorted(groups[k]):
                r = results[u]
                extra = f" -> {r['final']}" if k == "redirected" else f" (HTTP {r.get('code')})" if r.get("code") else ""
                lines.append(f"- {u}{extra} — cited in {', '.join(urls[u][:3])}{' ...' if len(urls[u]) > 3 else ''}")
            lines.append("")
    pathlib.Path(a.out).write_text("\n".join(lines) + "\n")
    if a.write_fingerprints:
        merged = dict(prev)
        for u, r in results.items():
            merged[u] = {k: r[k] for k in ("checked", "sha256", "final", "code") if k in r} | ({} if r.get("sha256") else {"sha256": prev.get(u, {}).get("sha256")})
        pathlib.Path(a.write_fingerprints).write_text(json.dumps(merged, indent=1, sort_keys=True) + "\n")
    print(f"{a.out}: " + ", ".join(f"{k} {len(v)}" for k, v in sorted(groups.items())))


if __name__ == "__main__":
    main()
