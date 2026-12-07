"""Measurements for specs/supermicro-as-a126gs-tnbr.yaml (writes the spec).

Source: Supermicro AS-A126GS-TNBR User's Manual MNL-2800 rev 1.00, chapter 1.2 'System Features':
Figure 1-1 Chassis Front View (p15, photo 8066 x 4523 px), Figure 1-2 Control Panel (p16, drawing 1895 x 1673 px),
Figure 1-3 Rear View (p17, photo 7885 x 4504 px). Both photos were downsampled 4x (2016 x 1130 / 1971 x 1126) and
every pixel value below is in those downsampled images (about 2 px/mm). The front photo is taken slightly from
above and the GPU drawer stands proud of the lower trays, so the front is rectified linearly between the drawer
corners (top) and the fan-tray corners (bottom). Images are not stored here.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-as-a126gs-tnbr.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, source, write, zone  # noqa: E402

W, H, D = 449.0, 438.8, 843.28
URL = "https://www.supermicro.com/manuals/superserver/10U/MNL-2800.pdf"

# ---- front
F = Frame(W, H, (563, 183), (1467, 183), (578, 1037), (1458, 1037))
front = []
for n, (x0, x1) in enumerate([(585, 763), (766, 935), (937, 1105), (1108, 1277), (1280, 1450)], start=1):
    front.append(bfeat(F, f"fan{n}", "fan", f"Front system fan module {n}", (x0, 858, x1, 1021)))
front.append(bfeat(F, "pcie2", "pcie_slot", "Slot 2: PCIe 5.0 x16 FHHL via CPU2", (655, 701, 912, 775), slot=2))
front.append(bfeat(F, "pcie3", "pcie_slot", "Slot 3: PCIe 5.0 x16 FHHL via CPU1", (1175, 701, 1400, 775), slot=3))
for i in range(8):
    x0 = 916 + 31.25 * i
    front.append(bfeat(F, f"e1s{i}", "drive_bay", f"EDSFF E1.S NVMe bay {i}", (x0 + 2, 704, x0 + 29, 779),
                       form="E1.S", bay=i, note="numbered left to right (assumed; Fig 1-1 labels the group only)"))
for i, (x0, x1) in enumerate([(591, 616), (622, 647)]):
    front.append(bfeat(F, f"m2-{i}", "drive_bay", f"M.2 NVMe slot {i}", (x0, 711, x1, 776), form="M.2", bay=i))
cols = [(622, 772), (776, 935), (938, 1096), (1100, 1256)]
for c, (x0, x1) in enumerate(cols):
    for r, (y0, y1) in enumerate([(790, 822), (824, 852)]):
        n = 2 * c + r
        front.append(bfeat(F, f"nvme{n}", "drive_bay", f"2.5in NVMe hot-swap tray {n}", (x0, y0, x1, y1), form="U.2",
                           bay=n, note="numbering assumed (column by column, top first); Fig 1-1 labels the group only"))
for r, (y0, y1) in enumerate([(790, 822), (824, 852)]):
    front.append(bfeat(F, f"sata{r}", "drive_bay", f"2.5in SATA hot-swap tray {r}", (1266, y0, 1416, y1),
                       form="2.5in SATA", bay=8 + r))
front.append(bfeat(F, "usb1", "usb", "USB Type-A (left)", (1422, 729, 1435, 757), orient="vertical", colour="blue"))
front.append(bfeat(F, "usb2", "usb", "USB Type-A (right)", (1437, 729, 1450, 757), orient="vertical", colour="blue"))
front.append(bfeat(F, "vga", "video", "VGA (DE-15, vertical)", (1422, 795, 1441, 842), orient="vertical"))
# control panel: Fig 1-2 drawing (755 x 1670 px panel) mapped onto the photo panel 594..622 x 786..850
front.append(bfeat(F, "cp", "other", "Control panel", (594, 786, 622, 851)))
s = 64 / 1670.0


def cpb(fx, fy, d):
    x, y = 594 + fx * s, 786 + fy * s
    return (x - d * s / 2, y - d * s / 2, x + d * s / 2, y + d * s / 2)


for id_, lab, fy, col in [("led-pwr", "Power / overheat LED", 250, "green"), ("led-uid", "UID LED", 452, "blue"),
                          ("led-lan", "LAN activity LED", 657, "green"), ("led-hdd", "Storage activity LED", 862, "green")]:
    front.append(bfeat(F, id_, "led", lab, cpb(243, fy, 100), shape="round", colour=col))
front.append(bfeat(F, "uid", "button", "UID / reset switch", cpb(265, 1097, 110), shape="round"))
front.append(bfeat(F, "pwr", "button", "Power button", cpb(385, 1435, 250), shape="round"))
front.append(bfeat(F, "handle-l", "handle", "Fan-tray handle (left)", (545, 860, 578, 1030), on_ear=True, z_mm=30))
front.append(bfeat(F, "handle-r", "handle", "Fan-tray handle (right)", (1458, 860, 1495, 1030), on_ear=True, z_mm=30))
fzones = [
    zone(F, "z-gpu", "zone", "GPU drawer (HGX B200, air): vented front", (563, 183, 1467, 690)),
    zone(F, "z-io", "io_zone", "Motherboard tray: 2x FHHL, 8x E1.S, M.2, 8x NVMe + 2x SATA, USB, VGA, CP",
         (578, 695, 1458, 855)),
    zone(F, "z-fans", "fan_zone", "Front fan modules 1-5", (580, 857, 1455, 1025)),
]

# ---- rear (straight-on photo)
R = Frame(W, H, (642, 155), (1545, 155), (642, 1038), (1545, 1038))
rear = []
fcols = [(645, 822), (825, 1002), (1005, 1182), (1185, 1362), (1365, 1542)]
for row, (y0, y1, first) in enumerate([(160, 330, 11), (337, 510, 6)]):
    for i, (x0, x1) in enumerate(fcols):
        rear.append(bfeat(R, f"fan{first + i}", "fan", f"Rear system fan module {first + i}", (x0, y0, x1, y1)))
psus = {3: (643, 530, 857, 687), 4: (867, 530, 1088, 687), 5: (1095, 530, 1318, 687), 6: (1325, 530, 1544, 687),
        1: (643, 692, 857, 853), 2: (1325, 692, 1544, 853)}
for n, (x0, y0, x1, y1) in sorted(psus.items()):
    rear.append(bfeat(R, f"psu{n}", "psu", f"PSU {n}: 5250 W Titanium", (x0, y0, x1, y1), psu_slot=n))
    ins = [(y0 + 12, y0 + 68), (y0 + 75, y0 + 142)] if y0 < 600 else [(y0 + 20, y0 + 76), (y0 + 84, y0 + 148)]
    for ab, (a, b) in zip("AB", ins):
        rear.append(bfeat(R, f"psu{n}-inlet-{ab.lower()}", "power_inlet", f"PSU {n} AC inlet {ab} (C20)",
                          (x0 + 5, a, x0 + 52, b), connector="c20", port=f"PSU{n}-{ab}",
                          note="two stacked C20 inlets per PSU; upper = A assumed"))
    rear.append(bfeat(R, f"psu{n}-handle", "handle", f"PSU {n} release handle (red)", (x1 - 20, y1 - 55, x1 - 6, y1 + 3),
                      colour="red"))
rear.append(bfeat(R, "psu-blank", "other", "PSU-bay blank (between PSU 1 and 2)", (867, 695, 1318, 853)))
for n, xc in zip(range(8, 0, -1), [935, 990, 1040, 1091, 1145, 1195, 1246, 1300]):
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: PCIe 5.0 x16 LP (LPIO drawer, from PLX to GPUs)",
                      (xc - 17, 873, xc + 17, 1000), slot=n))
rear.append(bfeat(R, "lan1", "port", "10GbE LAN1 RJ45", (823, 880, 850, 903), connector="rj45", port="eth0",
                  note="stacked pair; upper = LAN1 assumed"))
rear.append(bfeat(R, "lan2", "port", "10GbE LAN2 RJ45", (823, 907, 850, 930), connector="rj45", port="eth1"))
rear.append(bfeat(R, "bmc", "port", "Dedicated IPMI RJ45", (823, 943, 852, 973), connector="rj45", port="bmc"))
rear.append(bfeat(R, "handle-l", "handle", "LPIO drawer handle (left)", (765, 960, 785, 1025), z_mm=20))
rear.append(bfeat(R, "handle-r", "handle", "LPIO drawer handle (right)", (1400, 960, 1420, 1025), z_mm=20))
rzones = [
    zone(R, "z-fans", "fan_zone", "Rear fan modules 6-15", (645, 160, 1542, 510)),
    zone(R, "z-psu", "psu_zone", "PSU 1-6 (6x 5250 W)", (640, 528, 1546, 855)),
    zone(R, "z-lpio", "io_zone", "LPIO drawer: 8x LP PCIe, 2x 10GbE, IPMI", (790, 865, 1395, 1030)),
]

src = source("2800", "1.00", URL, ["AS-A126GS-TNBR"])
spec = {
    "id": "supermicro-as-a126gs-tnbr",
    "title": "Supermicro AS-A126GS-TNBR (10U air, HGX B200, AMD)",
    "lod": 300,
    "lod_note": ("Front rectified from the Fig 1-1 photo (MNL-2800 p15; GPU drawer proud, camera slightly above) at "
                 "tol 5; rear scaled from the straight-on Fig 1-3 photo (p17) at tol 4; control panel from the Fig 1-2 "
                 "drawing (p16) fitted to the photo's panel. Every fan, PSU, inlet, slot, bay, port, LED and button "
                 "positioned. Assumed (not tolerance): NVMe/E1.S bay numbering (the figure labels groups only), "
                 "LAN1 upper, inlet A upper."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "published (datasheet / equipment YAML); scale reference"},
    "ears": {"w_mm": 16.8, "t_mm": 3, "tol_mm": 5, "note": "~19 mm in Fig 1-1, clamped to the EIA panel width"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "rectified-photo", "tol_mm": 5,
            "figure": {"src": src["key"], "ref": "MNL-2800 rev 1.00 p15 Figure 1-1 Chassis Front View (photo, used at 1/4: "
                                                 "2016 x 1130 px); p16 Figure 1-2 Control Panel",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "corners TL (563,183) TR (1467,183) BL (578,1037) BR (1458,1037) = 449 x 438.8 mm",
                       "check": ("bottom width 880 px = 1.96 px/mm vs height 854 px = 1.95 px/mm (0.5 %); top (GPU drawer, "
                                 "proud) 2.01 px/mm; 2.5in tray 150 px = 76 mm wide incl. latch, 15 mm tall")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 4,
            "figure": {"src": src["key"], "ref": "MNL-2800 rev 1.00 p17 Figure 1-3 Rear View (photo, used at 1/4: 1971 x 1126 px)",
                       "url": URL, "orthographic": True, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear body 642..1545 px = 449 mm",
                       "check": (f"height 155..1038 px = {883 / R.sx:.1f} mm vs 438.8; PSU pitch {228 / R.sx:.1f} mm; "
                                 "fan module 88 x 85 mm")},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
