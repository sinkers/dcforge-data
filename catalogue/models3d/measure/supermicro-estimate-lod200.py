"""LOD 200 estimate specs (no manual available) for Supermicro items whose equipment YAML lists a face inventory:
supermicro-sys-222gs-nb3ot-alc and supermicro-sys-422ga-nrt.

No user's manual for either model is in vendor-docs/supermicro/index.json (checked titles of all 52 PDFs), so these
specs are method: estimate. Envelope = equipment YAML; port groups are placed on the face the YAML inventory names,
laid out on standard pitches (OSFP ~30 mm, E1.S ~18 mm, RJ45 ~18 mm, PSU ~75 mm) in plausible zones. Every feature is
conf: estimate with tol 30 mm. Replace with a measured spec when a manual or QRG figure is available.

  ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-estimate-lod200.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import write  # noqa: E402

TOL = 30
NOTE = "ESTIMATE: no manual/figure available; placed on a standard pitch inside the zone; only the face and count are sourced (equipment YAML inventory)"


def f(id_, kind, label, x, y, **kw):
    d = {"id": id_, "kind": kind, "label": label, "x_mm": x, "y_mm": y, "conf": "estimate", "tol_mm": TOL, "note": NOTE}
    d.update(kw)
    return d


def face(zones, feats):
    return {"method": "estimate", "tol_mm": TOL, "conf": "estimate",
            "figure": {"ref": "none (no manual available)", "scale_ref": "equipment YAML envelope", "check": "none"},
            "zones": zones, "features": feats}


def z(id_, kind, label, x, y, w, h):
    return {"id": id_, "kind": kind, "label": label, "x_mm": x, "y_mm": y, "w_mm": w, "h_mm": h}


# ---- SYS-222GS-NB3OT-ALC: 2OU ORv3 (537 x 94 x 805)
W, H = 537.0, 94.0
fr = [f(f"osfp{i + 1}", "port", f"OSFP 800G (ConnectX-8) {i + 1}", round(163.5 + 30 * i, 1), 68, connector="osfp",
        port=f"ib{i}") for i in range(8)]
fr += [f(f"bay{i}", "drive_bay", f"E1.S NVMe hot-swap bay {i}", round(40 + 18 * i, 1), 24, connector="e1s",
         orient="vertical", bay=i, form="E1.S") for i in range(8)]
fr += [f("bmc", "port", "BMC RJ45 1GbE (DC-SCM)", 420, 24, connector="rj45", port="bmc"),
       f("lan1", "port", "RJ45 10GbE (AIOM) 1", 440, 24, connector="rj45"),
       f("lan2", "port", "RJ45 10GbE (AIOM) 2", 460, 24, connector="rj45"),
       f("vga", "video", "VGA", 490, 24, connector="vga"),
       f("pwr", "button", "Power button", 20, 68, shape="round"),
       f("led-uid", "led", "UID / network LEDs", 20, 55)]
rr = [f("busbar", "power_inlet", "ORv3 busbar connector (48-52 Vdc)", 268.5, 47, w_mm=60, h_mm=40),
      f("lq-supply", "liquid_connector", "Coolant connection (supply/return not published)", 45, 47, connector="uqd08"),
      f("lq-return", "liquid_connector", "Coolant connection (supply/return not published)", 492, 47, connector="uqd08")]
write(__file__, {
    "id": "supermicro-sys-222gs-nb3ot-alc", "title": "Supermicro SYS-222GS-NB3OT-ALC (2OU ORv3, HGX B300, liquid)",
    "lod": 200, "lod_note": "Estimate only: no manual available. Envelope from the YAML; port groups on the faces the YAML inventory names, positions guessed (tol 30).",
    "body": {"w_mm": W, "d_mm": 805.0, "h_mm": H, "note": "equipment YAML (datasheet)"},
    "sources": [{"key": "ds", "kind": "datasheet", "title": "SYS-222GS-NB3OT-ALC datasheet",
                 "url": "https://www.supermicro.com/en/products/system/datasheet/sys-222gs-nb3ot-alc", "accessed": "2026-12-06"}],
    "faces": {"front": face([z("z-net", "io_zone", "8x OSFP 800G (CX-8)", 268.5, 68, 260, 30),
                             z("z-io", "io_zone", "8x E1.S, BMC, 2x RJ45, VGA", 268.5, 24, 500, 30)], fr),
              "rear": face([z("z-rear", "zone", "Busbar + coolant connections", 268.5, 47, 520, 80)], rr)}})

# ---- SYS-422GA-NRT: 4U (437 x 178 x 737)
W, H = 437.0, 178.0
fr = [f(f"bay{i}", "drive_bay", f"E3.S 1T / E3.L / 2.5in NVMe hot-swap bay {i}", round(155 + 18 * i, 1), 40,
        connector="u2", orient="vertical", bay=i) for i in range(8)]
rr = []
for i in range(4):
    rr.append(f(f"psu{i + 1}", "psu", f"PSU {i + 1}: 3200 W", 395, round(152 - 42 * i, 1), w_mm=75, h_mm=40, psu_slot=i + 1))
    rr.append(f(f"psu{i + 1}-inlet", "power_inlet", f"PSU {i + 1} AC inlet", 420, round(152 - 42 * i, 1), w_mm=20, h_mm=25))
rr += [f("usb1", "usb", "USB 3.0 Type-A 1", 250, 15, connector="usb-a"),
       f("usb2", "usb", "USB 3.0 Type-A 2", 250, 25, connector="usb-a"),
       f("vga", "video", "VGA", 280, 20, connector="vga"),
       f("lan1", "port", "10GbE RJ45 (X710) 1", 220, 20, connector="rj45", port="eth0"),
       f("lan2", "port", "10GbE RJ45 (X710) 2", 200, 20, connector="rj45", port="eth1")]
write(__file__, {
    "id": "supermicro-sys-422ga-nrt", "title": "Supermicro SYS-422GA-NRT (4U air, 8 double-width PCIe GPU, Intel Xeon 6900)",
    "lod": 200, "lod_note": "Estimate only: no manual available. Envelope from the YAML; inventory groups on the faces the YAML names, positions guessed (tol 30).",
    "body": {"w_mm": W, "d_mm": 737.0, "h_mm": H, "note": "equipment YAML (datasheet)"},
    "sources": [{"key": "ds", "kind": "datasheet", "title": "SYS-422GA-NRT datasheet",
                 "url": "https://www.supermicro.com/en/products/system/datasheet/sys-422ga-nrt", "accessed": "2026-12-06"}],
    "faces": {"front": face([z("z-intake", "zone", "Air intake / fans (not in inventory)", 218.5, 110, 420, 120),
                             z("z-drives", "drive_zone", "8 NVMe bays", 218.5, 40, 160, 75)], fr),
              "rear": face([z("z-gpu", "io_zone", "PCIe GPU/NIC slots (8 double-width)", 175, 110, 340, 120),
                            z("z-psu", "psu_zone", "4x 3200 W PSU", 395, 89, 80, 170),
                            z("z-io", "io_zone", "USB, VGA, 2x 10GbE", 240, 20, 120, 30)], rr)}})
