# Cabling for GPU clusters: reach limits, trays and structured cabling, and a layout optimiser

Stream E, 7 Dec 2026. Public research for the dcforge toolkit. Factual: what sources say and what the tool measures;
no product or design recommendation. Every claim cites a source in the list at the end ([S#], all read 7 Dec 2026
unless marked). Machine-readable version: `data/cabling.yaml`. Code: `tools/refarch/cabling.py` (TOOLKIT.md section 10).

## 1. Answer

- **Reach decides media, and at XDR copper reach is about 2.5 to 3 m.** NVIDIA lists no passive DAC for 1.6T/800G
  XDR ("under 0.7 m" usable), LACC to 2.5 m and AEC to 3 m; at 800G/400G (100G per lane) passive DAC reaches 3 m and
  LACC 5 m [S1]. Every NVIDIA DR4/2xDR4 optic is rated 500 m single-mode, 2xFR4 2 km, and 2xSR4 multimode 30 m (OM3)
  / 50 m (OM4) [S3][S10][S13]. NVIDIA's DR/FR reach figures already assume two patch panels (four connectors) [S6][S10].
  NVIDIA's cabling guide says to keep runs under 90% of a medium's maximum [S20]; the tool applies that factor.
- **No source gives a numeric cluster size at which structured cabling starts.** The nearest statements:
  OCP: home-run (direct) cabling "only for very small installations, such as 1 to 2 racks" [S45]; Panduit:
  point-to-point becomes hard "as the network grows from one to multiple clusters" [S33]; CommScope: DAC/AEC/AOC suits
  small networks refreshed every 3 to 5 years, ultra-low-loss structured cabling suits AI networks refreshed every 1 to
  2 years [S36]; Siemon: back-end and front-end may be either, structured runs typically over 10 m [S38]. NVIDIA's
  B300 and Vera Rubin SuperPOD reference architectures do not mention patch panels [S23][S24]; NVIDIA's cabling guide
  documents point-to-point cable maps and says AOCs are not compatible with optical patch panels [S20]. The tool's
  default switches structured cabling on above one NVIDIA SU of GPUs (> 576), an interpretation of Panduit's wording,
  configurable in `data/cabling.yaml`.
- **What structured cabling changes**: AOC links become transceivers plus fibre (AOCs cannot be patched [S20]);
  each link gains two mated pairs (one per panel); with low-loss MPO at 0.35 dB per pair [S14] and DR's 3.0 dB channel
  (0.2 dB of it fibre at 500 m) [S40] there is room for 8 such pairs, 5 at 0.5 dB, 3 at 0.75 dB (derived); reflectance
  caps DR4 at 4 connectors at -45 dB, 10 at -49 dB [S40]. Panel density per RU: 72 MPO ports / 1,152 fibres (MPO-16)
  or 264 MMC ports / 4,224 fibres (MMC-16) [S42].
- **Trays**: NVIDIA names fibre trays, wire-mesh basket and ladder [S20]; a BICSI study summary stacks fibre on top,
  copper in the middle, power busway/ladder at the bottom [S50]; 50% maximum fill (NVIDIA [S19], TIA-569 as summarised
  [S50]); 300 mm between tiers and from tray to cabinet top [S47]; 457 mm (18 in) below sprinkler deflectors [S55].
- **The optimiser shortens cabling by 6% to 31% on the five examples** (point-to-point, routed over the trays): SuperPOD
  B300 XDR 288 nodes drops from 95.2 km to 66.0 km and the longest link from 35.1 m to 21.1 m; no link exceeds reach in
  any case before or after, because every cross-rack link has a 500 m optic available. Structured cabling switches on
  for SuperPOD B300 288 nodes and GB300 16 racks (section 7).

## 2. Reach limits per media and speed

| Technology (lane rate) | Media | Form, part | Max reach | Source |
|---|---|---|---|---|
| IB XDR 1.6T/800G (200G) | passive DAC | not offered; "under 0.7 m" usable | 0.7 m | [S1] |
| IB XDR 1.6T/800G | LACC (ACC) | 1.6T/800G OSFP LACC | 2.5 m | [S1] |
| IB XDR 1.6T | ACC | MCA4K50 OSFP-OSFP switch to switch | 3.0 m (longest listed) | [S2] |
| IB XDR 1.6T to 2x800G | ACC splitter | MCA7K10 switch to ConnectX-8 | 2 m | [S4] |
| IB XDR 1.6T | AEC | 1.6T OSFP AEC, switch to switch | 3 m | [S1] |
| IB XDR 1.6T | SMF | OSFP 2xDR4 MMS4A00, MMS4C10/C11 | 500 m | [S3][S5] |
| IB XDR / Eth 1.6T | SMF | OSFP 2xFR4 MMS4A50 | 2 km | [S6] |
| Eth 1.6T (Spectrum-X) | SMF | OSFP 2xDR4 TRO MMS4B10-XM | 500 m | [S7] |
| IB NDR / Eth 800G/400G (100G) | passive DAC | 800G/400G OSFP (MCP4Y10 parts 0.5-2 m; MCP7Y00 to 3 m) | 3 m | [S1][S8][S9] |
| Eth 400G QSFP-DD | passive DAC | | 2.5 m | [S1] |
| IB NDR / Eth 800G/400G | LACC | MCA4J80 3, 4, 5 m | 5 m | [S11] |
| Eth 800G | AEC | Credo SPAN, 4.0-7.0 m | 7 m | [S26] |
| Eth 800G | AOC | Jabil 800G AOC (3, 10, 50 m) | 50 m | [S29] |
| IB NDR / Eth 800G | MMF | 2xSR4 MMA4Z00-NS | 30 m OM3, 50 m OM4 | [S13] |
| Eth 800G | MMF | 800GBASE-VR8 | 30 m OM3, 50 m OM4/5 | [S27] |
| IB NDR / Eth 800G | SMF | 2xDR4 MMS4X00-NM | 500 m | [S10] |
| IB NDR / Eth 800G | SMF | 2xDR4 short MMS4X00-NS | 100 m | [S12] |
| IB NDR / Eth 800G | SMF | 2xFR4 MMS4X50-NM | 2 km | [S14b] |
| Eth 1.6T (200G) | passive DAC | OSFP 224G (TE); Volex 0.5-1.5 m (1.5 m preliminary) | 1.3 m | [S30][S31] |
| Eth 1.6T (200G) | ACC | OSFP 224G (TE 1.2-2.5 m; Volex to 2.5 m) | 2.5 m | [S30][S32] |
| Eth 1.6T | SMF | DR8 / 2xDR4 (Jabil); DR8+ 2 km | 500 m / 2 km | [S28] |
| IEEE 802.3dj 200G/lane copper | twinax | objective "at least 1.0 m" (floor, not a cap) | >= 1.0 m | [S33b] |
| IEEE 802.3df 100G/lane | twinax / MMF / SMF | CR8 >= 2 m; VR8 50 m, SR8 100 m; DR8 500 m, DR8-2 2 km | | [S34] |
| H100 SuperPOD (NDR) | MMF / SMF | multimode total travel <= 50 m (DGX to leaf preferably <= 30 m); single-mode <= 500 m | | [S21] |
| NVLink (GB200/GB300 NVL72) | copper cartridge | four rear cartridges, over 5,000 copper cables; rack only | in rack | [S16] |
| NVLink 5 multi-rack | | domain up to 576 GPUs; no media or reach published | n/a | [S17] |
| OOB 1GBASE-T | Cat6/6A | channel 100 m = 90 m permanent link + 10 m cords; Cat6 10GBASE-T 55 m | 100 m | [S25] |

Not found: an NVIDIA XDR multimode transceiver; current NVIDIA NDR/XDR AOC parts (the networking-docs index lists only
400G and 200G AOCs); MPO-16 patch cord OD. The old NVIDIA 800G/200G-PAM4 parts list is deprecated and several
docs.nvidia.com LinkX pages return 404.

## 3. Cable diameter, bend radius, weight

| Item | OD | Min bend radius | Weight | Source |
|---|---|---|---|---|
| 800G twin-port OSFP DAC, 30 AWG (to 1.5 m) / 26 AWG (2 m) | 7.2 / 8.9 mm | 72 / 89 mm | not published | [S9] |
| NVIDIA copper rule | | 10 x OD near connector; 5 x OD single bend far from it | | [S9] |
| 1.6T XDR ACC MCA4K50, 26 AWG | 10.5-11.5 mm | 90 mm | not published | [S2] |
| MCA7K10 splitter | 9-10 mm single, 14-15 mm combined | 90 / 100 mm | | [S4] |
| Volex 1.6T 25 AWG DAC/ACC | 11.9 mm | | | [S32] |
| Credo 800G AEC | not published | not published | 500 g at 4 m to 740 g at 7 m (0.08 kg/m derived) | [S26] |
| AOC (H100 SuperPOD) | 3.0 +/- 0.4 mm | 30 mm (NVIDIA 400G AOC page) | 0.009 kg/m | [S19] |
| MPO-12/APC SM / MM cable (MFP7E30 / MFP7E10) | 3.0 mm | 30 mm | | [S15][S15b] |
| Corning EDGE MTP trunk 96F SM | 11.9 mm | 178.5 mm install / 59.5 mm operation | 0.111 kg/m | [S37] |
| Corning EDGE MTP trunk 144F SM | 12.5 mm | 187.5 / 62.5 mm | 0.122 kg/m | [S37b] |
| Cat6A U/UTP (Leviton RDT) | 6.22 mm (average Cat6A 6.6 mm) | 25 mm (4 x OD) | 0.043 kg/m | [S39] |
| Cat6 (Nexans, sd-dc `cables/`) | 6.3 mm | 4 x OD installed | 0.0415 kg/m | sd-dc repo |
| H05VV-F 3G1.5 flex (power cords) | 9.4 mm max | 4 x OD static | 0.1 kg/m | [S56] |

## 4. Structured versus point-to-point

| Who | What they say | Source |
|---|---|---|
| NVIDIA cabling guide | point-to-point cable map approach for SuperPOD; AOCs not compatible with optical patch panels; segregate power, copper and fibre; keep runs under 90% of max distance; one spare per 200 endpoints | [S20][S22] |
| NVIDIA B300 SuperPOD RA | SU = 64 DGX B300 (512 GPUs), 512 node-leaf + 512 leaf-spine cables per SU; no patch panels mentioned | [S23] |
| NVIDIA Vera Rubin SuperPOD RA | SU = 8 NVL72 racks (576 GPUs), about 2 MW; build the full SU fabric even when fewer nodes are installed | [S24] |
| NVIDIA optics pages | DR/FR reach assumes two patch panels / four connectors | [S6][S7][S10] |
| Panduit NVIDIA guide | patch panels / structured cabling as its practice, direct connect also used; AI fibre density 4-8x traditional; 576 fibres/RU (HD Flex, NVL72 racks), 512/RU (QuickNet, 8-GPU servers) | [S41] |
| Panduit white paper | rail-optimised back ends hard to deploy and scale point-to-point; structured cabling helps "as the network grows from one to multiple clusters"; extra connectors add loss, not latency; IEEE 802.3df allows ~1.5 dB connector loss (SR8), ~2.5 dB (DR8) | [S33] |
| CommScope | refresh 3-5 years: DAC/AEC/AOC; 1-2 years: ultra-low-loss structured with reusable trunks; MPO-16 backbone fewer panel connectors than MPO-8; reference designs 288-GPU and 1,152-GPU NVL72 PODs; 1RU panel 960 fibres (GPU cabinet) / 1,728 (switch cabinet) | [S36][S35] |
| CommScope white paper | nearly all AI-cluster links within 100 m; VR targets in-row 50 m | [S35b] |
| Siemon | either P2P or structured; DAC in cabinet 3 m, AEC 3-5 m, AOC in row up to 30 m, MTP P2P 3-50 m, structured over 10 m; panels allow cross-connects to add pods | [S38] |
| OCP colo guidelines v4.0 | home-run only for 1-2 racks; centralised patch field most flexible; 2-3 overhead containment levels (intra-pod, inter-pod, OOB) | [S45] |
| TIA-942 (summary) | MDA holds the main cross-connect; a ZDA must not contain cross-connects or active equipment | [S51] |
| US Conec / Leviton | 1RU: 72 MPO or 264 MMC ports; 1,152 (MPO-16) vs 4,224 (MMC-16) fibres; Leviton MMC 3,456 fibres/RU | [S42][S43] |
| Loss | TIA-568.3-D mated pair max 0.75 dB, low-loss MPO 0.35 dB (secondary); NVIDIA MPO-12/APC cable <= 0.35 + 0.0004 x L dB per end; DR4 3.0 dB channel incl. 0.2 dB fibre; VR8 1.6/1.7 dB; FR4 4.0 dB | [S14][S15][S40][S27] |

Corning's AI cabling pages returned 403 and NVIDIA's "structured cabling requirements" page did not load; both are
listed unread in `data/cabling.yaml` research notes.

## 5. Trays, fill, separation and clearances

| Topic | Fact | Source |
|---|---|---|
| Types | fibre optic trays, wire-mesh basket, ladder; trapeze single-layer, dual-layer, mixed-use; busway counts in support load | [S20] |
| Fibre runner sizes | FiberRunner 2x2 2,195 mm2; 4x4 11,354; 6x4 15,354; 12x4 51 in2 (~32,900 mm2); 24x4 63,613 mm2; fittings 2 in (2x2) and 3 in (24x4) radius | [S44a-e] |
| Wire basket | Panduit widths 4-36 in, 2/4/6 in sidewalls, 3,006 mm sections; PWB4X12 102/84/75/57 lb/ft at 4/5/6/7 ft spans; brackets within 2 ft of intersections, 4-8 ft apart | [S46] |
| Fill | do not fill above 50%; 11.5 in2 of tray per H100 SU of 3 mm AOCs | [S19] |
| Fill (TIA-569 summary) | 25% at initial design, 50% max, cables no deeper than 150 mm | [S50] |
| Fill (NEC 392) | control/signal cable in ladder/ventilated trough <= 150 mm deep: 50% of interior area | [S54] |
| Separation (ISO/IEC 14763-2) | S by class x containment: class d 10/8/5/0 mm, c 50/38/25/0, b 100/75/50/0, a 300/225/150/0 (free/open/perforated/solid metal); A = S x P, P from 0.2 (1-3 circuits) to 6 (> 75 circuits); Cat5-7A Type Ia cables are class d | [S48] |
| Separation (AS/CA S009:2020) | conductive customer cable 50 mm from LV power, or a barrier (cl. 16.3.1); shared trunking needs a separate compartment (16.3.3); terminations 150 mm (9.1.2.3); not for all-dielectric fibre | [S49] |
| Separation (US specs) | 305 mm from power parallel, 76 mm at crossings (Houston); legacy TIA-569 table: < 2 kVA 127 mm, 2-5 kVA 305 mm, > 5 kVA 610 mm in open pathways (TMU) | [S53][S47] |
| Tier order | fibre top, copper basket middle, 415/480 V busway/ladder bottom (BICSI study summary) | [S50] |
| Clearances | 300 mm above tray, tray to cabinet top, between tiers (TMU); 150 mm above (GMU); TIA-942 18 in above pathways (CommScope blog, secondary) | [S47][S52][S57] |
| Sprinklers | 18 in (457 mm) below deflectors (OSHA 1910.159 / NFPA 13); trays over 4 ft wide need sprinklers beneath | [S55][S58] |
| Containment | horizontal containment roofs sit on cabinets; trays and power whips pass over the roof | [S59] |
| Ceiling | OCP colo: >= 3.1 m acceptable, >= 4.5 m optimum; network fed top and front, power rear | [S45] |

AS/NZS 3080/3084, EN 50174-2, TIA-569, TIA-942, BICSI 002 and AS/NZS 3000 are paywalled and were not read; their
figures above come from the cited summaries, reproductions or specs.

## 6. What the tool does

`cabling.optimise(layout, options)` runs after `core.generate` (Pyodide-safe, standard library only):

1. **Placement.** Racks are permuted over the slots `plan_hall` made (rows, aisles, CDUs and busways stay). Racks stay
   in their pod; racks with liquid load only in rows with CDUs and within the row's active CDU capacity; optional row
   kW limit; fixed racks. Objective (lexicographic, as in sd-dc `site-placement` `score`): links over reach, then
   sum(L) + sum(L^2)/30 m (the quadratic term stands in for the longest link), L the routed length. Start from the
   better of the generated order and a constructive placement (most-connected racks on the most central slots, then
   greedy), then simulated annealing (swaps, moves to free slots) and first-improvement descent, the
   `site-placement` `search` pattern without numpy. Deterministic for a seed. Busway feeds and CDU pipes of racks
   that change row are re-pointed. `shape_search` also tries row lengths through `core.generate`.
2. **Trays.** Power busway (from `hall.busways`) at rack top + 300 mm, copper wire basket 300 mm above the busway,
   fibre runner 300 mm above that [S47][S50]; network trays toward the rack front [S45]. Row trays on each tier, cross
   trays at both row ends and every 8 slots. Each run takes the smallest catalogue size whose area x 50% covers its
   fullest segment, side by side when none does; support span from published load ratings plus 25% growth
   (ported from sd-dc `trays/tray.py choose_span`).
3. **Routing and length.** Rise to the tier, row tray, cross tray, row tray, lateral to the drop, fall, 500 mm loop per
   end, x 1.1, rounded up to 0.1 m (core's rule, extended to the tray network).
4. **Media.** First of DAC, ACC, AEC, AOC, MMF, SMF whose reach x 0.9 covers the length, per technology class read
   from the fabric (XDR, NDR, 100G or 200G Ethernet); OOB is Cat6A against 100 m; NVLink stays in rack.
5. **Structured** (auto above the threshold, or forced): optical cross-rack links become cord, panel, trunk (96F/144F,
   the sizes with published OD and weight [S37]), panel, cord; AOCs become transceivers; trunks replace the cables in
   the tray fill; loss = fibre + 2 x 0.35 dB against 3.0 dB (SMF) or 1.7 dB (MMF); panel RU = MPO ports / 72.
6. **Checks** (in `layout.checks`, prefix `cabling:`): reach, tray fill per segment, bend radius against published
   fitting radii, power/data separation, tier spacing, containment roof clearance, ceiling/sprinkler (when a ceiling
   height is given), patch panel RU, loss budget.

## 7. Results on the examples

Generated with `core.generate` on 7 Dec 2026 (default request, seed 1); `python3 tools/cabling_demo.py`; files in
`out/cabling/`. Lengths: data links between and within racks (OOB and NVLink in-rack copper excluded from "links over
reach" only where noted).

**Placement effect (point-to-point, routed over the tray tiers, before media choice; `layout.placement`):**

| Example | Racks / rows | Total before -> after | Max before -> after | Change | Racks moved |
|---|---|---|---|---|---|
| ERA HGX B300, 32 nodes | 19 / 2 | 9.85 -> 9.31 km | 16.7 -> 16.5 m | -5.5% | 18 |
| SuperPOD B300 XDR, 72 nodes | 32 / 2 | 14.47 -> 13.03 km | 18.8 -> 16.3 m | -10.0% | 29 |
| SuperPOD B300 XDR, 288 nodes | 125 / 8 | 95.21 -> 65.99 km | 35.1 -> 21.1 m | -30.7% | 125 |
| SuperPOD GB300, 8 racks | 19 / 2 | 16.24 -> 14.88 km | 15.6 -> 15.0 m | -8.4% | 18 |
| SuperPOD GB300, 16 racks | 27 / 2 | 24.08 -> 19.70 km | 15.6 -> 14.0 m | -18.2% | 24 |

Links over reach: 0 before and after in every case (each cross-rack link has a 500 m optic; the constraint binds only
when a request restricts media, e.g. `media: {ib: [acc, aec]}`).

**After media choice (`layout.cabling`), optimised placement:**

| Example | core "direct" total / max | Routed P2P total / max | Media mix (data links) | Fibre tray (largest run, fill) | Copper tray | Structured |
|---|---|---|---|---|---|---|
| ERA HGX B300 32 | 5.99 km / 11.9 m | 9.07 km / 16.6 m | ACC 98, AEC 171, AOC 819, Cat6A 53 | 4x4, 30% | 457 mm basket, 34% | off (256 GPUs) |
| SuperPOD B300 XDR 72 | 9.77 / 15.1 | 13.37 / 16.3 | ACC 36, AEC 2, AOC 286, SMF 1,116, Cat6A 113 | 4x4, 39% | 102 mm, 1% | off (576 GPUs, not > 576) |
| SuperPOD B300 XDR 288 | 76.58 / 31.4 | 67.12 / 21.2 (P2P) | ACC 8, AOC 1,152, SMF 4,600, Cat6A 419 | 12x4, 42% | none | **on** (2,304 GPUs) |
| SuperPOD GB300 8 | 11.69 / 11.3 | 15.85 / 15.0 | ACC 18, SMF 1,710, Cat6A 410 | 4x4, 40% | none | off (576 GPUs) |
| SuperPOD GB300 16 | 16.87 / 11.6 | 21.49 / 14.1 (P2P) | ACC 18, SMF 2,286, Cat6A 770 | 6x4, 45% | none | **on** (1,152 GPUs) |

"core direct" is core's manhattan between rack centres over one tray 300 mm above the racks; the routed figure adds
the higher tiers, the detour to a cross tray and the lateral drops, so it is longer for the same placement (before
placement the routed totals were 9.62, 14.82, 114.98 (structured), 17.22 and 33.31 (structured) km). Before
placement, SuperPOD 288 in structured mode needed two 24x4 fibre runners side by side (49% fill); after placement,
one 24x4 at 48% (structured) or one 12x4 at 42% (point-to-point).

**Structured on vs off (optimised placement; `out/cabling/structured-on-off.json`):**

| Example | P2P links | Structured: trunks / trunk m / cord m | Panel RU | Worst loss | Fibre tray | Note |
|---|---|---|---|---|---|---|
| SuperPOD B300 XDR 288 | 67.1 km of cables | 648 trunks, 7.1 km trunk + 25.4 km cords for 5,752 links | 214 U over 117 racks, all fit | 0.77 dB of 1.7 (MMF) | 24x4 at 48% (P2P: 12x4 at 42%) | 1,152 storage/in-band AOCs become MMF optics; 7 96F trunks need 59.5 mm vs 51 mm 2x2 fittings (WARN) |
| SuperPOD GB300 16 | 21.5 km | 157 trunks, 1.2 km + 10.0 km cords for 2,286 links | 64 U | 0.71 dB of 3.0 (SMF) | 6x4 at 43% (P2P 6x4 at 45%) | |
| SuperPOD B300 XDR 72 (forced on) | 13.4 km | 150 trunks, 1.3 km + 6.2 km | 51 U | 0.76 of 1.7 | 6x4 at 47% (P2P 4x4 at 39%) | |

With one trunk set per rack pair, a 96F trunk (11.9 mm [S37]) carries 8 to 12 links whose individual 3 mm cords
would occupy less tray area, so tray fill rises in structured mode; aggregating trunks per row or at a zone
distribution area is the lever the tool does not model yet.

**Row length (SuperPOD B300 XDR 288, `shape_search`, structured on):** 8 / 10 / 12 / 14 / 16 racks per row give
105.8 / 92.8 / 89.5 / 86.1 / 85.8 km total and 36.7 / 28.8 / 29.7 / 27.1 / 24.4 m maximum (16 rows to 8 rows).

## 8. Limits and assumptions

- Assumptions (no published figure): busway depth 150 mm; cross tray every 8 racks; containment roof clearance
  300 mm; 1 m cord slack; storage/in-band links without a speed in the layout taken as 400G; MPO cable weight equal to
  the 3 mm AOC; DAC/ACC weight not published (fill counts them, tray weight does not, `weight_unknown_n`).
- Wire-basket fitting radius is not published for the sizes held, so bend checks on copper tiers are INFO.
- Trunks are per rack pair; no row/zone aggregation, no cross-connect at an MDA.
- Placement keeps the hall grid `plan_hall` made; `shape_search` varies only row length.
- The separation check is vertical clearance between tiers; ISO/IEC 14763-2 S x P per circuit count is in the rules
  for reference, not computed per circuit.

## Sources (all read 7 Dec 2026)

- [S1] NVIDIA LinkX interconnect overview, https://www.nvidia.com/en-us/networking/interconnect.md
- [S2] NVIDIA MCA4K50 specifications, https://networking-docs.nvidia.com/mca4k50osfp1600/specifications
- [S3] NVIDIA MMS4A00 1.6T 2xDR4, https://networking-docs.nvidia.com/9iahx00xmosfptcvr1600
- [S4] NVIDIA MCA7K10 specifications, https://networking-docs.nvidia.com/9809iao500xxxxrhs2x800/specifications
- [S5] NVIDIA MMS4C10/C11, https://networking-docs.nvidia.com/9iau000xmosfptcvr1600
- [S6] NVIDIA MMS4A50 2xFR4, https://networking-docs.nvidia.com/mms4a501600gosfp
- [S7] NVIDIA MMS4B10-XM, https://networking-docs.nvidia.com/mms4b10xmtro1600g
- [S8] NVIDIA MCP4Y10, https://networking-docs.nvidia.com/mcp4y10nxxx2x400pub
- [S9] NVIDIA MCP4Y10 specifications, https://networking-docs.nvidia.com/mcp4y10nxxx2x400pub/specifications ; MCP7Y00 https://networking-docs.nvidia.com/mcp7y00nxxx800pub/specifications
- [S10] NVIDIA MMS4X00-NM, https://networking-docs.nvidia.com/mms4x00nm800g500m
- [S11] NVIDIA MCA4J80, https://networking-docs.nvidia.com/mca4j80nxxx800pub
- [S12] NVIDIA MMS4X00-NS, https://networking-docs.nvidia.com/800gmms4x00ns
- [S13] NVIDIA MMA4Z00-NS, https://networking-docs.nvidia.com/800gmma4z00ns/
- [S14] L-com, insertion loss and return loss (citing TIA-568.3-D, secondary), https://www.l-com.com/resources/blog/insertion-loss-return-loss-fiber-links
- [S14b] NVIDIA MMS4X50-NM, https://networking-docs.nvidia.com/mms4x50nm800g2kmpub
- [S15] NVIDIA MFP7E30, https://networking-docs.nvidia.com/mfp7e30nxxxpub/specifications ; [S15b] MFP7E10, https://networking-docs.nvidia.com/mfp7e10nxxx/specifications
- [S16] NVIDIA blog, GB200 NVL72 designs to OCP, https://developer.nvidia.com/blog/nvidia-contributes-nvidia-gb200-nvl72-designs-to-open-compute-project
- [S17] NVIDIA blog, GB200 NVL72, https://developer.nvidia.com/blog/nvidia-gb200-nvl72-delivers-trillion-parameter-llm-training-and-real-time-inference/
- [S19] NVIDIA DGX SuperPOD data center design (H100), networking, https://docs.nvidia.com/dgx-superpod/design-guides/dgx-superpod-data-center-design-h100/latest/networking.html
- [S20] NVIDIA Cabling Data Centers design guide, https://docs.nvidia.com/dgx-superpod/design-guide-cabling-data-centers/latest/_downloads/007b75019903bb70b2c53693fceb9e15/TEMD025-DU10438001-CablingDataCenters.pdf
- [S21] NVIDIA DGX SuperPOD (H100) layouts, https://docs.nvidia.com/dgx-superpod/design-guides/dgx-superpod-data-center-design-h100/latest/layouts.html
- [S22] NVIDIA cabling guide, considerations, https://docs.nvidia.com/dgx-superpod/design-guide-cabling-data-centers/latest/considerations.html
- [S23] NVIDIA DGX SuperPOD B300 RA, https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-b300/latest/dgx-superpod-architecture.html
- [S24] NVIDIA DGX SuperPOD Vera Rubin NVL72 RA, https://docs.nvidia.com/dgx-superpod-reference-architecture-with-dgx-vera-rubin-nvl72.pdf
- [S25] Category 6 cable (Wikipedia, citing TIA-568), https://en.wikipedia.org/wiki/Category_6_cable
- [S26] Credo 800G AEC brief, https://credosemi.com/wp-content/uploads/Credo_AEC_800G_SPAN_O_O_RHS_Product_Brief_2025Sept26.pdf
- [S27] Cisco OSFP 800G data sheet, https://www.cisco.com/c/en/us/products/collateral/interfaces-modules/transceiver-modules/osfp-800g-transceiver-modules-ds.pdf
- [S28] Jabil 1.6T DR8 data sheet, https://jabil.com/dam/jcr:9e9b1eaf-b060-46a1-aca4-e62e12133b8f/Jabil_1.6T%20DR8-DR8+-2xDR4-2xDR4+%20Transceiver%20Datasheet_05.pdf
- [S29] Jabil 800G AOC, https://jabil.com/dam/jcr:77a0337a-4d3a-423b-82cf-2cab1bf6ee15/Jabil_800G%20Active%20Optical%20Cable_02.pdf
- [S30] TE OSFP 224G copper, https://www.te.com/content/dam/te-com/documents/consumer-devices/global/ddn-fly-osfp-224g-copper-cable-assemblies.pdf
- [S31] Volex 1.6T passive DAC, https://www.volex.com/media/fyop0pca/volex-16t-osfp1600-passive-dac-data-sheet.pdf
- [S32] Volex 1.6T ACC, https://www.volex.com/media/oxtf5qtp/volex-16t-osfp1600-acc-cable-data-sheet.pdf
- [S33] Panduit AI network performance testing white paper, https://www.panduit.com/content/dam/panduit/en/fiber-optic-systems/documents/fbat9-sa-eng-ai-network-performance-testing-white-paper/white%20paper/ai-network-performance-testing-white-paper-web-fbat9-sa-eng.pdf
- [S33b] IEEE P802.3dj objectives, https://www.ieee802.org/3/dj/projdoc/objectives_P802d3dj_240314.pdf
- [S34] IEEE P802.3df objectives, https://www.ieee802.org/3/df/proj_doc/objectives_P802d3df_221117.pdf
- [S35] CommScope NVIDIA NVL72 ordering guide, https://webresources.commscope.com/download/assets/CO-120443-EN_NVIDIA+NVL72+DC+Ordering+Guide.pdf/e6cd640a10b611f1944a3a47d01923dd ; [S35b] CommScope AI data centers white paper, https://COMMSCOPE.COM/globalassets/digizuite/973303-ai-data-centers-wp-117872-en.pdf
- [S36] CommScope AI ordering guide, https://commscope.com/globalassets/digizuite/1008695-ai-ordering-guide-co-119128-en.pdf
- [S37] Corning EDGE MTP trunk 96F, https://ecatalog.corning.com/optical-communications/US/en/Products/Fiber-Optic-Cable-Assemblies/Multifiber-Cable-Assemblies/EDGE%E2%84%A2-Trunk/p/G909096GPNDDU100F ; [S37b] 144F, https://ecatalog.corning.com/optical-communications/US/en/Products/Fiber-Optic-Cable-Assemblies/Multifiber-Cable-Assemblies/EDGE%E2%84%A2-MTP%C2%AE-Trunk/p/G9090E4GPNDDU060F
- [S38] Siemon, emerging AI data centre network architectures, https://files.siemon.com/en/guide/guide-siemon-emerging-ai-data-center-network-architectures-and-applications.pdf
- [S39] Leviton BERK-TEK RDT Cat 6A, https://leviton.com/content/dam/leviton/network-solutions/product_documents/product_specification/Leviton-Spec-RDT-Cat-6A-UTP-CMR-Cable.pdf
- [S40] Siemon, optimising short-reach singlemode, https://files.siemon.com/en/whitepaper/23-01-26-optimizing-new-short-reach-singlemode-deployments.pdf
- [S41] Panduit NVIDIA AI guide, https://www.panduit.com/content/dam/panduit/en/fiber-optic-systems/documents/fbag15-sa-eng-nvidia-ai/nvidia-ai-web-fbag15-sa-eng.pdf
- [S42] US Conec MMC brochure, https://www.usconec.com/media/hohfpwn1/mmc_brochure.pdf
- [S43] Leviton STRATA MMC, https://leviton.com/markets/data-centers/hyperscale-ai-network-infrastructure/mmc
- [S44a-e] Panduit FiberRunner 2x2 / 4x4 / 6x4 / 12x4 / 24x4 spec sheets, URLs in `data/cabling.yaml` (`panduit-fr2x2` .. `panduit-fr24x4`)
- [S45] OCP colo facility guidelines v4.0, https://www.opencompute.org/documents/colo-facility-guidelines-for-deployment-of-open-racks-v4-0-pdf
- [S46] Panduit wire basket overhead tray, https://www.panduit.com/content/dam/panduit/en/wire-routing-management-protection/documents/frag01-sa-eng-wire-basket-overhead-cable-tray/wire-basket-overhead-cable-tray-web-frag01-sa-eng.pdf
- [S47] Toronto Metropolitan University 27 05 36, https://www.torontomu.ca/content/dam/ccs/services/cabling/27_05_36_tmu_final.pdf
- [S48] Flatman, IEEE 802.3bq, reproduction of ISO/IEC 14763-2 FDIS tables, https://www.ieee802.org/3/bq/public/sep14/flatman_3bq_01_0914.pdf
- [S49] AS/CA S009:2020, https://www.commsalliance.com.au/wp-content/uploads/2025/06/S009_2020.pdf
- [S50] BICSI DCDC study guide, pathways and fill (secondary summary of TIA-569, NEC), https://open-exam-prep.com/study-guides/bicsi-dcdc/ch10-communications-cabling/sec04-pathways-fill-ratios-emi-separation
- [S51] BICSI RCDD study guide, data centres (secondary summary of TIA-942), https://open-exam-prep.com/study-guides/bicsi-rcdd/specialized-environments/data-centers
- [S52] George Mason University 27 05 36, https://facilities.gmu.edu/wp-content/uploads/DIV-27-05-36-Cable-Tray-for-Communications-Systems.pdf
- [S53] City of Houston 27 05 28, https://houstontx.gov/sites/default/files/migrated/hits/dc-standards/270528-INTERIOR-PATHWAYS-FOR-COMMUNICATIONS-SYSTEMS.pdf
- [S54] NEC 2008 Article 392 (reproduction), https://solar365.com/green-homes/national-electric-code-2008/cable-trays/page/0/4
- [S55] OSHA 1910.159(c)(10) interpretation, https://osha.gov/laws-regs/standardinterpretations/2008-09-29
- [S56] Nexans H05VV-F, https://latrivenetacavi.nexans.com/en/products/industrial-and-logistics/industrial-Eca-class/H05VV-F38485/product~021121007~.html
- [S57] CommScope blog, overhead or underfloor (cites TIA-942), https://www.commscope.com/blog/2011/where-to-place-your-data-center-cabling-overhead-or-underfloor-is-one-better-than-the-other/
- [S58] CSE magazine, NFPA 13 obstructions, https://www.csemag.com/sprinkler-installations-and-obstructions/
- [S59] Legrand, containment and overhead trays, https://www.legrand.com/datacenter/au-en/faq/how-are-cable-openings-power-whips-and-overhead-trays-handled

Blocked or not read: Corning AI cabling guide (403), NVIDIA structured cabling requirements and GB300 ERA pages
(did not load), Excel Networking and Mayflex EN 50174 notes, Eaton fill guide, Marvell 1.6T AEC brief (403); the
paywalled standards named in section 5.
