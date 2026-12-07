#!/usr/bin/env python3
"""Pixel measurements behind specs/nvidia-gb300-compute-tray.yaml and specs/lenovo-gb300-nvl72-compute-tray.yaml.

Figures (download to a scratch dir; not stored in the repo):
  NV-F  https://docs.nvidia.com/dgx/dgxgb200-user-guide/_images/hardware-compute-tray-front-gb300.png (1226 x 276)
  LP-F  https://lenovopress.lenovo.com/lp2357.pdf p.6 Figure 3 (embedded image 1189 x 400, `pdfimages -f 6 -l 6`)
  LP-R  https://lenovopress.lenovo.com/lp2357.pdf p.7 Figure 4 (embedded image 1273 x 417)
Pixel centres/edges were read from 3x-6x nearest-neighbour crops with a pixel grid and from column/row intensity
profiles and dark-blob bounding boxes (scipy.ndimage.label). Body edges:
  NV-F  x 93.5..1122 (ears outside), y 78.5..181.5      -> sx 2.3482, sy 2.3624 px/mm (W 438, H 43.6; 0.6 % apart)
  LP-F  x 86..1067, y 112..221                           -> sx 2.2397, sy 2.5000 (anisotropic render, 11 % apart)
  LP-R  x 22..1225, y 63..186                            -> sx 2.7465, sy 2.8211 (2.7 % apart)
Run: python3 measure/nvidia-gb300-compute-tray.py  -> prints face-frame mm for every measured feature.
"""

FIG = {
    "NV-F": dict(x0=93.5, x1=1122.0, ytop=78.5, ybot=181.5),
    "LP-F": dict(x0=86.0, x1=1067.0, ytop=112.0, ybot=221.0),
    "LP-R": dict(x0=22.0, x1=1225.0, ytop=63.0, ybot=186.0),
}
W, H = 438.0, 43.6

# id: (figure, cx, cy, w_px, h_px)
PX = {
    # NVIDIA front
    "nv.osfp-l1": ("NV-F", 163.7, 155.0, 57.3, 26.7), "nv.osfp-l2": ("NV-F", 271.3, 155.0, 57.3, 26.7),
    "nv.rj45-10g": ("NV-F", 358.3, 154.7, 43.3, 29.3),
    "nv.bmc": ("NV-F", 747.5, 125.0, 38.3, 26.7), "nv.usb": ("NV-F", 747.5, 151.7, 38.3, 20.0),
    "nv.console": ("NV-F", 783.3, 115.0, 20.0, 6.7), "nv.minidp": ("NV-F", 783.3, 155.0, 20.0, 13.3),
    "nv.led-nvl": ("NV-F", 782.7, 125.0, 5.0, 5.0), "nv.led-warn": ("NV-F", 782.7, 135.0, 5.0, 5.0),
    "nv.btn1": ("NV-F", 735.0, 98.3, 8.0, 8.0), "nv.btn2": ("NV-F", 759.3, 98.3, 8.0, 8.0), "nv.btn3": ("NV-F", 782.7, 98.3, 8.0, 8.0),
    "nv.pulltab": ("NV-F", 800.8, 136.7, 5.0, 50.0),
    "nv.bf-rj45": ("NV-F", 890.0, 102.5, 43.3, 28.3),
    "nv.bf-p1": ("NV-F", 975.5, 105.0, 47.7, 23.3), "nv.bf-p2": ("NV-F", 1027.0, 105.0, 46.0, 23.3),
    "nv.osfp-r1": ("NV-F", 876.7, 155.0, 56.7, 26.7), "nv.osfp-r2": ("NV-F", 983.8, 155.0, 55.7, 26.7),
    # E1.S bays (8 carriers, pitch ~36.5 px), y 88.3..169.3
    **{f"nv.e1s-{i + 1}": ("NV-F", c, 128.8, 35.0, 81.0)
       for i, c in enumerate([444.2, 480.8, 517.5, 554.2, 593.8, 630.8, 667.5, 704.2])},
    # Lenovo front
    "lp.osfp-l1": ("LP-F", 149.2, 185.8, 58.3, 28.3), "lp.osfp-l2": ("LP-F", 251.7, 185.8, 56.7, 28.3),
    "lp.rj45-1g": ("LP-F", 335.0, 186.7, 40.0, 26.7),
    "lp.led-sys": ("LP-F", 695.0, 136.7, 6.0, 6.0), "lp.led-2": ("LP-F", 717.7, 136.7, 6.0, 6.0), "lp.led-3": ("LP-F", 741.0, 136.7, 6.0, 6.0),
    "lp.bmc": ("LP-F", 707.5, 161.3, 35.0, 24.0), "lp.usb3": ("LP-F", 705.8, 186.7, 31.7, 16.7),
    "lp.usb2": ("LP-F", 741.7, 152.2, 16.7, 5.7), "lp.minidp": ("LP-F", 740.8, 189.2, 18.3, 11.7),
    "lp.bf-rj45": ("LP-F", 840.0, 137.5, 40.0, 28.3),
    "lp.bf-p1": ("LP-F", 922.5, 140.0, 45.0, 23.3), "lp.bf-p2": ("LP-F", 971.7, 140.0, 46.7, 23.3),
    "lp.osfp-r1": ("LP-F", 829.2, 186.7, 55.0, 26.7), "lp.osfp-r2": ("LP-F", 930.8, 186.7, 55.0, 26.7),
    **{f"lp.e1s-{i + 1}": ("LP-F", 395 + 17.5 + 35.0 * i, 160.8, 33.0, 78.3) for i in range(8)},
    # Lenovo rear (used for both trays)
    "r.lq-return": ("LP-R", 68.5, 109.5, 57.0, 55.0), "r.lq-supply": ("LP-R", 1176.0, 107.5, 60.0, 55.0),
    "r.busbar-clip": ("LP-R", 620.0, 114.0, 71.0, 93.0),
    "r.nvl1": ("LP-R", 224.0, 120.5, 175.0, 86.0), "r.nvl2": ("LP-R", 426.5, 120.5, 176.0, 86.0),
    "r.nvl3": ("LP-R", 811.0, 120.5, 177.0, 86.0), "r.nvl4": ("LP-R", 1016.5, 120.5, 178.0, 86.0),
}


def scale(f):
    g = FIG[f]
    return (g["x1"] - g["x0"]) / W, (g["ybot"] - g["ytop"]) / H


def mm(key):
    f, cx, cy, w, h = PX[key]
    sx, sy = scale(f)
    g = FIG[f]
    return round((cx - g["x0"]) / sx, 1), round((g["ybot"] - cy) / sy, 1), round(w / sx, 1), round(h / sy, 1)


if __name__ == "__main__":
    for f in FIG:
        sx, sy = scale(f)
        print(f"{f}: sx {sx:.4f} sy {sy:.4f} px/mm (diff {100 * (sy / sx - 1):+.1f} %)")
    for k in PX:
        print(k, mm(k))
    # checks
    print("NV OSFP cage width mm", mm("nv.osfp-l1")[2], "(OSFP module 22.58, cage ~23-24)")
    print("NV OSFP pitch in bay mm", round(mm("nv.osfp-l2")[0] - mm("nv.osfp-l1")[0], 1))
    print("NV BMC RJ45 width mm", mm("nv.bmc")[2], "(RJ45 jack ~15-16)")
    print("rear symmetry: clip x", mm("r.busbar-clip")[0], "vs W/2", W / 2,
          "; NVLink pair centres", round((mm('r.nvl1')[0] + mm('r.nvl4')[0]) / 2, 1), round((mm('r.nvl2')[0] + mm('r.nvl3')[0]) / 2, 1))
    for a, b in (("osfp-l1", "osfp-l1"), ("osfp-l2", "osfp-l2"), ("bmc", "bmc"), ("osfp-r1", "osfp-r1"), ("osfp-r2", "osfp-r2")):
        n, l = mm("nv." + a), mm("lp." + b)
        print(f"NV vs Lenovo front {a}: dx {l[0] - n[0]:+.1f} dy {l[1] - n[1]:+.1f} mm")
