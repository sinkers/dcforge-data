#!/usr/bin/env python3
"""Fail if a public file names a private project, account or internal host (run by CI and before every push).

    python3 scripts/privacy_scan.py [paths...]      (default: the whole repo except .git)

Generic patterns come from scripts/privacy-patterns.txt (one regex per line, case-insensitive). Names (private
projects, sites, hosts, account ids) are checked against scripts/privacy-tokens.txt, which holds only truncated
SHA-256 hashes of lowercase words and two-word phrases, so the list itself publishes nothing. Allowed false positives
(e.g. a vendor URL that happens to contain a pattern) go in scripts/privacy-allow.txt as `path:regex` lines.
Base64 data URIs inside HTML reports are skipped.
"""
import hashlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent


def load(name):
    p = HERE / name
    return [ln.strip() for ln in p.read_text().splitlines() if ln.strip() and not ln.startswith("#")] if p.exists() else []


def h(tok):
    return hashlib.sha256(tok.encode()).hexdigest()[:16]


def token_hits(line, hashes):
    words = re.findall(r"[a-z0-9]+", line.lower())
    cands = words + [f"{a} {b}" for a, b in zip(words, words[1:])]
    return [w for w in cands if h(w) in hashes]


def main():
    if sys.argv[1:2] == ["--hash"]:
        print("\n".join(h(w.lower()) for w in sys.argv[2:]))
        return
    pats = [re.compile(x, re.I) for x in load("privacy-patterns.txt")]
    hashes = set(load("privacy-tokens.txt"))
    allow = [(a, re.compile(b, re.I)) for a, b in (ln.split(":", 1) for ln in load("privacy-allow.txt"))]
    targets = [pathlib.Path(x) for x in sys.argv[1:]] or [ROOT]
    hits = 0
    for t in targets:
        files = [t] if t.is_file() else [p for p in t.rglob("*") if p.is_file() and ".git" not in p.parts]
        for p in files:
            if p.resolve() in (HERE / "privacy-patterns.txt", HERE / "privacy-allow.txt", HERE / "privacy-tokens.txt") or p.suffix in (".png", ".glb", ".step", ".sqlite"):
                continue
            try:
                text = p.read_text()
            except (UnicodeDecodeError, OSError):
                continue
            text = re.sub(r"data:image/[a-z]+;base64,[A-Za-z0-9+/=]+", "", text)
            rel = str(p.resolve().relative_to(ROOT)) if p.resolve().is_relative_to(ROOT) else str(p)
            for n, line in enumerate(text.splitlines(), 1):
                for w in token_hits(line, hashes):
                    if any(rel == a and r.search(line) for a, r in allow):
                        continue
                    hits += 1
                    print(f"{rel}:{n}: private name (hashed list): {line.strip()[:160]}")
                for pat in pats:
                    for m in pat.finditer(line):
                        if any(rel == a and r.search(line) for a, r in allow):
                            continue
                        hits += 1
                        print(f"{rel}:{n}: {m.group(0)!r}: {line.strip()[:160]}")
    print(f"{hits} hits")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
