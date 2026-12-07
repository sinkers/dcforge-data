# dcforge-data

This is the public catalogue behind **dcforge**, a software-defined data centre toolkit. It holds the published
reference architectures for GPU clusters, the equipment that fills them, the software that manages them, and the
rules used to size, cable and cool them. Every fact cites its source.

The code that reads this data (generator, viewer, service) is in [`sinkers/sd-dc`](https://github.com/sinkers/sd-dc)
under `dcforge/`. Releases of this repo attach a built `catalogue.json` and a SQLite database.

**Vendor names, model numbers and specifications are facts cited to their public sources** (datasheets, user manuals,
reference architectures and product pages), each with a URL and an access date. Trademarks belong to their owners.
This repo is not affiliated with or endorsed by any vendor. No product is recommended. Where a vendor publishes
no figure, the field is `null` and says so; it is not estimated. Labelled planning allowances
(`conf: allowance` or `estimate`) are marked as such.

## Layout

| Path | What |
|---|---|
| `schema/VERSION`, `schema/v0.1/` | catalogue schema version; JSON Schemas for architectures and lean equipment items; the `equipment@0.2` model format (`equipment-0.2.md`) |
| `catalogue/architectures/` | one published reference architecture per file: scalable unit, node options, fabrics, rack rules, control plane, workload |
| `catalogue/models/<vendor>/` | `equipment@0.2` models: every fact wrapped `{v, conf, src}`, with ports, PSUs, liquid connections and `faces` (front and rear features with positions and tolerance) |
| `catalogue/equipment/` | lean seed items (`equipment@0.1`); a model with the same id wins |
| `catalogue/software/` | software layers, tools (from the cluster-ops feature map), sizing bands, host minimums, virtualisation overheads, management servers |
| `catalogue/rules/` | `cabling.yaml` (reach, media, trays, structured cabling), `thermal.yaml` (inlet limits you configure yourself, fan walls, twin calibration), `storage-sizing.yaml` |
| `catalogue/ontology/` | GPU-cluster connection ontology (IndustroML 0.2 format) and one overlay per architecture |
| `catalogue/models3d/` | 3D specs (`specs/`), the measurements behind them (`measure/`), resolved feature tables and `index.json`. Generated GLB, STEP and PNG files are not stored here |
| `catalogue/research/` | comparison matrix, RA workload wording, agentic stack map, software host minimums, equipment comparison |
| `catalogue/cluster-ops/` | cluster management tooling feature map (22 tools x 157 capabilities) |
| `catalogue/netbox/` | NetBox devicetype-library YAML generated from the models |
| `sources/` | numbered source lists for the comparison matrix and the cluster-ops map |
| `reports/` | public research reports (see `reports/README.md`) |
| `scripts/` | CI helpers: schema checks, privacy scan, scheduled source re-check |

## Use it

```sh
git clone https://github.com/sinkers/sd-dc && git clone https://github.com/sinkers/dcforge-data
python3 sd-dc/dcforge/tools/build_db.py --data dcforge-data       # -> sd-dc/dcforge/db/catalogue.json
python3 sd-dc/dcforge/tools/refarch.py --data dcforge-data generate --arch nvidia-enterprise-ra-hgx-b300 --nodes 32 --out out/era-32
```

Or skip the build and use a released catalogue:
`https://github.com/sinkers/dcforge-data/releases/latest/download/catalogue.json`.

Your own project data (rack templates, defaults, private equipment) belongs in a private **project overlay**
(`--project DIR`). Never put it here. See sd-dc `dcforge/DEPLOY-CONTRACT.md`.

## Change it

Corrections arrive as pull requests that carry evidence. See [CONTRIBUTING.md](CONTRIBUTING.md). The scheduled
source re-check, the reviewed-corrections flow, vendor contributions and releases are covered in
[UPDATING.md](UPDATING.md).

## Licence

MIT, Copyright (c) 2026 Andrew Sinclair. See [LICENSE](LICENSE). The licence covers how this data is compiled and
structured. The facts belong to their sources.
