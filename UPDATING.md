# Keeping dcforge-data up to date

Four processes keep the catalogue true to its sources: a scheduled source re-check, reviewed corrections from the
service, vendor contributions, and versioned releases.

## 1. Scheduled source re-check

`.github/workflows/source-recheck.yml` runs weekly (Monday 03:17 UTC) and on demand. It is a dry run. It reads the
sources and changes no data.

1. `scripts/recheck_sources.py` collects every `url` cited under `catalogue/` and `sources/` (about 1,400 URLs).
2. For each URL, oldest-checked first, up to the run's limit (default 400):
   - it reads the host's `robots.txt` and skips the URL if our User-Agent is disallowed;
   - it waits 5 s between requests to the same host and sends one GET with an honest User-Agent
     (`dcforge-data-source-recheck/...`, linking to this file), no cookies and no credentials;
   - it records the HTTP status, the final URL and a SHA-256 fingerprint of the page text.
3. Each URL gets one status: `ok`, `dead` (404/410), `redirected`, `changed` (the fingerprint differs from the last run),
   `blocked` (401/403/429 or a challenge page) or `robots-disallowed`.
4. The workflow opens one issue labelled `source-recheck`, or comments on the open one, with the findings. The report
   and the fingerprints are kept as a run artifact, and the fingerprints are cached for the next run.

The re-check never tries to get past a block. It does not rotate User-Agents, use headless browsers to beat
challenges, add proxies or retry around 429s. A `blocked` source is for a person to check by hand. Public pages
need no secrets; the workflow uses only the built-in `GITHUB_TOKEN`, to write the issue.

**Triage (maintainer).** For each finding:
- `dead`: find the document's new home (vendor site search or archive). Update the `url` and `accessed` fields. If
  the document is gone, keep the fact and add a note `source withdrawn <date>; archived copy: <url>`, or set the fact
  to `null` if nothing confirms it.
- `changed`: open the page and compare the cited figure. If it changed, open a PR with the new value and the same
  source with a new access date. If only the layout changed, do nothing; the next run takes the new fingerprint.
- `redirected`: update the URL if the new page is the same document.
- `blocked` and `robots-disallowed`: check by hand when the item is next touched.

Close the issue when every finding has a PR or a note.

## 2. Reviewed corrections from the dcforge service

The service (sd-dc `dcforge/service`) lets signed-in users override any value and submit the override as a
correction, with a basis and evidence. Reviewers approve or reject it in the service. On approval, the service
creates a branch here, `refarch/correction-<n>`, and opens a PR against `main` (`DCFORGE_DATA_REPO`, default
`sinkers/dcforge-data`). The PR changes the one field, adds the evidence as a source and records who submitted and
who approved. A maintainer reviews and merges it here, and CI must pass. The service never pushes to `main`
(`DCFORGE_APPLY_MODE=pr`). Items that come from a private project overlay are refused: they have no file here.

## 3. Vendor contributions

Vendors are welcome to correct or add their own products:
- Open a PR (or an issue with the data) from an account that clearly belongs to the vendor, or say who you are in
  the PR.
- Cite a public document for every figure: a datasheet, a user manual or a product page. Unpublished figures stay
  `null`; a vendor statement in a PR is not a source.
- Use `catalogue/models/_template.yaml` for new models. Add `faces` with `method` and `tol_mm` if you have
  dimensioned drawings, and `catalogue/models3d/specs/_template.yaml` for a 3D spec.
- Vendor PRs are reviewed like any other. Wording stays neutral and nothing is ranked.

## 4. Releases and versioning

- Tags are `vMAJOR.MINOR.PATCH`. **PATCH**: corrections and new sources. **MINOR**: new items, architectures or
  fields that old code ignores. **MAJOR**: a schema change that needs new code (`schema/VERSION` changes, and sd-dc
  `dcforge` is updated in step).
- To release: update `CHANGELOG.md` (a `## vX.Y.Z` section), check `.github/sd-dc-ref` names a sd-dc ref whose
  `build_db.py` matches the schema, then tag and push the tag. `.github/workflows/release.yml` validates the data,
  builds `catalogue.json` and `dcforge.sqlite`, writes `SHA256SUMS` and attaches all three to the GitHub release.
- Consumers pin a release URL and, if they want, the checksum (`DCFORGE_CATALOGUE`, `DCFORGE_CATALOGUE_SHA256`), or
  follow `releases/latest/download/catalogue.json`.
- Release at least monthly when `main` has merged changes. Release a patch soon after any correction that changes a
  power, weight or port figure.
