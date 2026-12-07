#!/usr/bin/env python3
"""Pixel measurements behind specs/nvidia-nvl72-power-shelf-33kw.yaml.

PS-F  https://docs.nvidia.com/dgx/dgxgb200-user-guide/_images/hardware-power-shelf.png (2028 x 481).
Body edges from a column profile over rows 250-300 (sharp dark seam at x 133 between the left ear and the power
management board; right ear starts at x 1905) and the row extent 141..313. PSU LEDs located as green blobs
(scipy.ndimage.label on G>150, R<190, B<120); RJ45 and reset button as light / red blobs inside the PMB.
"""
W, H = 448.0, 43.6
x0, x1, yt, yb = 133.0, 1905.0, 141.0, 313.0
sx, sy = (x1 - x0) / W, (yb - yt) / H
LED_X = [235.0, 511.0, 787.0, 1066.5, 1344.0, 1623.5]     # upper LED row y 163.5, lower 194.0
PSU0, PITCH = 216.0, (LED_X[-1] - LED_X[0]) / 5            # PSU1 left edge (PMB/PSU seam), LED pitch
PX = {"rj45": (175.5, 221.0, 43, 62), "reset": (187.5, 278.0, 8, 8)}

if __name__ == "__main__":
    print(f"sx {sx:.4f} sy {sy:.4f} (diff {100 * (sy / sx - 1):+.1f} %); 1U check: {(yb - yt) / sx:.2f} mm")
    print(f"PSU pitch {PITCH:.1f} px = {PITCH / sx:.2f} mm; 6 PSUs = {6 * PITCH / sx:.1f} mm; PMB width {(PSU0 - x0) / sx:.1f} mm")
    for i in range(6):
        print(f"psu{i + 1} centre x {(PSU0 + (i + 0.5) * PITCH - x0) / sx:.1f}; LED x {(LED_X[i] - x0) / sx:.1f}")
    print("LED y", round((yb - 163.5) / sy, 1), round((yb - 194.0) / sy, 1))
    for k, (cx, cy, w, h) in PX.items():
        print(k, round((cx - x0) / sx, 1), round((yb - cy) / sy, 1), round(w / sx, 1), round(h / sy, 1))
    print("ears: left", round((x0 - 16) / sx, 1), "right", round((2008 - x1) / sx, 1), "mm")
