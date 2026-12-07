#!/usr/bin/env python3
"""Write specs/nvidia-q3400-ra.yaml from pixel measurements of the XDR switches user-manual renderings.

Pixel values below were read (edge/run profiles and blob centroids with PIL/numpy) from the vendor images, which are
NOT kept in the repo:
  front: https://networking-docs.nvidia.com/xdrswitcheshw/1.6/introduction  'Q3400-RA Front View' (1296 x 520 px)
  rear:  same page, 'Q3400-RA Rear View'                                                 (1058 x 421 px)
Image coordinates: x right, y DOWN, origin top-left. Converted here to the face frame (mm, origin bottom-left, y up).
Front = connector (port) side, the air inlet (C2P only); rear = PSUs and fans.

usage: ~/.venvs/xl/bin/python catalogue/models3d/measure/nvidia-q3400-ra.py
"""
import os
import yaml

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "specs", "nvidia-q3400-ra.yaml")
W, H = 438.0, 177.8

# ---------------------------------------------------------------- front (port side)
FX0, FX1, FY0, FY1 = 0, 1296, 0, 520          # body outline = full image
fsx, fsy = (FX1 - FX0) / W, (FY1 - FY0) / H


def fpt(px, py):
    return round((px - FX0) / fsx, 2), round((FY1 - py) / fsy, 2)


def F(id, kind, label, px, py, wpx, hpx, sx, sy, pt, **kw):
    x, y = pt(px, py)
    d = {"id": id, "kind": kind, "label": label, "x_mm": x, "y_mm": y,
         "w_mm": round(wpx / sx, 2), "h_mm": round(hpx / sy, 2)}
    d.update(kw)
    return d


WALLS = [[182.5, 251.5, 321, 390.5, 460], [506, 575.5, 644.5, 714.5, 784], [830.5, 900, 969.5, 1039, 1108.5]]
COLS = [(g[k] + g[k + 1]) / 2 for g in WALLS for k in range(4)]
ROWS = [65.0, 119.0, 235.25, 288.5, 404.75, 458.25]   # three bands of two rows, top to bottom
front = []
for c, cx in enumerate(COLS):
    for r, cy in enumerate(ROWS):
        n = 6 * c + r + 1
        front.append(F(f"osfp{n}", "port", f"OSFP cage {n} (sw{n}p1 + sw{n}p2)", cx, cy, 67, 40, fsx, fsy, fpt,
                       connector="osfp", port=f"sw{n}p1",
                       note=f"twin-port XDR cage: also carries sw{n}p2 (xdr-um cable installation)"))
# port LED matrices: two LEDs (one per logical port) per cage, upper dot taken as p1
LEFT_X = [84, 92.5, 100.5, 108.5, 125.5, 134]
LEFT_Y = [19, 27, 37.5, 46, 71, 79, 89, 98, 123, 131, 141, 149.5]
RIGHT_X = [1157.5, 1166, 1182.5, 1191, 1199.5, 1207.5]
RIGHT_Y = [18, 26.5, 37, 45, 70, 78.5, 89, 97, 122, 131, 141, 149]
for base, XS, YS in ((0, LEFT_X, LEFT_Y), (36, RIGHT_X, RIGHT_Y)):
    for c, x in enumerate(XS):
        for j, y in enumerate(YS):
            n = base + 6 * c + j // 2 + 1
            p = j % 2 + 1
            front.append(F(f"led-sw{n}p{p}", "led", f"Port LED sw{n}p{p}", x, y, 4.5, 4.5, fsx, fsy, fpt,
                           shape="round", colour="green", port=f"sw{n}p{p}",
                           note="matrix column/band from the silkscreen numbers; upper dot of each pair assumed p1"))
front += [
    F("led-fnm1", "led", "FNM 1 port LED", 126.6, 192.0, 6, 5, fsx, fsy, fpt, shape="round", colour="green"),
    F("fnm1", "port", "FNM 1 (OSFP, UFM in-band)", 111, 288, 70, 41, fsx, fsy, fpt, connector="osfp", port="fnm1"),
    F("badge", "label", "NVIDIA / Q3400-RA badge", 112.5, 431, 73, 78.5, fsx, fsy, fpt),
    F("reset", "button", "Reset (R, recessed, tool)", 1139.3, 192.2, 8, 9, fsx, fsy, fpt, shape="round",
      colour="black"),
    F("led-status", "led", "System status LED (warning-triangle icon)", 1157.0, 192.0, 5, 5, fsx, fsy, fpt,
      shape="round", colour="green"),
    F("led-psu", "led", "PSU status LED (power icon)", 1167.7, 192.0, 5, 5, fsx, fsy, fpt, shape="round",
      colour="green"),
    F("led-fan", "led", "Fan status LED (fan icon)", 1178.1, 191.9, 5, 5, fsx, fsy, fpt, shape="round",
      colour="green"),
    F("led-uid", "led", "UID LED (T icon)", 1188.8, 192.0, 5, 5, fsx, fsy, fpt, shape="round", colour="blue",
      note="T icon taken as UID (xdr-um LED symbol table lists status, PSU, fan, UID)"),
    F("led-5", "led", "Fifth status LED (no icon in the figure)", 1199.4, 192.0, 5, 5, fsx, fsy, fpt,
      shape="round", colour="green", note="function not printed in the figure"),
    F("usb", "usb", "USB 2.0 Type A (upper left stack)", 1151.7, 278.3, 40, 17, fsx, fsy, fpt, connector="usb-a"),
    F("console", "port", "Console RS-232 RJ45 (lower left stack)", 1151.7, 313, 40, 30.6, fsx, fsy, fpt,
      connector="rj45", port="con0"),
    F("mgt0", "port", "MGT 1GbE RJ45 (upper right stack)", 1216.7, 284.7, 43, 30.7, fsx, fsy, fpt, connector="rj45",
      port="eth0", note="upper = eth0 per the equipment YAML (label-to-name mapping not published)"),
    F("mgt1", "port", "MGT 1GbE RJ45 (lower right stack)", 1216.7, 324.2, 43, 31.7, fsx, fsy, fpt, connector="rj45",
      port="eth1"),
]
front_zones = [
    {"id": "z-osfp", "kind": "io_zone", "label": "OSFP XDR cages 1-72 (6 rows x 12)",
     **dict(zip(("x_mm", "y_mm"), fpt((182.5 + 1108.5) / 2, (44 + 478.5) / 2))),
     "w_mm": round((1108.5 - 182.5) / fsx, 1), "h_mm": round((478.5 - 44) / fsy, 1)},
    {"id": "z-left", "kind": "zone", "label": "Port LED matrix 1-36, FNM, badge",
     **dict(zip(("x_mm", "y_mm"), fpt(111, 240))), "w_mm": round(76 / fsx, 1), "h_mm": round(470 / fsy, 1)},
    {"id": "z-right", "kind": "io_zone", "label": "Port LED matrix 37-72, status, USB, console, MGT",
     **dict(zip(("x_mm", "y_mm"), fpt(1182, 176))), "w_mm": round(130 / fsx, 1), "h_mm": round(340 / fsy, 1)},
]

# ---------------------------------------------------------------- rear (PSU / fan side)
RX0, RX1, RY0, RY1 = 3, 1054, 1, 419         # body outline (white background outside)
rsx, rsy = (RX1 - RX0) / W, (RY1 - RY0) / H


def rpt(px, py):
    return round((px - RX0) / rsx, 2), round((RY1 - py) / rsy, 2)


rear = []
for k in range(4):
    dy = 101.6 * k
    rear += [
        F(f"psu{k + 1}", "psu", f"PSU {k + 1} (2 kW AC)", 82, 59.5 + dy, 132, 97, rsx, rsy, rpt, psu_slot=k + 1),
        F(f"psu{k + 1}-inlet", "power_inlet", f"PSU {k + 1} AC inlet (C16)", 50, 53.5 + dy, 54.6, 47.8, rsx, rsy, rpt,
          connector="c14", port=f"PSU{k + 1}",
          note="visible part of the inlet; its right edge is behind the PSU handle in the figure"),
        F(f"psu{k + 5}", "psu", f"PSU {k + 5} (2 kW AC)", 971.7, 59.2 + dy, 130, 95, rsx, rsy, rpt, psu_slot=k + 5),
        F(f"psu{k + 5}-inlet", "power_inlet", f"PSU {k + 5} AC inlet (C16)", 955, 54.2 + dy, 70, 52, rsx, rsy, rpt,
          connector="c14", port=f"PSU{k + 5}"),
    ]
for j in range(5):
    cx = 226.25 + 151.3 * j
    for r, (cy, ly) in enumerate(((115, 212.3), (310, 406))):
        n = 2 * j + r + 1
        rear += [
            F(f"fan{n}", "fan", f"Fan module {n}", cx, cy, 143.5, 170.5, rsx, rsy, rpt),
            F(f"fan{n}-led", "led", f"Fan {n} status LED (triangle by the fan number)", 225 + 151.3 * j, ly, 5, 5,
              rsx, rsy, rpt, shape="round", colour="green"),
        ]
rear_zones = [
    {"id": "z-psu-l", "kind": "psu_zone", "label": "PSU 1-4", **dict(zip(("x_mm", "y_mm"), rpt(82, 211))),
     "w_mm": round(132 / rsx, 1), "h_mm": round(402 / rsy, 1)},
    {"id": "z-fans", "kind": "fan_zone", "label": "Fan modules 1-10", **dict(zip(("x_mm", "y_mm"), rpt(529, 213))),
     "w_mm": round(749 / rsx, 1), "h_mm": round(380 / rsy, 1)},
    {"id": "z-psu-r", "kind": "psu_zone", "label": "PSU 5-8", **dict(zip(("x_mm", "y_mm"), rpt(971.7, 211))),
     "w_mm": round(130 / rsx, 1), "h_mm": round(402 / rsy, 1)},
]

spec = {
    "id": "nvidia-q3400-ra",
    "lod": 300,
    "lod_note": ("Every OSFP XDR cage (1-72) and FNM port, all 144 port LEDs of the two LED matrices, status LEDs, "
                 "reset, USB, console, 2 MGT, badge, 8 PSUs with inlets, 10 fan modules and fan LEDs positioned from "
                 "the XDR user-manual renderings (scaled-figure). PSU status LEDs (one bi-colour LED each per the "
                 "manual) are not identifiable in the rear rendering and are not modelled."),
    "body": {"w_mm": W, "d_mm": 850, "h_mm": H, "note": "xdr-um 438 x 850 x 177.8 mm (4U)"},
    "sources": [
        {"key": "xdr-um-intro", "kind": "user_guide",
         "title": "NVIDIA Quantum-X800 XDR Switch Systems Hardware User Manual 1.6: Introduction (front/rear views)",
         "url": "https://networking-docs.nvidia.com/xdrswitcheshw/1.6/introduction", "accessed": "2026-12-07"},
    ],
    "faces": {
        "front": {
            "src": ["xdr-um-intro"], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "xdr-um-intro", "ref": "Q3400-RA Front View",
                       "url": "https://networking-docs.nvidia.com/xdrswitcheshw/__attachments/"
                              "a_f9c925887e8b4fffe87fbe4ce02e92ecbd0566627830bdd7a08b60482508e6a8/image-2024-11-18_12-23-30.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(fsx, 4), "y": round(fsy, 4)},
                       "scale_ref": "image = panel outline: 1296 px = 438 mm body width; 520 px = 177.8 mm (4U) height",
                       "check": ("OSFP cage pitch 69.4 px = 23.45 mm (same as the SN5610 figure, 23.4 mm); "
                                 "x/y scale differ 1.2 % (< 2.2 mm over the height)")},
            "zones": front_zones, "features": front,
            "note": ("silkscreen numbering in column pairs: column c holds cages 6c+1 (top) .. 6c+6 (bottom), bands "
                     "'1/2', '3/4', '5/6'; front = port side = air inlet (C2P only)"),
        },
        "rear": {
            "src": ["xdr-um-intro"], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "xdr-um-intro", "ref": "Q3400-RA Rear View",
                       "url": "https://networking-docs.nvidia.com/xdrswitcheshw/__attachments/"
                              "a_f70baeb0c2ffe211ade0d95a86e07fa25597eb289c8a594dd6c7c1e815c4716b/image-2024-11-18_12-23-6.png",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(rsx, 4), "y": round(rsy, 4)},
                       "scale_ref": "body outline x 3-1054 px = 438 mm; y 1-419 px = 177.8 mm",
                       "check": ("x/y scale differ 2.0 % (< 3.6 mm over the height, < 1 mm for most features); "
                                 "PSU pitch 101.6 px = 43.2 mm (4 per 4U column = 44.45 mm nominal)")},
            "zones": rear_zones, "features": rear,
            "note": "silkscreen: PSU 1-4 left column top to bottom, 5-8 right column; fans 1,3,5,7,9 top row, 2,4,6,8,10 bottom",
        },
    },
}

with open(OUT, "w") as f:
    f.write("# Generated by models3d/measure/nvidia-q3400-ra.py from pixel measurements of the XDR user-manual figures.\n")
    yaml.safe_dump(spec, f, sort_keys=False, width=120, allow_unicode=True)
print("wrote", os.path.relpath(OUT))
