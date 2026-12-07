# GPU server options and in-rack equipment: what each vendor publishes, how the models compare, where the data runs out

Status: research report, 7 December 2026. For: the dcforge rack layout tool (sd-dc).
Data: `models/<vendor>/*.yaml` (144 files, schema `sd-dc/equipment@0.2`, see `SCHEMA.md`); every figure
below comes from those files, each with a cited source, a document version or date where one exists, and a
confidence label. Generated parts: `tools/report_tables.py`; interactive version with filters:
`reports/2026-12-07-server-options-comparison.html`; machine-readable: `data/comparison.yaml`.
This is data and comparison, not a recommendation.

## 1. Answer first

- **Coverage.** 144 model files from 19 vendors: 91 GPU servers, compute trays and
  rack-scale systems across HGX H200, HGX B200, HGX B300, GB200 NVL72, GB300 NVL72, GB200 NVL4 and RTX PRO 6000
  Blackwell Server Edition, plus 53 in-rack items (NVIDIA InfiniBand and Ethernet switches, BlueField-3,
  ConnectX-7/8, rack PDUs, in-rack CDUs, manifolds, a rear-door heat exchanger, a patch panel, storage nodes).
  Gigabyte, Wiwynn and most of MSI are missing: their sites refuse automated clients (HTTP 403) or publish no
  specifications for these platforms (§6).
- **How they compare.** Air-cooled HGX B200/B300 servers (19) are 8–10 RU, 800–1023 mm deep, 116–226 kg, with
  6–12 PSUs of 3.0–6.6 kW (N+N, N+1, 3+3, 4+2, 5+1) and 12.8–19.8 kW of active PSU capacity; the five with a
  published maximum draw 14.3–16.4 kW. Direct-liquid-cooled (DLC) versions (14) are 2–5 RU and 70–103 kg; three
  Dell/Supermicro ones are ORv3 busbar-fed. HGX H200 servers (14) are 6–8 RU, 75–130 kg, 10.2–12.5 kW where
  published. NVL72 racks (12, GB200 and GB300) are 48 RU, 600 mm wide, 1068–1200 mm deep, 1472–1600 kg where
  published, 120–155 kW maximum, busbar-fed from 33 kW shelves. RTX PRO 6000 servers (17) are 2–6 RU,
  22–71 kg, 4–8 GPUs, 3.2–10.8 kW of PSU capacity. Ranges are over the files; matrices in §3.
- **The single largest gap is power.** Only 16 of 91 servers and racks have a vendor-published
  maximum system power. For the rest, `power.nameplate_kw` is the PSU capacity that must carry the load
  (count × rating with redundant units removed), labelled `derived`; where both exist the bound is 0.96–1.34 × the
  published maximum. Typical power is published for
  6. Heat-to-liquid split is published for 6 of 39 liquid-cooled systems (75–95 %); coolant flow for
  a handful; pressure drop for one. Airflow (CFM), ASHRAE class, acoustics, minimum rack depth and list prices are
  almost never published.
- **3D and BIM.** No server vendor publishes STEP, IFC or Revit for these GPU servers. Lenovo publishes
  interactive 3D tours; NVIDIA points to SimReady USD assets of NVL72 racks (registration) and the OCP MGX
  contribution for tray drawings; Dell publishes chassis dimension drawings in its install and service manuals;
  every major vendor publishes labelled front and rear figures. Installer-grade positions therefore have to be
  measured from figures or units (§7).
- **Proof of concept.** The DGX B200 was built at LOD 300 from NVIDIA's user-guide figures: 107 positioned
  features, ±2.5 mm at the rear I/O and PSUs and ±3–4 mm at the front, exported as STEP and glTF with one named
  node per port, and linked to the 18 OS-named interfaces and 6 power ports the cabling uses (§7).

## 2. What is available, by vendor and platform

| Vendor | HGX H100 | HGX H200 | HGX B200 | HGX B300 | GB200 NVL72 | GB300 NVL72 | GB200 NVL4 | RTX PRO 6000 Blackwell SE | Other MGX | Infrastructure | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ASUS | 2 | 1 | 1 | 1 | 2 | 2 |  | 3 |  |  | 12 |
| Cisco |  | 1 |  | 1 |  |  |  | 1 |  |  | 3 |
| CommScope |  |  |  |  |  |  |  |  |  | 1 | 1 |
| CoolIT Systems |  |  |  |  |  |  |  |  |  | 3 | 3 |
| DDN |  |  |  |  |  |  |  |  |  | 1 | 1 |
| Dell |  | 1 | 2 | 4 | 1 |  | 1 | 2 |  |  | 11 |
| HPE |  | 1 | 1 | 2 |  |  |  | 1 | 1 |  | 6 |
| Ingrasys |  |  |  |  |  |  |  | 1 |  |  | 1 |
| Inventec |  |  | 1 | 1 | 1 | 1 |  |  |  |  | 4 |
| Lenovo |  | 2 | 2 | 1 |  | 3 | 1 | 2 |  |  | 11 |
| MSI |  |  |  |  |  |  |  | 2 |  |  | 2 |
| Motivair |  |  |  |  |  |  |  |  |  | 5 | 5 |
| NVIDIA |  | 1 | 1 | 2 | 6 | 2 |  | 1 |  | 19 | 32 |
| QCT |  | 4 |  | 2 | 2 | 2 |  | 1 | 1 |  | 12 |
| Schneider Electric |  |  |  |  |  |  |  |  |  | 4 | 4 |
| Server Technology |  |  |  |  |  |  |  |  |  | 3 | 3 |
| Supermicro |  | 3 | 5 | 6 | 2 | 2 |  | 4 |  | 5 | 27 |
| VAST Data |  |  |  |  |  |  |  |  |  | 3 | 3 |
| WEKA |  |  |  |  |  |  |  |  |  | 3 | 3 |
| **Total** | 2 | 14 | 13 | 20 | 14 | 12 | 2 | 18 | 2 | 47 | 144 |

Rack-scale NVL72 systems are counted once as the rack and once per sub-unit (compute tray, switch tray, power
shelf, busbar, manifold) where the vendor documents the sub-unit; the layout tool needs both (SCHEMA.md §2).
"Infrastructure" = switches, NICs/DPUs, PDUs, CDUs, manifolds, patch panels, storage.

## 3. How they compare: one matrix per platform

One row per attribute, one column per model (GPU servers, trays and racks; infrastructure items are in the HTML page under the Infrastructure filter). Values are as published unless marked. `Nameplate (summary)` is what the layout generator uses: the vendor maximum where published, otherwise the active PSU capacity (marked (d)) or a stated estimate (e). Long values are cut at 38 characters; the files and the HTML page have them in full.

Legend: (d) derived, (e) estimate, (q) vendor quote, (dist) distributor, n/p not published (looked), – not recorded.

### 3.1 HGX H100 (2 models)

| Attribute | ASUS ESC N8-E11 | ASUS ESC N8A-E12 |
|---|---|---|
| Cooling variant | air | air |
| Form | 7U chassis | 7U chassis |
| Status | shipping | eol |
| Rack units (U) | 7 | 7 |
| Width (mm) | 447 | 447 |
| Depth (mm) | 885 | 885 |
| Height (mm) | 306.65 | 306.65 |
| Net weight (kg) | 99 | 99 |
| Max system power (W) | n/p | n/p |
| Nameplate (summary) (kW) | 12 | 12 |
| PSU count | 6 | 6 |
| PSU rating (W) | 3000 | 3000 |
| PSU redundancy | 4+2 | 4+2 or 3+3 |
| PSU inlet | iec-60320-c20 (e) | iec-60320-c20 (e) |
| Airflow | front-to-rear | front-to-rear |
| Airflow (max) (CFM) | n/p | n/p |
| Inlet temperature (°C) | 10–35 | 10–35 |
| GPU | H100 SXM (HGX H100) | H100 SXM 80GB (HGX H100) |
| GPU count | 8 | 8 |
| CPU | 4th/5th Gen Intel Xeon Scalable | AMD EPYC 9004 |
| NICs | 2× Intel X710-AT2 10G RJ45 | 2× Intel X710-AT2 10G RJ45 |
| BMC | AST2600 / ASMB11-iKVM (ASUS) | AST2600 / ASMB11-iKVM (ASUS) |
| Default credentials | n/p | n/p |
| CAD (STEP etc.) | n/p | n/p |
| Labelled drawings | 2 labelled, orthographic | 2 labelled, orthographic |
| LOD reached | 100 (d) | 100 (d) |
| Overall confidence | derived | derived |

### 3.2 HGX H200 (14 models)

| Attribute | ASUS ESC N8-E11V | Cisco UCS C885A M8 Rack Server (H200) | Dell PowerEdge XE9680 | HPE ProLiant Compute XD685 (air cooled) | Lenovo ThinkSystem SR680a V3 | Lenovo ThinkSystem SR685a V3 | NVIDIA DGX H200 | QCT QuantaGrid D74F-7U | QCT QuantaGrid D74H-7U | QCT QuantaGrid D75F-7U | QCT QuantaGrid D75T-7U | Supermicro AS-8125GS-TNHR | Supermicro SYS-421GE-TNHR2-LCC | Supermicro SYS-821GE-TNHR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cooling variant | air | air | air | air | air | air | air | air | air | air | air | air | dlc | air |
| Form | 7U chassis | 8U chassis | 6U chassis | 6U chassis | 8U chassis | 8U chassis | 8U chassis | 7U chassis | 7U chassis | 7U chassis | 7U chassis | 8U chassis | 4U chassis | 8U chassis |
| Status | shipping | shipping | shipping | shipping | withdrawn | withdrawn | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping |
| Rack units (U) | 7 | 8 | 6 | 6 | 8 | 8 | 8 | 7 | 7 | 7 | 7 | 8 | 4 | 8 |
| Width (mm) | 447 | 447 | 482 | 448 | 447 | 447 | 482.3 | 447.8 | 447.8 | 447.8 | 447.8 | 437 | 449 | 437 |
| Depth (mm) | 885 | 800 | 995 | 1049 | 924 | 924 | 897.1 | 886 | 886 | 950 | 950 | 843.28 | 895.35 | 843.28 |
| Height (mm) | 306.65 | 353 | 263.2 | 261.95 | 351 | 351 | 356 | 307.85 | 307.85 | 307.85 | 307.85 | 355.6 | 174 | 355.6 |
| Net weight (kg) | 99 | 120 | 114.05 | 103 | 102.9 | 104.4 | 130.45 | 116.58 | 116.58 | 123 | 123 | 75.3 | 80 | 75.3 |
| Max system power (W) | n/p | 12500 | n/p | n/p | n/p | n/p | 10200 | n/p | n/p | n/p | n/p | n/p | n/p | n/p |
| Nameplate (summary) (kW) | 12 | 12.5 | – | n/p | 10.4 (d) | 10.4 (d) | 10.2 | 12 (d) | 12 (d) | 16 (d) | 16 (d) | 9 (d) | 10.5 (d) | 12 (d) |
| PSU count | 6 | 8 | n/p | n/p | 8 | 8 | 6 | 6 | 6 | 6 | 6 | 6 | 4 | 6 |
| PSU rating (W) | 3000 | 3000 | 2800 | 3000 | 2600 | 2600 | 3300 | 4000 | 4000 | 4000 | 4000 | 3000 | 5250 | 3000 |
| PSU redundancy | 4+2 | 4+2 (54 V) and 1+1 (12 V) | redundant (scheme not on page) | n/p | N+N | N+N | 4+2 | 3+3 | 3+3 | 4+2 | 4+2 | 3+3 | 2+2 | 4+2 |
| PSU inlet | iec-60320-c20 (e) | n/p | n/p | n/p | iec-60320-c20 | iec-60320-c20 | iec-60320-c20 | n/p | n/p | n/p | n/p | – | iec-60320-c20 (e) | – |
| Airflow | front-to-rear | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear | front-to-rear | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) |
| Airflow (max) (CFM) | n/p | – | – | – | 1461 | 1457 | – | n/p | n/p | n/p | n/p | n/p | n/p | n/p |
| Inlet temperature (°C) | 10–35 | 5–35 | n/p | n/p | 10–35 | 10–35 | 5–30 | 5–35 | 5–35 | 5–35 | 5–35 | 10–35 | 10–35 | 10–35 |
| Liquid connectors | – | – | – | – | – | – | – | – | – | – | – | – | id: lq-supply | – |
| GPU | H200 SXM 141GB (HGX H200) | H200 SXM (alt H100 SXM) | H200 SXM5 141GB (H100 SXM5 80GB optio… | H200 SXM 141GB (HGX H200 8-GPU, S3P89… | H200 SXM5 (or H100 SXM5) | H200 SXM5 (alt H100 SXM5 | H200 SXM | H200 SXM5 (HGX H200 8-GPU) | H100 or H200 SXM5 (HGX 8-GPU) | H200 SXM5 (HGX H200 8-GPU) | H200 SXM5 (HGX H200 8-GPU) | H200 SXM | H200 SXM | H200 SXM |
| GPU count | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| CPU | 4th/5th Gen Intel Xeon Scalable | AMD EPYC 9004 / 9005 | Intel Xeon Scalable 5th Gen (up to 64… | AMD EPYC 9005 (9645/9655/9565/9535/95… | 5th Gen Intel Xeon Scalable | AMD EPYC 9005 (Turin) / 9004 (Genoa) | Intel Xeon Platinum 8480C | 5th/4th Gen Intel Xeon Scalable | 5th/4th Gen Intel Xeon Scalable | 5th/4th Gen Intel Xeon Scalable | AMD EPYC 9005 | AMD EPYC 9004 (SP5), up to 128C | 5th/4th Gen Intel Xeon Scalable (LGA-… | 5th/4th Gen Intel Xeon Scalable (LGA-… |
| NICs | 2× Intel X710-AT2 10G RJ45 | – | 1× OCP 3.0 (optional); 1× 2x 1GbE LOM… | × customer-selected: CX-7 NDR OSFP/QS… | – | – | 8× ConnectX-7 single-port 400G OSFP | – | – | – | – | – | – | – |
| DPUs | – | – | – | × BlueField-3 B3220 / B3140H / BF3 32… | – | – | – | – | – | – | – | – | – | – |
| BMC | AST2600 / ASMB11-iKVM (ASUS) | OpenBMC-based host BMC on DC-SCM | iDRAC9 (Dell iDRAC) / iDRAC9 | HPE iLO 6 ASIC / iLO 6 | AST2600 / XClarity Controller 2 (XCC2) | AST2600 / XClarity Controller 2 (XCC2) | – | AST2600 (e) | AST2600 (e) | AST2600 (e) | AST2600 (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) |
| Default credentials | n/p | fixed-default | unique-per-unit (e) | unique-per-unit | fixed-default | fixed-default | set-at-first-boot | n/p | n/p | n/p | n/p | unique-per-unit | unique-per-unit | unique-per-unit |
| CAD (STEP etc.) | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p |
| BIM (Revit/IFC) | – | – | – | – | – | – | – | – | – | – | – | n/p | n/p | n/p |
| Labelled drawings | 2 labelled, orthographic | 1 labelled, orthographic | 1 labelled, orthographic | 1 labelled, orthographic | 2 labelled, orthographic | 2 labelled, orthographic | 2 labelled | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) |
| LOD reached | 100 (d) | 100 (d) | 0 (d) | 0 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) |
| Overall confidence | derived | published | published | published | derived | derived | published | derived | derived | derived | derived | derived | derived | derived |

### 3.3 HGX B200 (13 models)

| Attribute | ASUS ESC NB8-E11 | Dell PowerEdge XE9680L | Dell PowerEdge XE9685L | HPE ProLiant Compute XD685 (direct liquid cooling) | Inventec P9000AG7 (AC) | Lenovo ThinkSystem SR680a V3 with B200 | Lenovo ThinkSystem SR780a V3 | NVIDIA DGX B200 | Supermicro AS-4126GS-NBR-LCC | Supermicro AS-A126GS-TNBR | Supermicro SYS-422GS-NBRT-LCC | Supermicro SYS-822GS-NBRT | Supermicro SYS-A21GE-NBRT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cooling variant | air | dlc | dlc | dlc | air | air | dlc | air | dlc | air | dlc | air | air |
| Form | 10U chassis | 4U chassis (upper 2U 447 mm wide, low… | 4U chassis (upper 2U 447 mm wide, low… | 5U chassis | 10U chassis | 8U chassis | 5U chassis | 10U chassis | 4U chassis | 10U chassis | 4U chassis | 8U chassis | 10U chassis |
| Status | eol | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping |
| Rack units (U) | 10 | 4 | 4 | 5 | 10 | 8 | 5 | 10 | 4 | 10 | 4 | 8 | 10 |
| Width (mm) | 447 | 447 | 447 | 448 | 448 | 447 | 447 | 447.1 (d) | 449 | 449 | 448 | 449 | 449 |
| Depth (mm) | 885 | 1025.62 | 1025.62 | 1049 | 850 | 943 | 942 | 897.1 | 895.35 | 843.28 | 991.4 | 950 | 843.28 |
| Height (mm) | 435.95 | 174.3 | 174.3 | 217.7 | 441 | 351 | 219 | 444 | 174 | 438.8 | 174 | 356 | 438.8 |
| Net weight (kg) | 121 | 91.63 | 94.6 | 103 | n/p | 116 | 92 | 142.4 | 92 | 133 | 85 | 133 | 133 |
| Max system power (W) | n/p | n/p | n/p | n/p | n/p | n/p | n/p | 14300 | n/p | n/p | n/p | n/p | n/p |
| Nameplate (summary) (kW) | 15 | – | – | n/p | n/p | 12.8 (d) | 12.8 (d) | 14.3 | 13.2 (d) | 15.75 (d) | 13.2 (d) | 19.8 (d) | 15.75 (d) |
| PSU count | 6 | n/p | n/p | 12 | 8 | 8 | 8 | 6 | 4 | 6 | 4 | 6 | 6 |
| PSU rating (W) | 3000 | 3000 | 3000 | 3000 | 3300 | 3200 | 3200 | 3300 | 6600 | 5250 | 6600 | 6600 | 5250 |
| PSU redundancy | 5+1 | hot swap redundant (scheme not on pag… | hot swap redundant (scheme not on pag… | n/p | 54 V: 4+2; 12 V: 1+1 | N+N | N+N | 5+1 | 2+2 | 3+3 | 2+2 | 3+3 | 3+3 |
| PSU inlet | iec-60320-c20 (e) | n/p | n/p | n/p | n/p | iec-60320-c20 | iec-60320-c20 | iec-60320-c20 | iec-60320-c20 (e) | iec-60320-c20 (e) | iec-60320-c20 (e) | iec-60320-c20 (e) | iec-60320-c20 (e) |
| Airflow | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear | front-to-rear | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) |
| Airflow (max) (CFM) | n/p | – | – | – | – | 1835 | – | 1550 | n/p | n/p | n/p | n/p | n/p |
| Inlet temperature (°C) | 10–35 | n/p | n/p | n/p | n/p | 10–35 | 10–35 | 10–35 | 10–35 | 10–35 | 10–35 | 10–35 | 10–35 |
| Heat to liquid (%) | – | n/p | n/p | n/p | – | – | 75 | – | – | – | 87 | – | – |
| Liquid connectors | – | n/p | n/p | n/p | – | – | quick-disconnect hoses to Neptune rac… | – | id: lq-supply | – | id: lq-supply | – | – |
| GPU | B200 SXM 180GB (HGX B200) | B200 SXM 180GB (H200 SXM 141GB option) | B200 SXM 180GB | B200 SXM 192GB (S3W20A); H200 DLC opt… | B200 SXM | B200 SXM6 | B200 SXM6 (alt H100 SXM5) | B200 SXM | B200 SXM | B200 SXM | B200 SXM | B200 SXM | B200 SXM |
| GPU count | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| CPU | 4th/5th Gen Intel Xeon Scalable | Intel Xeon Scalable 5th Gen up to 64c | AMD EPYC 9005 up to 192c | AMD EPYC 9005 (9645/9655/9565/9535/95… | AMD EPYC 9005 | 5th Gen Intel Xeon Scalable (Emerald … | 5th Gen Intel Xeon Scalable | Intel Xeon Platinum 8570 | AMD EPYC 9005/9004, up to 192C | AMD EPYC 9005/9004 | Intel Xeon 6700 P-core (LGA-4710), up… | Intel Xeon 6700/6500 P-core (LGA-4710… | 5th/4th Gen Intel Xeon Scalable (LGA-… |
| NICs | 1× Intel X710-AT2 10G RJ45 | 1× OCP 3.0 (x8) | 1× OCP 3.0 (x8) | × customer-selected: CX-7 NDR OSFP/QS… | – | 8× ConnectX-7 NDR400 OSFP 1-port (4XC… | – | 8× ConnectX-7 single-port 400G OSFP (… | – | – | – | – | – |
| DPUs | – | – | – | × BlueField-3 B3220 / B3140H / BF3 32… | – | 2× BlueField-3 B3220 VPI 2x200G (4XC7… | – | 2× BlueField-3 dual-port 400G QSFP112 | – | – | – | – | – |
| BMC | AST2600 / ASMB11-iKVM (ASUS) | iDRAC9 (Dell iDRAC) / iDRAC9 | iDRAC9 (Dell iDRAC) / iDRAC9 | HPE iLO 6 ASIC / iLO 6 | AST2600 | AST2600 / XClarity Controller 2 (XCC2… | AST2600 / XClarity Controller 2 (XCC2) | NVIDIA DGX BMC (web UI, KVM, virtual … | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) |
| Default credentials | n/p | unique-per-unit (e) | unique-per-unit (e) | unique-per-unit | not_published | fixed-default | fixed-default | set-at-first-boot | unique-per-unit | unique-per-unit | unique-per-unit | unique-per-unit | unique-per-unit |
| CAD (STEP etc.) | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p |
| BIM (Revit/IFC) | – | – | – | – | – | – | – | n/p | n/p | n/p | n/p | n/p | n/p |
| Labelled drawings | 2 labelled, orthographic | 1 labelled, orthographic | 1 labelled, orthographic | 1 labelled, orthographic | – | 3 labelled, orthographic | 3 labelled, orthographic | 5 labelled, orthographic | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) |
| LOD reached | 100 (d) | 0 (d) | 0 (d) | 0 (d) | 0 (d) | 100 (d) | 100 (d) | 300 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) |
| Overall confidence | derived | published | published | published | not_published | derived | derived | published | derived | derived | derived | derived | derived |

### 3.4 HGX B300 (20 models)

| Attribute | ASUS XA NB3I-E12 | Cisco UCS C880A M8 Rack Server | Dell PowerEdge XE9780 | Dell PowerEdge XE9780L | Dell PowerEdge XE9785 | Dell PowerEdge XE9785L | HPE Compute XD690 | HPE ProLiant Compute XD685 (B300 direct liquid cooling, high power) | Inventec P9000G7 (AC) | Lenovo ThinkSystem SR680a V4 | NVIDIA DGX B300 (AC / PSU version) | NVIDIA DGX B300 (DC busbar version) | QCT QuantaGrid D75H-10U | QCT QuantaGrid D75L-3U | Supermicro AS-4126GS-NB3RT-LCC | Supermicro AS-8126GS-NB3RT | Supermicro SYS-222GS-NB3OT-ALC | Supermicro SYS-422GS-NB3RT-ALC | Supermicro SYS-422GS-NB3RT-LCC | Supermicro SYS-822GS-NB3RT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cooling variant | air | air | air | dlc | air | dlc | air | dlc | air | air | air | air | air | dlc | dlc | air | dlc | dlc | dlc | air |
| Form | 9U chassis | 10U chassis | 10U chassis | 3OU ORv3 sled in Dell IR7000 rack | 10U chassis | 3OU ORv3 sled in Dell IR7000 rack | 10U chassis | 5U chassis | 10U chassis | 8U chassis | 10U chassis | 10U chassis | 10U chassis | 3U node in 19in MGX 1.1 rack | 4U chassis | 8U chassis | 2U chassis | 4U chassis | 4U chassis | 8U chassis |
| Status | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping |
| Rack units (U) | 9 | 10 | 10 | 3 (d) | 10 | 3 (d) | 10 | 5 | 10 | 8 | 10 | 10 | 10 | 3 | 4 | 8 | 2 | 4 | 4 | 8 |
| Width (mm) | 447 | 447 | 482.3 | 537 | 482.3 | 537 | 447 | 448 | 448 | 447 | 482.6 | 482.6 | 447 | 438 | 448 | 449 | 537 | 448 | 448 | 449 |
| Depth (mm) | 945 | 800 | 1023 | 974.15 | 1023 | 889.65 | 800 | 1049 | 850 | 924 | 904.2 | 904.2 | 800 | 864.5 | 896.8 | 950 | 805 | 991.4 | 896.8 | 950 |
| Height (mm) | 394.5 | 441 | 439.5 | 140.5 | 439.5 | 140.5 | 441.7 | 217.7 | 441 | 351 | 442 | 442 | 441.75 | 131.7 | 174 | 356 | 94 | 174 | 174 | 356 |
| Net weight (kg) | 120 | 164 | 156 | 92.6 | 163.65 | 95 | 226 | 103 | n/p | 124.7 | 168 | 123 | n/p | n/p | 92 | 119 | 70 | 101 | 84.6 | 119 |
| Max system power (W) | n/p | 14300 | n/p | n/p | n/p | n/p | 16400 | n/p | n/p | n/p | 14500 | 15000 | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p |
| Nameplate (summary) (kW) | 16 | 14.3 | 19.2 (e) | n/p | 19.2 (e) | n/p | 16.4 | n/p | n/p | 16 (d) | 14.5 | 15 | 19.2 (d) | n/p | 13.2 (d) | 19.8 (d) | n/p | 13.2 (d) | 13.2 (d) | 19.8 (d) |
| PSU count | 10 | 12 | 12 | 0 | 12 | 0 | 12 | 12 | 8 | 8 | 12 | 0 | 12 | n/p | 4 | 6 | – | 4 | 4 | 6 |
| PSU rating (W) | 3200 | 3200 | 3200 | – | 3200 | – | 3200 | 3000 | 3300 | 3200 | 3200 | – | 3200 | – | 6600 | 6600 | – | 6600 | 6600 | 6600 |
| PSU redundancy | 5+5 | N+N | hot swap redundant (scheme not on pag… | – | hot swap redundant (scheme not on pag… | – | N+N | n/p | 54 V: 5+1; 12 V: 1+1 | N+1 (3200 W AC, 6 or 8 PSUs); 3800 W … | N+N | power shelves in rack (external) | N+N (6+6) | – | 2+2 | 3+3 | – | 2+2 | 2+2 | 3+3 |
| PSU inlet | iec-60320-c20 (e) | iec-60320-c20 | n/p | – | n/p | – | iec-60320-c20 | n/p | n/p | iec-60320-c20 | iec-60320-c20 | – | n/p | – | iec-60320-c20 (e) | iec-60320-c20 (e) | – | iec-60320-c20 (e) | iec-60320-c20 (e) | iec-60320-c20 (e) |
| Busbar (V) | – | – | – | 54 (e) | – | 54 (e) | – | – | – | – | – | 54 | – | – | – | – | 48-52 | – | – | – |
| Airflow | front-to-rear | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear | front-to-rear | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) |
| Airflow (max) (CFM) | n/p | – | – | – | – | – | – | – | – | 1777 | – | – | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p |
| Inlet temperature (°C) | 10–35 | 5–35 | n/p | n/p | n/p | n/p | 5–35 | n/p | n/p | 10–35 | 10–35 | 10–35 | 5–35 | 5–35 | 10–35 | 10–35 | 10–35 | 10–35 | 10–35 | 10–35 |
| Heat to liquid (%) | – | – | – | n/p | – | n/p | – | n/p | – | – | – | – | – | n/p | – | – | – | 95 | 87 | – |
| Liquid connectors | – | – | – | n/p | – | n/p | – | n/p | – | – | – | – | – | – | id: lq-supply | – | id: lq-supply | id: lq-supply | id: lq-supply | – |
| GPU | B300 SXM (HGX B300) | B300 SXM (HGX B300 NVL8) | B300 SXM6 270GB (B200 180GB option) | B300 SXM6 (B200 180GB option) | B300 SXM6 270GB | B300 SXM (page: '1200W SXM7') | B300 SXM6 288GB (HGX B300, S6A37A) | B300 SXM 288GB (S4W08A) | B300 SXM | B300 SXM (HGX B300 NVL8) | B300 SXM (Blackwell Ultra) | B300 SXM (Blackwell Ultra) | B300 SXM (HGX B300 8-GPU) | B300 SXM (HGX B300 8-GPU) | B300 SXM (Blackwell Ultra) | B300 SXM (Blackwell Ultra) | B300 SXM (Blackwell Ultra) | B300 SXM (Blackwell Ultra) | B300 SXM (Blackwell Ultra) | B300 SXM (Blackwell Ultra) |
| GPU count | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| CPU | Intel Xeon 6 (6700P series) | Intel Xeon 6776P (6767P on B308) | Intel Xeon 6 (6th Gen Xeon Scalable) … | Intel Xeon 6 up to 72c | AMD EPYC 9005 up to 192c | AMD EPYC 9005 up to 192c | Intel Xeon 6776P or 6767P, 64c, 350 W | AMD EPYC 9005 (9645/9655/9565/9535/95… | Intel Xeon 6 6700E / 6700P / 6500P | Intel Xeon 6700P (Granite Rapids), up… | Intel Xeon Platinum 6776P | Intel Xeon Platinum 6776P | Intel Xeon 6 (P-core) | Intel Xeon 6 (P-core) | AMD EPYC 9005/9004, up to 192C | AMD EPYC 9005 (up to 384C/768T total) | Intel Xeon 6700 P-core (LGA-4710), up… | Intel Xeon 6700 P-core (LGA-4710), up… | Intel Xeon 6700 P-core (LGA-4710), up… | Intel Xeon 6700 P-core (LGA-4710), up… |
| NICs | 8× ConnectX-8 SuperNIC 800G OSFP; 1× … | 8× ConnectX-8 800G OSFP | 8× ConnectX-8 SuperNIC (on HGX B300) … | 1× OCP NIC 3.0 | 8× ConnectX-8 SuperNIC (on HGX B300) … | 1× OCP NIC 3.0 | 8× ConnectX-8 800G OSFP | × customer-selected: CX-7 NDR OSFP/QS… | 8× ConnectX-8 SuperNIC 800G OSFP | 8× ConnectX-8 (integrated on HGX B300… | 8× ConnectX-8 800G OSFP | 8× ConnectX-8 800G OSFP | 8× ConnectX-8 SuperNIC (onboard) 800G… | 8× ConnectX-8 SuperNIC (onboard) 800G | 8× ConnectX-8 SuperNIC 800G OSFP | 8× ConnectX-8 SuperNIC 800G OSFP | 8× ConnectX-8 SuperNIC 800G OSFP | 8× ConnectX-8 SuperNIC 800G OSFP | 8× ConnectX-8 SuperNIC 800G OSFP | 8× ConnectX-8 SuperNIC 800G OSFP |
| DPUs | × BlueField-3 | 2× BlueField-3 B3220 (UCSAI-P-NC3220)… | – | – | – | – | × BlueField-3 3240 (S6F44A), optional | × BlueField-3 B3220 / B3140H / BF3 32… | – | × adapter-dependent in 4x front FHHL … | 2× BlueField-3 dual-port 400G QSFP112 | 2× BlueField-3 dual-port 400G QSFP112 | × BlueField-3 | – | 2× BlueField-3 (dual-port, optional) | 2× BlueField-3 (dual-port, optional) | 2× BlueField-3 (dual-port, optional) | 2× BlueField-3 (dual-port, optional) | 2× BlueField-3 (dual-port, optional) | 2× BlueField-3 (dual-port, optional) |
| BMC | AST2600 / ASMB12-iKVM (ASUS) | Host BMC on DC-SCM (UCSAI-880A-DCSCM) | iDRAC10 (Dell iDRAC) / iDRAC10 | iDRAC10 (Dell iDRAC) / iDRAC10 | iDRAC10 (Dell iDRAC) / iDRAC10 | iDRAC10 (Dell iDRAC) / iDRAC10 | DC-SCM BMC / OpenBMC | HPE iLO 6 ASIC / iLO 6 | AST2600 | AST2600 / XClarity Controller 3 (XCC3… | DC-SCM module (replaceable) containin… | DC-SCM module (replaceable) containin… | AST2600 (e) | n/p | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) |
| Default credentials | fixed-default | n/p | unique-per-unit (e) | unique-per-unit (e) | unique-per-unit (e) | unique-per-unit (e) | unique-per-unit | unique-per-unit | not_published | fixed-default | set-at-first-boot | set-at-first-boot | n/p | n/p | unique-per-unit | unique-per-unit | unique-per-unit | unique-per-unit | unique-per-unit | unique-per-unit |
| CAD (STEP etc.) | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p |
| BIM (Revit/IFC) | – | – | – | – | – | – | – | – | – | – | – | – | – | – | n/p | n/p | n/p | n/p | n/p | n/p |
| Labelled drawings | 3 labelled, orthographic | 1 labelled, orthographic | 1 labelled, orthographic | 1 labelled, orthographic | 1 labelled, orthographic | 1 labelled, orthographic | 1 (unlabelled) | 1 labelled, orthographic | – | 3 labelled, orthographic | 4 labelled, orthographic | 4 labelled, orthographic | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) |
| LOD reached | 100 (d) | 100 (d) | 100 (d) | 0 (d) | 100 (d) | 0 (d) | 100 (d) | 0 (d) | 0 (d) | 100 (d) | 100 (d) | 100 (d) | 0 (d) | 0 (d) | 100 (d) | 100 (d) | 0 (d) | 100 (d) | 100 (d) | 100 (d) |
| Overall confidence | derived | published | published | published | published | published | published | published | not_published | derived | published | published | not_published | not_published | derived | derived | derived | derived | derived | derived |

### 3.5 GB200 NVL72 (10 models)

| Attribute | ASUS ESC NM2N-E1 | NVIDIA DGX GB200 compute tray | QCT QuantaGrid D75B-1U | Supermicro ARS-121GL-NBO | ASUS ESC NM2N721-E1 | Dell PowerEdge XE9712 (rack-scale, IR9048) | Inventec Artemis Rack (NVIDIA GB200 NVL72) | NVIDIA DGX GB200 NVL72 (rack) | QCT NVIDIA GB200 NVL72 built by QCT | Supermicro SRS-GB200-NVL72 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cooling variant | hybrid | hybrid | dlc | dlc | hybrid | dlc | dlc | hybrid | dlc | dlc |
| Form | 1U compute tray in NVL72 rack (ESC NM… | 1RU compute tray in NVL72 rack (19in … | 1U compute tray in NVL72 rack | 1U compute tray in NVL72 rack | 48RU NVIDIA MGX rack (integrated) | 48RU integrated rack (Dell IR9048) of… | 48RU NVIDIA MGX rack | 48RU MGX rack (NVIDIA NVL rack), 600 … | NVIDIA NVL72 rack | 48U 19in NVL72 rack (600 x 1068 x 223… |
| Status | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping |
| Rack units (U) | 1 | 1 | 1 | 1 | 48 | 48 | 48 | 48 | 48 (e) | 48 |
| Width (mm) | 428 | – | – | – | 600 | 750 | 600 | 600 | – | 600 |
| Depth (mm) | 766.6 | n/p | – | – | 1068 | 1200 | 1068 | 1068 | – | 1068 |
| Height (mm) | 43.6 | – | – | – | 2236 | 2294 | 2236 | 2236 | – | 2236 |
| Net weight (kg) | 28 | n/p | n/p | n/p | 1600 | 1590 | n/p | 1472 (e) | n/p | n/p |
| Max system power (W) | n/p | n/p | – | – | n/p | n/p | 125000 | n/p | – | 135000 |
| Nameplate (summary) (kW) | n/p | n/p | n/p | n/p | 198 (d) | n/p | 125 | 120 | n/p | 132 |
| PSU count | – | 0 | – | – | 8 | – | n/p | 48 | – | 48 |
| PSU rating (W) | – | – | – | – | 33000 | 5500 | – | 5500 | – | 5500 |
| PSU redundancy | – | rack bus bar from power shelves | – | – | 6+2 (8 shelves) or 6 shelves without … | – | – | N+N per user guide; N per SuperPOD RA… | – | 4+4 shelves |
| Busbar (V) | 50 | 50.5 | – | n/p | 50 | 54 | – | 50.5 | – | n/p |
| Airflow | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear |
| Inlet temperature (°C) | 10–45 | – | – | – | 10–45 | – | – | n/p | – | – |
| Heat to liquid (%) | n/p | – | – | – | n/p | n/p | – | n/p | – | – |
| Liquid connectors | id: lq-supply; location: rear; note: … | id: lq; location: rear; note: blind-m… | – | id: lq | FD83 coupling (blue inlet hose) rear;… | – | blind-mate manifold rear | id: lq-supply; location: rear, bottom… | – | – |
| GPU | B200 | B200 (GB200 Superchip) | B200 (GB200 superchip) | B200 | B200 (GB200 superchip) | Blackwell / Blackwell Ultra (see desc… | B200 (GB200 Grace Blackwell Superchip) | B200 (GB200 Superchip) | GB200 | B200 (GB200 superchip) |
| GPU count | 4 | 4 | 4 | 4 | 72 | 72 | 72 | 72 | 72 | 72 |
| CPU | NVIDIA Grace (GB200 superchip) | NVIDIA Grace | NVIDIA Grace | NVIDIA Grace 72-core Arm Neoverse V2 | NVIDIA Grace (in GB200) | NVIDIA Grace 72c | NVIDIA Grace 72-core | NVIDIA Grace (Arm Neoverse V2) | – | – |
| NICs | 4× ConnectX-7 400G OSFP | 4× ConnectX-7 single-port 400G OSFP | – | 4× ConnectX-7 400G | – | – | × ConnectX-7 400G | 72× ConnectX-7 single-port OSFP 400G | – | – |
| DPUs | 2× BlueField-3 B3240 400G | 2× BlueField-3 dual-port 400G QSFP112 | – | 2× BlueField-3 | – | 1× BlueField-3 SuperNIC | × BlueField-3 400G | 36× BlueField-3 dual-port 200G | – | – |
| BMC | ASMB11-iKVM (optional) | BMC + HMC (Host Management Controller… | – | n/p | per tray (ASMB11-iKVM optional on com… | AST2600 (DC-SCM) / OpenBMC | n/p | – | – | – |
| Default credentials | fixed-default | fixed-default | – | n/p | fixed-default | n/p | – | fixed-default | – | – |
| CAD (STEP etc.) | n/p | OCP MGX tray spec drawings (registrat… | n/p | n/p | n/p | n/p | n/p | USD (SimReady) (registration) | n/p | n/p |
| Labelled drawings | 1 labelled, orthographic | 3 labelled, orthographic | – | – | 2 labelled, orthographic | – | – | 3 labelled, orthographic | – | 1 labelled |
| LOD reached | 0 (d) | 0 (d) | 0 (d) | 0 (d) | 100 (d) | 0 (d) | 0 (d) | 100 (d) | 0 (d) | 0 (d) |
| Overall confidence | not_published | not_published | not_published | not_published | derived | published | not_published | estimate | estimate | published |

### 3.6 GB300 NVL72 (11 models)

| Attribute | ASUS XA NMB3N-E1 | Lenovo Lenovo NVIDIA GB300 Compute Tray | NVIDIA DGX GB300 compute tray | QCT QuantaGrid D75U-1U | Supermicro ARS-121GL-NB3-LC | ASUS XA GB721-E2 | Inventec Artemis II Rack (NVIDIA GB300 NVL72) | Lenovo Lenovo NVIDIA GB300 NVL72 (rack) | NVIDIA DGX GB300 NVL72 (rack) | QCT NVIDIA GB300 NVL72 built by QCT (QuantaGrid D75U-1U) | Supermicro SRS-GB300-NVL72 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cooling variant | hybrid | hybrid | hybrid | dlc | dlc | hybrid | dlc | hybrid | hybrid | dlc | dlc |
| Form | 1U compute tray in NVL72 rack (XA GB7… | 1U compute tray in NVL72 MGX rack | 1RU compute tray in NVL72 rack (19in … | 1U compute tray in NVL72 rack | 1U compute tray in NVL72 rack | 48RU NVIDIA MGX rack (integrated) | 48RU NVIDIA MGX rack | 48U MGX rack, 600 mm wide | 48RU MGX rack (NVIDIA NVL rack), 600 … | NVIDIA NVL72 rack | 48U 19in NVL72 rack (600 x 1068 x 223… |
| Status | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping |
| Rack units (U) | 1 | 1 | 1 | 1 | 1 | 48 | 48 | 48 | 48 | 48 (e) | 48 |
| Width (mm) | 438 | 438 | – | – | – | 600 | 600 | 600 | 600 | – | 600 |
| Depth (mm) | 766 | 766 | n/p | – | – | 1159 | 1068 | 1068 | 1068 | – | 1068 |
| Height (mm) | 43.6 | 43.6 | – | – | – | 2300 | 2236 | 2294 | 2236 | – | 2236 |
| Net weight (kg) | 28 | 29 | n/p | n/p | n/p | 1600 | n/p | n/p | n/p | n/p | n/p |
| Max system power (W) | n/p | – | n/p | – | – | n/p | 136000 | 155000 | n/p | – | 140000 |
| Nameplate (summary) (kW) | n/p | 8.6 (e) | n/p | n/p | n/p | 198 (d) | 136 | 155 | 120 (e) | n/p | 132 |
| PSU count | – | 0 | 0 | – | – | 8 | 6 | 48 | 48 | – | 48 |
| PSU rating (W) | – | – | – | – | – | 33000 | 33000 | 5500 | 5500 | – | 5500 |
| PSU redundancy | – | busbar-fed, 50 V | rack bus bar from power shelves | – | – | 6+2 (8 shelves) or 6 shelves without … | N+N feed redundancy | per shelf 6x 5.5 kW single-phase hot-… | N+N per user guide; N per SuperPOD RA… | – | 4+4 shelves |
| PSU inlet | – | – | – | – | – | – | n/p | 7-pin 60 A AC input connector on each… | – | – | – |
| Busbar (V) | 50 | 50 | 50.5 | – | n/p | 50 | n/p | 50 | 50.5 | – | n/p |
| Airflow | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear |
| Inlet temperature (°C) | 10–40 | 10–35 | – | – | – | 10–40 | n/p | 10–35 | n/p | – | – |
| Heat to liquid (%) | n/p | – | – | – | – | n/p | n/p | 90 | – | – | – |
| Liquid connectors | id: lq-supply; location: rear; note: … | UQDB04 rear right (QD in; UQDB04 rear… | id: lq; location: rear; note: blind-m… | – | id: lq | FD83 coupling (blue inlet hose) rear;… | blind-mate manifold rear | UQDB04 rear manifold to trays; UQD04 … | id: lq-supply; location: rear bottom … | – | – |
| GPU | B300 | B300 (GB300) | B300 (GB300 Superchip, Blackwell Ultr… | B300 (GB300 superchip) | B300 | B300 (GB300 superchip) | B300 (GB300 Grace Blackwell Ultra Sup… | B300 (GB300 Superchip | B300 (GB300 Superchip, Blackwell Ultr… | GB300 | B300 |
| GPU count | 4 | 4 | 4 | 4 | 4 | 72 | 72 | 72 | 72 | 72 | 72 |
| CPU | NVIDIA Grace (GB300 superchip) | NVIDIA Grace (72-core Arm Neoverse V2) | NVIDIA Grace | NVIDIA Grace | NVIDIA Grace 72-core Arm Neoverse V2 | NVIDIA Grace (in GB300) | NVIDIA Grace 72-core | – | NVIDIA Grace | – | – |
| NICs | 4× ConnectX-8 800G OSFP | 4× ConnectX-8 800G OSFP | 4× ConnectX-8 single-port 800G OSFP | 4× ConnectX-8 SuperNIC 800G | 4× ConnectX-8 SuperNIC 800G | – | 72× ConnectX-8 SuperNIC 800G | – | 72× ConnectX-8 single-port OSFP 800G | – | – |
| DPUs | 1× BlueField-3 B3240 400G | 1× BlueField-3 | 1× BlueField-3 dual-port QSFP112 | 1× BlueField-3 | 2× BlueField-3 | – | × BlueField-3 400G | – | 18× BlueField-3 dual-port 200G | – | – |
| BMC | ASMB11-iKVM (optional) | AST2600 + HMC | BMC + HMC (Host Management Controller… | – | n/p | per tray (ASMB11-iKVM optional on com… | n/p | AST2600 per tray (+ HMC on compute tr… | – | – | – |
| Default credentials | fixed-default | n/p | fixed-default | – | n/p | fixed-default | – | n/p | fixed-default | – | – |
| CAD (STEP etc.) | n/p | n/p | OCP MGX tray spec drawings (registrat… | n/p | n/p | n/p | n/p | n/p | USD (SimReady) (registration) | n/p | n/p |
| Labelled drawings | 1 labelled, orthographic | 1 labelled, orthographic | 2 labelled, orthographic | – | – | 2 labelled, orthographic | 1 labelled, orthographic | 3 labelled, orthographic | 3 labelled, orthographic | – | 1 labelled |
| LOD reached | 0 (d) | 100 (d) | 0 (d) | 0 (d) | 0 (d) | 100 (d) | 0 (d) | 0 (d) | 0 (d) | 0 (d) | 0 (d) |
| Overall confidence | not_published | estimate | not_published | not_published | not_published | derived | not_published | published | estimate | estimate | published |

### 3.7 GB200 NVL4 (2 models)

| Attribute | Dell PowerEdge XE8712 | Lenovo ThinkSystem N1380 Neptune Enclosure with 8x SC777 V4 |
|---|---|---|
| Cooling variant | dlc | dlc |
| Form | 1OU ORv3 sled in Dell IR7044/IR7050 r… | 13U enclosure, 8 vertical 1-slot GB20… |
| Status | shipping | shipping |
| Rack units (U) | 1 | 13 |
| Width (mm) | 560 | 540 |
| Depth (mm) | 840.85 | 1302 |
| Height (mm) | 46.45 | 572 |
| Net weight (kg) | 33.07 | 470 |
| Max system power (W) | n/p | 54000 |
| Nameplate (summary) (kW) | n/p | 54 |
| PSU count | 0 | 4 |
| PSU rating (W) | – | 15000 |
| PSU redundancy | – | N+1 (1+1 18 kW, 2+1 36 kW, 3+1 54 kW … |
| PSU inlet | – | Harting Han-ECO 10B |
| Busbar (V) | 54 | 48 |
| Airflow | front-to-rear | passive |
| Inlet temperature (°C) | – | 5–40 |
| Heat to liquid (%) | n/p | 95 |
| Liquid connectors | n/p | rack supply hoses to CDU (blind-mate … |
| GPU | Blackwell (GB200) 192GB HBM3e | B200 (GB200 NVL4) |
| GPU count | 4 | 32 |
| CPU | NVIDIA Grace 72c | – |
| DPUs | 1× BlueField-3 SuperNIC | – |
| BMC | iDRAC10 (Dell iDRAC) / iDRAC10 | SMM3 (enclosure) + XCC3 AST2600 per t… |
| Default credentials | unique-per-unit (e) | fixed-default |
| CAD (STEP etc.) | n/p | n/p |
| Labelled drawings | – | 2 labelled, orthographic |
| LOD reached | 0 (d) | 100 (d) |
| Overall confidence | published | published |

### 3.8 RTX PRO 6000 Blackwell SE (17 models)

| Attribute | ASUS ESC8000-E12P | ASUS ESC8000A-E13P | ASUS ESC8000A-E13X | Cisco UCS C845A M8 Rack Server | Dell PowerEdge XE7740 | Dell PowerEdge XE7745 | HPE ProLiant Compute DL380a Gen12 | Ingrasys IGS-MX408A (GSV4220) | Lenovo ThinkSystem SR650a V4 / SR650i V4 | Lenovo ThinkSystem SR675 V3 (8-DW GPU model) / SR675i V3 | MSI CG290-S3063 | MSI CG681-S6093 | QCT QuantaGrid D75E-4U | Supermicro AS-5126GS-TNRT | Supermicro SYS-422GA-NRT | Supermicro SYS-422GL-NR | Supermicro SYS-522GA-NRT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cooling variant | air | air | air | air | air | air | air | air | air | air | air | dlc | air | air | air | air | air |
| Form | 4U chassis | 4U chassis | 4U chassis | 4U chassis | 4U chassis | 4U chassis | 4U chassis | 4U chassis | 2U chassis | 3U chassis | 2U chassis (NVIDIA MGX) | 6U chassis (NVIDIA MGX) | 4U MGX chassis | 5U chassis | 4U chassis | 4U MGX chassis | 5U chassis |
| Status | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | shipping | announced | announced | shipping | shipping | shipping | shipping | shipping |
| Rack units (U) | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 2 | 3 | 2 | 6 | 4 | 5 | 4 | 4 | 5 |
| Width (mm) | 439.5 | 439.5 | 439.5 | 482.6 | 482 | 482 | 447.8 | – | 445 | 448 | – | – | 438 | 438 | 437 | 438.4 | 438 |
| Depth (mm) | 800 | 800 | 800 | 801.9 | 886.73 | 886.73 | 802.6 | – | 924 | 892 | n/p | n/p | 800 | 786.1 | 737 | 800 | 786.1 |
| Height (mm) | 175 | 175 | 175 | 175 | 174.3 | 174.3 | 174.7 | – | 87 | 131 | 88.9 (d) | 266.7 (d) | 176 | 222.5 | 178 | 176 | 222.5 |
| Net weight (kg) | 45 | 45 | 45 | 55 | 71.35 | 68.5 | 62.5 | n/p | 38.8 | 39 | n/p | n/p | n/p | 29.7 | 29.7 | 22.45 | 29.7 |
| Max system power (W) | n/p | n/p | n/p | – | n/p | n/p | n/p | n/p | – | – | – | – | n/p | n/p | n/p | 9100 | 9100 |
| Nameplate (summary) (kW) | 9.6 | 9.6 | 9.6 | 9.6 (d) | n/p | n/p | n/p | n/p | 3.2 (d) | 7.8 (d) | n/p | n/p | 9.6 (d) | 10.8 (d) | 9.6 (d) | 9.1 | 9.1 |
| PSU count | 4 | 4 | 4 | 4 | n/p | n/p | 8 | 4 | 2 | 4 | – | – | 4 | 6 | 4 | 4 | 6 |
| PSU rating (W) | 3200 | 3200 | 3200 | 3200 | 3200 | 3200 | 3200 | 3200 | 3200 | 2600 | – | – | 3200 | 2700 | 3200 | 3200 | 2700 |
| PSU redundancy | 3+1 | 3+1 | 3+1 | N+1 | – | – | n/p | 3+1 | 1+1 | N+1 or N+N (OVS always on) | – | – | 3+1 | 4+2 | 3+1 | 3+1 | 4+2 |
| PSU inlet | iec-60320-c20 (e) | iec-60320-c20 (e) | iec-60320-c20 (e) | n/p | n/p | n/p | iec-60320-c20 | n/p | iec-60320-c20 | iec-60320-c20 | – | – | n/p | iec-60320-c20 | – | – | – |
| Airflow | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear | front-to-rear (e) | front-to-rear | front-to-rear | front-to-rear | front-to-rear | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) | front-to-rear (e) |
| Airflow (max) (CFM) | n/p | n/p | n/p | – | – | – | – | – | – | – | – | – | n/p | n/p | n/p | n/p | n/p |
| Inlet temperature (°C) | 10–35 | 10–35 | 10–35 | 5–40 | n/p | n/p | 10–35 | n/p | – | – | – | – | 5–35 | 10–35 | 10–35 | 10–35 | 10–35 |
| GPU | RTX PRO 6000 Blackwell Server Edition… | RTX PRO 6000 Blackwell Server Edition… | RTX PRO 6000 Blackwell Server Edition… | RTX PRO 6000 Blackwell Server Edition… | RTX PRO 6000 Blackwell Server Edition… (d) | RTX PRO 6000 Blackwell Server Edition… (d) | RTX PRO 6000 Blackwell Server Edition… | RTX PRO 6000 Blackwell Server Edition | RTX PRO 6000 Blackwell Server Edition… | RTX PRO 6000 Blackwell Server Edition… | RTX PRO 6000 Blackwell Server Edition | RTX PRO 6000 Blackwell Server Edition… | RTX PRO 6000 Blackwell Server Edition | RTX PRO 6000 Blackwell Server Edition | RTX PRO 6000 Blackwell Server Edition | RTX PRO 6000 Blackwell Server Edition | RTX PRO 6000 Blackwell Server Edition |
| GPU count | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 |
| CPU | Intel Xeon 6 | AMD EPYC 9005/9004 | AMD EPYC 9005 | AMD EPYC 9005 (Turin), 32-96 cores | Intel Xeon 6 up to 86c | AMD EPYC 9005 up to 192c | Intel Xeon 6 | Intel Xeon 6 | – | AMD EPYC 9005 / 9004 | Intel Xeon 6500P / 6700P | AMD EPYC 9006 | Intel Xeon 6 | AMD EPYC 9005/9004, up to 192C | Intel Xeon 6900 P-core | Intel Xeon 6900 P-core (LGA-7529), 12… | Intel Xeon 6900 P-core (LGA-7529), up… |
| NICs | 1× Intel X710-AT2 10G RJ45 | 1× Intel X710-AT2 10G RJ45 | 1× ConnectX-8 SuperNIC switch board 4… | – | 1× OCP NIC 3.0 | 1× OCP NIC 3.1 | 2× OCP 3.0 | n/p | – | – | – | 8× ConnectX-8 SuperNIC 400G | – | – | – | – | – |
| BMC | AST2600 / ASMB12-iKVM (ASUS) | AST2600 / ASMB12-iKVM (ASUS) | AST2600 / ASMB12-iKVM (ASUS) | AST2600 on DC-SCM (TPM) | iDRAC10 (Dell iDRAC) / iDRAC10 | iDRAC10 (Dell iDRAC) / iDRAC10 | HPE iLO 7 ASIC / iLO 7 | n/p | AST2600 / XClarity Controller 3 | AST2600 / XClarity Controller 2 | – | n/p | AST2600 (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) | AST2600 / Supermicro BMC (IPMI 2.0, R… | AST2600 / Supermicro BMC (IPMI 2.0, R… (e) |
| Default credentials | fixed-default | fixed-default | fixed-default | n/p | unique-per-unit (e) | unique-per-unit (e) | unique-per-unit | – | fixed-default | fixed-default | – | – | n/p | unique-per-unit | unique-per-unit | unique-per-unit | unique-per-unit |
| CAD (STEP etc.) | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | – | n/p | n/p | n/p | n/p | n/p | n/p |
| BIM (Revit/IFC) | – | – | – | – | – | – | – | – | – | – | – | – | – | n/p | n/p | n/p | n/p |
| Labelled drawings | 2 labelled, orthographic | 2 labelled, orthographic | 2 labelled, orthographic | 1 labelled, orthographic | – | – | 1 labelled, orthographic | – | – | 1 labelled, orthographic | – | – | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) | 1 (unlabelled) |
| LOD reached | 100 (d) | 100 (d) | 100 (d) | 100 (d) | 0 (d) | 0 (d) | 0 (d) | 0 (d) | 100 (d) | 100 (d) | 0 (d) | 0 (d) | 0 (d) | 100 (d) | 100 (d) | 100 (d) | 100 (d) |
| Overall confidence | derived | derived | derived | published | published | published | published | not_published | derived | derived | estimate | estimate | not_published | derived | derived | published | published |

### 3.9 Other MGX (2 models)

| Attribute | HPE ProLiant Compute DL384 Gen12 | QCT QuantaGrid S74G-2U |
|---|---|---|
| Cooling variant | air | air |
| Form | 2U chassis | 2U MGX chassis |
| Status | shipping | shipping |
| Rack units (U) | 2 | 2 |
| Width (mm) | 448 | 438 |
| Depth (mm) | 789 | 900 |
| Height (mm) | 87.5 | 87.5 |
| Net weight (kg) | 31 | n/p |
| Max system power (W) | 3048 | n/p |
| Nameplate (summary) (kW) | 3.048 | 2 (d) |
| PSU count | 4 | 2 |
| PSU rating (W) | 2200 | 2000 |
| PSU redundancy | n/p | 1+1 |
| PSU inlet | – | n/p |
| Airflow | front-to-rear | front-to-rear (e) |
| Airflow (max) (CFM) | – | n/p |
| Inlet temperature (°C) | 10–35 | 5–35 |
| GPU | GH200 144GB HBM3e (superchip) | GH200 (H100 96 GB HBM3) |
| GPU count | 2 | 1 |
| CPU | NVIDIA Grace (in GH200), 72 Arm Neove… | NVIDIA Grace (GH200), 72 Arm Neoverse… |
| BMC | HPE iLO 6 ASIC / iLO 6 | n/p |
| Default credentials | unique-per-unit | n/p |
| CAD (STEP etc.) | n/p | n/p |
| Labelled drawings | 1 labelled, orthographic | 1 (unlabelled) |
| LOD reached | 100 (d) | 0 (d) |
| Overall confidence | published | not_published |

## 4. Where data is missing

Coverage over the 91 GPU servers, trays and racks. "Recorded" = a value exists in the file;
"not published (looked)" = the researcher searched the vendor's documents and recorded `not_published`.

| Attribute | recorded (of 91) | of which published or unlabelled | not published (looked) |
|---|---|---|---|
| Cooling variant | 91 | 91 | 0 |
| Form | 91 | 91 | 0 |
| Status | 91 | 91 | 0 |
| Rack units | 91 | 87 | 0 |
| Width | 80 | 79 | 0 |
| Depth | 80 | 80 | 4 |
| Height | 82 | 80 | 0 |
| Net weight | 68 | 67 | 23 |
| Max system power | 16 | 16 | 63 |
| Nameplate (summary) | 61 | 25 | 27 |
| PSU count | 71 | 71 | 8 |
| PSU rating | 71 | 71 | 0 |
| PSU redundancy | 67 | 67 | 5 |
| PSU inlet | 35 | 16 | 23 |
| Busbar | 17 | 15 | 5 |
| Airflow | 91 | 50 | 0 |
| Airflow (max) | 5 | 5 | 34 |
| Inlet temperature | 56 | 56 | 18 |
| Heat to liquid | 6 | 6 | 15 |
| Liquid connectors | 23 | 9 | 7 |
| GPU | 91 | 89 | 0 |
| GPU count | 91 | 91 | 0 |
| CPU | 84 | 84 | 0 |
| NICs | 51 | 51 | 1 |
| DPUs | 32 | 32 | 0 |
| BMC | 73 | 50 | 8 |
| Default credentials | 61 | 51 | 19 |
| CAD (STEP etc.) | 4 | 4 | 86 |
| BIM (Revit/IFC) | 0 | 0 | 19 |
| Labelled drawings | 74 | 74 | 0 |
| LOD reached | 91 | 0 | 0 |
| Overall confidence | 91 | 91 | 0 |
| Shipping weight | 33 | 33 | 28 |
| ASHRAE class | 10 | 10 | 58 |
| Acoustics | 0 | 0 | 11 |
| Flow | 7 | 4 | 26 |
| Supply temperature | 8 | 7 | 20 |
| Pressure drop | 1 | 1 | 17 |
| Min rack depth | 0 | 0 | 51 |
| Rail kit | 47 | 30 | 10 |
| List price | 0 | 0 | 89 |
| Warranty | 15 | 15 | 9 |
| Typical system power | 6 | 5 | 6 |
| Per-port interfaces listed | 47 | 47 | 0 |

What the gaps mean for the layout tool:

1. **Power per node is mostly a PSU bound, not a measurement.** 16 of 91 have a vendor maximum. Where both
   exist for 8-GPU servers, the PSU bound (active PSUs × rating) is 0.96–1.34 × the published maximum (DGX B300
   and Cisco C880A 1.32–1.34, DGX H200 1.29, HPE XD690 1.17, DGX B200 1.15, Cisco C885A 0.96). Dell publishes
   neither system power nor PSU redundancy for the XE9780/XE9785: the files carry 19.2 kW as a labelled estimate
   (N+N half of 12 × 3.2 kW). Rack sizing from these files will over-provision unless a quote or measured TDP
   replaces the bound; an operator's own practice (nameplate × block derating) is still needed.
2. **The liquid/air split is published for six systems** (Lenovo SR780a V3 75 %, Supermicro SYS-422GS-NBRT-LCC and
   -NB3RT-LCC 87 %, SYS-422GS-NB3RT-ALC 95 %, Lenovo GB300 NVL72 rack 90 %, Lenovo N1380 95 %). The other 33 liquid
   systems leave `cooling.liquid_fraction` empty with a basis note, so the generator falls back to the
   architecture or facility default. Air-cooled items are set to 0.0 (derived from the cooling variant), so
   `heat_to_air_fraction` is always populated where the split is known.
3. **Liquid interface data is nearly absent**: coolant flow is published for 7 systems (ASUS GB200/GB300 trays
   6.44–8 l/min per tray, Lenovo SR780a V3 12 l/min, N1380 69.6 l/min, NVIDIA NVL72 ≈ 2 l/s from a press quote),
   supply temperature for 8, pressure drop for one (N1380, 93 kPa). Connector types are known where a vendor names
   them (UQD/UQDB04 to trays and 1 in FD83 to the CDU on Lenovo and ASUS GB300 racks; CoolIT manifold FD83).
4. **Rack fit data**: no vendor publishes a minimum rack depth for these servers; rail adjustment ranges are
   published for some (DGX 29–35 in post-to-post, DDN 680–860 mm, Lenovo flange-to-rear 861–917 mm on SR680a V4).
   Rail kit part numbers exist for 30.
5. **Airflow (CFM)** for 5, **ASHRAE class** for 10, **acoustics** for none, **list price** for none. List prices
   are not published by any vendor for these systems.
6. **Inlet type** is published for 16; most 3 kW+ PSUs are C20 inlets (C19 cord), Supermicro's 5.25 kW and 6.6 kW
   PSUs have **two** AC inputs each (80 PLUS reports give current as "× 2"), and the Lenovo N1380 uses Harting
   Han-ECO 10B. Several files mark C20 as `estimate` where the inlet is only visible in figures.
7. **Contradictions inside vendor documents** are recorded, not resolved: DGX B300 PSU 3.2 vs 3.3 kW and 14.5 vs
   15 kW; GB300 tray BF-3 count 1 vs 2; NVL72 power-shelf redundancy N+N (user guide) vs N (SuperPOD RA);
   Supermicro B300 LCC depth 896.8 mm vs 39.03 in (991 mm); SN5610 depth and inlet range datasheet vs manual;
   Inventec Artemis II 3 of 6 × 33 kW shelves = 99 kW against a 136 kW maximum; Cisco C845A page copies C885A
   power; VAST EBox PSU 1200 W (spec) vs 2000 W (BOM); Dell XE9712 page now shows GB300 content.

## 5. Per-vendor notes

| Vendor | What was found | Access and quality |
|---|---|---|
| **NVIDIA** (DGX, NVL72 parts, networking) | DGX H200, B200, B300 (AC and DC busbar), DGX GB200/GB300 NVL72 racks with compute trays, NVLink switch tray, 33 kW power shelf, busbar, rack manifold; RTX PRO 6000 card; Q3400-RA, Q3200-RA, Q3401-RD, Q3450-LD, Q3300-LD, QM9700/QM9790, SN5600, SN5610, SN5400, SN4700, SN2201, BlueField-3 (B3140H, B3220, B3240, B3140L), ConnectX-8 (C8180, C8240), ConnectX-7 | The best documentation found: user guides with labelled orthographic figures, OS port names, PCI/rail maps (DGX B200 OSFPnPm → `ibp*`/`mlx5_*` → rail), BMC behaviour (Redfish on; DGX admin created at first boot; GB trays admin/admin with forced change). NVL72 tray dimensions, weights, per-tray power and liquid figures are not published. Switch maxima are mostly not published (PSU bound used). Q3xxx and SN56xx are C2P (port side = cold aisle) only. |
| **Supermicro** | 27: HGX H200, B200, B300 air and DLC (incl. DLC-2 ALC at 95 % to liquid and a 2-OU ORv3 busbar system), RTX PRO 6000 4U/5U, GB200/GB300 NVL72 racks and trays, in-rack 250 kW CDU, in-row 1.8/2.5/5 MW CDUs, vertical manifold | Datasheets are complete on dimensions, weights, PSUs (with the input-voltage derating table: 6.6 kW only at 239–240 Vac) and BMC (unique per-unit password since 2019). No system power for HGX, no CFM, no liquid figures, user manuals not reachable by a fetcher. |
| **Dell** | 11: XE9680/XE9680L, XE9685L, XE9780/XE9785 and L variants (3 OU ORv3 busbar), XE8712 (GB200 NVL4 sled), XE9712 (GB200 NVL72 rack, 1590 kg with coolant), XE7740/XE7745 | Only the shop "Tech Specs" tab was readable (spec-sheet PDFs 403, manuals behind sign-in). Dimensions and weights yes; power, PSU count, redundancy, inlet, thermal no. Dell publishes glTF/USDZ "View in AR" models for XE9680, XE9780L, XE9785L, XE8712 (marketing meshes). |
| **HPE** | 6: ProLiant Compute XD685 (air H200; DLC B200; DLC B300), XD690 (B300 air, 16.4 kW peak / 14.3 kW typical, 226 kg), DL380a Gen12 (RTX PRO 6000), DL384 Gen12 (GH200 NVL2) | QuickSpecs PDFs via the support API; www.hpe.com timed out. QuickSpecs have labelled front/rear views (DL380a: 11 + 13 callouts). iLO unique per-unit password. HPE GB200/GB300 NVL72 and Cray XD670 not written (no reachable source). |
| **Lenovo** | 11: SR680a V3 (H200, B200), SR685a V3, SR680a V4 (B300), SR780a V3 (DLC, 75 % to liquid), N1380 + SC777 V4 (GB200 NVL4, 95 % to liquid), GB300 NVL72 rack/compute tray/switch tray, SR675 V3, SR650a V4 | Lenovo Press product guides are the richest server source: labelled front/rear figures, a **dimensioned** width/depth drawing (SR680a V4 Fig. 9 + Table 35: flange 483, rail width 447, flange-to-rear 861/889/917, front-of-flange 35/71 mm), interactive 3D tours. No max power for rack servers (DCSC / Capacity Planner instead). XCC default USERID/PASSW0RD. |
| **Cisco** | 3: UCS C880A M8 (B300, 14.3 kW), C885A M8 (H200, 12.5 kW), C845A M8 (RTX PRO) | Spec sheets with callout figures (C880A Fig. 3 captioned "front" is the rear). C880A puts PSUs, OSFP and BMC at the front. |
| **ASUS** | 12: ESC N8-E11/E11V, ESC N8A-E12 (H100/H200), ESC NB8-E11 (B200, EOL), XA NB3I-E12 (B300), ESC8000(A)-E12P/E13P/E13X (RTX PRO), GB200 NVL72 (ESC NM2N721-E1) and GB300 NVL72 (XA GB721-E2) racks and trays | User manuals with numbered callouts (XA NB3I-E12 E28915 §1.4–1.5) and rack-level U-position tables for GB300; tray flow 6.44–8 l/min. No system power, no CAD. |
| **QCT** | 12: D74F/D74H/D75F/D75T-7U (H200), D75H-10U and D75L (B300), D75E-4U (RTX PRO), S74G-2U (GH200), GB200/GB300 trays and racks | Thin: product pages only; manuals behind a registration form; several model-name conflicts (D75B-1U/2U, D75L-2U/3U). |
| **Inventec** | 4: Artemis (GB200) and Artemis II (GB300) racks, P9000AG7 (B200), P9000G7 (B300) | 2-page briefs with labelled rack elevations; 54 V PSUs with ATS in the HGX servers. No weights. |
| **Foxconn / Ingrasys** | 1: IGS-MX408A (RTX PRO) | GB300 page 404; HGX page now Rubin only. |
| **Gigabyte, Wiwynn, MSI** | none, none, 2 (thin) | Gigabyte: Akamai 403 to every automated client. Wiwynn lists no orderable GB200/GB300/HGX product. MSI: 403; two RTX PRO entries from a press article. |
| **Rack infrastructure** | Schneider APC APDU11450SM / 11350SM / 11452SM / AP8886, ServerTech PRO4X (3), Motivair MCDU-4U / -10 / -25, ChilledDoor M16, in-rack manifold; CoolIT CHx200 / CHx80 / rack manifold; CommScope Propel 1U; VAST Ceres DBox, EBox, CBox; DDN AI400X3M; WEKApod (3) | Vertiv, Eaton, nVent, Boyd, Corning, Stäubli, Parker all 403; Raritan family-level only; Panduit script-rendered. PDU files list every outlet (NetBox power-outlet templates); breaker-to-phase mapping is not published. |

## 6. 3D, BIM and drawing availability

| Vendor | Models | CAD offered (access) | BIM offered | 3D viewer | Labelled face drawings | LOD reached (count) |
|---|---|---|---|---|---|---|
| ASUS | 12 | none found | none found | – | 12 | 0: 2, 100: 10 |
| Cisco | 3 | none found | none found | – | 3 | 100: 3 |
| CommScope | 1 | none found | none found | – | – | 0: 1 |
| CoolIT Systems | 3 | ? (on-request) ×3 | none found | – | – | 0: 3 |
| DDN | 1 | none found | none found | – | – | 0: 1 |
| Dell | 11 | none found | none found | 11 | 7 | 0: 9, 100: 2 |
| HPE | 6 | none found | none found | – | 5 | 0: 4, 100: 2 |
| Ingrasys | 1 | none found | none found | – | – | 0: 1 |
| Inventec | 4 | none found | none found | – | 1 | 0: 4 |
| Lenovo | 11 | none found | none found | 8 | 9 | 0: 2, 100: 9 |
| MSI | 2 | none found | none found | – | – | 0: 2 |
| Motivair | 5 | ? (partner-portal) ×1 | none found | – | – | 0: 5 |
| NVIDIA | 32 | STEP (on-request) ×19; USD (SimReady) (registration) ×2; OCP MGX tray spec drawings (registration) ×2; OCP MGX switch tray drawings (registration) ×1 | none found | – | 26 | 0: 14, 100: 17, 300: 1 |
| QCT | 12 | none found | none found | – | – | 0: 8, 100: 4 |
| Schneider Electric | 4 | none found | none found | – | – | 100: 4 |
| Server Technology | 3 | none found | none found | – | – | 0: 3 |
| Supermicro | 27 | none found | none found | – | 2 | 0: 7, 100: 20 |
| VAST Data | 3 | none found | none found | – | 1 | 100: 3 |
| WEKA | 3 | none found | none found | – | – | 0: 3 |

- **No vendor publishes STEP, IFC or Revit for any GPU server, tray or switch in scope.** NVIDIA's CAD is "on
  request" (NVOnline / partner channel; not confirmed), CoolIT and Motivair the same. BIMobject could not be
  searched (search budget exhausted, see §9) so BIM availability for PDUs and CDUs remains open.
- **Viewers and meshes**: Lenovo Press 3D tours (8 models); Dell glTF/USDZ AR models (4 public URLs); NVIDIA
  SimReady USD for NVL72 racks in the Omniverse DSX blueprint (registration).
- **Drawings**: labelled front and rear figures exist for most models (NVIDIA user guides, Lenovo Press, HPE
  QuickSpecs, ASUS manuals, Cisco spec sheets, Supermicro rack datasheets); **dimensioned** drawings only from
  Lenovo (width/depth incl. flange and handle stack-up) and, by reputation, Dell installation manuals (not
  readable here). No vendor dimensions port positions.
- **Route to installer grade (LOD 400)**: (1) ask vendors for STEP under NDA through the supply chain (NVIDIA,
  Supermicro, Dell all do this for integrators); (2) otherwise measure one received unit: a calibrated
  orthographic photo of each face (camera square to the face, scale bar, lens distortion corrected) through the
  same pipeline as the PoC gives ±1–2 mm; (3) add connector orientation and label text from the unit.

## 7. Proof of concept: DGX B200 at LOD 300, ±2.5–3 mm, from two published figures

**Pick.** NVIDIA DGX B200, because its user guide has the best published face drawings found: three orthographic,
fully labelled renders (front with bezel removed, rear overview, rear motherboard-tray close-up) where every port,
button, LED, PSU, fan module and drive bay is named. No vendor checked publishes dimensioned face drawings or STEP
for a GPU server, so no candidate could reach LOD 400 without measurement.

**Result.** `models/nvidia/dgx-b200.yaml` now carries 107 positioned features (front 45: 20 fan modules, 8 U.2
bays, 2 USB, VGA, temperature sensor, power/UID buttons and fault LED on the right ear, 8 rack screws, ears; rear 62:
6 PSUs with C20 inlets, PSU LEDs and latches, 4 twin-port OSFP cages, 2 BlueField-3 dual QSFP112 plus OOB RJ45, 100 GbE
NIC, BMC and 10 GbE RJ45, USB, VGA, DB-9, UID/power/BMC-reset buttons, POST-code display, tray screws, serial pull
tab, M.2 carrier) and 5 face zones. All 18 interfaces, 6 power ports and the console port point at their feature, so
a cable end in the layout resolves to a position in mm. The validator reports LOD 300.

`poc/build_model.py models/nvidia/dgx-b200.yaml poc/out/nvidia-dgx-b200` (headless FreeCAD 1.1.4) produces:

| File | What |
|---|---|
| `nvidia-dgx-b200.step` (1.3 MB) | solid chassis with port/inlet pockets cut 8–14 mm deep, every feature a named solid |
| `nvidia-dgx-b200.glb` (1.9 MB) | glTF 2.0, one node per feature named `rear.osfp1`, `front.pwr` …; node extras carry label, port name, face, x/y/w/h mm, tolerance, method, so a viewer click identifies the port |
| `nvidia-dgx-b200-front.png`, `-rear.png` | orthographic elevations with numbered callouts and a legend of label, port name and (x, y) mm |
| `nvidia-dgx-b200-3d-front.png`, `-3d-rear.png`, `-3d-*-io.png` | three.js renders of the GLB, whole unit and I/O close-up |

**How each position was derived** (`poc/dgx_b200_measurements.py` holds every pixel reading, so the work is
repeatable and auditable):

1. Scale. Front figure: rack ears span 467 px = 482.3 mm (published max width); body height 424.5 px = 444 mm
   (published). Rear figure: body 426 px = 444 mm, giving a 447.1 mm body width (the user guide's 482.3 mm includes
   the ears).
2. Datum. Bottom-left corner of the chassis body as seen facing each face (SCHEMA.md §5.1).
3. Detail figure. The motherboard-tray close-up (1.75 px/mm) was registered onto the rear overview by normalised
   cross-correlation over scale and offset (best r = 0.903), so its ports inherit the overview's datum.
4. Centres. Read on 3× gridded zooms (±2 px) and refined by dark-pixel centroids for isolated cages; PSU inlets
   found as dark runs (pitch 69.2 px = 72.1 mm).
5. Checks against independent known sizes: OSFP cage pitch in a pair 24.2 mm (OSFP module 22.58 mm plus cage
   wall); VGA D-shell 17.1 mm (DE-15 ≈ 16.9 mm); U.2 carrier faces 68 × 15.5 mm (15 mm U.2); body width from front
   and rear figures 448.2 vs 447.1 mm; horizontal and vertical pixel scales differ by 1.3 % on the front figure.

**Tolerance achieved**: ±2.5 mm (rear I/O and PSUs), ±3 mm (front controls, bays), ±4 mm (fan-module seams, from an
even division of the fan field). That is LOD 300 (≤ 5 mm) and enough to say "third OSFP cage from the left, 98 mm
above the bottom" to remote hands; it is not LOD 400.

**What it does not know** (recorded as such in the file): connector latch orientation, label text, LED states,
which logical port maps to which physical cage beyond NVIDIA's published OSFPnPm → PCI/rail table, PSU and bay
numbering order (assumed, noted), depth of features behind the face, the bezel. Reaching LOD 400 needs one of:
vendor STEP (on request from NVIDIA; not public), a dimensioned drawing, or a site measurement of one unit with a
calibrated photo (the same pipeline takes a rectified photo as input; expected ±1–2 mm).

**Re-use.** The pipeline is model-agnostic: any model file with `faces.*.features` builds the same way. The next
best candidates found by the research agents are DGX B300 (front and rear figures for both AC and DC versions,
all I/O at the front), Q3400-RA (orthographic front/rear renders, 438 mm = 1296 px, so ≈ 0.3 mm/px), ASUS XA
NB3I-E12 (manual E28915 §1.4–1.5, numbered callouts) and the GB200/GB300 compute-tray front figures.

## 8. Data model and hand-offs

- `SCHEMA.md` defines `sd-dc/equipment@0.2`: a strict superset of the ref-arch catalogue item (the sibling's
  `refarch.py` already loads `equipment/models/**`; checked: 148 items load, DGX B200 gives 142.4 kg, 14.3 kW,
  liquid fraction 0). Faces use a stated datum (front-bottom-left of the body; face coordinates as seen facing the
  face) and every feature carries method and tolerance; LOD 100–400 are defined by required fields; NetBox
  device-type and IFC 4.3 mappings are tabled (§11–12).
- `tools/sync_summary.py` fills the summary fields the generator reads (`weight_kg`, `power.nameplate_kw`,
  `cooling.liquid_fraction`, `cooling.heat_to_air_fraction`, envelope) from the detail, without overwriting. Run
  it after editing any model. `tools/to_catalogue.py --check` lists five intentional summary/detail differences
  (switch depth with vs without handles; Supermicro NVL72 nameplate 132 kW vs 135/140 kW maximum).
- Interfaces carry OS names for cluster-ops (`../../cluster-ops/INTERFACE.md` §2): DGX B200 `ib0..ib7`
  with NVIDIA's `ibp*`/`mlx5_*` in `os_names`, `bf0p0..bf1p1`, `bf0-oob`, `bmc`; Cumulus `swp1..swp64`,
  `swpNs0..s7` splits; NVOS Q3400 `sw1p1..sw72p2` (no split), Q3200 `swA1p1`. These answer INTERFACE.md open
  item 8.5 for NVOS naming as far as NVIDIA's hardware manual documents it; UFM naming is still not documented.
- **Finding for the layout and cluster-ops**: NVIDIA documents the Q3400-RA, Q3200 and SN56xx as **C2P only**
  (connector side faces the cold aisle). INTERFACE.md §5.1 places the Q3400-RA `rear` with `rear-to-front`
  airflow; that is consistent only if the switch is mounted ports-to-rear in a rack whose rear is the cold
  aisle. The model files record front = port side, airflow front-to-rear; the layout must choose the face per rack.
- `data/netbox/device-types/<Vendor>/<id>.yaml` holds NetBox devicetype-library YAML for all 144 models (`tools/to_netbox.py`), including the five types INTERFACE.md §4 says the community library lacks where the vendor data allows (Q3400-RA, SN5610; the Supermicro AS-4126GS-NB3RT-LCC with two inputs per PSU).
- NVIDIA names DGX PSUs `PSU0..PSU5` in its BMC; the DGX files use those names (other vendors `PSU1..n`).

## 9. Method and limits

- Eight research agents worked in parallel from vendor sites, one per vendor group, each writing schema-checked
  files; every file passes `tools/validate.py` (144 of 144, 0 errors). Figures are transcribed from vendor
  documents accessed 2026-12-06/07 with URL, version and date; derived values show their arithmetic; estimates say
  why.
- **The session's shared web-search quota ran out early**; after that only direct fetches of known vendor URLs
  worked. This is the main reason for the thin ODM, MSI, Gigabyte and PDU/CDU coverage and for open BIM
  questions. A second pass with search (or a browser session for 403 sites: Gigabyte, Vertiv, Eaton, nVent, Corning,
  Dell manuals, hpe.com) would close most of the gaps in §4–6.
- Status (shipping / EOL) is as each vendor page showed it; H200 availability was not checked beyond that.
- Prices: no vendor publishes list prices for these systems; none recorded.
