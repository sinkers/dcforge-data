#!/usr/bin/env python3
"""Write specs/nvidia-sn2201.yaml from pixel measurements of the SN2201 user-manual figures.

Pixel values below were read (edge/run profiles with PIL/numpy) from the vendor images, which are NOT kept in the repo:
  front: https://networking-docs.nvidia.com/sn2201hw/introduction  'Front View' (1487 x 152 px rendering)
  rear:  same page, 'Rear View'                                      (1502 x 147 px CAD-style drawing)
Image coordinates: x right, y DOWN, origin top-left. Converted here to the face frame (mm, origin bottom-left, y up).

usage: ~/.venvs/xl/bin/python catalogue/models3d/measure/nvidia-sn2201.py
"""
import os
import yaml

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "nvidia-sn2201.yaml")
W, H = 428.0, 43.9

# ---------------------------------------------------------------- front (port side)
FX0, FX1, FY0, FY1 = 0, 1487, 0, 152          # body outline = full image
fsx, fsy = (FX1 - FX0) / W, (FY1 - FY0) / H


def fpt(px, py):
    return round((px - FX0) / fsx, 2), round((FY1 - py) / fsy, 2)


def F(id, kind, label, px, py, wpx, hpx, sx, sy, pt, **kw):
    x, y = pt(px, py)
    d = {"id": id, "kind": kind, "label": label, "x_mm": x, "y_mm": y,
         "w_mm": round(wpx / sx, 2), "h_mm": round(hpx / sy, 2)}
    d.update(kw)
    return d


# RJ45 jack-opening centres (px) from dark-run profiles; 3 groups of 8 columns
RJ_COLS = [51.5, 99.5, 146, 193.5, 241, 288, 335.5, 383.5, 452, 499.5, 547, 594.5, 642.5, 690, 738, 786,
           854, 901.5, 949.5, 997.5, 1045, 1093, 1141, 1188]
RJ_ROWS = [53.5, 99.0]                         # top, bottom
front = []
for c, cx in enumerate(RJ_COLS):
    for r, cy in enumerate(RJ_ROWS):
        n = 2 * c + r + 1
        front.append(F(f"rj{n}", "port", f"RJ45 {n} (1GbE)", cx, cy, 40, 29, fsx, fsy, fpt, connector="rj45",
                       port=f"swp{n}", note="link/activity LEDs are integrated in the jack (green/amber), not modelled"))
for n, (cx, cy) in zip((49, 50, 51, 52), [(1262.5, 55), (1262.5, 108), (1327.5, 55), (1327.5, 108)]):
    front.append(F(f"qsfp{n}", "port", f"QSFP28 {n}", cx, cy, 63, 28, fsx, fsy, fpt, connector="qsfp28",
                   port=f"swp{n}"))
for a, cx in ((49, 1262.5), (51, 1327.5)):
    front.append(F(f"led-qsfp{a}-{a + 1}", "led", f"Port LEDs QSFP28 {a}/{a + 1} (light-pipe block)", cx, 81.5, 63, 20,
                   fsx, fsy, fpt, shape="rect", colour="green",
                   note="light-pipe block between the two cage rows; individual LED positions not resolvable"))
front += [
    F("logo", "label", "NVIDIA logo badge", 1384, 33, 30, 26, fsx, fsy, fpt),
    F("led-status", "led", "System status LED (warning-triangle icon)", 1376, 64.6, 9, 9, fsx, fsy, fpt,
      shape="round", colour="green"),
    F("led-psu", "led", "PSU status LED (power icon)", 1376, 81.5, 9, 9, fsx, fsy, fpt, shape="round", colour="green"),
    F("led-fan", "led", "Fan status LED (fan icon)", 1376, 98.5, 9, 9, fsx, fsy, fpt, shape="round", colour="green"),
    F("led-uid", "led", "UID LED (T icon)", 1376, 115.5, 9, 9, fsx, fsy, fpt, shape="round", colour="blue",
      note="icon-to-function mapping: warning triangle = status, power = PSU, fan = fan, T = UID"),
    F("reset", "button", "Reset (recessed, tool)", 1396.8, 118.4, 6, 6, fsx, fsy, fpt, shape="round", colour="black"),
    F("mgt", "port", "MGT 1GbE RJ45 (top)", 1437.5, 45, 40, 28, fsx, fsy, fpt, connector="rj45", port="eth0"),
    F("usb", "usb", "USB Type A (middle)", 1437.5, 79.5, 45, 17, fsx, fsy, fpt, connector="usb-a"),
    F("console", "port", "Console RS-232 RJ45 (bottom)", 1437.5, 110.5, 40, 28, fsx, fsy, fpt, connector="rj45",
      port="con0"),
]
front_zones = [
    {"id": "z-rj45", "kind": "io_zone", "label": "RJ45 1-48 (2 rows x 24)",
     **dict(zip(("x_mm", "y_mm"), fpt((24 + 1215) / 2, (36 + 117) / 2))),
     "w_mm": round((1215 - 24) / fsx, 1), "h_mm": round((117 - 36) / fsy, 1)},
    {"id": "z-qsfp", "kind": "io_zone", "label": "QSFP28 49-52",
     **dict(zip(("x_mm", "y_mm"), fpt((1228 + 1362) / 2, (38 + 125) / 2))),
     "w_mm": round(134 / fsx, 1), "h_mm": round(87 / fsy, 1)},
]

# ---------------------------------------------------------------- rear (power / fan side)
RX0, RX1, RY0, RY1 = 9.5, 1488.5, 3, 145.5   # body outline in the drawing (side tabs outside)
rsx, rsy = (RX1 - RX0) / W, (RY1 - RY0) / H


def rpt(px, py):
    return round((px - RX0) / rsx, 2), round((RY1 - py) / rsy, 2)


rear = []
for k in range(4):
    dx = 157.7 * k
    rear += [
        F(f"fan{k + 1}", "fan", f"Fan module {k + 1}", 153.5 + dx, 74, 135, 134, rsx, rsy, rpt),
        F(f"fan{k + 1}-led-r", "led", f"Fan {k + 1} LED (upper, drawn red)", 208.5 + dx, 112.5, 9, 9, rsx, rsy, rpt,
          shape="round", colour="red"),
        F(f"fan{k + 1}-led-g", "led", f"Fan {k + 1} LED (lower, drawn green)", 208.5 + dx, 126, 9, 9, rsx, rsy, rpt,
          shape="round", colour="green"),
    ]
for n, dx in ((1, 0), (2, 286)):
    rear += [
        F(f"psu{n}", "psu", f"PSU {n}", 1031 + dx, 73.5, 245, 133, rsx, rsy, rpt, psu_slot=n),
        F(f"psu{n}-inlet", "power_inlet", f"PSU {n} AC inlet (C14, vertical)", 969 + dx, 84, 67, 100, rsx, rsy, rpt,
          connector="c14", orient="vertical", port=f"PSU{n}"),
        F(f"psu{n}-led", "led", f"PSU {n} status LED", 929.5 + dx, 21.5, 7, 7, rsx, rsy, rpt, shape="round",
          colour="amber"),
    ]
rear_zones = [
    {"id": "z-fans", "kind": "fan_zone", "label": "Fan modules 1-4", **dict(zip(("x_mm", "y_mm"), rpt(390, 74))),
     "w_mm": round(608 / rsx, 1), "h_mm": round(134 / rsy, 1)},
    {"id": "z-blank", "kind": "zone", "label": "Blank panel", **dict(zip(("x_mm", "y_mm"), rpt(800, 74))),
     "w_mm": round(200 / rsx, 1), "h_mm": round(134 / rsy, 1)},
    {"id": "z-psu", "kind": "psu_zone", "label": "PSU 1-2", **dict(zip(("x_mm", "y_mm"), rpt(1174, 73.5))),
     "w_mm": round(532 / rsx, 1), "h_mm": round(133 / rsy, 1)},
]

spec = {
    "id": "nvidia-sn2201",
    "lod": 300,
    "lod_note": ("Every RJ45 and QSFP28 cage, MGT/USB/console, reset, status LEDs, PSUs with inlets and LEDs, fan "
                 "modules and fan LEDs positioned from the SN2201 user-manual figures (scaled-figure). RJ45 link LEDs "
                 "are integrated in the jacks; QSFP28 port LEDs modelled as the light-pipe block per column."),
    "body": {"w_mm": W, "d_mm": 432, "h_mm": H, "note": "sn2201-um 428 x 432 x 43.9 mm"},
    "sources": [
        {"key": "sn2201-um-intro", "kind": "user_guide",
         "title": "NVIDIA Spectrum SN2201 1U Switch Systems Hardware User Manual: Introduction (front/rear views)",
         "url": "https://networking-docs.nvidia.com/sn2201hw/introduction", "accessed": "2026-12-07"},
    ],
    "faces": {
        "front": {
            "src": ["sn2201-um-intro"], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "sn2201-um-intro", "ref": "Front View (SN2201)",
                       "url": "https://networking-docs.nvidia.com/sn2201hw/__attachments/"
                              "a_306f2e33acdd7877c6f12570625f09715a416ceb3c36e332aa0d863fd3ba7215/image2021-12-7_10-37-52.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(fsx, 4), "y": round(fsy, 4)},
                       "scale_ref": "image = panel outline: 1487 px = 428 mm body width; 152 px = 43.9 mm height",
                       "check": ("RJ45 column pitch 47.6 px = 13.70 mm (ganged RJ45 pitch 13.72 mm); x/y scale "
                                 "differ 0.3 %; QSFP28 opening 63 x 28 px = 18.1 x 8.1 mm (module 18.35 x 8.5)")},
            "zones": front_zones, "features": front,
            "note": "silkscreen '1 up/down 2': odd ports top row, even bottom; QSFP28 '49/50' left column, '51/52' right",
        },
        "rear": {
            "src": ["sn2201-um-intro"], "conf": "derived", "method": "scaled-figure", "tol_mm": 4,
            "figure": {"src": "sn2201-um-intro", "ref": "Rear View (SN2201)",
                       "url": "https://networking-docs.nvidia.com/sn2201hw/__attachments/"
                              "a_ed573389a82fabaee3d8dacafef7d5f96339d6546e52fd13150a1c2e4fc5f330/image2021-12-7_10-54-1.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(rsx, 4), "y": round(rsy, 4)},
                       "scale_ref": "body outline x 9.5-1488.5 px = 428 mm; y 3-145.5 px = 43.9 mm",
                       "check": ("drawing is 6 % squashed vertically (isotropic scale would give 41.2 mm height); "
                                 "fan module 135 x 134 px = 39.1 x 41.1 mm, consistent with 40 mm fans; tol 4")},
            "zones": rear_zones, "features": rear,
            "note": "PSU 1 left, PSU 2 right as seen from the rear (silkscreen); fans 1-4 left to right",
        },
    },
}

with open(OUT, "w") as f:
    f.write("# Generated by models3d/measure/nvidia-sn2201.py from pixel measurements of the SN2201 user-manual figures.\n")
    yaml.safe_dump(spec, f, sort_keys=False, width=120, allow_unicode=True)
print("wrote", os.path.relpath(OUT))
