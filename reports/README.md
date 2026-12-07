# Research reports

These are public research notes written while building dcforge (7 Dec 2026). They are factual: what each source
says, with citations. They make no product recommendation. File paths inside the reports date from the
toolkit's working repo. Here is where those paths live now:

| Path in a report | Now |
|---|---|
| `data/*.yaml` (rules) | `catalogue/rules/` |
| `data/*.yaml` (research), `equipment/data/comparison.yaml` | `catalogue/research/` |
| `data/sources.yaml` | `sources/sources.yaml` |
| `equipment/models/` | `catalogue/models/` |
| `equipment/models3d/` | `catalogue/models3d/` |
| `cluster-ops/data/` | `catalogue/cluster-ops/`, `sources/cluster-ops-sources.yaml` |
| `tools/...` | sd-dc `dcforge/tools/...` (code) |

The HTML pages are built from the data by sd-dc tools: `build_comparison.py`, `build_agentic_map.py`,
`build_cluster_ops_map.py` and `equipment/tools/build_comparison.py`.
