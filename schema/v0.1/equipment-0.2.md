# Equipment data model (`sd-dc/equipment@0.2`)

Status: draft 0.2 (0.2.1 adds weight bases and `physical.floor_load`, section 3.1), 7 December 2026. Owner: `ref-arch/equipment/`. Consumers: the rack layout generator
(`ref-arch/tools/refarch.py`), the HTML rack viewer, the 3D/BIM exporters, and cluster-ops
(`../../cluster-ops/INTERFACE.md`).

One YAML file per orderable model in `models/<vendor>/<model-slug>.yaml`. The file describes the **type**
(what every unit of that model has), never an instance (serials, MACs, IPs, U position belong to the layout
and the site model).

## 0. Relationship to `catalogue/equipment` (`sd-dc/ref-arch/equipment@0.1`)

This schema is a **strict superset** of the ref-arch catalogue item. Every top-level field the generator reads
today (`id, category, vendor, model, part_numbers, aliases, description, ru, mount, depth_mm, envelope_mm,
weight_kg, power, cooling, gpus, capacity, ports, roles, confidence, public, sources`) keeps its name, type and
meaning. A model file can therefore be dropped into `catalogue/equipment/` as is; `tools/to_catalogue.py`
(here) strips the detail sections when a lean copy is wanted. Detail lives in new top-level sections
(`physical`, `electrical`, `thermal`, `compute`, `management`, `faces`, `interfaces`, `power_ports`,
`console_ports`, `liquid_ports`, `geometry`, `commercial`, `compliance`) that 0.1 readers ignore.

Rule for both: when a 0.1 summary field and a 0.2 detail field disagree, the detail field wins and the summary
is regenerated from it (`tools/to_catalogue.py --check` reports differences).

## 1. Conventions

| Topic | Rule |
|---|---|
| Units | SI in field names: `_mm`, `_kg`, `_w`, `_kw`, `_v`, `_a`, `_c` (°C), `_lpm` (l/min), `_kpa`, `_cfm` (the one imperial unit kept, because every vendor publishes it; `_m3h` may sit beside it), `_dba`, `_gbps`. Convert imperial at entry and keep the original in `note` if rounding matters. |
| Missing data | Omit the field, or set it to the fact `{v: null, conf: not_published, src: <where you looked>}` when the absence itself is worth recording (a reader should know we looked). Never invent. |
| Ranges | `{min: , max: }` objects, or `_min`/`_max` field pairs where the schema names them. |
| Identifiers | `id` = `<vendor-slug>-<model-slug>`, lower case `a-z0-9-.`; file name = model slug. |
| Category | One of [`categories.yaml`](categories.yaml), a fixed list (0.2.2). A new category is added there in the same PR as the first item that needs it. `scripts/check_schema.py` and the equipment validator reject anything else. |
| Dates | ISO `YYYY-MM-DD`; a document's own revision/date goes in `sources[].version` / `.date`; `accessed` = date read. |
| Licensed content | Record figures and links. Never copy vendor PDFs, images or CAD into the repo. ASHRAE classes by name only (`A2`, `W45`). |

### 1.1 Provenance and confidence (per field)

Every section carries default provenance, any field can override it.

```yaml
electrical:
  src: [smc-ds-2025-11]        # default source key(s) for every field in this section
  conf: published              # default confidence for every field in this section
  psu_count: 4                 # plain value: inherits src/conf of the section
  max_system_w: {v: 14300, conf: derived, src: [smc-ds-2025-11], note: "4 x 6600 W in 2+2 -> 13200; vendor quotes 14.3 kW incl. fans"}
```

A **fact** is a mapping with key `v` (and optional `src`, `conf`, `note`, `tol`). Readers unwrap it with
`tools/schema.py: val(x)`; anything that is not a mapping with a `v` key is a plain value.

`conf` enum (superset of 0.1):

| Value | Meaning |
|---|---|
| `published` | in a vendor document or page, cited |
| `quoted` | from a vendor quote, email or briefing (normally `public: false`) |
| `distributor` | distributor or reseller listing |
| `derived` | computed from published figures; the `note` shows the arithmetic |
| `estimate` | engineering estimate or third-party figure (press review, teardown); `note` says why |
| `allowance` | planning allowance with no product behind it |
| `not_published` | looked for and not found; `src` lists where |

`sources[]`: `{key, title, url, version, date, accessed, kind, public, note}`. `kind` ∈ `datasheet,
product_page, user_guide, service_guide, install_guide, spec_sheet_pdf, product_guide (Lenovo Press, HPE
QuickSpecs), ra_doc, cad, bim, 3d_viewer, photo, press, price_list, quote, other`. The top-level `confidence`
(0.1 field) is the lowest confidence among the fields the generator uses (RU, kW, kg).

## 2. Identity

```yaml
schema: sd-dc/equipment@0.2
id: nvidia-dgx-b200
category: it.gpu_server            # 0.1 taxonomy: it.gpu_server | it.server.cpu | it.server.management |
                                   # it.storage.node | it.network.switch.infiniband | it.network.switch.ethernet[.oob] |
                                   # it.network.switch.nvlink | it.network.nic | it.network.dpu | it.gpu (PCIe card) |
                                   # it.network.transceiver | power.rack_pdu |
                                   # power.power_shelf | power.busbar | cooling.cdu.in_rack | cooling.cdu.in_row |
                                   # cooling.manifold.rack | cooling.rdhx | it.passive.patch_panel | it.rack | it.rack.nvl
vendor: NVIDIA
model: DGX B200
family: DGX                        # vendor product line
part_numbers: [920-23687-2530-000]
aliases: []
platform: hgx-b200                 # hgx-h100 | hgx-h200 | hgx-b200 | hgx-b300 | gb200-nvl72 | gb300-nvl72 | gb200-nvl4 |
                                   # rtx-pro-6000-bse | mgx-other | none (switches, PDUs...)
cooling_variant: air               # air | dlc (direct liquid, cold plates) | hybrid (liquid GPUs, air rest) | immersion | passive
form: 10U chassis                  # free text: "4U chassis", "1U compute tray in NVL72 rack", "OCP ORv3 rack", "PCIe card"
status: shipping                   # announced | shipping | eol | withdrawn
announced: 2024-03-18
description: one paragraph
lod: 300                           # LOD reached by THIS file (section 9)
public: true
confidence: published
sources: [...]
```

Rack-scale systems (GB200/GB300 NVL72) are modelled twice: the **rack** (`category: it.rack.nvl`,
`contains[]` lists the trays, switches, power shelves and manifolds with their U), and each **tray** as its own
model (compute tray, NVLink switch tray, power shelf) so the layout can drill down and the 3D model can place
each tray.

```yaml
contains:                          # rack-scale and modular items only
  - {item: nvidia-gb300-compute-tray, qty: 18, u: [ ... ], note: "1U, 2 superchips per tray"}
```

## 3. Physical envelope and mounting

```yaml
ru: 10                             # 0.1 field; 0 for 0U (PDU, manifold). Required for it.* only (0.2.2): plant leaves it out
mount: rack                        # 0.1: rack | 0U-rear-vertical | floor | in-row | rear-door | card (PCIe/OCP in a host)
envelope_mm: {w: 482.2, d: 897.1, h: 444}   # 0.1 field = physical.body (incl. ears in w if the vendor quotes it so)
depth_mm: 897.1                    # 0.1 field
weight_kg: 142                     # 0.1 field = physical.weight.net_kg
physical:
  src: [..]
  conf: published
  body: {w_mm: , d_mm: , h_mm: }                 # chassis body without ears, handles, bezel
  overall: {w_mm: , d_mm: , h_mm: }              # incl. ears, handles, bezel, cable-management arm if fitted
  depth_breakdown: {behind_flange_mm: , front_of_flange_mm: , handles_mm: , bezel_mm: }
  weight: {net_kg: , max_config_kg: , shipping_kg: , heaviest_fru_kg: , lift: "4-person / lift required",
           operating_kg: , rack_empty_kg: , coolant_l: , coolant_kg: , components_kg: {compute_tray: , ...}, basis: }   # 0.2.1, see 3.1
  shipping: {w_mm: , d_mm: , h_mm: , pallet: }
  rack:
    standard: EIA-310 19in         # EIA-310 19in | ORv3 21in | ORv3 19in | MGX rack | NVIDIA NVL rack
    rail_kit: {name: , part_number: , type: sliding | fixed | shelf | tool-less, adjust_mm: {min: , max: }}
    rack_depth_min_mm:             # minimum rack (post-to-post or cabinet) depth the vendor states
    rack_depth_rec_mm:
    post_spacing_mm: {min: , max: } # front-to-rear post (rail adjust range)
    flange_setback_mm:             # chassis front face to front rail plane (positive = chassis face proud of rail)
    service_clearance_mm: {front: , rear: }
    cable_mgmt_arm: 
    floor_load_kg_m2:
  centre_of_gravity_mm: {x: , y: , z: }  # device frame (section 5.1)
  floor_load:                       # 0.2.1, floor-standing items (racks, rack-scale systems, CDUs); see 3.1
    footprint_mm: {w: , d: }        # plan footprint the load spreads over (body, not incl. extension frame unless stated)
    footprint_m2:
    distributed_kg_m2:              # operating_kg (else net_kg) / footprint_m2 unless the vendor states it
    supports: {count: 4, kind: caster | leveller | caster+leveller | plinth}
    point_load_kg:                  # per caster/leveller; NVIDIA convention total/3 (DG-11301-001 Table 17), else total/4
    point_load_basis:
    required_floor_kg_m2:           # what the vendor says the floor must carry
    rack_rating_kg:                 # static load rating of the rack frame the system ships in (dynamic in note)
    floor: slab | raised | either   # vendor statement on floor type
    seismic:                        # bracing/anchoring note (seismic base, kit part number)
```

### 3.1 Weight bases (0.2.1, 7 Dec 2026)

Racks and rack-scale systems are weighed four ways; record every one that is published and never mix them:

| Field | Meaning |
|---|---|
| `physical.weight.net_kg` | dry: fully populated, no coolant in the trays, manifolds or hoses (how racks ship) |
| `physical.weight.operating_kg` | net plus the secondary coolant in the rack (cold plates, manifolds, hoses) - the floor sees this |
| `physical.weight.shipping_kg` | crated, on pallet/skid with packaging |
| `physical.weight.rack_empty_kg` | empty rack frame (no trays, busbar or manifolds unless the vendor says so) |
| `physical.weight.coolant_l`, `coolant_kg` | coolant volume held in the rack and its mass (`coolant_l` x fluid density; PG25 about 1.02 kg/l) |
| `physical.weight.components_kg` | published or estimated sub-assembly weights (tray, switch tray, power shelf, busbar, manifold); for drill-down and lifting plans only, never summed into the rack weight |
| `physical.weight.basis` | the vendor's own words ("cabinet wet weight", "fully loaded (with PGW)", "net weight") |

The 0.1 summary `weight_kg` stays `net_kg`. When a vendor publishes only an operating (wet) figure, `net_kg` is
`not_published` (or `derived` = operating - coolant, with the arithmetic) and `weight_kg` carries the published
figure with a note naming its basis. Consumers doing floor loading read `operating_kg` first, then `weight_kg`.
A rack-scale system's weight is the **whole-rack** figure; the trays inside it (`contains[]`) are not summed.

## 4. Electrical, thermal, liquid

```yaml
power:                              # 0.1 summary, regenerated from electrical
  nameplate_kw: 14.3                # vendor max system power (or PSU-derived with basis)
  typical_kw:
  basis: "..."
  psu: {count: 6, rating_w: 3300, redundancy: 4+2}
electrical:
  src: []
  conf: published
  max_system_w:                     # vendor "max power" / "system power usage"
  typical_system_w:
  idle_w:
  psu:
    count: 6
    rating_w: 3300                  # at the stated input; record low-line derating separately
    rating_by_input: [{input: "200-240 Vac", w: 3300}, {input: "100-127 Vac", w: null}]
    efficiency: 80 PLUS Titanium
    redundancy: "4+2"              # N+N | N+1 | 4+2 | 2+2 ... as published
    redundancy_note: "full performance requires 5 of 6 supplies"   # what the vendor says about loss of a PSU
    hot_swap: true
    input_v: {min: 200, max: 240, kind: ac}       # kind: ac | dc-hvdc | dc-48v | dc-54v busbar
    phase: 1ph
    inlet: iec-60320-c20            # the APPLIANCE INLET on the PSU (NetBox power-port type)
    cord_connector: C19             # the cord end the installer brings (C13, C19, C21, Saf-D-Grid, busbar clip...)
    inlets_per_psu: 1
    max_input_a: 16
    per_psu_draw_w: {at_max: , at_typical: }   # what a PDU outlet sees: max_system_w / active PSUs, with basis
  busbar: {voltage_v: 50, kind: ORv3 | NVL, clip: , current_a: }   # rack-scale/busbar-fed items
  power_shelf: {item: , count: , redundancy: }
  inrush_a:
  power_cords_supplied: 
thermal:
  src: []
  conf: published
  cooling_method: air               # = cooling.method (0.1): air | dlc | liquid | hybrid
  airflow: front-to-rear            # NetBox airflow enum: front-to-rear | rear-to-front | left-to-right | right-to-left |
                                    # side-to-rear | passive | mixed; switches: C2P = front-to-rear when ports at front? see note
  airflow_note: "port side = rear on Q3400-RA; RA suffix = reverse airflow"
  airflow_cfm: {max: , typical: , note: "at 35 C inlet, max load"}
  inlet_c: {min: 10, max: 35}       # operating inlet range at the vendor's stated altitude
  inlet_derating: "1 C per 300 m above 900 m"
  humidity: "8-80 % RH non-condensing"
  ashrae_class: A2                 # name only
  heat_to_air_w:
  acoustics: {dba: , bels: , condition: }
  fans: {count: , redundancy: , hot_swap: , location: front | rear | internal}
  liquid:                           # absent for air items
    coolant: "PG25"                 # PG25 | water (treated) | vendor-specified fluid
    coolant_spec: "OCP / ASHRAE W-class TCS fluid per vendor guide"
    flow_lpm: {min: , nominal: , max: , basis: "1.5 lpm/kW" }
    supply_c: {min: , max: }
    ashrae_liquid_class: W45
    delta_t_c:
    pressure_drop_kpa: {v: , at_flow_lpm: }
    max_pressure_kpa:
    heat_to_liquid_pct: {v: 85, note: "at max load, 35 C air, 40 C coolant"}
    heat_to_liquid_w:
    connectors: [{id: lq-supply, type: "UQD04", size: "1/2in", gender: , location: rear, feature: rear.lq-supply}]
    cooled_components: [GPU, CPU, NVSwitch, DIMM]
```

## 5. Faces and positioned features

### 5.1 Frames (datum)

**Device frame** (3D, mm): origin at the **front-bottom-left corner of the chassis body** as seen from the front
(ears, handles and bezel excluded); **+X** to the right as seen from the front, **+Y** towards the rear
(depth), **+Z** up. The rear face lies in the plane Y = `physical.body.d_mm`.

**Face frame** (2D, mm), one per face, **as seen by a person standing in front of that face**: origin at the
bottom-left corner of the face's body outline, **x** to the viewer's right, **y** up. So for the rear face,
x = 0 is the chassis's right-hand side as seen from the front. Conversion:

| Face | Device X | Device Y | Device Z |
|---|---|---|---|
| front | x | 0 (or −`z_mm` for proud features) | y |
| rear | W − x | D (+`z_mm`) | y |
| top / left / right | (defined if a vendor shows them; rare) | | |

Feature positions are the **centre** of the feature's front-most visible outline (the port cage opening, the
button cap, the LED lens, the PSU handle-side face). `w_mm`, `h_mm` are the outline size in the face plane.
`z_mm` is how far the feature stands proud of (+) or is recessed behind (−) the face plane.

Rack placement: the layout puts the device frame origin at (rack opening left edge + (450 − W)/2,
front rail plane − `flange_setback_mm`, U bottom + 0.4 mm gap). The rack frame and U numbering belong to the
layout schema, not here.

### 5.2 Face and feature schema

```yaml
faces:
  front:
    src: [nv-dgxb200-ug-2025-09]
    conf: derived
    method: scaled-figure            # cad | dimensioned-drawing | scaled-figure | rectified-photo | estimate (section 8)
    tol_mm: 3                        # default 1-sigma-ish positional tolerance for this face (see section 8)
    figure: {src: nv-dgxb200-ug, ref: "Figure 2, Front panel", px_per_mm: 2.13, scale_ref: "chassis body width 482.2 mm = 1027 px"}
    zones:                           # LOD 200: rectangles for groups (fan wall, PSU bank, I/O zone, drive cage)
      - {id: fan-wall, kind: fan_zone, x_mm: , y_mm: , w_mm: , h_mm: }
    features:                        # LOD 300/400: one per physical item
      - id: f-pwr-btn                # unique within the model; referenced as front.f-pwr-btn
        kind: button                 # see 5.3
        label: "Power"               # text printed on the chassis/bezel, or the manual's callout name
        function: power on/off, hold 4 s forced off
        x_mm: 455.0
        y_mm: 410.5
        w_mm: 8
        h_mm: 8
        shape: round                 # rect | round | obround
        z_mm: 0
        orientation: null            # for connectors: latch-up | latch-down | latch-left | latch-right; tab side for RJ45
        colour: 
        port: null                   # name in `interfaces`/`power_ports`/`console_ports`/`liquid_ports` if a connector
        callout: "2"                 # the manual's callout number
        tol_mm: 3                    # overrides the face default
        conf: derived
        note:
  rear: {...}
```

**Face inventory (LOD 200 without positions).** When a manual lists what is on a face but positions have not
been measured yet, record it as `inventory` so the counts are usable and the measuring job is defined:

```yaml
faces:
  rear:
    src: [nv-dgxb200-ug]
    inventory:                       # one entry per kind/label, in the manual's callout order
      - {kind: psu, label: "PSU 1-6", count: 6, callout: "1", note: "3.3 kW, C20 inlet each"}
      - {kind: port, label: "OSFP (ConnectX-7)", count: 4, callout: "5"}
      - {kind: port, label: "BMC 1GbE RJ45", count: 1}
    figure: {src: nv-dgxb200-ug, ref: "Rear panel figure", url: "...", orthographic: true, labelled: true}
```

`inventory` and `features` may coexist; once every inventory entry has positioned `features`, `inventory` is
kept as the checklist.

### 5.3 Feature kinds

`port` (data or console connector; links to `interfaces[]` or `console_ports[]`), `usb`, `video`, `serial`,
`power_inlet` (links to `power_ports[]`), `psu` (the module bay outline; `psu_slot` number), `fan` (module),
`fan_zone`, `drive_bay` (`bay` number, form factor E1.S/E3.S/U.2/M.2), `pcie_slot`, `ocp_slot`, `module_bay`
(compute tray, NIC tray), `button` (power, reset, UID, NMI, BMC reset), `led` (`indicates`, colours and
states in `states: [{colour, pattern, meaning}]`), `display` (LCD), `label` (serial/MAC pull-tab, QR,
rating plate), `liquid_connector` (links to `liquid_ports[]`), `handle`, `ear`, `latch`, `vent`,
`cable_exit`, `ground_stud`, `other`.

## 6. Ports and logical names (ties to cabling and cluster-ops)

Group summaries stay in 0.1 `ports[]`. The per-connector lists are new and follow NetBox's device-type
library and cluster-ops INTERFACE.md §2/§3.3:

```yaml
interfaces:
  - name: ib0                       # OS name the device reports (INTERFACE.md §2): mlx5_0 netdev ib0, swp1, eth0, bmc
    label: "OSFP 1"                 # front-panel / silkscreen label
    type: 800gbase-x-osfp           # NetBox interface type
    group: east-west                # = ports[].group (0.1)
    class: ib-compute               # INTERFACE.md §3.3 class: ib-compute | en-frontend | en-storage | oob | bmc | dpu-oob | uplink | breakout
    speed_gbps: 800
    lanes: 8
    breakout: {max: 2, child_names: ["ib0", "ib1"]}   # twin-port OSFP etc.
    nic: {model: ConnectX-8, slot: "CX8-1", pci: null}
    rail: 1                         # GPU-to-rail mapping where the vendor fixes it
    mgmt_only: false
    face: rear
    feature: rear.r-osfp1           # back-reference to the positioned feature
    os_names: {ubuntu-doca: mlx5_0, nvos: null, cumulus: null}  # where they differ per OS
power_ports:
  - {name: PSU1, label: "PS1", type: iec-60320-c20, maximum_draw_w: 3300, allocated_draw_w: 2380, feed: A, face: rear, feature: rear.r-psu1-inlet}
  # 0.2.2: electrical ratings under cable sizing's names, so a port is a valid sizing request without translation.
  # maximum_draw_w (NetBox) stays accepted. Each is a plain number or a fact {v, conf, src}.
  - {name: LV-OUT, label: "LV terminals", voltage_v: 415, phase_mode: 3-phase, kva: 2500, current_a: 3478}
console_ports:
  - {name: con0, type: rj-45, label: "Console", face: front, feature: front.f-con}
liquid_ports:
  - {name: supply, type: UQD04, size: "1/2in", direction: in, face: rear, feature: rear.r-lq-in}
power_outlets:                       # PDUs only (NetBox power-outlet templates)
  - {name: "1", type: iec-60320-c19, power_port: inlet-A, feed_leg: L1}
front_ports: []                      # patch panels (NetBox front-ports/rear-ports)
rear_ports: []
module_bays: []                      # NetBox module bays (PCIe, OCP, PSU slots when modelled as modules)
```

Naming rules: `name` must be the OS name where one exists (LLDP, UFM, NetBox compare on it); else a
stable generated name (`psu1`, `fan3`, `bay0`) and the label holds what is printed. The generator turns each
`interfaces[]` entry into a cabling endpoint; INTERFACE.md §6 "every port in a cable exists in the device
type" is checked against this list. Where the OS name depends on firmware or OS, put the variants in
`os_names` and set `name` to the Ubuntu/DOCA default.

## 7. Compute, management and commercial

```yaml
gpus: {model: B200 SXM, count: 8, hbm_gb: 180, tdp_w: 1000}            # 0.1 field
compute:
  cpu: {model: , count: , tdp_w: , cooling: }
  memory: {dimm_slots: , max_gb: , type: DDR5-6400 RDIMM | LPDDR5X}
  gpu_interconnect: {kind: NVLink 5, bandwidth_gbps: 1800, switch: }
  storage: {os: "2x 1.92 TB M.2 NVMe", data: "8x 3.84 TB U.2", bays: [{form: E1.S, count: 8, face: front}]}
  nics: [{model: ConnectX-7, count: 8, ports_each: 1, speed_gbps: 400, connector: OSFP, form: mezz | PCIe | OCP3 | integrated}]
  dpus: [{model: BlueField-3 B3140H, count: 2, ports_each: 2, speed_gbps: 400, connector: QSFP112}]
  pcie_slots: [{gen: 5, lanes: 16, form: FHHL, count: 4}]
management:
  bmc:
    type: AST2600                  # chip; firmware family: OpenBMC | iDRAC10 | iLO 7 | XCC3 | MegaRAC | Supermicro BMC | NVIDIA BMC
    firmware: 
    redfish: {supported: true, version: , profiles: [] }
    ipmi: true
    port: {interface: bmc, face: rear, speed: 1000base-t}
    shared_nic: false
    default_credentials: unique-per-unit   # unique-per-unit (label/pull-tab) | fixed-default (change on first login) | set-at-first-boot | not_published
    credential_label: "pull-out tag on front left"   # where the unique password is printed
    licence: "SFT-DCMS-SINGLE needed for Redfish firmware update"
  buttons: [front.f-pwr-btn, front.f-uid]           # references to features
  leds: [front.f-led-status]
  front_panel_display: 
commercial:
  list_price: {v: , currency: , date: , src: }
  warranty: 
  support: 
compliance:
  certifications: [UL 62368-1, CE, FCC Class A, RCM]
  nvidia_certified: true
  noise: 
```

## 8. Position method and tolerance

| Method (`method`) | Source | How | Typical `tol_mm` |
|---|---|---|---|
| `cad` | vendor STEP/IGES/Revit | read the feature's bounding box in FreeCAD | 0.5 |
| `dimensioned-drawing` | vendor drawing with dimensions | transcribe dimensions | 1 |
| `scaled-figure` | orthographic front/rear figure in a user/service guide | scale by a known overall dimension (body width); measure pixel centres; check against a second known dimension (height, or a standard pitch such as OSFP 22.6 mm or 1U = 44.45 mm) | 2–5 (state the residual of the check) |
| `rectified-photo` | product photo at an angle | perspective-correct on the four body corners, then as above | 5–10 |
| `estimate` | text only ("8 OSFP ports at the rear") | lay out on standard pitches | 20+ |

Every face records `method`, `tol_mm`, the figure used and the scale reference. The check residual (measured
known dimension minus published) goes in `figure.check`.

## 9. Levels of detail

| LOD | Name | Required fields | Geometry produced | Use |
|---|---|---|---|---|
| **100** | box | `ru`, `envelope_mm` (or `depth_mm` + standard width), `weight_kg`, `power.nameplate_kw` | box | rack fit, weight, power |
| **200** | envelope with faces | 100 + `physical.body/overall`, `physical.rack` (rail, flange setback, depth range), `faces.*.zones` (fan wall, PSU bank, I/O zone, drive cage, liquid connector zone), `thermal.airflow`, port group counts | box with face zones and ears; front/rear textures optional | DCIM elevation, airflow/containment, clash |
| **300** | positioned features | 200 + every port, PSU, fan, bay, button, LED and liquid connector as a `features[]` entry with `tol_mm` ≤ 5; `interfaces[]`/`power_ports[]` linked by `feature` | parametric chassis with recessed port cages, PSU/fan modules, buttons, LEDs, labels | cable routing, port maps, remote hands "third OSFP from the left" |
| **400** | installer-grade | 300 with `tol_mm` ≤ 2 (cad or dimensioned drawing), connector `orientation`, label text, LED states, service clearances, cable bend/exit zones, liquid connector type and orientation, CoG | as 300 plus clearance volumes; can be replaced by vendor CAD | installers, BIM handover LOD 350–400, work instructions |

`lod` in the file is the highest level whose required fields are all present.

## 10. Geometry and 3D-data availability

```yaml
geometry:
  cad:   [{format: STEP, url: , access: public | registration | partner-portal | on-request | none, note: }]
  bim:   [{format: RFA | IFC, url: , access: , lod: }]
  viewer: [{kind: 3D viewer | 360 photo | AR, url: }]
  drawings: [{title: "Front panel", src: <source key>, ref: "Figure 3", orthographic: true, labelled: true}]
  photos: [{face: front | rear | top | iso, url: , orthographic: false}]
  model_files: {gltf: , step: }       # files generated here (path in this repo), never vendor files
```

## 11. Mapping to NetBox device-type YAML

`tools/to_netbox.py` (here; the ref-arch `to_netbox_devicetypes.py` can consume the same fields):

| NetBox devicetype-library field | From |
|---|---|
| `manufacturer`, `model`, `slug`, `part_number` | `vendor`, `model`, `id`, `part_numbers[0]` |
| `u_height`, `is_full_depth` | `ru`; `physical.body.d_mm > 600` (or vendor statement) |
| `airflow` | `thermal.airflow` (NetBox enum) |
| `weight`, `weight_unit: kg` | `physical.weight.net_kg` |
| `front_image`, `rear_image` | not populated from vendor images (licensing); a rendered face PNG from §10 may be used |
| `comments` | description + source URLs |
| `interfaces[]` `{name, label, type, mgmt_only}` | `interfaces[]` |
| `power-ports[]` `{name, label, type, maximum_draw, allocated_draw}` | `power_ports[]` (W) |
| `console-ports[]` `{name, label, type}` | `console_ports[]` |
| `power-outlets[]` `{name, type, power_port, feed_leg}` | `power_outlets[]` (PDUs) |
| `front-ports[]`/`rear-ports[]` `{name, type, rear_port, positions}` | patch panels |
| `module-bays[]` `{name, position}` | `module_bays[]` |
| custom field `sddc_features` (JSON) | `faces` (positions are not a NetBox concept; kept for the rack viewer) |

NetBox has no positions, liquid ports or sources; those stay here and travel to DCIM via the interchange
workbook and to BIM via IFC.

## 12. Mapping to IFC (BIM)

| This schema | IFC 4.3 (ISO 16739-1:2024) |
|---|---|
| model file | `IfcCommunicationsApplianceType` (servers `USERDEFINED` `GPU_SERVER`/`COMPUTER`; switches `NETWORKAPPLIANCE`), PDU `IfcElectricDistributionBoardType` with `IfcOutletType`, CDU `IfcPumpType`/`USERDEFINED CDU`, manifold `IfcPipeFittingType`, patch panel `IfcCommunicationsApplianceType` `USERDEFINED PATCH_PANEL`, rack `IfcFurnitureType` `TECHNICALCABINET` (aligned with ref-arch DESIGN.md §7) |
| `vendor`, `model`, `part_numbers` | `Pset_ManufacturerTypeInformation` (Manufacturer, ModelLabel, ArticleNumber) |
| `envelope_mm`, `weight_kg` | `Qto_*BaseQuantities` / custom `Qto_SDDC_Equipment` (Width, Depth, Height, GrossWeight) |
| electrical | `Pset_ElectricalDeviceCommon` (RatedVoltage, NominalPower, NumberOfPoles) + `Pset_SDDC_Power` |
| thermal / liquid | `Pset_SDDC_Thermal` (Airflow, InletTempRange, HeatToLiquid, FlowRate, SupplyTemp, PressureDrop) |
| LOD 100/200 geometry | `IfcExtrudedAreaSolid` box (+ zone faces as `IfcStyledItem`) in the type's `RepresentationMap` |
| LOD 300/400 geometry | `IfcTriangulatedFaceSet`/`IfcPolygonalFaceSet` from the generated glTF/STEP |
| `interfaces`, `power_ports`, `liquid_ports` | `IfcDistributionPort` nested on the type (`IfcRelNests`), `PredefinedType` CABLE / PIPE, `FlowDirection`, `SystemType` (DATA, ELECTRICAL, CHILLEDWATER/USERDEFINED TCS), placed at the feature centre (device frame §5.1) |
| features that are not connectors (buttons, LEDs, labels) | `IfcAnnotation` or omitted; kept in `Pset_SDDC_Features` as JSON for viewers |
| sources and confidence | `Pset_SDDC_Provenance` (per-section source keys and confidence) |
| instances (U, rack, serial) | layout / site model, not this file: `Pset_DCIM_Mounting {RackName, UPosition, Face, UHeight}` |

## 13. Tools here

| Tool | Does |
|---|---|
| `tools/schema.py` | `load(path)`, `val(x)`, `validate(doc)` (required fields per LOD, enums, feature/port cross-refs) |
| `tools/validate.py models/` | validate every file, print LOD reached and errors |
| `tools/build_comparison.py` | `data/comparison.yaml` and the HTML comparison page from all model files |
| `tools/to_catalogue.py` | lean 0.1 catalogue copy; `--check` reports summary/detail disagreements |
| `tools/sync_summary.py` | fills missing 0.1 summary fields (weight_kg, nameplate_kw, cooling.liquid_fraction, heat_to_air_fraction, envelope) from the detail |
| `tools/report_tables.py` | Markdown matrices and coverage counts for the report |
| `tools/to_netbox.py` | NetBox device-type YAML |
| `poc/build_model.py` (+ `poc/fc_build.py`) | FreeCAD parametric LOD 300 model from a model file → STEP, GLB (one node per feature, extras = label/port/tolerance), labelled elevation PNGs, 3D PNGs |
| `poc/<model>_measurements.py`, `poc/merge_faces.py` | measured feature table for one model (pixel readings, scale, checks) and its merge into the model file |
