# Reference-architecture comparison matrix (2026-12-07)

Generated from `data/comparison.yaml` by `tools/build_comparison.py`; do not edit by hand. Superscript-style `[n]` = source number in `data/sources.yaml` (listed at the end). *not published* = looked for and absent; *not stated* = not found in the sources read. PRIVATE (NCP column is derived).

## NVIDIA SuperPOD / BasePOD

| Attribute | SuperPOD B300 XDR | SuperPOD B300 Spectrum-4 | SuperPOD B200 | SuperPOD H100 / H200 | SuperPOD GB200 | SuperPOD GB300 | SuperPOD Vera Rubin NVL72 | BasePOD |
|---|---|---|---|---|---|---|---|---|
| Document, version | RA-11339-001 V01, 2025-07-23 [1] | RA-11337-001 V01, 2025-05-29 [2] | RA-11334-001 V08, 2025-04-24 [4] | RA-11333-001 V11 (2023-09-22); RA-11336-001 V2 (2025-04-14) [6] | RA-11338-001 V01, 2025-06-16 [7] | unnumbered PDF, 2025-11-07 [8] | unnumbered PDFs (IB, Spectrum-X), 2026-09-15 [9] | RA-11127-001 V5, 2025-08-06 [11] |
| Standing relative to NVIDIA | NVIDIA RA | NVIDIA RA | NVIDIA RA | NVIDIA RA | NVIDIA RA | NVIDIA RA | NVIDIA RA | NVIDIA RA |
| Workload (RA's own wording; class only where its words say so) | no training/inference/agentic wording: "The NVIDIA DGX SuperPOD architecture has been designed to power the next-generation AI factories with unparalleled performance, scalability, and innovation that supports all customers in the enterprise, higher education, research, and the public sector." [1] | no training/inference/agentic wording: "The NVIDIA DGX SuperPOD architecture has been designed to power the next-generation AI factories with unparalleled performance, scalability, and innovation that supports all customers in the enterprise, higher education, research, and the public sector." [2] | no training/inference/agentic wording: "Designed to provide the levels of computing performance required to solve advanced computational challenges in AI, high performance computing (HPC), and hybrid applications where the two are combined to improve prediction performance and time-to-solution." [4] | no training/inference/agentic wording: "Designed to provide the levels of computing performance required to solve advanced computational challenges in AI, high performance computing (HPC), and hybrid applications where the two are combined to improve prediction performance and time-to-solution." [6] | no training/inference/agentic wording: "The NVIDIA DGX SuperPOD architecture has been designed to power the next-generation AI factories with unparalleled performance, scalability, and innovation that supports all customers in the enterprise, higher education, research, and the public sector." [7] | inference: "The NVIDIA DGX SuperPOD architecture has been designed to power the next-generation AI factories with unparalleled performance, scalability, and innovation that supports all customers in the enterprise, higher education, research, and the public sector." [8] | inference: "The NVIDIA DGX SuperPOD architecture has been designed to power next-generation AI factories with unparalleled performance, scalability, and innovation that supports all customers in the enterprise, finance, higher education, research, and th[e public sector]" [9] | training, inference: "The system required to process, train, and serve these next generation models must also grow. Training models commonly use dozens of GPUs for evaluating and optimizing different model configurations and parameters." [11] |
| Scalable unit (SU) | 72 DGX B300 / 576 GPUs [1] | 64 DGX B300 / 512 GPUs [2] | 32 DGX B200 / 256 GPUs (31 usable: one port to UFM) [4] | 32 DGX / 256 GPUs (31 usable) [6] | 8 NVL72 racks / 576 GPUs [7] | 8 NVL72 racks / 576 GPUs [8] | IB: 8 racks / 576 GPUs; Spectrum-X: 3 racks / 216 GPUs [9] | none (2-8 nodes) [11] |
| Scale range stated | 1-18 SU tabled (10,368 GPUs); 'beyond 72 SU'; focus 8 SU [1] | 1-16 SU tabled; 'beyond 64 SU, 2000+ nodes'; focus 4 SU [2] | 1-4 SU; core tier from 512 nodes; 'beyond 64 SU' [4] | as B200 [6] | to 16 SU / 9,216 GPUs; contact NVIDIA from 4 SU [7] | to 16 SU / 9,216 GPUs; contact NVIDIA from 4 SU [8] | IB to 18 SU / 10,368; SX to 32 SU / 6,912 [9] | 2-8 DGX [11] |
| Compute node / system | DGX B300 (AC): 8x B300, 2x Xeon 6776P, 2 TB [1,3] | DGX B300 (DC busbar) [2] | DGX B200: 8x B200, 2x Xeon 8570 [4] | DGX H100 / H200: 2x Xeon 8480C [6] | DGX GB200 NVL72: 18 trays x (2 Grace + 4 B200) + 9 NVSwitch trays [7] | DGX GB300 NVL72 [8] | DGX VR NVL72: 18 trays x (2 Vera + 4 Rubin) [9] | DGX B200 / H200 / H100 [11] |
| Node pattern (C-G-N-B) | not used (DGX) | not used (DGX) | not used | not used | not used | not used | not used | not used |
| East-west NICs per node / tray | 8x CX-8 800G (8 OSFP) [1] | 8x CX-8; each GPU 2x400G into two planes [2] | 8x CX-7 400G (4 twin-port OSFP) [4] | 8x CX-7 400G [6] | 4x CX-7 NDR 400G per tray (72 per rack) [7] | 4x CX-8 XDR 800G per tray [8] | 8x CX-9 per tray (2x 800G per GPU, 2 planes) [9] | 8x 400G NDR [11] |
| North-south / storage adapters | 2x BlueField-3 dual-port 400G [1] | 2x BlueField-3 [2] | 2x BlueField-3 dual-port 400G [4] | 2x dual-port CX-7 [6] | 2x BlueField-3 per tray (2x 200G) [7] | 1x BlueField-3 B3240 per tray [8] | 1x BlueField-4 B4240V per tray [9] | 2x BlueField-3 (B200) / 2x CX-7 [11] |
| Node power | AC: 15 kW average, 19.7 kW peak; 12x 3.3 kW PSU N+N [3] | DC: 14.5 kW, 19 kW peak [3] | 14.3 kW max; 6x 3.3 kW PSU 5+1 [4] | 10.2 kW max [6] | rack ~120 kW [10] | *not published* | rack up to 227 kW (ERA VR) [17] | as the DGX node used |
| Node RU / weight | 10U, 168 kg (AC) [3] | 10U, 123 kg (DC) [3] | 10U, 142.4 kg [4] | 8U, 130.45 kg [6] | rack: not published by NVIDIA [7] | rack: not published by NVIDIA [8] | *not published* | as the DGX node used |
| Technology and switch | InfiniBand XDR, Q3400-RA (144x 800G) [1] | Spectrum-X Ethernet, SN5600 [2] | InfiniBand NDR, QM9700 (64x 400G) [4] | InfiniBand NDR, QM9700 [6] | InfiniBand NDR, QM9700 [7] | InfiniBand XDR, Q3400-RD [8] | IB XDR (Q3400) or Spectrum-X SN6600-LD [9] | 2x QM9700 [11] |
| Topology and planes | rail-optimised fat tree, 2-tier, 1 plane of 800G [1] | rail-optimised, twin plane (planes not joined), 2-tier [2] | rail-optimised, 2-tier; core tier from 512 nodes [4] | as B200 [6] | rail-optimised (4 rails), 3-tier with core groups at multi-SU [7] | 2-tier, 8 leaves per SU [8] | IB 2 planes, 16 leaves per SU; SX 4 leaves per plane per SU [9] | each DGX dual-connected to each switch [11] |
| Leaf / spine (/ core) counts | 1 SU 8/4; 2 SU 16/8; 4 SU 32/18; 8 SU 64/36; 18 SU 144/72 [1] | per SU 16/8, linear to 16 SU [2] | 1 SU 8/4; 2 SU 16/8; 3 SU 24/16; 4 SU 32/16; 512 nodes 128/128/64 core [4] | as B200 [6] | 1 SU 32 leaf / 9 spine (figure); 2 SU 64/48/18 core; 4 SU 128/96/36; 8 SU 256/192/72 [7] | 2 SU 16/8; 4 SU 32/18; 8 SU 64/36; 16 SU 128/72; 1 SU not published [8] | IB: 2 SU 32/18, 4 SU 64/36, 8 SU 128/72; SX: per SU 8/4, 32 SU 256/128 [9] | 2 leaf, no spine [11] |
| Compute cables / optics | 576 node-leaf + 576 leaf-spine per SU; switch 2x800G OSFP DR4, node 800G DR4, MPO12 APC SMF <500 m [1,3] | 512 + 512 per SU (400G) [2] | 4 SU: 1,020 + 1,024 cables; 1,536 switch twin-port + 508 system transceivers; 2,044 NDR fibres [4] | *not published* | [INF] 576 node + 576 uplinks per SU [7] | *not published* | [INF] VR-IB 1,152 + 1,152 per SU [9] | 8 DGX: 32 NDR fibres, 32 flat + 32 finned twin OSFP, 16 NDR DAC ISL [11] |
| North-south / converged / in-band | in-band SN5610: 8 SU 6 leaf + 2 spine [1] | in-band SN5600D 200G bonded, VXLAN/EVPN; 4 SU 4 leaf + 2 spine [2] | SN5600 2 leaf + 2 spine + SN2201 (4 SU) [4] | SN4600C 100G [6] | converged SN5600: 4 compute leaves per SU, 2 spines; 5:3 blocked [7] | converged SN5600: 2 SU 8 compute + 2 storage leaves, 4 spines; 8 SU 32 + 4, 12 [8] | SX: 2 compute leaves per 3-rack SU [9] | 2x SN4600C in-band and storage [11] |
| Storage fabric | >80 GBps per node; IB MQM9700 or Ethernet SN5610: 8 SU 16 + 4 leaves, 12 spines [1] | >40 GBps per node; IB or SN5600: 4 SU 8 + 2 leaves, 4 spines [2] | QM9700, 16 switches at 4 SU [4] | QM9700, 16 at 4 SU [6] | in converged fabric [7] | in converged fabric [8] | in converged fabric [9] | shared SN4600C [11] |
| OOB management | SN2201; 8 SU 69 switches, 3,290 Cat6 [1] | SN2201 [2] | 17 SN2201 at 4 SU [4] | 8 SN2201 at 4 SU [6] | 2 SN2201 per rack; 3x 1G per tray [7] | 2 SN2201 per rack [8] | 2 per rack [9] | 1 SN2201 at 4 DGX, 2 at 8 [11] |
| Control-plane nodes | 7 (2 BCM HA, 3 K8s, 2 Slurm) + 2 UFM [1] | 7 + 2 storage UFM [2] | 7 + 4 UFM [4] | 5 + 4 UFM [6] | 10 (Mission Control 2.5) + 2 UFM; NMX [21] | 10 + 2 UFM; NMX [21] | 10 (2 BCM, 3 admin K8s, 3 user K8s, 2 Slurm) [9] | 5 (2 BCM + 3 Slurm/K8s) [11] |
| Storage sizing and certification | per SU read/write: Standard 80/40 GB/s, Enhanced 250/124; 8 appliances per SU area [1] | as XDR; 4 SU example 32 DDN AI400X3 + NetApp AFF A90A [2] | per SU Standard 40/20, Enhanced 125/62 [4] | Good/Better/Best per SU 15/40/125 GB/s read [6] | per SU Standard 40/20, Enhanced 125/62 [7] | per SU Standard 90/45, Enhanced 280/140 [8] | as GB300 [9] | *not published* [11] |
| Software assumed | Mission Control (BCM, Run:ai), Slurm, NVAIE [1] | Mission Control, Slurm, NVAIE [2] | Mission Control [4] | BCM, NVAIE [6] | Mission Control, NMX, UFM [7] | Mission Control 2.5, NMX, UFM [21] | Mission Control; NetQ [9] | Base Command / BCM, NGC, NVAIE [11] |
| Tenancy | single tenant | single tenant | single tenant | single tenant | single tenant | single tenant | single tenant | single tenant |
| Nodes per rack, rack type | 4 DGX per 48U EIA rack, 3x 2U rPDUs [1] | 4 DGX per 48U MGX rack, 4x 33 kW shelves [2,3] | 2 per 48U rack (4 per 52U 'extreme') [4,5] | H100 4 per rack; H200 2 per rack [6] | NVL72 rack, 8x 33 kW shelves, 50 V busbar [7] | NVL72 rack, 8x 33 kW shelves [8] | 4x 110 kW shelves [9] | *not published* [11] |
| Racks per SU | 18 compute (2 rows x 9) + 8 management area (BOM implies 6) [1] | 16 compute + 8 others (2 rows x 8 + 2 x 6 for 4 SU area) [2,3] | 16 compute (2 x 8); 4 SU: 70 racks [4] | H100 8 + 2 mgmt; 4 SU 38 racks [6] | [INF] 8 NVL72 + ~10 non-compute in one row [7] | *not published* | *not published* | *not published* |
| kW per compute rack | ~56 kW [1] | 58 kW average, 76 kW peak (4 DC B300); 2 AC B300: 30 / 39.4 kW [3] | >25 kW (2/rack); DCBP 28.6 kW (2/rack), 57.2 kW (4/rack) [4,5] | H100 >40 kW; H200 >25 kW [6] | ~120 kW (user guide) [10] | *not stated in RA* [8] | SU ~2 MW [9] | *not published* |
| Cooling, liquid fraction, CDU | air [1] | air with active RDHx (6,200 CFM per rack); 2 CDUs per SU [3] | air, 150 CFM/kW; RDHx/in-row 'not typically suitable' [5] | air | *hybrid DLC; split not published (gated)* [7] | hybrid DLC; split not published [8] | 100% liquid, 45 °C inlet [9] | air |
| Facility requirements / SU power | *not published* | SU 975 kVA average, 1,450 kVA peak [3] | 458 kW per SU [5] | *not stated* | Tier 3 / TIA-942 Rated 3 / EN 50600 Class 3; SU 1.2 MW [7] | Tier 3 equivalent [8] | Tier 3 equivalent; SU ~2 MW [9] | *not stated* |
| Left to the integrator | storage product/count, rack/PDU make, cable lengths, edge, user NFS [1] | same; RDHx model not recommended [3] | same [4] | *not stated* | BMS integration (customer); facility guide gated [7] | same [8] | *not stated* | *not stated* |
| Known errors in the document | 18-SU GPUs printed 9,216 (10,368); 4-SU spine 18 breaks doubling [1] | Table 1 names Q3400 IB fabric (BOM SN5600) [2] | Table 3 SU labels doubled; PDF still V07 [4] | H200 rack BOM copied from H100 [6] | power-shelf redundancy N (RA) vs N+N (user guide) [7] | 'NVL32', 'NDR', 1.2 MW copied from GB200 [8] | NVSwitch chips 18 vs 36; max scale 16 vs 18 SU [9] | *not stated* |

## NVIDIA Enterprise RA / NCP

| Attribute | ERA HGX B300 (2-8-9-800) | ERA HGX H/B200 (2-8-9-400) | ERA RTX PRO (2-8-5-200) | ERA GB300 NVL72 (2-4-5-800) | ERA Vera Rubin NVL72 |
|---|---|---|---|---|---|
| Document, version | no number or version; © 2025-2026 [13] | no number or version; © 2025-2026 [14] | no number or version; © 2025-2026 [15] | no number or version; © 2025-2026 [16] | no number or version; © 2026 [17] |
| Standing relative to NVIDIA | NVIDIA RA | NVIDIA RA | NVIDIA RA | NVIDIA RA | NVIDIA RA |
| Workload (RA's own wording; class only where its words say so) | training, inference: "The NVIDIA HGX AI Factory is designed to support enterprise AI inference workloads with industry-leading performance in an air-cooled form factor, AI training and fine-tuning, and high-performance computing (HPC) applications." [13] | training, inference: "The NVIDIA HGX AI Factory is designed to support enterprise AI training, fine-tuning, and inference workloads with industry-leading performance in an air-cooled form factor, as well as high-performance computing (HPC) applications." [14] | inference, inference-agentic: "The NVIDIA RTX PRO AI Factory supports a range of enterprise workloads, including agentic AI inference, physical and industrial AI, visual computing, and high-performance computing for data analytics and simulation." [15] | training, inference: "The NVIDIA Enterprise Reference Architecture (Enterprise RA) with NVIDIA GB300 NVL72 and NVIDIA Spectrum-X Networking powers enterprise data centers for AI training and inference at massive scale, enabling real-time applications and trillion-parameter models." [16] | inference, inference-agentic: "Enterprise AI is moving from pilots to production as reasoning models and long-running agents increase demand for inference, context retrieval, and tool execution." [17] |
| Scalable unit (SU) | 4 nodes / 32 GPUs [13] | 4 nodes / 32 GPUs [14] | 4 nodes / 32 GPUs [15] | 1 rack / 72 GPUs [16] | 3 racks / 216 GPUs (partial fSU of 1-2 racks allowed) [17] |
| Scale range stated | tables at 32/64/128 nodes; max 128 nodes / 1,024 GPUs [13] | 32/64/128 nodes [14] | 16 and 32 nodes (1-8 SU, 256 GPUs) [15] | 1-8 racks / 576 GPUs [16] | 1-9 SU / 1,944 GPUs [17] |
| Compute node / system | OEM HGX B300, 2-socket 48-56 cores, >=2 TB [13] | OEM HGX H100/H200/B200 [14] | OEM 8x RTX PRO 6000 BSE (96 GB) [15] | GB300 NVL72 rack: tray 2 Grace + 4 B300 [16] | VR NVL72: tray 2 Vera + 4 Rubin [17] |
| Node pattern (C-G-N-B) | 2-8-9-800 [13,12] | 2-8-9-400 [14] | 2-8-5-200 (also 2-4-3-200, 2-X-1-NA) [15,12] | 2-4-5-800 per tray [16] | *not published* [17] |
| East-west NICs per node / tray | 8x CX-8, 1:1 GPU, 800G as 2x400G dual plane [13] | 8x B3140H 400G (CX-7 or CX-8 C8240 allowed) [14] | 4x B3140H 400G [15] | 4x CX-8, 800G as 2x400G [16] | 8x CX-9, 1.6 Tb/s per GPU [17] |
| North-south / storage adapters | 1x BlueField-3 B3240, 2x400G [13] | 1x BlueField-3 B3220 [14] | 1x B3220 (2x200G) [15] | 1x B3240 per tray [16] | 1x BlueField-4 B4240V [17] |
| Node power | *not published* | B200 'up to 1 kW per GPU' [14] | *not published* | rack up to 142 kW [16] | rack up to 227 kW TDP [17] |
| Node RU / weight | *not published by NVIDIA (OEM's node)* | *not published by NVIDIA (OEM's node)* | *not published by NVIDIA (OEM's node)* | 48U MGX rack [16] | 48U MGX 1.2 rack [17] |
| Technology and switch | Spectrum-X SN5600 (SN5610 interchangeable) [13] | Spectrum-X SN5600 [14] | SN5610 or SN5600 [15] | Spectrum-X SN5600 [16] | SN6600-LD / SN6600 / SN6810-LD [17] |
| Topology and planes | rail-optimised, dual plane, non-blocking, end-of-row; rail groups 1+5, 2+6, 3+7, 4+8 per leaf [13] | rail-optimised, single fabric [14] | single tier to 32 nodes [15] | dual plane; one leaf per GPU position per plane; leaf serves 2 racks [16] | dual plane [17] |
| Leaf / spine (/ core) counts | 32 nodes 8/4; 64 nodes 16/8; 128 nodes 32/16 [13] | 32 nodes 4/2; 64 8/4; 128 16/8 [14] | 16 and 32 nodes: 2/0 [15] | 2 racks 8/4; 4 racks 16/8; 8 racks 32/12 [16] | SU 1-9 leaf 8-72, spine 4/8/12/14/18/22/28/28/36 [17] |
| Compute cables / optics | 32n 512/512; 64n 1,024/1,024; 128n 2,048/2,048 [13] | 32n 256/256; 64n 512/512; 128n 1,024/1,024 [14] | 16n: 96 node QSFP, 40 switch OSFP; 32n: 192/80 [15] | 2 racks 288/288; 4 576/576; 8 1,152/1,152; per rack 144 SuperNIC + 36 DPU fibres, 71 Cat6 [16] | *not published* |
| North-south / converged / in-band | converged (storage, in-band, customer by VLAN): 32n 2/0; 64n 4/2; 128n 8/4 [13] | 2/0, 2/0, 6/4 [14] | shares E-W switches to 16 nodes; 2 leaves at 32 [15] | 2/0, 4/2, 7/4 [16] | SN5610 [17] |
| Storage fabric | converged | converged | converged | converged | converged |
| OOB management | SN2201; 6x 1G per node; BOM 4/8/16 at 32/64/128 nodes [13] | SN2201; 12x 1G per node; 4/8/16 [14] | SN2201; 6x 1G per node [15] | 2 SN2201 per rack [16] | SN2201 [17] |
| Control-plane nodes | up to 8; example 7 (2 BCM, 2 Slurm, 3 K8s) [13] | as HGX B300 [14] | up to 8; example 7 [15] | 12 [16] | *not published* [17] |
| Storage sizing and certification | >=12.5 Gb/s per GPU; certified Foundation (<=256 GPUs) or Enterprise (<=4,000) [19,20] | as HGX B300 [19] | >=12.5 Gb/s per GPU [15] | certified partners [20] | CMX storage rack [17] |
| Software assumed | NVAIE (incl. BCM), Run:ai, NetQ [13] | NVAIE, Run:ai, NetQ [14] | NVAIE, Run:ai, Omniverse, vGPU, NetQ [15] | Mission Control (highly recommended), NVAIE, Dynamo, Run:ai, NetQ [16] | Mission Control [17] |
| Tenancy | single tenant, VLANs [18] | single tenant [18] | single tenant [18] | single tenant [18] | single tenant |
| Nodes per rack, rack type | *not published ('depends on available rack power')* [13] | *not published* | *not published* | 48U MGX, 8x 33 kW shelves [16] | 48U MGX 1.1 (air) and 1.2 (liquid); network racks <=8 switches [17] |
| Racks per SU | *not published* | *not published* | *not published* | 1 rack per SU [16] | 1 SU: 3 NVL72 + 3 Vera CPU + 1 storage + 1 support + 2 E-W + 2 N-S switch racks [17] |
| kW per compute rack | *not published* | *not published* | *not published* | up to 142 kW [16] | up to 227 kW; network racks ~30 kW [17] |
| Cooling, liquid fraction, CDU | air [13] | air | air | liquid MGX [16] | liquid; CDUs 640 kW class (1 SU), 1,350 kW class (2 SU) [17] |
| Facility requirements / SU power | *not stated* | *not stated* | *not stated* | NVL72 DC design guide gated (NVIDIA id 1119226) [8] | *not stated* |
| Left to the integrator | node OEM and kW, rack elevation and kW, storage, cable lengths and part numbers [13] | *not stated* | *not stated* | facility, CDU, storage [16] | *not stated* |
| Known errors in the document | BOM switch and SN2201 counts disagree with tables [13] | 'planes' wording vs single-fabric counts [14] | '5 NICs at 200G' wording [15] | HBM 1,152 vs 720 GB; 'collapsed' vs 'dedicated' [16] | *not stated* |

## Server OEMs

| Attribute | Supermicro SRS-48UAC-B300SX | Supermicro 72-node LC B300 | Supermicro GB300 NVL72 | Dell AI Factory H04688 | HPE XD690 / NVL72 | Lenovo Hybrid AI 289 | Lenovo GB300 NVL72 (LP2357) | Gigabyte GIGAPOD B300 | ASUS AI POD |
|---|---|---|---|---|---|---|---|---|---|
| Document, version | datasheet © 2026 [29] | datasheet © 2025 [30] | product page, undated [31] | H04688.1, Jul 2026 [33] | RA a00157780enw (not retrieved); QuickSpecs [35,34] | LP2286, 2026-09-09 [36] | LP2357, 2026-08-30 [37] | product pages, undated [38] | AI Factory page, undated [39] |
| Standing relative to NVIDIA | NVIDIA-endorsed ERA implementation [12,29] | OEM design on a 72-node SU; not on NVIDIA's ERA index [30] | OEM rack product [31] | ERA implementation (XE9780 listed on NVIDIA index) [33] | ERA implementation (XD690, 128 nodes, on NVIDIA index) [35] | ERA implementation, NVIDIA Design Review Board certified to 32 SU [36] | OEM rack product guide [37] | OEM design; not on NVIDIA's ERA index [38] | 'validated by NVIDIA'; not on NVIDIA's ERA index [39] |
| Workload (RA's own wording; class only where its words say so) | training, inference, inference-agentic: "Target Deployment Use Cases High-volume AI inference, foundation AI model training, FP32 HPC, large scale Agentic AI workloads" [29] | training, inference, inference-agentic: "The Supermicro NVIDIA HGX platform is the building block of the world's largest AI training clusters" [30] | training, inference: "AI/Deep Learning Training and Inference" [31] | training: "the solution enables enterprises to efficiently train, fine‑tune, and deploy LLMs using resilient, predictable, cost‑effective, on‑premises infrastructure." [33] | *not stated* | training, inference: "is ideally suited for model training and large-scale inference use cases." [36] | training, inference: "The NVIDIA GB300 NVL72 is a platform designed for AI reasoning performance and efficiency, a scalable building block approach design" [37] | *not stated* [38] | inference-agentic: "The AI Factory with ASUS AI POD, validated by NVIDIA, provides guidance for developing, deploying, and managing agentic AI, physical AI, and HPC workloads on the NVIDIA Blackwell platform on-premises." [39] |
| Scalable unit (SU) | 4 / 8 / 32 nodes [29] | 72 nodes / 576 GPUs [30] | 1 rack [31] | cluster of 2-16 XE9780 (no SU named) [33] | ERA 4-node SU, 128 nodes [35] | 4 nodes / 32 GPUs (1 rack, or 2 if power-limited) [36] | single rack [37] | 72 servers / 576 GPUs; GB300: 16 racks / 1,152 GPUs [38] | HGX B300 LC 72 (Quantum) or 32 (Spectrum) nodes; NVL72 16 racks [39] |
| Scale range stated | up to 32 nodes / 256 GPUs [29] | 72 nodes [30] | 1 rack [31] | 2-16 XE9780 (128 GPUs) [33] | 128 nodes [35] | 3/4, 8, 32 SU (to 1,024 GPUs) [36] | 1 rack [37] | 72 nodes; 16 NVL72 racks [38] | *not published* |
| Compute node / system | SYS-822GS-NB3RT 8U air, 15 kW max [29] | AS-4126GS-NB3RT-LCC / SYS-422GS-NB3RT-LCC 4U DLC [30,32] | 18x ARS-121GL-NB3 trays [31] | XE9780 (8x B300, Xeon 6 6767P) [33] | Compute XD690 (B300, air); GB200/GB300 NVL72 by HPE [34] | SR680a V4 (B300); V3 400G versions SR680a/SR685a/SR780a [36] | GB300 NVL72, 18 trays [37] | G4L4 4U or TO46 4OU (DLC); 8U (air) [38] | 5RU (LC) / 9RU (air) HGX B300 [39] |
| Node pattern (C-G-N-B) | 2-8-9-800 [29] | *not published* | *not published* | 2-8-9-800 / 2-8-9-400 [33] | 2-8-9-800 [35] | 2-8-9-400 (V3) / 2-8-9-800 (V4) [36] | *not published* | *not published* | *not published* |
| East-west NICs per node / tray | 8x CX-8 [29] | 8x OSFP 800G CX-8 [32] | CX-8 [31] | 8x CX-8 800G [33] | 8x CX-8 (XDR or Spectrum-X) [34] | 8x CX-8 (V4); per server 2 solo + 8 twin transceivers [36] | 4x 800G CX-8 per tray [37] | *not published* | *not published* |
| North-south / storage adapters | BlueField-3 [29] | *not published* | BF-3 up to 200G [31] | B3240 400GbE (CX-7 alternative) [33] | *not published* | B3240 [36] | BF-3 per tray [37] | *not published* | *not published* |
| Node power | 15 kW max (50,000 BTU/h) [29] | max not published; 4x 6600 W 2+2 [32] | 132 kW of power shelves [31] | *not published* | XD690 14.3 kW continuous / 16.4 kW peak; NVL72 132 kW TDP, EDPp ~155-192 kW [34] | SR680a V3 8,996 W; SR780a V3 8,555 W [36] | rack 135 kW TDP, up to 155 kW peak [37] | *not published* | *not published* |
| Node RU / weight | 8U [29] | 4U, 174x448x897 mm, 92 / 84.6 kg [32] | 48U, 600x1068x2236 mm; weight not published [31] | XE9780 10U (air) [33] | XD690: 10U vs 4U conflicting [34] | 8U (SR680a), 5U (SR780a LC) [36] | 48U MGX [37] | 4U/4OU DLC; 8U air [38] | 5RU LC, 9RU air [39] |
| Technology and switch | SN5610 [29] | Quantum-X800 or Spectrum-4 [30] | Q-X800 or Spectrum-X [31] | SN5610, Enterprise SONiC [33] | XDR IB or Spectrum-X [34] | SN5610 [36] | *not published* | 'IB or Ethernet flexible' [38] | NVL72: Q3400-RA; GB200: QM9700 [39] |
| Topology and planes | rail-optimised [29] | *not published* | *not published* | rail-optimised, single tier, EVPN-VXLAN [33] | ERA dual plane [35] | rail-optimised; dual plane (port 1 plane 1, port 2 plane 2) [36] | *not published* | *not published* | *not published* |
| Leaf / spine (/ core) counts | up to 12x SN5610 at 32 nodes [29] | 8 leaf + 4 spine [30] | *not published* | 2x SN5610 E-W (dedicated) or converged pair; no spines [33] | not retrieved | 800G: 4 SU 4/0; 8 SU 8/4; 32 SU 32/16 (49 SN5610 in BoM). 400G: 3 SU 2/0; 8 SU 4/2; 32 SU 16/8 [36] | *not published* | *not published* | NVL72: 16 Q3400 leaf, 9 spine [39] |
| Compute cables / optics | *not published* | *not published* | *not published* | *not published* | *not published* | per server (800G): 2 solo + 8 twin server-side, 9 twin switch-side, 18 fibres; 32 SU 1,024/1,024/2,048 transceivers (400G) [36] | *not published* | *not published* | *not published* |
| North-south / converged / in-band | up to 2x SN5610 [29] | 3x SN4600 100GbE [30] | BF-3 up to 200G [31] | converged 2x SN5610, or dedicated 2x SN5610 N-S [33] | *not published* | shares compute switches to 5 SU, separate beyond [36] | *not published* | *not published* | NVL72: 8 SN5610 leaf + 4 spine [39] |
| Storage fabric | 'dedicated storage fabric options' [29] | *not published* | *not published* | converged or dedicated [33] | *not published* | converged [36] | *not published* | *not published* | WEKA nodes 2x 400G IB [39] |
| OOB management | up to 4 SN2201 [29] | 2x 1G + 1x 10G Supermicro ToR [30] | 1G/10G [31] | 1-2 SN2201 [33] | *not published* | SN2201 [36] | *not published* | *not published* | *not published* |
| Control-plane nodes | 'login node may be required; UFM optional' [29] | *not published* | *not published* | 4 R6715 (3 K8s + 1 ESXi) [33] | *not published* | 9 SR655 V3 (2 BCM, 3 K8s, 2 Slurm, 1 login, 1 NetQ) [36] | *not published* | *not published* | RS700-E12 management nodes [39] |
| Storage sizing and certification | *not published* | *not published* | *not published* | PowerScale F710, 3-8 nodes [33] | Alletra MP X10000 (press) [35] | not in BoM [36] | *not published* | *not published* | WEKA: GB 27 nodes / 10 PB; B 19 / 7 PB; HGX 8 / 2.2 PB [39] |
| Software assumed | SuperCloud Composer, NVAIE, Run:ai [29] | SuperCloud Composer [30] | *not published* | Ubuntu 24.04, K8s 1.34.5, NVAIE 8.0, Dell Automation Platform 2.0, Run:ai 2.21 [33] | OpsRamp/Morpheus (press, unverified) [35] | XClarity One; BCM, K8s, Run:ai or OpenShift AI; NVAIE [36] | BCM, NVAIE, Confluent [37] | GPM (GIGABYTE POD Manager) [38] | AIDC, ACC, UFM/NMX, Slurm/K8s [39] |
| Tenancy | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* |
| Nodes per rack, rack type | 4 per 48U 800x1200 rack [29] | 8 per 48U 800x1470 rack [30] | 1 NVL72 per 48U [31] | *not published* | Cray XD685: 8 per rack (marketing) [34] | 4 per rack [36] | 48U MGX, 6 or 8 x 33 kW shelves [37] | DLC 8 per rack; air 4 per rack [38] | *not published* |
| Racks per SU | up to 8 compute + 1 networking (32 nodes) [29] | 11 racks (9 compute + 2) per 72 nodes [30] | *not published* | *not published* | *not published* | 400G: 4/9/37 racks at 3/8/32 SU; 800G 4 SU: 5 [36] | *not published* | DLC 9+3 or 9+4; air 18+2; GB300 16+8 [38] | HGX B300 LC 9 (Quantum) / 4 (Spectrum); air 18 / 8; NVL72 16 [39] |
| kW per compute rack | 60 kW [29] | *not published* [30] | 132 kW shelves; 125-135 kW operating (GB200 datasheet) [31] | *not published* | NVL72 132 kW TDP; provision 192 kW [34] | ≈34 kW (4x SR680a V3) [36] | 135 kW TDP, 155 kW peak [37] | DLC up to 109 kW (90/105 on other pages); air 70 kW; GB300 140 kW [38] | *not published* |
| Cooling, liquid fraction, CDU | air [29] | DLC; 9x 250 kW in-rack CDUs; node 'up to 87%' to liquid [30,32] | 250 kW in-rack / 1.8 MW in-row ('up to 8 racks') / 200 kW L2A [31] | *not published* | NVL72 115 kW liquid / 17 kW air; XDU1350 1.3 MW <=8 racks [34] | air; SR780a V3 liquid variant [36] | ~90% liquid; DI water or PG25; inlet <=45 °C [37] | 1,350 kW in-row CDU [38] | *not published* |
| Facility requirements / SU power | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* |
| Left to the integrator | *not stated* | storage, control plane, facility water [30] | *not stated* | racks/kW (sold via IRSS) [33] | *not stated* | storage, CDU, elevations [36] | *not stated* | fabric and storage detail [38] | *not stated* |
| Known errors in the document | *not stated* | *not stated* | *not stated* | *not stated* | *not stated* | SR680a V4 power 1,238 W; 800G 4-SU transceiver row [36] | *not stated* | brochure vs product-page rack counts and kW [38] | '576 GPUs across eight racks' vs 16-rack table [39] |

## Network OEM

| Attribute | Cisco N9000 HGX B300 ERA | Cisco N9000 GB300 NVL72 ERA | Cisco N9000 Cloud (NCP) B300 |
|---|---|---|---|
| Document, version | 2026-09-08 [40] | 2026-10-19 [41] | 2026-09-08 [42] |
| Standing relative to NVIDIA | ERA implementation [40] | ERA implementation [41] | states 'NCP compliant' [42] |
| Workload (RA's own wording; class only where its words say so) | *not stated* [40] | *not stated* [41] | *not stated* [42] |
| Scalable unit (SU) | design points 16/32/64/128 nodes [40] | 2/4/8/16 racks [41] | 32 nodes / 256 GPUs; SU group 4 SU [42] |
| Scale range stated | 128-1,024 GPUs [40] | 144-1,152 GPUs [41] | 2-tier to 1,024 nodes / 8,192 GPUs; 3-tier to 65,536 [42] |
| Compute node / system | UCS C880A M8 or Supermicro NB3RT [40] | Supermicro SRS-GB300-NVL72 [41] | HGX B300 [42] |
| Node pattern (C-G-N-B) | 2-8-9-800 or 2-8-10-800 [40] | 2-4-5-800 [41] | 2-8-9-800 or 2-8-10-800 [42] |
| East-west NICs per node / tray | 8x CX-8 as 2x400G [40] | 4x CX-8 per tray [41] | 8x CX-8 2x400G [42] |
| North-south / storage adapters | 1-2x B3240 [40] | 36x 400G DPU ports per rack [41] | 1-2x B3240 [42] |
| Node power | *not published* | *not published* | *not published* |
| Node RU / weight | *not stated* | *not stated* | *not stated* |
| Technology and switch | N9364E-SG2X-O (Silicon One) or N9164E-NS4-O (Spectrum-4) [40] | N9364E / N9164E [41] | N9164E-NS4-O for NCP compliance [42] |
| Topology and planes | single or dual plane (dual recommended) [40] | single or dual plane [41] | dual plane; VXLAN/BGP EVPN overlay [42] |
| Leaf / spine (/ core) counts | dual plane: 16n 4/0; 32n 8/4; 64n 16/8; 128n 32/16 (single plane half) [40] | dual plane: 2 racks 8/4; 4 16/6; 8 32/12; 16 64/18 [41] | SU 32 nodes; to 1,024 nodes 2-tier [42] |
| Compute cables / optics | single plane 128-1,024 GPUs: OSFP-800G-DR8 174/466/992/1,996; MPO-12 264/640/1,336/2,696; dual plane 1,024 GPUs 3,532 OSFP [40] | single plane OSFP 310/680/1,344/2,684; dual plane 526/1,112/2,208/4,412; SMF dual 724/1,496/2,960/5,920 [41] | *not published* |
| North-south / converged / in-band | 12.5 Gb/s per GPU storage; 128n: 8 leaf / 4 spine / 4 storage leaf [40] | 2 ToR per rack; 2:1 at 16 racks [41] | 50 Gb/s per GPU; per-tenant VRFs [42] |
| Storage fabric | storage leaves 4 at 128 nodes [40] | *not published* | per-tenant storage VLAN [42] |
| OOB management | N93108TC-FX3, 3-14 [40] | *not published* | OOB VRF, not exposed to tenants [42] |
| Control-plane nodes | 8 support servers [40] | 12 support servers [41] | ~5 per 32 + 8 [42] |
| Storage sizing and certification | Cisco EBox (VAST), min 12 nodes [40] | EBox 12 nodes (to 20 or 32) [41] | EBox NCP-level certified [42] |
| Software assumed | Nexus Dashboard, Intersight [40] | Mission Control + BCM; Nexus Dashboard [41] | multi-tenant VXLAN EVPN [42] |
| Tenancy | *not stated* | *not stated* | multi-tenant: per-tenant VRFs, storage VLAN and account [42] |
| Nodes per rack, rack type | *not published* | *not published* | *not published* |
| Racks per SU | *not published* | *not published* | *not published* |
| kW per compute rack | *not published* | *not published* | *not published* |
| Cooling, liquid fraction, CDU | *not stated* | *not stated* | *not stated* |
| Facility requirements / SU power | *not stated* | *not stated* | *not stated* |
| Left to the integrator | power, cooling, racks [40] | *not stated* | *not stated* |
| Known errors in the document | *not stated* | *not stated* | *not stated* |

## Power / cooling

| Attribute | Vertiv RD027 (GB300) | Schneider RD110/111 (GB300) | Eaton RD505 |
|---|---|---|---|
| Document, version | RD027, 2025 [43] | RD110DSR0 / RD111DSR0 (press release 2025-09-18; PDF not retrieved) [45] | RD505, 2026-08 [46] |
| Standing relative to NVIDIA | facility reference design for NVIDIA GB300 SuperPOD [43] | facility reference design for GB300 NVL72 [45] | facility reference design (gigawatt campus) [46] |
| Workload (RA's own wording; class only where its words say so) | *not stated* | *not stated* | *not stated* |
| Scalable unit (SU) | 2 SuperPODs (pods) of 8 NVL72 [43] | three 1,152-GPU GB300 clusters in one hall [45] | 8 modules of 102.4 MW [46] |
| Scale range stated | 2.5 MW [43] | 7.5 MW [45] | 1 GW [46] |
| Compute node / system | GB300 NVL72 [43] | GB300 NVL72 [45] | GB200/GB300/VR NVL72 and beyond [46] |
| Node pattern (C-G-N-B) | *not stated* | *not stated* | *not stated* |
| East-west NICs per node / tray | *not stated* | *not stated* | *not stated* |
| North-south / storage adapters | *not stated* | *not stated* | *not stated* |
| Node power | *not stated* | *not stated* | *not stated* |
| Node RU / weight | *not stated* | *not stated* | *not stated* |
| Technology and switch | *not stated* | *not stated* | *not stated* |
| Topology and planes | *not stated* | *not stated* | *not stated* |
| Leaf / spine (/ core) counts | *not stated* | *not stated* | *not stated* |
| Compute cables / optics | *not stated* | *not stated* | *not stated* |
| North-south / converged / in-band | *not stated* | *not stated* | *not stated* |
| Storage fabric | *not stated* | *not stated* | *not stated* |
| OOB management | *not stated* | *not stated* | *not stated* |
| Control-plane nodes | *not stated* | *not stated* | *not stated* |
| Storage sizing and certification | *not stated* | *not stated* | *not stated* |
| Software assumed | *not stated* | Mission Control integration over MQTT (CRD1DS) [45] | *not stated* |
| Tenancy | *not stated* | *not stated* | *not stated* |
| Nodes per rack, rack type | 16 NVL72 + 24 support racks [43] | *not stated* | *not stated* |
| Racks per SU | per pod 8 compute + 12 support [43] | *not stated* | *not stated* |
| kW per compute rack | 142 kW (+24 at 10 kW) [43] | up to 142 kW [45] | GB300 ≈140 kW; VR 190-230 kW [46] |
| Cooling, liquid fraction, CDU | 77% liquid / 23% air; 2x XDU1350 per pod N+1 [43] | Motivair L2L CDUs, high-temperature chillers [45] | CDUs 1-2 MW now, 5-10 MW trend [46] |
| Facility requirements / SU power | 2.5 MW; 4x 1,000 kVA UPS 4-make-3; 400 A busbar [43] | 7.5 MW Tier III, chilled water [45] | 800 VDC vs 480 VAC comparison; UPS on CDU pods [46] |
| Left to the integrator | *not stated* | *not stated* | *not stated* |
| Known errors in the document | *not stated* | *not stated* | *not stated* |

## Sources

1. NVIDIA, DGX SuperPOD Reference Architecture, DGX B300 with Quantum-X800 XDR InfiniBand. RA-11339-001 V01, 2025-07-23 (page updated 2026-09-02). https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-b300-xdr/latest/abstract.html (public)
2. NVIDIA, DGX SuperPOD Reference Architecture, DGX B300 with Spectrum-4 Ethernet, DC busbar. RA-11337-001 V01, 2025-05-29. https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-b300/latest/abstract.html (public)
3. NVIDIA, Data Center Best Practices with DGX B300. v1.0, 2026-02-27. https://docs.nvidia.com/dgx-pdf/data-center-best-practices-with-dgx-b300-v1.pdf (public)
4. NVIDIA, DGX SuperPOD Reference Architecture, DGX B200. RA-11334-001 V08, 2025-04-24. https://docs.nvidia.com/dgx-superpod/reference-architecture-scalable-infrastructure-b200/latest/index.html (public)
5. NVIDIA, DGX SuperPOD Data Center Best Practices with DGX B200. 2024-06-07 (PDF metadata). https://docs.nvidia.com/dgx-pdf/nvidia-dgx-superpod-data-center-best-practices-with-dgx-b200.pdf (public)
6. NVIDIA, DGX SuperPOD Reference Architectures, DGX H100 and DGX H200. H100 RA-11333-001 V11 2023-09-22; H200 RA-11336-001 V2 2025-04-14. https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-h200/latest/index.html (public)
7. NVIDIA, DGX SuperPOD Reference Architecture, DGX GB200. RA-11338-001 V01, 2025-06-16 (HTML 2025-11-19). https://docs.nvidia.com/dgx-superpod/reference-architecture-scalable-infrastructure-gb200/latest/index.html (public)
8. NVIDIA, DGX SuperPOD Reference Architecture, DGX GB300. no number; PDF 2025-11-07. https://docs.nvidia.com/pdf/dgx-spod-gb300-ra.pdf (public)
9. NVIDIA, DGX SuperPOD Reference Architectures, DGX Vera Rubin NVL72 (InfiniBand; Spectrum-X). no number; PDFs 2026-09-15. https://docs.nvidia.com/dgx-superpod-reference-architecture-with-dgx-vera-rubin-nvl72.pdf (public)
10. NVIDIA, DGX GB Rack Scale Systems User Guide. 2026-09-17. https://docs.nvidia.com/dgx/dgxgb200-user-guide/ (public)
11. NVIDIA, DGX BasePOD: The Infrastructure Foundation for Enterprise AI. RA-11127-001 V5, 2025-08-06 (page 2026-04-14). https://docs.nvidia.com/dgx-basepod/reference-architecture-infrastructure-foundation-enterprise-ai/latest/index.html (public)
12. NVIDIA, Enterprise Reference Architecture overview: design tenets and deep dive. © 2025-2026. https://docs.nvidia.com/reference-architectures/enterprise-reference-architecture-overview/design-tenets (public)
13. NVIDIA, Enterprise RA: HGX AI Factory (HGX B300, 2-8-9-800). © 2025-2026; dateModified 2026-11-17. https://docs.nvidia.com/reference-architectures/hgx-ai-factory/ (public)
14. NVIDIA, Enterprise RA: HGX AI Factory (H100/H200/B200, 2-8-9-400). © 2025-2026; dateModified 2026-11-17. https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/ (public)
15. NVIDIA, Enterprise RA: RTX PRO AI Factory (2-8-5-200). © 2025-2026; dateModified 2026-11-17. https://docs.nvidia.com/reference-architectures/rtx-pro-ai-factory/ (public)
16. NVIDIA, Enterprise RA: NVL72 AI Factory (GB300 NVL72, 2-4-5-800). © 2025-2026; dateModified 2026-11-17. https://docs.nvidia.com/reference-architectures/nvl72-ai-factory/ (public)
17. NVIDIA, Enterprise RA: Vera Rubin NVL72 AI Factory. © 2026; dateModified 2026-11-30. https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/ (public)
18. NVIDIA, NVIDIA Enterprise Reference Architectures overview white paper. May 2025. https://dam-cdn.nvd.orangelogic.com/AssetLink/86247t1n184elod6454b4i33e1lrw422.pdf (public)
19. NVIDIA, Enterprise RA storage guidance (12.5 Gb/s per GPU). undated. https://docs.nvidia.com/enterprise-reference-architectures/hgx-ai-factory/latest/nvidia-certified-storage.html (public)
20. NVIDIA, NVIDIA-Certified Storage. undated (2026). https://docs.nvidia.com/certification-technology/certified-storage.md (public)
21. NVIDIA, NVIDIA Mission Control 2.5 installation guide. 2026-11-30. https://docs.nvidia.com/mission-control/docs/nmc-software-installation-guide/2.5.0/nmc-introduction.html (public)
22. NVIDIA, NVIDIA Cloud Partner reference architecture announcement. 2024-06-26. https://blogs.nvidia.com/blog/ai-cloud-providers-reference-architecture/ (public)
23. NVIDIA, NCP Software Reference Guide, incl. Data Center Architecture. undated (2025-26). https://docs.nvidia.com/dsx/ncp/software-reference-guide/data-center-architecture.md (public)
24. NVIDIA, NVIDIA Requirements for AI Clouds. v2.4, 2026-09-01. https://docs.nvidia.com/dsx/ncp/nvidia-requirements-for-ai-clouds/v2.4 (public)
25. NVIDIA, Inference Ready Infrastructure (GB300 NVL72). 2026. https://docs.nvidia.com/dsx/ncp/inference-ready-infrastructure/home (public)
26. NVIDIA, DSX Facilities Infrastructure Design Guide, overview (full guide gated). v2.0, 2026-08-19. https://docs.nvidia.com/dsx/facilities-infra/reference-design-overview.md (public overview)
27. NVIDIA, Omniverse DSX SimReady assets (GB300 NVL72 OpenUSD). 2026-12-03. https://docs.omniverse.nvidia.com/dsx/latest/simready-assets.html (public)
28. NVIDIA, NCP hardware reference designs (GB300 NVL72 RD #1138480 etc.). gated (NVOnline). no public URL (not public)
29. Supermicro, Datasheet: AI Factory Solutions with NVIDIA HGX B300 (SRS-48UAC-B300SX). © 2026. https://www.supermicro.com/datasheet/Datasheet_Supermicro_NVIDIA_AI_Factories_HGX_B300.pdf (public)
30. Supermicro, Datasheet: Air and Liquid-Cooled B300 Systems (Front I/O). © 2025. https://www.supermicro.com/datasheet/datasheet_SuperCluster_B300_Front_IO.pdf (public)
31. Supermicro, SRS-GB300-NVL72 rack page. undated. https://www.supermicro.com/en/products/rack/srs-gb300-nvl72 (public)
32. Supermicro, AS-4126GS-NB3RT-LCC / SYS-422GS-NB3RT-LCC product pages. undated. https://www.supermicro.com/en/products/system/gpu/4u/as-4126gs-nb3rt-lcc (public)
33. Dell, Dell AI Factory with NVIDIA (Spectrum-4, Dell SONiC) Reference Architecture. H04688.1, Jul 2026 (page 2026-10-20). https://www.dell.com/en-us/infohub/articles/dell-ai-factory-with-nvidia-including-nvidia-gpus-and-spectrum-4-switches-with-dell-sonic (public)
34. HPE, HPE Compute XD690 and GB200/GB300 NVL72 by HPE QuickSpecs. 2025-2026 (search excerpts). https://www.hpe.com/us/en/collaterals/collateral.a50009244enw.html (public)
35. HPE, HPE AI Factory with NVIDIA, Enterprise AI Reference Architectures. not retrieved. https://www.hpe.com/psnow/doc/a00157780enw (public (fetch failed))
36. Lenovo, Lenovo Hybrid AI 289 Platform Guide (LP2286). 2026-09-09. https://lenovopress.lenovo.com/lp2286-lenovo-hybrid-ai-289-platform-guide (public)
37. Lenovo, Lenovo NVIDIA GB300 NVL72 Rack Scale AI (LP2357). 2026-08-30. https://lenovopress.lenovo.com/lp2357 (public)
38. Gigabyte, GIGAPOD pages (HGX B300 DLC/AC, GB300 NVL72). undated (search excerpts; site returned 403). https://www.gigabyte.com/Enterprise/GIGAPOD-Pod-Scale/AI-DLC-POD_NVIDIA-HGX-B300 (public)
39. ASUS, ASUS AI Factory page. undated. https://www.asus.com/event/ASUS-AI-Factory/ (public)
40. Cisco, Cisco N9000 Reference Architecture with NVIDIA HGX B300. 2026-09-08. https://www.cisco.com/c/en/us/products/collateral/data-center-networking/nexus-hyperfabric/n9000-hgx-b300-era.html (public)
41. Cisco, Cisco N9000 Enterprise RA with NVIDIA GB300 NVL72. 2026-10-19. https://www.cisco.com/c/en/us/products/collateral/data-center-networking/n9000-gb300-nvl72-era.html (public)
42. Cisco, Cisco N9000 Cloud Partner (NCP) RA, HGX B300. 2026-09-08. https://www.cisco.com/c/en/us/products/collateral/data-center-networking/n9000-cloud-partner-b300-ra.html (public)
43. Vertiv, Vertiv 360AI Reference Design #027, 2x GB300 NVL72 SuperPOD. 2025. https://www.vertiv.com/4986e3/globalassets/documents/brochures/vertiv-reference-design-027-ds-en-na-2025-sl-80148-web.pdf (public)
44. Vertiv, Vertiv 360AI Reference Design #020, GB200 NVL72. GR-00109 R03/25. https://www.vertiv.com/493cf5/globalassets/campaigns/ai-hub/vertiv-reference-design-020-ds-en-na-2024-gr-00109-web.pdf (public)
45. Schneider Electric, Schneider Electric RD110DSR0/RD111DSR0 GB300 NVL72 reference designs (press release). 2025-09-18. https://www.se.com/ww/en/about-us/newsroom/news/press-releases/schneider-electric-announces-new-reference-designs-featuring-integrated-power-management-and-liquid-cooling-controls-supporting-nvidia-mission-control-and-nvidia-gb300-nvl72-68ca8fdd5e6c6f9d3a096133 (public)
46. Eaton / Trane, Eaton RD #505 with Trane RD #501/#502. 2026-08 (PDF metadata). https://www.trane.com/content/dam/trane-commercial/north-america/en/document/reference/trane-referencedesign-eaton.pdf (public)
