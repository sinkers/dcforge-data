#!/usr/bin/env python3
"""Write specs/nvidia-sn5610.yaml from pixel measurements of the SN5000 user-manual renderings.

Pixel values below were read (edge/line profiles with PIL/numpy, see the spec `figure` notes) from the vendor images,
which are NOT kept in the repo:
  front: https://networking-docs.nvidia.com/sn5000hw/introduction  'SN5610 Front View'  (2552 x 526 px)
  rear:  same page, 'SN5610 Rear View'                                                   (1940 x 358 px)
Image coordinates: x right, y DOWN, origin top-left. Converted here to the face frame (mm, origin bottom-left, y up).

usage: ~/.venvs/xl/bin/python catalogue/models3d/measure/nvidia-sn5610.py
"""
import os
import yaml

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "nvidia-sn5610.yaml")
W, H = 438.0, 88.0

# ---------------------------------------------------------------- front (port side)
FX0, FX1, FY0, FY1 = 0, 2552, 0, 526          # body outline = full image (rendering cropped to the panel)
fsx, fsy = (FX1 - FX0) / W, (FY1 - FY0) / H


def fpt(px, py):
    return round((px - FX0) / fsx, 2), round((FY1 - py) / fsy, 2)


# outer cage-wall lines (px) of the four groups of 4 columns
GROUPS = [(125, 672), (695, 1240.5), (1261.5, 1806), (1827, 2371)]
COLS = [L + (k + 0.5) * (R - L) / 4 for L, R in GROUPS for k in range(4)]
ROWS = [140.0, 227.5, 347.0, 434.5]            # cage-opening centres, top to bottom
CAGE_W, CAGE_H = 134, 78                       # opening, px
BARS = [184.0, 391.5]                          # light-pipe strips between the two rows of each block (h 7 px)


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
                       CAGE_W, 7, fsx, fsy, fpt, shape="rect", colour="green",
                       note="one bi-colour LED per OSFP sits in this strip (sn5k-um LED notifications); "
                            "the split between the two ports is not resolvable in the figure"))
front += [
    F("sfp65", "port", "SFP28 65 (upper)", 63.5, 242, 89, 60, fsx, fsy, fpt, connector="sfp28", port="swp65"),
    F("sfp66", "port", "SFP28 66 (lower)", 63.5, 332.5, 89, 60, fsx, fsy, fpt, connector="sfp28", port="swp66"),
    F("reset", "button", "Reset (R, recessed, tool)", 2105, 54, 20, 20, fsx, fsy, fpt, shape="round", colour="grey"),
    F("led-status", "led", "System status LED (warning-triangle icon)", 2147.5, 60, 8, 8, fsx, fsy, fpt,
      shape="round", colour="green"),
    F("led-psu", "led", "PSU status LED (power icon)", 2169, 60, 8, 8, fsx, fsy, fpt, shape="round", colour="green"),
    F("led-fan", "led", "Fan status LED (fan icon)", 2190, 60, 8, 8, fsx, fsy, fpt, shape="round", colour="green"),
    F("led-uid", "led", "UID LED (T icon)", 2213.0, 59.9, 8, 8, fsx, fsy, fpt, shape="round", colour="blue",
      note="icon-to-function mapping from the sn5k-um LED symbol table (status, fan, PSU, UID); T icon taken as UID"),
    F("btn-lane", "button", "Lane select (LED splitting control) button (Y icon)", 2247.5, 54, 20, 20, fsx, fsy, fpt,
      shape="round", colour="grey"),
]
for i, (lx, ly) in enumerate([(2351.1, 49.8), (2372.8, 49.8), (2393.9, 49.8), (2414.3, 49.8),
                              (2349.8, 85.9), (2371.1, 85.8), (2392.2, 85.8), (2413.6, 85.9)]):
    front.append(F(f"led-lane{i + 1}", "led", f"Lane-select state LED {i + 1}", lx, ly, 8, 8, fsx, fsy, fpt,
                   shape="round", colour="green"))
front += [
    F("usb", "usb", "USB 3.0 Type A", 2406, 231, 30, 75, fsx, fsy, fpt, connector="usb-a", orient="vertical"),
    F("mgt", "port", "MGT 1GbE RJ45 (upper)", 2487.5, 207, 93, 68, fsx, fsy, fpt, connector="rj45", port="eth0"),
    F("console", "port", "Console RS-232 RJ45 (lower)", 2487.5, 276, 93, 68, fsx, fsy, fpt, connector="rj45",
      port="con0"),
]
front_zones = [
    {"id": "z-osfp", "kind": "io_zone", "label": "OSFP 1-64 (4 rows x 16)",
     **dict(zip(("x_mm", "y_mm"), fpt((125 + 2371) / 2, (101 + 473) / 2))),
     "w_mm": round((2371 - 125) / fsx, 1), "h_mm": round((473 - 101) / fsy, 1)},
    {"id": "z-mgmt", "kind": "io_zone", "label": "Status LEDs, USB, MGT, console",
     **dict(zip(("x_mm", "y_mm"), fpt((2090 + 2536) / 2, (30 + 312) / 2))),
     "w_mm": round(446 / fsx, 1), "h_mm": round(282 / fsy, 1)},
]

# ---------------------------------------------------------------- rear (power / fan side)
RX0, RX1, RY0, RY1 = 90, 1852, 0, 358        # body side walls at x 90 / 1852 (rail-kit brackets outside); full height
rsx, rsy = (RX1 - RX0) / W, (RY1 - RY0) / H


def rpt(px, py):
    return round((px - RX0) / rsx, 2), round((RY1 - py) / rsy, 2)


rear = []
for n, (cx, cy) in enumerate([(223, 97), (223, 267), (1726, 97), (1726, 267)], start=1):
    rear += [
        F(f"psu{n}", "psu", f"PSU {n} (2 kW AC)", cx, cy, 226, 162, rsx, rsy, rpt, psu_slot=n),
        F(f"psu{n}-inlet", "power_inlet", f"PSU {n} AC inlet (C16)", cx - 38, cy - 4, 122, 94, rsx, rsy, rpt,
          connector="c14", port=f"PSU{n}"),
    ]
for k, cx in enumerate([464.5, 716.5, 971, 1226, 1479.5]):
    rear += [
        F(f"fan{k + 1}", "fan", f"Fan module {k + 1}", cx, 178.5, 242, 287, rsx, rsy, rpt),
        F(f"fan{k + 1}-led", "led", f"Fan {k + 1} status LED", [463.5, 717.5, 972, 1226.5, 1480.5][k], 339, 8, 7,
          rsx, rsy, rpt, shape="round", colour="green"),
    ]
rear_zones = [
    {"id": "z-fans", "kind": "fan_zone", "label": "Fan modules 1-5", **dict(zip(("x_mm", "y_mm"), rpt(972.5, 178.5))),
     "w_mm": round(1257 / rsx, 1), "h_mm": round(287 / rsy, 1)},
]

spec = {
    "id": "nvidia-sn5610",
    "lod": 300,
    "lod_note": ("Every OSFP/SFP28 cage, MGT, console, USB, reset and lane-select buttons, status and lane LEDs, "
                 "4 PSUs with AC inlets, 5 fan modules and fan LEDs positioned from the SN5000 user-manual renderings "
                 "(scaled-figure). Per-port OSFP LEDs are modelled as one light-pipe strip per cage pair. PSU status "
                 "LEDs (two per PSU per the manual) and SFP28 port LEDs are not identifiable in the rendering and "
                 "are not modelled."),
    "body": {"w_mm": W, "d_mm": 775, "h_mm": H, "note": "sn5k-um 438 x 775 x 88 mm (depth without fan levers)"},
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
            "figure": {"src": "sn5k-um-intro", "ref": "SN5610 Front View",
                       "url": "https://networking-docs.nvidia.com/sn5000hw/__attachments/"
                              "a_da4e36db77b56e2247e995cdef04cd50e43cb88bcc6d3851b24349362b47f37d/image-2025-12-7_11-20-5.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(fsx, 4), "y": round(fsy, 4)},
                       "scale_ref": "image = panel outline: 2552 px = 438 mm body width; 526 px = 88 mm body height",
                       "check": ("OSFP cage opening 134 x 78 px = 23.0 x 13.05 mm (OSFP module 22.58 x 13.0); "
                                 "cage pitch 136.3 px = 23.4 mm; x/y scale differ 2.6 % (figure aspect), "
                                 "worst-case y error < 2.3 mm")},
            "zones": front_zones, "features": front,
            "note": "port numbering from the silkscreen: per column 'n/n+1 up, n+2/n+3 down' -> 4c+1..4c+4 top to bottom; SFP28 '65/66 up/down'",
        },
        "rear": {
            "src": ["sn5k-um-intro"], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "sn5k-um-intro", "ref": "SN5610 Rear View",
                       "url": "https://networking-docs.nvidia.com/sn5000hw/__attachments/"
                              "a_6dd49def148b69c66dd0f01ff1fb30c4eda6c4dde169729f3bf4a1bc88de8162/image-2025-6-25_14-40-28.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(rsx, 4), "y": round(rsy, 4)},
                       "scale_ref": "body side walls x 90-1852 px = 438 mm (rail-kit brackets outside); 358 px = 88 mm",
                       "check": ("same x scale as the SN5600 rear figure (4.023 px/mm); isotropic scale would give "
                                 "89.0 mm height (+1.0 mm); fan pitch 253.8 px = 63.1 mm")},
            "zones": rear_zones, "features": rear,
            "note": "silkscreen: PSU 1 top-left, 2 bottom-left, 3 top-right, 4 bottom-right (as seen from the rear); fans 1-5 left to right",
        },
    },
}

with open(OUT, "w") as f:
    f.write("# Generated by models3d/measure/nvidia-sn5610.py from pixel measurements of the SN5000 user-manual figures.\n")
    yaml.safe_dump(spec, f, sort_keys=False, width=120, allow_unicode=True)
print("wrote", os.path.relpath(OUT))
