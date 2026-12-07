# Changelog

Versions follow UPDATING.md section 4. Each release attaches `catalogue.json`, `dcforge.sqlite` and `SHA256SUMS`.

## v0.1.0

First public release of the dcforge catalogue, split from the toolkit's working repo:
- 10 published reference architectures (NVIDIA DGX SuperPOD and BasePOD, NVIDIA Enterprise RA, Supermicro), with
  per-architecture ontology overlays.
- 199 `equipment@0.2` models with faces, and 20 lean seed items. Generic passive items carry labelled planning
  allowances. Two items still lack hardware figures: the UFM Enterprise Appliance 3.5 (weight, power, port detail)
  and the Supermicro in-rack CDU (envelope, weight, power). They are stated as not published, not estimated.
- Software layers, tools, sizing bands, host minimums, virtualisation overheads and management servers.
- Rules: cabling (reach, trays, structured cabling), thermal config (user-configurable inlet limits), storage sizing
  (no default TB per GPU: none is published).
- 3D specs and measurements for 54 items (no generated GLB, STEP or PNG).
- The cluster-ops feature map data, and the comparison matrix with its sources.
- Public research reports.
