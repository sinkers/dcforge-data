# Contributing to dcforge-data

Every change is a pull request. Every changed fact names a public source a reviewer can open.

## Ways a correction arrives

1. **From the dcforge service (reviewed corrections).** A signed-in user overrides a value in the viewer and submits
   it as a correction, with its basis (`published`, `quoted`, `distributor`, `derived`, `estimate`, `allowance`) and
   evidence (a URL or a document, a page, and a note). A reviewer in the service approves it. The service then opens
   a PR here on branch `refarch/correction-<n>`. That PR changes only the field, appends the evidence to the item's
   `sources`, and adds a `corrections[]` entry naming the submitter and the reviewer. A maintainer here still
   reviews and merges it. Approval in the service does not merge anything.
2. **Manual PR with evidence.** Edit the YAML and cite the source:
   - In a `catalogue/models/**` file, wrap the fact: `weight_kg: {v: 130, conf: published, src: [my-key]}`, and add
     `{key: my-key, kind: datasheet, title: ..., url: ..., accessed: YYYY-MM-DD, public: true}` to `sources`.
   - In architectures and lean items, add the source to `sources` and set the value.
   - Say in the PR which page, table or figure the value comes from.
3. **Vendor contributions.** See UPDATING.md section 3. In short: a vendor may propose its own products' data, under
   the same evidence rule, with a public datasheet or manual.

## Rules

- **Public sources only.** A fact must come from a document anyone can read: a datasheet, a user manual, a product
  page or a published reference architecture. Data under NDA, private quotes, customer documents and login-gated
  pages do not belong here. Put them in your own private project overlay.
- **No guessing.** If a vendor does not publish a figure, set it to `null` and add a note saying where you looked
  (`not_published: ...`). A planning number is allowed only when it is labelled `conf: allowance` or `estimate` and
  carries a basis.
- **Facts, not recommendations.** No ranking, no "best". The comparison matrix states what each source says.
- **No project or customer data.** That covers site names, customer names, internal document names, account ids,
  hostnames and anyone's private figures. CI runs `scripts/privacy_scan.py` and fails on hits.
- Keep the file format: the YAML key order, comments and flow style stay as they are. Patch the field. Do not
  re-dump the whole file.

## Checks (CI runs them on every PR)

```sh
pip install pyyaml jsonschema
python3 scripts/privacy_scan.py
python3 scripts/check_schema.py
python3 <sd-dc>/dcforge/equipment/tools/validate.py catalogue/models
python3 <sd-dc>/dcforge/tools/build_db.py --data . --json /tmp/catalogue.json
```

A new architecture also needs an ontology overlay, built with `<sd-dc>/dcforge/tools/build_overlays.py --data .`.
At least one example layout must generate from it.

## Licence of contributions

Contributions are accepted under the repo's MIT licence. Cited facts remain facts of their sources.
