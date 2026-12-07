#!/usr/bin/env python3
"""Lenovo ThinkSystem SR680a V4 front and rear feature positions, scaled from vendor figures -> specs YAML.

    ~/.venvs/xl/bin/python catalogue/models3d/measure/lenovo_thinksystem_sr680a_v4.py > catalogue/models3d/specs/lenovo-thinksystem-sr680a-v4.yaml

Method `scaled-figure` (SCHEMA.md 8). Figures (not copied into the repo), accessed 2026-12-07:
  F1 https://pubs.lenovo.com/sr680a-v4/sr680av4-165-fv-450.png  (2055x1604) front view, line drawing, callouts 1-12
  F2 https://pubs.lenovo.com/sr680a-v4/sr680av4-168-led-250.png front operator (integrated diagnostics) panel, callouts 1-4
  F3 LP2264 Figure 3 rear view (PDF p.8 embedded image 1230x842), rendered orthographic
  F1 cross-checked against LP2264 Figure 2 (rendered front view; labels OSFP 9..16, USB 1..4, drive bays 0..7).

Scale and datum
  F1: rack-ear outline 135..1936 px; body (between ears) 207..1864 px = 1657 px = 447 mm (published Xb/Xc) -> sx 3.707 px/mm.
      Height 145..1450 px = 1305 px; 351 mm published -> sy 3.718 px/mm (anisotropy 0.3 %).
      Checks: overall over ears 1801 px = 485.8 mm (Xa 483 published, +2.8 mm); OSFP cage 88 px = 23.7 mm (OSFP ~23 mm);
      2.5in bay pitch 65.9 px = 17.8 mm; front fan module pitch 253 px = 68.3 mm (60 mm fans in 68 mm carriers).
  F3: body 217..1162 px = 945 px = 447 mm -> sx 2.114; height 37..781 px = 744 px -> 351.9 mm at sx (published 351,
      +0.9 mm; sy 2.120 used). Checks: PSU pitch 89.1 px = 42.1 mm (CRPS-style 40 mm modules); rear fan module
      ~181 px = 85.6 mm (80 mm fans).
  Centres read from row/column dark-run profiles (thresholded) and gridded zooms, +/-2 px source.
Tolerance: F1 features 2-3 mm; F3 features 3-4 mm.
Numbering assumptions: front fan, PSU and rear-fan numbering are not given in the figures; left-to-right,
top-to-bottom as seen facing that face is assumed (stated per feature).
"""
import sys

import yaml

W, H = 447.0, 351.0
SX1, SY1, X1, Y1 = 1657 / W, 1305 / H, 207, 1450     # F1 front
SX3, SY3, X3, Y3 = 945 / W, 744 / H, 217, 781        # F3 rear


def f(px, py):
    return round((px - X1) / SX1, 1), round((Y1 - py) / SY1, 1)


def fs(wpx, hpx):
    return round(wpx / SX1, 1), round(hpx / SY1, 1)


def r(px, py):
    return round((px - X3) / SX3, 1), round((Y3 - py) / SY3, 1)


def rs(wpx, hpx):
    return round(wpx / SX3, 1), round(hpx / SY3, 1)


def feat(face, fid, kind, label, px, py, wpx=None, hpx=None, **kw):
    x, y = (f if face == "front" else r)(px, py)
    d = {"id": fid, "kind": kind, "label": label, "x_mm": x, "y_mm": y}
    if wpx is not None:
        w, h = (fs if face == "front" else rs)(wpx, hpx)
        d["w_mm"], d["h_mm"] = w, h
    d.update(kw)
    return d


def zone(face, zid, kind, label, x0, y0, x1, y1):
    a, b = (f if face == "front" else r)(x0, y1)
    c, e = (f if face == "front" else r)(x1, y0)
    return {"id": zid, "kind": kind, "label": label, "x_mm": round((a + c) / 2, 1), "y_mm": round((b + e) / 2, 1),
            "w_mm": round(c - a, 1), "h_mm": round(e - b, 1)}


front = []
# front fans (callout 1): carriers 285-522, 538-775, ... ; y 185-430
for i, cx in enumerate([403.5, 656.5, 909.5, 1162.5, 1415.5, 1668.5]):
    front.append(feat("front", f"fan{i + 1}", "fan", f"Front fan {i + 1} (60 mm dual-rotor)", cx, 307.5, 237, 245, tol_mm=2,
                      note="numbering left-to-right assumed; the figure does not number the fans"))
# integrated diagnostics panel (callout 2) with operator controls (F2)
front.append(feat("front", "diag-panel", "display", "Integrated diagnostics panel (pull-out LCD)", 1681, 478.5, 238, 43, tol_mm=2,
                  callout="2"))
front.append(feat("front", "pwr", "button", "Power button with power status LED", 1606, 479, 47, 26, shape="obround",
                  colour="green", tol_mm=2, callout="F2-1", z_mm=1))
front.append(feat("front", "led-net", "led", "Network activity LED", 1637, 479, colour="green", tol_mm=2, callout="F2-2"))
front.append(feat("front", "id-btn", "button", "System ID button with ID LED", 1683, 479, 20, 20, colour="blue", tol_mm=2,
                  callout="F2-3", z_mm=1))
front.append(feat("front", "led-err", "led", "System error LED", 1716, 479, colour="yellow", tol_mm=2, callout="F2-4"))
# M.2 bays (callout 3)
front.append(feat("front", "m2-0", "drive_bay", "M.2 bay 0", 1599, 577, 134, 72, bay=0, form="M.2", tol_mm=2, callout="3"))
front.append(feat("front", "m2-1", "drive_bay", "M.2 bay 1", 1741, 577, 134, 72, bay=1, form="M.2", tol_mm=2, callout="3"))
# PCIe slots 2-5 (callout 4): brackets 1178-1228, 1254-1304, 1330-1380, 1406-1456; y 478-861
for n, cx in zip((2, 3, 4, 5), (1203, 1279, 1355, 1431)):
    front.append(feat("front", f"pcie{n}", "pcie_slot", f"PCIe 5.0 x16 FHHL slot {n}", cx, 669.5, 50, 383, tol_mm=2, callout="4"))
# OSFP 9-16 (callout 5): cages 455-543, 576-664, 697-785, 818-906, 1165-1253, 1286-1374, 1407-1495, 1528-1616; y 1024-1063
for n, cx in zip(range(9, 17), (499, 620, 741, 862, 1209, 1330, 1451, 1572)):
    front.append(feat("front", f"osfp{n}", "port", f"OSFP {n} (800G, ConnectX-8)", cx, 1043.5, 88, 39, connector="osfp", tol_mm=2,
                      callout="5", note="Lenovo labels the cages OSFP 9..16 (LP2264 Fig 2); interfaces[] is empty in the model file"))
# USB vertical pair (callouts 6, 7) = LP2264 USB 3 (upper) and USB 4 (lower, XCC)
front.append(feat("front", "usb3", "usb", "USB 3.2 Gen 1 (5 Gb/s) 3", 844, 726.5, 26, 47, connector="usb-a", orient="vertical",
                  tol_mm=2, callout="6"))
front.append(feat("front", "usb4", "usb", "USB 3.2 Gen 1 (5 Gb/s) 4, XCC management", 844, 809, 26, 47, connector="usb-a",
                  orient="vertical", tol_mm=2, callout="7"))
# 2.5in bays 0-7 (callout 8): 264-324 ... 726-785; y 625-892
for n, cx in enumerate((294, 360, 425.5, 491.5, 557.5, 623.5, 689.5, 755.5)):
    front.append(feat("front", f"bay{n}", "drive_bay", f"2.5in NVMe bay {n}", cx, 758.5, 59, 267, bay=n, form="U.2", tol_mm=2,
                      callout="8"))
# OCP (callout 9), VGA (10), USB 1-2 (11), XCC RJ45 (12), 3 status LEDs, pull-out tab
front.append(feat("front", "ocp", "ocp_slot", "OCP 3.0 slot 1 (PCIe 5.0 x16)", 561.5, 512.5, 287, 65, tol_mm=2, callout="9",
                  note="adapter-dependent; the figure shows a 4-port adapter"))
front.append(feat("front", "vga", "video", "VGA", 835, 508, 70, 35, connector="vga", tol_mm=2, callout="10",
                  note="LP2264 spec table says Mini DisplayPort; both figures show VGA"))
front.append(feat("front", "usb1", "usb", "USB 3.2 Gen 1 (5 Gb/s) 1", 938, 485, 50, 22, connector="usb-a", tol_mm=2, callout="11"))
front.append(feat("front", "usb2", "usb", "USB 3.2 Gen 1 (5 Gb/s) 2", 938, 521, 50, 22, connector="usb-a", tol_mm=2, callout="11"))
front.append(feat("front", "xcc", "port", "XCC system management port (1GbE RJ45)", 1005, 504, 70, 52, connector="rj45", port="bmc",
                  tol_mm=2, callout="12", note="management.bmc.port.interface = bmc (no interfaces[] entry yet)"))
for i, cx in enumerate((1048, 1063, 1078)):
    front.append(feat("front", f"led-st{i + 1}", "led", f"Status LED {i + 1} (by XCC port)", cx, 491, tol_mm=2,
                      note="three LEDs (LP2264 'ID ! RoT'); individual meaning not in the figure"))
front.append(feat("front", "info-tab", "label", "Pull-out information tab (network access tag)", 313, 540, 138, 10, tol_mm=3))

front_zones = [
    zone("front", "z-fans", "fan_zone", "Front fan cage (6x 60 mm)", 248, 165, 1825, 445),
    zone("front", "z-io", "io_zone", "CPU shuttle I/O: OCP, VGA, USB, XCC, PCIe, M.2, diagnostics", 207, 445, 1864, 915),
    zone("front", "z-drives", "drive_zone", "2.5in NVMe bays 0-7", 245, 608, 793, 910),
    zone("front", "z-osfp", "io_zone", "OSFP cages 9-16 (GPU board ConnectX-8)", 397, 943, 1670, 1108),
    zone("front", "z-gpu", "zone", "GPU tray front (perforated intake)", 207, 925, 1864, 1450),
]

rear = []
# PSUs: separators 333, 422, ..., 1046 px; module y 45-203; C20 inlet box centre y 80
for i, cx in enumerate((377.5, 466.5, 555.5, 644.5, 734, 823.5, 912.5, 1001.5)):
    n = i + 1
    rear.append(feat("rear", f"psu{n}", "psu", f"PSU {n} (3200 W AC)", cx, 124, 85, 158, psu_slot=n, tol_mm=3,
                     note="PSU numbering left-to-right as seen from the rear assumed"))
    rear.append(feat("rear", f"psu{n}-inlet", "power_inlet", f"PSU {n} inlet (C20)", cx, 80, connector="c20", port=f"PSU{n}",
                     tol_mm=3))
rear.append(zone("rear", "vent-l", "zone", "Vent left of PSUs", 230, 60, 325, 210) | {"kind": "vent"})
rear.append(zone("rear", "vent-r", "zone", "Vent right of PSUs", 1060, 60, 1150, 210) | {"kind": "vent"})
# rear fans 3 x 5: separators x 230, 411, 600, 787, 976, 1160; y 231, 407, 588, 770
for ri, cy in enumerate((319, 497.5, 679)):
    for ci, cx in enumerate((320.5, 505.5, 693.5, 881.5, 1068)):
        n = ri * 5 + ci + 1
        rear.append(feat("rear", f"rfan{n}", "fan", f"Rear fan {n} (80 mm dual-rotor)", cx, cy, 178, 172, tol_mm=3,
                         note="numbering left-to-right, top-to-bottom assumed"))
rear_zones = [
    zone("rear", "z-psu", "psu_zone", "PSU bay (8x)", 333, 40, 1046, 210),
    zone("rear", "z-fans", "fan_zone", "Rear fan wall (15x 80 mm)", 230, 231, 1160, 770),
]

spec = {
    "id": "lenovo-thinksystem-sr680a-v4",
    "lod": 300,
    "lod_note": "Every front port, slot, bay, fan, button and LED and every rear PSU, inlet and fan scaled from orthographic "
                "vendor figures (tol 2-3 mm). OCP adapter ports not modelled (adapter-dependent). Fan/PSU numbering assumed.",
    "body": {"w_mm": W, "d_mm": 924, "h_mm": H, "note": "LP2264 Table 35 (Xb/Xc 447, Ya 351; depth 924 from model file)"},
    "ears": {"w_mm": 18.0, "t_mm": 3, "note": "(Xa 483 - 447)/2; F1 shows 19.4 mm handles"},
    "notes": "Generated by measure/lenovo_thinksystem_sr680a_v4.py (pixel tables and checks in its docstring).",
    "sources": [
        {"key": "lnv-pubs-front", "kind": "user_guide", "title": "ThinkSystem SR680a V4 User Guide: Front view",
         "url": "https://pubs.lenovo.com/sr680a-v4/server_front_view", "accessed": "2026-12-07"},
        {"key": "lp2264-pdf", "kind": "product_guide", "title": "Lenovo Press LP2264 ThinkSystem SR680a V4 Product Guide (PDF)",
         "url": "https://lenovopress.lenovo.com/lp2264.pdf", "accessed": "2026-12-07"},
    ],
    "faces": {
        "front": {
            "method": "scaled-figure", "tol_mm": 2,
            "figure": {"src": "lnv-pubs-front", "ref": "Front view (callouts 1-12) + integrated diagnostics panel",
                       "url": "https://pubs.lenovo.com/sr680a-v4/sr680av4-165-fv-450.png",
                       "url_detail": "https://pubs.lenovo.com/sr680a-v4/sr680av4-168-led-250.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(SX1, 4), "y": round(SY1, 4)},
                       "scale_ref": "body between ears 1657 px = 447 mm; height 1305 px = 351 mm",
                       "check": "over ears 485.8 mm vs Xa 483 (+2.8); OSFP cage 23.7 mm (~23); bay pitch 17.8 mm; aniso 0.3 %"},
            "zones": front_zones, "features": front,
        },
        "rear": {
            "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "lp2264-pdf", "ref": "Figure 3. Rear view (p.8)", "url": "https://lenovopress.lenovo.com/lp2264.pdf",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(SX3, 4), "y": round(SY3, 4)},
                       "scale_ref": "body width 945 px = 447 mm; height 744 px = 351 mm",
                       "check": "height at sx = 351.9 mm (+0.9); PSU pitch 42.1 mm (40 mm modules); rear fan 85.6 mm (80 mm fans)"},
            "zones": rear_zones, "features": rear,
        },
    },
}
yaml.safe_dump(spec, sys.stdout, sort_keys=False, width=140, allow_unicode=True)
