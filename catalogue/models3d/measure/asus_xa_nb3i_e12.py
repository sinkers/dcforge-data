#!/usr/bin/env python3
"""ASUS XA NB3I-E12 front and rear feature positions, scaled from the user manual figures -> specs YAML.

    ~/.venvs/xl/bin/python catalogue/models3d/measure/asus_xa_nb3i_e12.py > catalogue/models3d/specs/asus-xa-nb3i-e12.yaml

Method `scaled-figure` (SCHEMA.md 8). Figures (not copied into the repo), accessed 2026-12-07:
  User manual E28915 V4, https://dlcdnets.asus.com/pub/ASUS/server/XA%20NB3I-E12/Manual/E28915_XA_NB3I-E12_UM_V4_WEB.pdf
  F1 section 1.4 Front panel features (PDF page 17, manual p.1-5), vector line art, callouts 1-14
  F2 section 1.5 Rear panel features (PDF page 18, manual p.1-6), vector line art, callouts 1-2
  Both rasterised with pdftoppm at 600 dpi (3308x4985 px).

Scale and datum
  F1: rack-ear outline 426..2892 px; ears 426..521 and 2797..2892; body 521..2797 px = 2276 px = 447 mm (published)
      -> sx 5.092 px/mm. Height 642..2644 px = 2002 px; 394.5 mm published -> sy 5.075 (2002 px at sx = 393.2 mm, -1.3 mm).
      Checks: OSFP cage 127 x 62 px = 24.9 x 12.2 mm (OSFP ~23 x 14 incl. cage; drawing simplified);
      2.5in bay pitch 88.6 px = 17.4 mm.
  F2: body 517..2786 px = 2269 px = 447 mm -> sx 5.076; height 717..2720 = 2003 px -> 394.6 mm at sx (+0.1 mm).
      Checks: rear fan module 410 px = 80.8 mm (8080 fans); PSU module 200 px = 39.4 mm high (~40 mm CRPS-style);
      F1 and F2 body width in px agree to 0.3 %.
  Centres read from thresholded row/column dark-run profiles and gridded zooms, +/-3 px (0.6 mm).
Tolerance: 2 mm for ports, slots, bays, buttons; 3 mm for PSU/fan modules (seams drawn as double lines).
Numbering assumptions: OSFP 1..8, bay, fan and PSU numbering are not printed in the figures; left-to-right,
top-to-bottom as seen facing that face is assumed (stated per feature).
"""
import sys

import yaml

W, H = 447.0, 394.5
SX1, SY1, X1, Y1 = 2276 / W, 2002 / H, 521, 2644
SX2, SY2, X2, Y2 = 2269 / W, 2003 / H, 517, 2720


def conv(face, px, py):
    if face == "front":
        return round((px - X1) / SX1, 1), round((Y1 - py) / SY1, 1)
    return round((px - X2) / SX2, 1), round((Y2 - py) / SY2, 1)


def size(face, w, h):
    sx, sy = (SX1, SY1) if face == "front" else (SX2, SY2)
    return round(w / sx, 1), round(h / sy, 1)


def feat(face, fid, kind, label, px, py, wpx=None, hpx=None, **kw):
    x, y = conv(face, px, py)
    d = {"id": fid, "kind": kind, "label": label, "x_mm": x, "y_mm": y}
    if wpx is not None:
        d["w_mm"], d["h_mm"] = size(face, wpx, hpx)
    d.update(kw)
    return d


def zone(face, zid, kind, label, x0, y0, x1, y1):
    a, b = conv(face, x0, y1)
    c, e = conv(face, x1, y0)
    return {"id": zid, "kind": kind, "label": label, "x_mm": round((a + c) / 2, 1), "y_mm": round((b + e) / 2, 1),
            "w_mm": round(c - a, 1), "h_mm": round(e - b, 1)}


F = "front"
front = []
for i, cx in enumerate((830, 1063, 1306, 1539, 1783, 2014, 2259, 2489)):
    front.append(feat(F, f"osfp{i + 1}", "port", f"OSFP {i + 1} (800G, ConnectX-8)", cx, 1569, 127, 62, connector="osfp",
                      port=f"ib{i}", callout="1", tol_mm=2, note="OSFP numbering left-to-right assumed (not printed in the figure)"))
for n, (cx, lab, co) in enumerate(((703, "PCIe Gen5 x16 slot for BF3 cards (left)", "2"),
                                   (910, "PCIe Gen5 x16 slot (left)", "7"),
                                   (1016, "PCIe Gen5 x16 slot for RAID cards", "3"),
                                   (2431, "PCIe Gen5 x16 slot for BF3 cards (right)", "2"),
                                   (2640, "PCIe Gen5 x16 slot (right)", "7"))):
    front.append(feat(F, f"pcie{n + 1}", "pcie_slot", lab, cx, 2281, 73, 482, callout=co, tol_mm=2,
                      note="id pcie1..5 left-to-right; ASUS slot numbers not printed in the figure"))
for n, cx in enumerate((1243, 1332, 1421, 1511, 1600, 1725, 1812, 1899, 1986, 2073)):
    front.append(feat(F, f"bay{n + 1}", "drive_bay", f"2.5in hot-swap NVMe bay {n + 1}", cx, 2232, 85, 392, bay=n + 1, form="U.2",
                      callout="4", tol_mm=2, note="bay numbering left-to-right assumed"))
front.append(feat(F, "lan1", "port", "10GbE LAN 1 (RJ45)", 2321, 2304, 62, 73, connector="rj45", port="lan1", callout="5", tol_mm=2,
                  note="upper = LAN 1 assumed"))
front.append(feat(F, "lan2", "port", "10GbE LAN 2 (RJ45)", 2321, 2381, 62, 73, connector="rj45", port="lan2", callout="5", tol_mm=2))
front.append(feat(F, "usb1", "usb", "USB 5Gbps 1", 2306, 2096, 32, 72, connector="usb-a", orient="vertical", callout="6", tol_mm=2))
front.append(feat(F, "usb2", "usb", "USB 5Gbps 2", 2306, 2205, 32, 72, connector="usb-a", orient="vertical", callout="6", tol_mm=2))
front.append(feat(F, "pwr", "button", "Power switch/LED", 1293, 2537, 63, 63, shape="round", colour="green", callout="8", tol_mm=2,
                  z_mm=1))
front.append(feat(F, "dm-lan", "port", "DM (dedicated management) LAN port, ASMB12-iKVM", 1390, 2530, 90, 80, connector="rj45",
                  port="bmc", callout="9", tol_mm=2))
front.append(feat(F, "loc", "button", "Location switch/LED", 1481, 2537, 63, 63, shape="round", colour="blue", callout="10", tol_mm=2,
                  z_mm=1))
front.append(feat(F, "vga", "video", "VGA port", 1836, 2530, 95, 45, connector="vga", callout="11", tol_mm=2))
front.append(feat(F, "qcode", "display", "Port 80/Q-Code LED", 1977, 2533, 85, 65, callout="12", tol_mm=2))
front.append(feat(F, "msg-led", "led", "Message LED", 2038, 2566, callout="13", tol_mm=2))
front.append(feat(F, "debug", "port", "Debug port", 2305, 2458, 32, 32, shape="round", callout="14", tol_mm=2))
front_zones = [
    zone(F, "z-gpu", "zone", "GPU tray front (perforated intake)", 521, 642, 2797, 1810),
    zone(F, "z-osfp", "io_zone", "OSFP strip (8x ConnectX-8)", 714, 1493, 2607, 1625),
    zone(F, "z-mb", "io_zone", "Server (motherboard) tray: PCIe, NVMe, LAN, USB, controls", 521, 1810, 2797, 2644),
    zone(F, "z-drives", "drive_zone", "2.5in NVMe bays 1-10", 1176, 2015, 2134, 2446),
]

R = "rear"
rear = []
for ri, cy in enumerate((1060, 1490, 1918)):
    for ci, cx in enumerate((795, 1222, 1653, 2083, 2513)):
        n = ri * 5 + ci + 1
        rear.append(feat(R, f"fan{n}", "fan", f"System fan {n} (8080)", cx, cy, 390, 410, callout="1", tol_mm=3,
                         note="fan numbering left-to-right, top-to-bottom assumed"))
for ri, (cy, iy) in enumerate(((2357, 2354), (2571, 2564))):
    for ci, (cx, ix) in enumerate(((780, 873), (1257, 1343), (1657, 1747), (2048, 2143), (2523, 2614))):
        n = ri * 5 + ci + 1
        rear.append(feat(R, f"psu{n}", "psu", f"PSU {n} (3200 W, 54 V)", cx, cy, 382, 200, psu_slot=n, callout="2", tol_mm=3,
                         note="PSU numbering top row then bottom row, left-to-right as seen from the rear, assumed"))
        rear.append(feat(R, f"psu{n}-inlet", "power_inlet", f"PSU {n} inlet (C20)", ix, iy, 114, 150, connector="c20",
                         orient="vertical", port=f"PSU{n}", tol_mm=3,
                         note="drawn as a vertical C20-style inlet; inlet type is conf: estimate in the model file"))
for i, cx in enumerate((1021, 2286)):
    rear.append(feat(R, f"psu-bar{i + 1}", "handle", f"PSU cage centre bar {i + 1} (unlabelled in the figure)", cx, 2464, 85, 410,
                     tol_mm=3))
rear_zones = [
    zone(R, "z-top", "zone", "Top cover plate", 517, 717, 2786, 855),
    zone(R, "z-fans", "fan_zone", "Fan wall (15x 8080)", 591, 855, 2715, 2124),
    zone(R, "z-psu", "psu_zone", "PSU bay (2x5)", 589, 2257, 2715, 2671),
]

spec = {
    "id": "asus-xa-nb3i-e12",
    "lod": 300,
    "lod_note": "Every front port, slot, bay, button and LED and every rear fan, PSU and inlet scaled from the user manual's "
                "orthographic line drawings (tol 2-3 mm). OSFP, bay, fan and PSU numbering assumed (not printed).",
    "body": {"w_mm": W, "d_mm": 945, "h_mm": H, "note": "UM 1.3 dimensions 945 x 447 x 394.5 mm"},
    "ears": {"w_mm": 18.7, "t_mm": 3, "note": "F1 ears 95 px = 18.7 mm each"},
    "notes": "Generated by measure/asus_xa_nb3i_e12.py (pixel tables and checks in its docstring).",
    "sources": [
        {"key": "asus-um-v4", "kind": "user_guide", "title": "ASUS XA NB3I-E12 User Manual E28915 V4",
         "url": "https://dlcdnets.asus.com/pub/ASUS/server/XA%20NB3I-E12/Manual/E28915_XA_NB3I-E12_UM_V4_WEB.pdf",
         "accessed": "2026-12-07"},
    ],
    "faces": {
        "front": {
            "method": "scaled-figure", "tol_mm": 2,
            "figure": {"src": "asus-um-v4", "ref": "1.4 Front panel features (p.1-5)", "orthographic": True, "labelled": True,
                       "url": "https://dlcdnets.asus.com/pub/ASUS/server/XA%20NB3I-E12/Manual/E28915_XA_NB3I-E12_UM_V4_WEB.pdf",
                       "px_per_mm": {"x": round(SX1, 4), "y": round(SY1, 4)},
                       "scale_ref": "600 dpi raster; body between ears 2276 px = 447 mm; height 2002 px = 394.5 mm",
                       "check": "height at sx 393.2 mm (-1.3); bay pitch 17.4 mm; rear figure width agrees 0.3 %"},
            "zones": front_zones, "features": front,
        },
        "rear": {
            "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "asus-um-v4", "ref": "1.5 Rear panel features (p.1-6)", "orthographic": True, "labelled": True,
                       "url": "https://dlcdnets.asus.com/pub/ASUS/server/XA%20NB3I-E12/Manual/E28915_XA_NB3I-E12_UM_V4_WEB.pdf",
                       "px_per_mm": {"x": round(SX2, 4), "y": round(SY2, 4)},
                       "scale_ref": "600 dpi raster; body width 2269 px = 447 mm",
                       "check": "height at sx 394.6 mm (+0.1); fan module 80.8 mm (8080 fans); PSU 39.4 mm high"},
            "zones": rear_zones, "features": rear,
        },
    },
}
yaml.safe_dump(spec, sys.stdout, sort_keys=False, width=140, allow_unicode=True)
