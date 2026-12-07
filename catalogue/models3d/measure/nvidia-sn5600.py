#!/usr/bin/env python3
"""Write specs/nvidia-sn5600.yaml from pixel measurements of the SN5000 user-manual renderings.

Pixel values below were read (edge/line profiles with PIL/numpy, see the spec `figure` notes) from the vendor images,
which are NOT kept in the repo:
  front: https://networking-docs.nvidia.com/sn5000hw/introduction  'SN5600 Front View'  (2076 x 428 px)
  rear:  same page, 'SN5400 and SN5600 Rear View'                                       (1940 x 350 px)
Image coordinates: x right, y DOWN, origin top-left. Converted here to the face frame (mm, origin bottom-left, y up).

usage: ~/.venvs/xl/bin/python catalogue/models3d/measure/nvidia-sn5600.py
"""
import os
import yaml

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "nvidia-sn5600.yaml")
W, H = 438.0, 88.0

# ---------------------------------------------------------------- front (port side)
FX0, FX1, FY0, FY1 = 0, 2076, 0, 428          # body outline = full image (rendering cropped to the panel)
fsx, fsy = (FX1 - FX0) / W, (FY1 - FY0) / H


def fpt(px, py):
    return round((px - FX0) / fsx, 2), round((FY1 - py) / fsy, 2)


# cage-wall lines (px) per group of 4 columns; column centre = midpoint of adjacent walls
WALLS = [[101, 211, 321.5, 432, 542.5], [559.5, 670, 780.5, 891, 1001],
         [1018, 1130, 1240, 1350.5, 1461], [1478, 1589, 1699, 1809.5, 1920]]
COLS = [(g[k] + g[k + 1]) / 2 for g in WALLS for k in range(4)]
ROWS = [113.25, 185.0, 282.5, 353.0]           # cage-opening centres, top to bottom
CAGE_W, CAGE_H = 107, 63.5                     # opening, px
BARS = [149.0, 317.5]                          # light-pipe strips between the two rows of each block (h 8 px)


def F(id, kind, label, px, py, wpx, hpx, sx, sy, pt, **kw):
    x, y = pt(px, py)
    d = {"id": id, "kind": kind, "label": label, "x_mm": x, "y_mm": y,
         "w_mm": round(wpx / sx, 2), "h_mm": round(hpx / sy, 2)}
    d.update(kw)
    return d


front = []
for c, cx in enumerate(COLS):
    for r, cy in enumerate(ROWS):
        n = 4 * c + r + 1
        front.append(F(f"osfp{n}", "port", f"OSFP {n}", cx, cy, CAGE_W, CAGE_H, fsx, fsy, fpt,
                       connector="osfp", port=f"swp{n}"))
for c, cx in enumerate(COLS):
    for b, by in enumerate(BARS):
        a = 4 * c + 2 * b + 1
        front.append(F(f"led-osfp{a}-{a + 1}", "led", f"Port LEDs OSFP {a}/{a + 1} (light-pipe strip)", cx, by,
                       CAGE_W, 8, fsx, fsy, fpt, shape="rect", colour="green",
                       note="one bi-colour LED per OSFP sits in this strip (sn5k-um LED notifications); "
                            "the split between the two ports is not resolvable in the figure"))
front += [
    F("sfp65", "port", "SFP28 65", 51.5, 269.25, 71, 46, fsx, fsy, fpt, connector="sfp28", port="swp65"),
    F("led-sfp65", "led", "SFP28 65 port LED", 51, 302.5, 9, 9, fsx, fsy, fpt, shape="round", colour="green"),
    F("reset", "button", "Reset (R, recessed, tool)", 1950, 45, 10, 10, fsx, fsy, fpt, shape="round", colour="black"),
    F("led-status", "led", "System status LED (warning-triangle icon)", 1978.0, 27.8, 8, 8, fsx, fsy, fpt,
      shape="round", colour="green"),
    F("led-psu", "led", "PSU status LED (power icon)", 1995.6, 27.7, 8, 8, fsx, fsy, fpt, shape="round",
      colour="green"),
    F("led-fan", "led", "Fan status LED (fan icon)", 2012.9, 27.7, 8, 8, fsx, fsy, fpt, shape="round",
      colour="green"),
    F("led-uid", "led", "UID LED (T icon)", 2030.3, 27.7, 8, 8, fsx, fsy, fpt, shape="round", colour="blue",
      note="icon-to-function mapping from the sn5k-um LED symbol table (status, fan, PSU, UID); T icon taken as UID"),
]
for i, (lx, ly) in enumerate([(1978.0, 69.0), (1995.5, 68.9), (2013.4, 69.0), (2030.2, 68.9),
                              (1978.0, 83.2), (1995.6, 83.3), (2013.3, 83.3), (2030.3, 83.3)]):
    front.append(F(f"led-lane{i + 1}", "led", f"Lane-select state LED {i + 1}", lx, ly, 8, 8, fsx, fsy, fpt,
                   shape="round", colour="green"))
front += [
    F("btn-lane", "button", "Lane select (LED splitting control) button (Y icon)", 2003, 108, 20, 20, fsx, fsy, fpt,
      shape="round", colour="black"),
    F("usb", "usb", "USB 3.0 Type A", 1948, 188.5, 25, 63, fsx, fsy, fpt, connector="usb-a", orient="vertical"),
    F("mgt", "port", "MGT 1GbE RJ45 (upper)", 2014.5, 167.5, 74, 55, fsx, fsy, fpt, connector="rj45", port="eth0"),
    F("console", "port", "Console RS-232 RJ45 (lower)", 2014.5, 222.5, 74, 55, fsx, fsy, fpt, connector="rj45",
      port="con0"),
]
front_zones = [
    {"id": "z-osfp", "kind": "io_zone", "label": "OSFP 1-64 (4 rows x 16)",
     **dict(zip(("x_mm", "y_mm"), fpt((101 + 1920) / 2, (81.5 + 385.5) / 2))),
     "w_mm": round((1920 - 101) / fsx, 1), "h_mm": round((385.5 - 81.5) / fsy, 1)},
    {"id": "z-mgmt", "kind": "io_zone", "label": "Status LEDs, USB, MGT, console",
     **dict(zip(("x_mm", "y_mm"), fpt((1932 + 2056) / 2, (15 + 252) / 2))),
     "w_mm": round(124 / fsx, 1), "h_mm": round(237 / fsy, 1)},
]

# ---------------------------------------------------------------- rear (power / fan side)
RX0, RX1, RY0, RY1 = 89, 1851, 0, 350        # body side walls at x 89 / 1851 (rail-kit brackets outside); full height
rsx, rsy = (RX1 - RX0) / W, (RY1 - RY0) / H


def rpt(px, py):
    return round((px - RX0) / rsx, 2), round((RY1 - py) / rsy, 2)


rear = []
for n, (cx, ix, lx) in enumerate([(191, 193, 141), (1745, 1749, 1697)], start=1):
    rear += [
        F(f"psu{n}", "psu", f"PSU {n} (3 kW AC)", cx, 172, 162, 316, rsx, rsy, rpt, psu_slot=n),
        F(f"psu{n}-inlet", "power_inlet", f"PSU {n} AC inlet", ix, 103, 126, 86, rsx, rsy, rpt, connector="c20",
          port=f"PSU{n}"),
        F(f"psu{n}-led", "led", f"PSU {n} status LED", lx, 43, 10, 10, rsx, rsy, rpt, shape="round",
          colour="green"),
    ]
for k in range(4):
    cx = 452.5 + 342.3 * k
    rear += [
        F(f"fan{k + 1}", "fan", f"Fan module {k + 1}", cx, 174, 323, 336, rsx, rsy, rpt),
        F(f"fan{k + 1}-led", "led", f"Fan {k + 1} status LED", 623 + 342.3 * k, 310, 8, 18, rsx, rsy, rpt,
          shape="rect", colour="green"),
    ]
rear_zones = [
    {"id": "z-fans", "kind": "fan_zone", "label": "Fan modules 1-4", **dict(zip(("x_mm", "y_mm"), rpt(966, 174))),
     "w_mm": round(1352 / rsx, 1), "h_mm": round(336 / rsy, 1)},
]

spec = {
    "id": "nvidia-sn5600",
    "lod": 300,
    "lod_note": ("Every OSFP/SFP28 cage, MGT, console, USB, reset and lane-select buttons, status and lane LEDs, "
                 "PSUs, AC inlets, PSU LEDs, fan modules and fan LEDs positioned from the SN5000 user-manual "
                 "renderings (scaled-figure). Per-port OSFP LEDs are modelled as one light-pipe strip per cage pair. "
                 "Positions are the vendor rendering, not CAD."),
    "body": {"w_mm": W, "d_mm": 720, "h_mm": H, "note": "sn5k-um 438 x 720 x 88 mm (depth without fan levers)"},
    "sources": [
        {"key": "sn5k-um-intro", "kind": "user_guide",
         "title": "NVIDIA Spectrum-4 SN5000 2U Switch Systems Hardware User Manual: Introduction (front/rear views)",
         "url": "https://networking-docs.nvidia.com/sn5000hw/introduction", "accessed": "2026-12-07"},
        {"key": "sn5k-um-led", "kind": "user_guide", "title": "SN5000 HW User Manual: LED Notifications / Interfaces",
         "url": "https://networking-docs.nvidia.com/sn5000hw/led-notifications", "accessed": "2026-12-07"},
    ],
    "faces": {
        "front": {
            "src": ["sn5k-um-intro"], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "sn5k-um-intro", "ref": "SN5600 Front View",
                       "url": "https://networking-docs.nvidia.com/sn5000hw/__attachments/"
                              "a_b2751a288b23de064176c3663c77290bf9e6ec5bb8a10d269b3ce2328196d1f2/image-2025-2-9_11-37-20.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(fsx, 4), "y": round(fsy, 4)},
                       "scale_ref": "image = panel outline: 2076 px = 438 mm body width; 428 px = 88 mm body height",
                       "check": ("OSFP cage opening 107 x 63.5 px = 22.6 x 13.1 mm (OSFP module 22.58 x 13.0); "
                                 "cage pitch 110.3 px = 23.3 mm; x/y scale differ 2.6 % (figure aspect), "
                                 "worst-case y error < 2.3 mm")},
            "zones": front_zones, "features": front,
            "note": "port numbering from the silkscreen: per column 'n/n+1 up, n+2/n+3 down' -> 4c+1..4c+4 top to bottom",
        },
        "rear": {
            "src": ["sn5k-um-intro"], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "sn5k-um-intro", "ref": "SN5400 and SN5600 Rear View",
                       "url": "https://networking-docs.nvidia.com/sn5000hw/__attachments/"
                              "a_c3f553be9a347344913897381d8ee5f0f9c65b637d450ae5973f757da4bb5c95/image-2025-6-25_14-39-1.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(rsx, 4), "y": round(rsy, 4)},
                       "scale_ref": "body side walls x 89-1851 px = 438 mm (rail-kit brackets outside); 350 px = 88 mm",
                       "check": ("isotropic scale would give 87.0 mm height (-1.0 mm); fan-module pitch 342.3 px = "
                                 "85.1 mm x 4 + 2 PSUs 40 mm fill the 438 mm width")},
            "zones": rear_zones, "features": rear,
            "note": "PSU 1 left, PSU 2 right as seen from the rear (silkscreen 1/2); fans 1-4 left to right",
        },
    },
}

with open(OUT, "w") as f:
    f.write("# Generated by models3d/measure/nvidia-sn5600.py from pixel measurements of the SN5000 user-manual figures.\n")
    yaml.safe_dump(spec, f, sort_keys=False, width=120, allow_unicode=True)
print("wrote", os.path.relpath(OUT))
