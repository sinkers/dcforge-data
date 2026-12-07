#!/usr/bin/env python3
"""Pixel measurements behind specs/nvidia-nvlink-switch-tray.yaml.

SW-F  https://docs.nvidia.com/dgx/dgxgb200-user-guide/_images/network-numbered-ports-gb300.png (1189 x 246), lower
      panel = GB300 NVLink switch tray front. Body x 76..1100 (ears outside), y 131..234.
SW-T  https://lenovopress.lenovo.com/lp2357.pdf p.8 Figure 6 (internal top view of the GB300 NVL switch tray,
      1317 x 764): tray side edges y 170..695, front x 87.5, rear x 1018.5 -> rear liquid fittings and busbar
      connector positions across the width (top of image = tray left as seen from the front).
"""
W, H, D = 438.0, 43.6, 770.0
x0, x1, yt, yb = 76.0, 1100.0, 131.0, 234.0
sx, sy = (x1 - x0) / W, (yb - yt) / H
PX = {  # id: cx, cy, w, h (px)
    "btn-power": (107.0, 156.25, 10, 10), "btn-reset": (131.25, 156.25, 10, 10), "btn-id": (155.5, 156.25, 10, 10),
    "led-status": (187.5, 156.25, 4, 4),
    "led-cart1": (203.0, 156.25, 4, 4), "led-cart2": (210.0, 156.25, 4, 4), "led-cart3": (217.0, 156.25, 4, 4), "led-cart4": (224.0, 156.25, 4, 4),
    "usb": (348.5, 157.25, 32.0, 14.5),
    "con0": (121.6, 203.75, 39.25, 28.5), "bmc": (177.1, 202.5, 43.25, 29.0), "eth1": (235.0, 202.5, 43.5, 29.0),
    "eth0": (292.9, 202.5, 43.25, 29.0), "leak": (349.1, 203.75, 39.25, 28.5),
}
# top view (Lenovo Fig. 6): y px of fitting centres; tray edges 170 (left from front) .. 695
TOP = dict(edge_l=170.0, edge_r=695.0, inlet=187.5, outlet=672.5, busbar=432.5, front=87.5, rear=1018.5, fit_tip=1060.0)

if __name__ == "__main__":
    print(f"front: sx {sx:.4f} sy {sy:.4f} (diff {100 * (sy / sx - 1):+.1f} %)")
    for k, (cx, cy, w, h) in PX.items():
        print(k, round((cx - x0) / sx, 1), round((yb - cy) / sy, 1), round(w / sx, 1), round(h / sy, 1))
    s = (TOP["edge_r"] - TOP["edge_l"]) / W
    print(f"top view: {s:.4f} px/mm; depth {(TOP['rear'] - TOP['front']) / s:.0f} mm (published 770)")
    for k in ("inlet", "outlet", "busbar"):
        left_from_front = (TOP[k] - TOP["edge_l"]) / s
        print(k, "from left (front view)", round(left_from_front, 1), "-> rear-face x", round(W - left_from_front, 1))
    print("fitting proud of rear", round((TOP["fit_tip"] - TOP["rear"]) / s, 1), "mm")
