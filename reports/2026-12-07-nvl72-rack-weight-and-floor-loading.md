# NVL72 rack weight and floor loading (stream F, 7 Dec 2026)

**Answer.** A loaded GB300 NVL72 rack weighs about **1.6 t**. The vendor figures sit between 1,497 kg and 1,600 kg. The GB300 compute rack in our layouts shows 26.8 kg only because it adds up tray models that have no weight. It should use the whole-rack figure: **1,580 kg dry, about 1,620 kg with coolant** (estimate, NVIDIA publishes none).

On its own 600 x 1068 mm footprint that is **about 2,500 kg/m² (24.8 kPa)**, with a **point load of about 540 kg** per foot (NVIDIA's convention: total / 3). Two further points:
- The racks it ships in are rated 1,600 kg static and 1,400 kg dynamic, so a loaded rack is at its frame's limit.
- A slab or raised floor rated at the common 7-12 kPa needs a structural check.

| | |
|---|---|
| Whole-rack figures found | 5 published by vendors (Lenovo, ASUS, HPE x2, Dell) |
| NVIDIA figures | none for any NVL72 rack |
| Supermicro, QCT, Gigabyte, Wiwynn, Foxconn, Inventec, MSI | none |
| Coolant volume | no vendor publishes it; estimate 30-50 l |

Confidence labels (`conf`):
- **published**: read in the vendor's own document.
- **estimate**: another vendor's figure or an engineering estimate.
- **derived**: calculated, with the arithmetic shown.

## 1. Whole-rack weights by vendor and basis

| Vendor / product | Platform | Net (dry) | Operating (with coolant) | Shipping (crated) | Empty frame | conf | Source (date, page) |
|---|---|---|---|---|---|---|---|
| Lenovo GB300 NVL72 | GB300 | **~1,580 kg** (3,483 lb). Wet or dry not stated; read as dry because "Rack ships without water" | not published | not published | 185 kg | published | [Lenovo GB300 NVL72 User Guide](https://pubs.lenovo.com/gb300-nvl72/gb300-nvl72_user_guide.pdf), 2nd ed. Aug 2026, p.14 "Rack solution: Approximately 1,580 kg (3,483.3 lbs), depending on the configuration". [LP2357](https://lenovopress.lenovo.com/lp2357.pdf), 30 Aug 2026, p.36 (rack 185 kg), p.24 (ships without water) |
| ASUS XA GB721-E2 | GB300 | **~1,600 kg** | not published | **~1,900 kg** | not published | published | [E28914 User Guide V6](https://dlcdnets.asus.com/pub/ASUS/server/XA%20GB721-E2/Manual/E28914_XA_GB721-E2_UM_V6_WEB.pdf), Nov 2026, PDF p.12 §1.1.1 "Net weight ~1,600kg / Gross weight ~1,900kg / 2300 x 600 x 1159 mm (with casters)". Ships with only "a residual amount of nitrogen gas and PG25 coolant" (§2.1.2) |
| HPE (NVIDIA GB300 NVL72 by HPE) | GB300 | not published | **1,497 kg** (3,300 lb "Fully Loaded (with PGW)") | not published | not published | published | QuickSpecs a50009244enw v2, 4 May 2026, p.5. hpe.com timed out, so this was read from a [reseller mirror](https://serverswitch.ir/quickspecs/NVIDIA%20GB300%20NVL72%20by%20HPE.pdf). PGW = propylene glycol water |
| Dell PowerEdge XE9712 (IR9048, 750 x 1200 mm) | GB300 per current page | not published | **1,590 kg** ("Cabinet wet weight 3505.35 pounds") | not published | not published | published | [Dell XE9712 Tech Specs](https://www.dell.com/en-us/shop/ipovw/poweredge-xe9712), read 7 Dec 2026. The spec sheet PDF returns 403 |
| HPE (NVIDIA GB200 NVL72 by HPE) | GB200 | not published | **~1,472 kg** (3,245 lb "with PGW") | not published | not published | estimate | QuickSpecs a50009224enw. Read only in the search engine's excerpt; hpe.com does not answer automated requests |
| NVIDIA DGX GB300 / GB200 | both | **none published** | none | none | none | - | DGX GB user guide (17 Sep 2026), GB200, B300 and B300-XDR SuperPOD RAs, and the H100 DC design guide: no rack weight in any of them |
| NVIDIA Vera Rubin NVL72 | VR | none | none | none | 185 kg (Lenovo LP2527 p.33) | - | Ceiling only: OCP MGX 1.2 "supports an IT payload up to 4000lbs" (1,814 kg, p.17 §5.2); Vertiv MGX v1.2 rack static rating 1,815 kg |
| Supermicro SRS-GB300-NVL72 / SRS-GB200-NVL72 | both | none | none | none | none | - | Datasheets (12 Sep 2025) and product pages have no weight. The generated spec PDF says "Net Weight 48.5 lbs (22 kg)" next to placeholder data ("Super X14-TEST"), so it is not a rack weight |
| QCT, Gigabyte (DLB2-CB1), Wiwynn, Foxconn/Ingrasys, Inventec Artemis, MSI, Pegatron, Wistron | various | none | none | none | none | - | Leaflets and datasheets give dimensions only. gigabyte.com returned 403 |

**Comparison.** The four GB300 figures agree to within 7%: 1,497 kg (wet), 1,580 kg, 1,590 kg (wet, in a wider rack) and 1,600 kg.

HPE's wet figure is *lower* than the Lenovo and ASUS dry figures. That means the coolant is tens of litres, not hundreds, and the build-to-build differences are as large as the coolant. The likely differences are:
- the number of power shelves: 6 or 8
- the top-feed or bottom-feed manifold kit
- the extension frame

Third-party figures we did not adopt:
- SemiAnalysis via TIKR: 1,590 kg, which is Dell's figure.
- Introl: "200 litres of coolant" and "3,000 kg" in the same article.
- Hashrate Index: "~4,000 lb" for Vera Rubin, with no source given.

**Planning values written to `nvidia/dgx-gb300-nvl72.yaml`:**
- net **1,580 kg** (estimate, Lenovo)
- operating **1,620 kg** (estimate)
- shipping **1,900 kg** (estimate, ASUS)
- if the vendor is not fixed, plan on 1,640 kg (ASUS + coolant)

**`dgx-gb200-nvl72.yaml`:** operating **1,472 kg** (HPE). The value is unchanged, but the file now says it is a wet figure.

## 2. Component breakdown (GB300 NVL72, 600 x 1068 mm MGX rack)

| Item | Qty | Unit kg | Subtotal kg | conf | Source |
|---|---|---|---|---|---|
| 48U MGX rack frame | 1 | 185 | 185 | published (Lenovo) | LP2357 p.36. Vertiv MGX v1.1 frame: net 180 kg, transport 200 kg ([SL-80496](https://www.vertiv.com/49912c/globalassets/shared/vertiv-mgxrack_data-sheet_emea_english_sl-80496_rev0426.pdf) p.2) |
| Compute tray | 18 | 29 | 522 | published (Lenovo) | LP2357 p.12. ASUS XA NMB3N-E1: 28 kg net, 32 kg gross (UM p.15) |
| NVLink switch tray | 9 | 17 | 153 | published (Lenovo) | LP2357 p.13 |
| Management switch SN2201 | 2 | 11.39 | 22.8 | published (Lenovo) | LP2357 p.36 |
| DC busbar (1400 A) | 1 | 31 | 31 | published (OCP spec target) | OCP MGX [1.0](https://www.opencompute.org/documents/mgx-accelerated-computing-rack-and-trays-specification-101024-pdf) p.40 and [1.2.0](https://www.opencompute.org/wp-content/uploads/2026/10/MGX-Accelerated-Computing-Rack-and-Trays-Specification-1.2.0-Final.pdf) p.37 "typical weight of 31 kg" |
| 33 kW power shelf (6 x 5.5 kW) | 6-8 | not published | - | - | Lenovo gives dimensions only: 448 x 718.5 x 43.6 mm |
| Rear manifolds, hoses | 2 | not published | - | - | - |
| NVLink cable cartridges (spine) | 4 | not published | - | - | - |
| **Known parts** | | | **913.8** | derived | sum of the rows above |
| **Residual** (shelves, manifolds, cartridges, extension frame, cabling) | | | **~666** | derived | 1,580 - 913.8 |
| Coolant in rack | 30-50 l | 1.024 kg/l | **~41** | estimate | No volume published by any vendor, NVIDIA or OCP. The estimate is about 1 l per tray loop x 27, plus 2 rear manifolds of about 4 l each, plus hose tails. PG25 density 1.024 kg/l at 20 °C ([Clariant Antifrogen PG 25](https://www.clariant.com/en/products/antifrogen-pg-25)). The OCP PG25 base spec gives no density value |

**Deriving the rack weight from components fails.** The cartridges, shelves and manifolds have no published weight, and they make up about 42% of the rack. A sum of the trays (about 700 kg) or of the known parts (about 914 kg) understates the rack by 40-55%. This is why stream A should use the whole-rack figure.

Component weights are now in:
- `nvidia/gb300-compute-tray.yaml`: 29 kg (estimate)
- `nvidia/nvlink-switch-tray.yaml`: 17 kg (estimate)
- `nvidia/nvl72-busbar.yaml`: 31 kg (published)

`nvidia/nvl72-power-shelf-33kw.yaml` and `nvidia/nvl72-rack-manifold.yaml` record that the weight was looked for and not found.

## 3. Floor loading

Distributed load is calculated over the rack's own footprint, with no share of the aisle. The point load follows NVIDIA's convention, total / 3 ([DG-11301-001 v4](https://docs.nvidia.com/dgx-superpod/design-guides/dgx-superpod-data-center-design-h100/latest/_downloads/9928713c379aa7ae4ab09fc22506fa01/nvidia-dgx-superpod-data-center-design-dgx-h100.pdf) p.30, Table 17: 650 lb rack gives a 217 lb point load; 1,500 lb gives 500 lb). In effect, one of the four feet carries nothing.

| Rack | Weight used (basis) | Footprint | kg/m² (kPa) | Point load kg (/3, /4) | Rack frame rating |
|---|---|---|---|---|---|
| GB300 NVL72, planning value | 1,620 kg (operating, estimate) | 600 x 1068 = 0.641 m² | **2,528 (24.8)** | **540**, 405 | 1,600 kg static / 1,400 kg dynamic (Vertiv MGX v1.1). Vertiv SmartIT for GB300 NVL72: 3,500 lb (1,588 kg) static / 3,000 lb (1,361 kg) dynamic ([SL-80699](https://www.vertiv.com/4a9fd7/globalassets/shared/vertiv-smartit-for-nvidia-gb300-nvl72_datasheet_englis_sl-80699.pdf)) |
| Lenovo GB300 | 1,580 (dry) | 0.641 m² (0.72 m² with extension frame) | 2,466 (24.2) | 527, 395 | - |
| ASUS XA GB721-E2 | 1,600 (net) | 600 x 1159 = 0.695 m² | 2,301 (22.6) | 533, 400 | - |
| HPE GB300 | 1,497 (wet) | 0.641 m² | 2,336 (22.9) | 499, 374 | - |
| Dell XE9712 / IR9048 | 1,590 (wet) | 750 x 1200 = 0.90 m² | 1,767 (17.3) | 530, 398 | - |
| HPE GB200 | 1,472 (wet) | 0.641 m² | 2,297 (22.5) | 491, 368 | 1,600 kg static (Vertiv MGX v1.1 "for GB200 NVL72") |
| Vera Rubin NVL72 (allowance) | 1,814 payload + 185 frame = 1,999 | 0.641 m² | 3,120 (30.6) | 666, 500 | 1,815 kg static (Vertiv MGX v1.2) |

Vendor statements on floor rating and bracing:
- **Required floor rating:** no vendor states one, for raised floor or for slab. NVIDIA, Lenovo, ASUS, HPE and Dell are all silent. Cisco's resale datasheet for the Supermicro rack says only "verify delivery path, floor loading".
- **Seismic bracing:**
  - NVIDIA shows a seismic base at the bottom of the rack (DGX GB user guide, Figs. 1-2).
  - OCP MGX 1.2 §5.2.2 keeps the ORv3 rear hole pattern for seismic bracing.
  - ASUS ships the rack with seismic brackets inside the crate and removes them at unboxing (UM §2.1.1).
  - NVIDIA's H100 design guide §4.5 says raised floors "may require seismic bracing ... in the subfloor space", designed by a structural engineer.
- **Casters:** the OCP ORv3 base spec tests casters at 700 lb (317.5 kg) per wheel, and compression "SHOULD exceed 1400 lbs (635 kg)" ([ORv3 base spec](https://www.opencompute.org/documents/open-rack-base-specification-version-3-pdf) §6.6.4). A 540 kg point load is within the compression limit but above the creep and life test load. Move racks dry and on their casters only as the rack maker says. Stand them on the levelling feet.
- **Context:** the TIA-942 figure of 7-12 kPa (150-250 lb/ft²) is quoted by TIKR/SemiAnalysis. At about 24 kPa on the footprint, an NVL72 row needs the slab or raised floor checked by a structural engineer, using the whole bay with its aisle share.

### HGX B300 racks in our examples (derived; no vendor publishes a per-rack figure)

NVIDIA, Supermicro and Dell publish weight per server only:
- DGX B300: 168 kg (PSU) or 123 kg (busbar) (DGX B300 user guide)
- SYS-822GS-NB3RT: 119 kg
- SYS-422GS-NB3RT-LCC: 84.6 kg

Neither of the Supermicro B300 SuperCluster datasheets gives a rack weight (Front IO, Aug 2026; NVIDIA AI Factories HGX B300, Mar 2026). The Front IO datasheet gives rack sizes only (48U x 800 x 1470 mm). The figures below take the layout's item weights and add NVIDIA's "typical IT cabinet ... 350 Pounds (158 Kg)" (DG-11301-001 p.30). The 0U rack PDUs and manifolds are unpublished and not included.

| Example rack type | Items (layout `totals.weight_kg`) | + cabinet | Rack kg | Footprint | kg/m² | Point kg (/3) |
|---|---|---|---|---|---|---|
| ERA DGX B300, 2 x DGX B300 AC (C, x16) | 371 | 158 | 529 | 0.96 m² | 551 | 176 |
| SuperPOD B300 XDR, 3 x DGX B300 AC (C, x96) | 547 | 158 | 705 | 0.72 m² | 980 | 235 |
| SuperPOD B300 Spectrum-X, 3 x DGX B300 DC busbar (C, x21) | 394 | 185 (MGX) | 579 | 0.72 m² | 804 | 193 |
| 4 x DGX B300 AC (NVIDIA's "four ... in a single rack", ~56 kW) | 672 + ~43 | 158 | ~873 | 0.72 m² | ~1,213 | ~291 |
| 4 x SYS-822GS-NB3RT (air) | 476 + ~43 | 158 | ~677 | 0.72 m² | ~940 | ~226 |
| ERA SMC 422-LCC, 4 x SYS-422GS-NB3RT-LCC (C, x8) | 378 | 158 | 536 + coolant | 0.96 m² | 558 | 179 |
| SuperCluster B300 LC, 8 x AS-4126GS-NB3RT-LCC (C, x9) | 855 | 158 | 1,013 + coolant | 0.72 m² | 1,407 | 338 |
| ERA Dell XE9780L x4 (C, x8) | 414 | 158 | 572 + coolant | 0.96 m² | 596 | 191 |

For comparison, NVIDIA's own table for 4 x DGX H100 gives 680 kg and a 226 kg point load. The heaviest HGX B300 rack in our examples is about 1 t, roughly two thirds of an NVL72 rack.

## 4. Gaps

- NVIDIA publishes no weight for any NVL72 or Vera Rubin rack, and no B200/B300/GB data-centre design guide with a "Static Weight and Point Load" section. Only the H100 guide has one.
- No vendor publishes an operating weight together with a dry weight, the coolant volume, or a required floor rating.
- No vendor publishes the weight of the power shelf, manifold or cable cartridge.
- Some sources could not be read directly:
  - Dell spec sheet: 403.
  - hpe.com: timeout. The GB300 figures were read from a mirror; the GB200 figure comes from a search excerpt only.
  - Schneider RD109 (GB200 reference design): Akamai block.
  - gigabyte.com: 403.
  - fourweekmba and the SemiAnalysis article: blocked or paywalled.
- Vera Rubin NVL72 has only the MGX 1.2 payload ceiling.
- Per-rack figures for HGX B300 are derived. They do not include rack PDUs: the ServerTech C4G36RC weight is unpublished in the catalogue.

## Files changed

The new fields are documented in `equipment/SCHEMA.md` §3.1 (0.2.1):
- `physical.weight.{operating_kg, rack_empty_kg, coolant_l, coolant_kg, components_kg, basis}`
- `physical.floor_load`

The following model files were updated (`tools/validate.py models/` passes):
- `nvidia/dgx-gb300-nvl72`, `nvidia/dgx-gb200-nvl72`, `nvidia/vera-rubin-nvl72`
- `nvidia/gb300-compute-tray`, `nvidia/nvlink-switch-tray`, `nvidia/nvl72-busbar`, `nvidia/nvl72-power-shelf-33kw`, `nvidia/nvl72-rack-manifold`, `nvidia/gb200-compute-tray`
- `lenovo/gb300-nvl72-rack`, `asus/xa-gb721-e2`, `dell/poweredge-xe9712`
- `supermicro/srs-gb300-nvl72`, `supermicro/srs-gb200-nvl72`
- new: `hpe/gb300-nvl72`, `hpe/gb200-nvl72`
