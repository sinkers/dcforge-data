#!/usr/bin/env python3
"""DGX B300 (AC) front and rear feature positions, scaled from the DGX B300 User Guide figures -> specs YAML.

    ~/.venvs/xl/bin/python catalogue/models3d/measure/nvidia_dgx_b300.py > catalogue/models3d/specs/nvidia-dgx-b300.yaml

Method `scaled-figure` (SCHEMA.md 8). Figures (not copied into the repo), docs.nvidia.com/dgx/dgxb300-user-guide/_images/:
  F1 dgx-b300-front-view-ac.png  (647x400)  front, labelled
  F2 dgx-b300-rear-view-ac.png   (571x367)  rear, labelled
  F3 dgx-b300-port-view.png      (665x241)  front lower trays (BlueField-3 slots, E1.S, DC-SCM I/O), labelled
  F4 dgx-b300-osfpport-view.png  (656x175)  front GPU-tray OSFP row, labelled
  page https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html (accessed 2026-12-07)

Scale and datum
  Height 442 mm is published (system size 17.4 in). The published width 482.6 mm is the 19in envelope; the figures'
  dark outline (F1 29..417 px) also includes the shelf-kit brackets, so body width is DERIVED: body edges F1 55..391 px
  (336 px), F2 49..385 px (336 px). With F1 sy = 340 px / 442 mm = 0.769 and F2 sy = 335 / 442 = 0.758, the body is
  437 / 443 mm wide; 444 mm is taken (B200 body 447 mm, same 19in family) and each figure scaled sx = 336 / 444 = 0.757.
  Residual: anisotropy 1.6 % (F1), 0 % (F2); the body width itself is uncertain by about +/-4 mm.
  F4: the GPU-tray front plate spans 37..619 px (582 px) = F1 53.75..394.5 px (450 mm) -> 1.293 px/mm.
      Check: OSFP cage opening 30 px = 23.2 mm (OSFP module 22.58 mm) ; pitch 38.33 px = 29.6 mm.
  F3: lower tray plate 15..627 px (612 px) = 450 mm -> 1.36 px/mm; height 44..138 px = 69.1 mm, F1 gives 53 px / 0.769 =
      68.9 mm (check +0.2 mm). Bottom of F3 tray = bottom of body.
  F2 check: C20 inlet housing 22 x 15.5 px = 29 x 20.5 mm (IEC C20 inlet ~31 x 24 incl. flange).
  Centres read on 4-6x gridded zooms (+/-1 px source).
Tolerance: F3/F4 features +/-3 mm, F1/F2 features +/-4 mm (module seams), body width +/-4 mm common-mode.
Numbering assumptions (stated per feature): PSU0..PSU11 and fan numbering order not shown in the figures.
"""
import sys

import yaml

WB, HB = 444.0, 442.0
SX1, SY1 = 336 / WB, 340 / HB          # F1
SX2, SY2 = 336 / WB, 335 / HB          # F2


def f1(px, py):
    return round((px - 55) / SX1, 1), round((358 - py) / SY1, 1)


def f2(px, py):
    return round((px - 49) / SX2, 1), round((348 - py) / SY2, 1)


def f3(px, py):
    return round(-1.65 + (px - 15) / 1.36, 1), round((138 - py) / 1.36, 1)


def f4x(px):
    return round(-1.65 + (px - 37) / 1.293, 1)


front, rear, fz, rz = [], [], [], []
# ---- front: 12 PSUs (2 rows x 6), F1
for r, py in enumerate((36.0, 71.0)):
    for c in range(6):
        n = r * 6 + c
        x, y = f1(87.7 + 55.4 * c, py)
        front.append({"id": f"psu{n}", "kind": "psu", "label": f"AC power supply (3.3 kW), position {n}", "x_mm": x,
                      "y_mm": y, "w_mm": round(53 / SX1, 1), "h_mm": round(33 / SY1, 1), "psu_slot": n, "tol_mm": 4,
                      "port": f"PSU{n}", "note": "PSU0..PSU11 order assumed left-to-right, top row first; the service "
                      "manual ch. 4 location diagram is authoritative"})
x, y = f1(245, 92)
front.append({"id": "serial-tab", "kind": "label", "label": "Pull-out tab with system serial number", "x_mm": x, "y_mm": y,
              "w_mm": 20, "h_mm": 5, "tol_mm": 5})
# 8 OSFP on the GPU tray, F4 x, F1 y
_, yo = f1(0, 292.5)
for i, px in enumerate((96.7, 135.0, 173.3, 211.7, 446.7, 485.0, 523.3, 561.7)):
    front.append({"id": f"osfp{i + 1}", "kind": "port", "connector": "osfp", "label": f"OSFP{i + 1} (800G, ConnectX-8)",
                  "x_mm": f4x(px), "y_mm": yo, "w_mm": 23.2, "h_mm": 13.0, "port": f"ib{i}", "tol_mm": 3})
# lower trays, F3
for fid, kind, label, px, py, w, h, port, extra in [
    ("s1-rj45", "port", "Slot 1 BlueField-3 OOB 1GbE RJ45", 92.5, 62.5, 15, 13.5, None, {"connector": "rj45"}),
    ("s1-p1", "port", "Slot 1 BlueField-3 port 1 (QSFP112)", 142.5, 62.5, 19.5, 10, "bf1p1", {"connector": "qsfp112"}),
    ("s1-p2", "port", "Slot 1 BlueField-3 port 2 (QSFP112)", 172.5, 62.5, 19.5, 10, "bf1p2", {"connector": "qsfp112"}),
    ("s2-rj45", "port", "Slot 2 BlueField-3 OOB 1GbE RJ45", 461.0, 62.5, 15, 13.5, None, {"connector": "rj45"}),
    ("s2-p1", "port", "Slot 2 BlueField-3 port 1 (QSFP112)", 512.5, 62.5, 19.5, 10, "bf2p1", {"connector": "qsfp112"}),
    ("s2-p2", "port", "Slot 2 BlueField-3 port 2 (QSFP112)", 542.5, 62.5, 19.5, 10, "bf2p2", {"connector": "qsfp112"}),
    ("ocp-m2", "module_bay", "OCP carrier with 2x M.2 boot NVMe (1.92 TB each)", 120.0, 120.0, 180 / 1.36, 20 / 1.36, None, {}),
    ("ocp-screw", "latch", "OCP carrier thumbscrew", 200.0, 120.0, 8, 8, None, {"shape": "round"}),
    ("pwr", "button", "Power button / status LED", 439.7, 123.3, 6, 6, None, {"shape": "round", "colour": "green"}),
    ("uid", "button", "UID button / LED", 450.8, 123.3, 6, 6, None, {"shape": "round", "colour": "blue"}),
    ("bmc-reset", "button", "BMC reset button", 462.5, 123.3, 4, 4, None, {"shape": "round", "colour": "black"}),
    ("serial", "serial", "Serial port (DC-SCM)", 475.0, 128.0, 8, 4, "con0", {"note": "small-form serial connector; type not stated"}),
    ("bmc", "port", "BMC 1GbE RJ45", 495.6, 117.5, 16.5, 14, "bmc", {"connector": "rj45"}),
    ("usb", "usb", "USB", 520.0, 121.0, 13, 6, None, {"connector": "usb-a"}),
    ("minidp", "video", "MiniDP video port", 542.0, 123.0, 8, 5, None, {"connector": "mini-dp"}),
    ("lan", "port", "LAN RJ45 (in-band host management)", 563.0, 118.0, 16.5, 14, "eno1", {"connector": "rj45"}),
]:
    x, y = f3(px, py)
    d = {"id": fid, "kind": kind, "label": label, "x_mm": x, "y_mm": y, "w_mm": round(w, 1), "h_mm": round(h, 1), "tol_mm": 3}
    if port:
        d["port"] = port
    d.update(extra)
    front.append(d)
for i, px in enumerate((252, 273, 295, 316, 338, 359, 380, 402)):
    x, y = f3(px, 76.5)
    front.append({"id": f"e1s{i}", "kind": "drive_bay", "connector": "e1s-15", "orient": "vertical",
                  "label": f"E1.S NVMe cache drive {i} (3.84 TB SED)", "x_mm": x, "y_mm": y, "w_mm": 14.5, "h_mm": 33.0,
                  "tol_mm": 3, "note": "bay numbering left-to-right assumed"})
for i, (px, py) in enumerate([(45, 47.5), (45, 138), (45, 240.5), (45, 330), (401, 47.5), (401, 138), (401, 240.5), (401, 330)]):
    x, y = f1(px, py)
    front.append({"id": f"rack-screw{i + 1}", "kind": "other", "label": "Rack attachment screw", "x_mm": x, "y_mm": y,
                  "w_mm": 9, "h_mm": 9, "shape": "round", "tol_mm": 4, "on_ear": True})
for zid, kind, label, x0, y0, x1, y1 in [("z-psu", "psu_zone", "AC power supplies (12)", 55, 20, 391, 90),
                                          ("z-gpu", "zone", "GPU tray (intake mesh)", 55, 90, 391, 282),
                                          ("z-osfp", "io_zone", "GPU tray OSFP row", 55, 282, 391, 302),
                                          ("z-io", "io_zone", "BlueField-3 slots, E1.S, DC-SCM I/O", 55, 305, 391, 358)]:
    xa, yb = f1(x0, y1)
    xb, ya = f1(x1, y0)
    fz.append({"id": zid, "kind": kind, "label": label, "x_mm": round((xa + xb) / 2, 1), "y_mm": round((ya + yb) / 2, 1),
               "w_mm": round(xb - xa, 1), "h_mm": round(ya - yb, 1)})
# ---- rear (F2): 12 C20 inlets, PSU rear faces, 20 fans
for r, py in enumerate((32.5, 63.75)):
    for c in range(6):
        n = r * 6 + c
        x, y = f2(87.0 + 52.2 * c, py)
        mx, _ = f2(78.75 + 52.2 * c, py)
        rear.append({"id": f"inlet{n}", "kind": "power_inlet", "connector": "c20", "label": f"PSU {n} power inlet (C20)",
                     "x_mm": x, "y_mm": y, "w_mm": 29.0, "h_mm": 20.5, "port": f"PSU{n}", "tol_mm": 4,
                     "note": "PSU-to-inlet mapping assumed by position (rear view mirrors the front: confirm with the service manual)"})
        rear.append({"id": f"psu{n}-rear", "kind": "psu", "label": f"PSU {n} rear (inlet side)", "x_mm": mx, "y_mm": y,
                     "w_mm": round(50 / SX2, 1), "h_mm": round(29 / SY2, 1), "tol_mm": 4})
k = 0
for r in range(4):
    for c in range(5):
        k += 1
        x, y = f2(88.75 + 65.25 * c, 120 + 65.1 * r)
        rear.append({"id": f"fan{k}", "kind": "fan", "label": f"Hot-swap fan {k}", "x_mm": x, "y_mm": y,
                     "w_mm": round(62.5 / SX2, 1), "h_mm": round(60 / SY2, 1), "tol_mm": 4,
                     "note": "fan numbering left-to-right, top-to-bottom assumed"})
        lx, ly = f2(88.75 + 65.25 * c + 25.75, 120 + 65.1 * r - 29.5)
        rear.append({"id": f"fan{k}-led", "kind": "led", "label": f"Fan {k} status LED", "x_mm": lx, "y_mm": ly, "w_mm": 2.5,
                     "h_mm": 2.5, "colour": "amber", "tol_mm": 4})
for zid, kind, label, x0, y0, x1, y1 in [("z-inlets", "psu_zone", "Power inlets (12x C20)", 49, 14, 385, 82),
                                          ("z-fans", "fan_zone", "Fan wall (20 hot-swap fans)", 49, 85, 385, 348)]:
    xa, yb = f2(x0, y1)
    xb, ya = f2(x1, y0)
    rz.append({"id": zid, "kind": kind, "label": label, "x_mm": round((xa + xb) / 2, 1), "y_mm": round((ya + yb) / 2, 1),
               "w_mm": round(xb - xa, 1), "h_mm": round(ya - yb, 1)})

FIG = "https://docs.nvidia.com/dgx/dgxb300-user-guide/_images/"
spec = {
    "id": "nvidia-dgx-b300", "lod": 300,
    "lod_note": "Every port, PSU, inlet, fan, E1.S bay, button and LED on front and rear positioned from the user guide "
                "figures (scaled-figure, tol 3-4 mm). Body width derived (444 +/-4 mm). Generated by measure/nvidia_dgx_b300.py.",
    "aliases": ["nvidia-dgx-b300-ac"],
    "body": {"w_mm": WB, "h_mm": HB, "d_mm": 904.2, "note": "h, d published (442 x 904.2 mm); w derived from the figures, "
             "see measure/nvidia_dgx_b300.py (482.6 mm published = 19in envelope incl. brackets)"},
    "ears": {"w_mm": 19.3, "t_mm": 3, "tol_mm": 4},
    "sources": [{"key": "b300-ug", "kind": "user_guide", "title": "NVIDIA DGX B300 System User Guide - Introduction "
                 "(front/rear views, port and OSFP close-ups)",
                 "url": "https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html", "accessed": "2026-12-07"}],
    "faces": {
        "front": {"method": "scaled-figure", "tol_mm": 3,
                  "figure": {"src": "b300-ug", "url": FIG + "dgx-b300-front-view-ac.png",
                             "url_detail": [FIG + "dgx-b300-port-view.png", FIG + "dgx-b300-osfpport-view.png"],
                             "px_per_mm": {"x": round(SX1, 4), "y": round(SY1, 4)}, "detail_px_per_mm": [1.36, 1.293],
                             "scale_ref": "body height 340 px = 442 mm (published); body width 336 px = 444 mm (derived)",
                             "check": "OSFP opening 23.2 mm (module 22.58); lower tray 68.9 vs 69.1 mm across figures"},
                  "zones": fz, "features": front},
        "rear": {"method": "scaled-figure", "tol_mm": 4,
                 "figure": {"src": "b300-ug", "url": FIG + "dgx-b300-rear-view-ac.png",
                            "px_per_mm": {"x": round(SX2, 4), "y": round(SY2, 4)},
                            "scale_ref": "body height 335 px = 442 mm; width 336 px = 444 mm",
                            "check": "C20 inlet housing 29 x 20.5 mm; inlet pitch 69 mm"},
                 "zones": rz, "features": rear}},
}
yaml.safe_dump(spec, sys.stdout, sort_keys=False, width=140, allow_unicode=True)
