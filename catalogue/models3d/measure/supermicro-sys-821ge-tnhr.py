"""Measurements for specs/supermicro-sys-821ge-tnhr.yaml (writes the spec).

Source: Supermicro SYS-821GE-TNHR User's Manual MNL-2596 rev 1.1 (index.json lists it under SYS-820GH-TNR2, but its
title page and figures are SYS-821GE-TNHR), chapter 1.2: Figure 1-1 Front View (p10, photo 699 x 504 px), Figure
1-2 I/O panel (p11, photo 622 x 524 px), Figure 1-3 Control Panel (p12, vector drawing), Figure 1-4 Rear View (p14,
photo 650 x 502 px). The photos are low resolution (~1.4 px/mm) and their height scale is ~4 % below the width
scale (cropped/compressed), so faces are rectified per axis and given tol 5. Images are not stored here.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-821ge-tnhr.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, feat, source, write, zone  # noqa: E402

W, H, D = 437.0, 355.6, 843.28
URL = "https://www.supermicro.com/manuals/superserver/8U/MNL-2596.pdf"

# ---- front
F = Frame(W, H, (36, 12), (660, 12), (36, 497), (660, 497))
front = []
for n, (x0, x1) in enumerate([(45, 166), (168, 289), (292, 413), (416, 534), (537, 655)], start=1):
    front.append(bfeat(F, f"fan{n}", "fan", f"Front fan module {n}", (x0, 250, x1, 368)))
bay_x = [123, 170, 215, 262, 307, 353, 400, 447, 498, 545, 592, 640, 685, 733, 778, 825, 872, 919, 966]
for i, zx in enumerate(bay_x):
    xc = zx / 1.9
    if i <= 15:
        lab, form = f"2.5in NVMe hot-swap bay {i}" + (" (needs optional NIC kit)" if i >= 12 else ""), "U.2"
    else:
        lab, form = f"2.5in SATA hot-swap bay {i}", "2.5in SATA"
    front.append(bfeat(F, f"bay{i}", "drive_bay", lab, (xc - 11.5, 376, xc + 11.5, 492), form=form, bay=i,
                       note="which 4 NVMe bays need the NIC kit is not stated; 12-15 assumed" if 12 <= i <= 15 else None))
# I/O panel (Fig 1-2 detail 622 x 524 px mapped onto the photo panel 526..647 x 382..492)
front.append(bfeat(F, "io", "other", "Front I/O panel", (526, 382, 647, 492)))


def io(x0, y0, x1, y1):
    return (526 + x0 * 121 / 622, 382 + y0 * 110 / 524, 526 + x1 * 121 / 622, 382 + y1 * 110 / 524)


front.append(bfeat(F, "bmc", "port", "BMC LAN RJ45", io(90, 400, 218, 482), connector="rj45", port="bmc"))
front.append(bfeat(F, "usb1", "usb", "USB 3.0 Type-A (upper)", io(237, 382, 330, 422), colour="blue"))
front.append(bfeat(F, "usb2", "usb", "USB 3.0 Type-A (lower)", io(237, 440, 330, 480), colour="blue"))
front.append(bfeat(F, "vga", "video", "VGA", io(372, 398, 588, 478)))
front.append(bfeat(F, "led-uid-io", "led", "UID LED (I/O panel)", io(38, 452, 52, 466), shape="round", colour="blue"))
front.append(bfeat(F, "uid-io", "button", "UID button (I/O panel)", io(56, 450, 80, 466), shape="obround"))
front.append(bfeat(F, "io-handle", "handle", "I/O tray pull handle", io(105, 252, 520, 305)))
front.append(bfeat(F, "service-tag", "label", "Service/asset tag with BMC password", (645, 410, 653, 474)))
# control panel on the left ear: Fig 1-3 drawing proportions (panel 125 x 470 drawing px) anchored on the photo's
# red power button (15, 222); 0.168 photo px per drawing px
k = 0.168
px0, py0 = 15 - 62 * k, 222 - 48 * k
front.append(bfeat(F, "cp", "other", "Control panel (left ear)", (px0, py0, px0 + 125 * k, py0 + 470 * k), on_ear=True))
front.append(bfeat(F, "pwr", "button", "Power button", (15 - 28 * k, 222 - 28 * k, 15 + 28 * k, 222 + 28 * k),
                   shape="round", colour="red", on_ear=True))
front.append(bfeat(F, "uid", "button", "UID / BMC reset button", (15 - 10 * k, py0 + 96 * k, 15 + 10 * k, py0 + 116 * k),
                   shape="round", on_ear=True))
for i, (id_, lab, col) in enumerate([("led-pwr", "Power LED", "green"), ("led-hdd", "HDD LED", "green"),
                                     ("led-nic1", "NIC LED 1", "green"), ("led-nic2", "NIC LED 2", "green"),
                                     ("led-info", "Information LED", "red"), ("led-pwrfail", "Power fail LED", "red")]):
    y = py0 + (180 + 41.6 * i) * k
    front.append(bfeat(F, id_, "led", lab, (px0 + 90 * k, y - 6 * k, px0 + 110 * k, y + 6 * k), colour=col, on_ear=True))
for side, (x0, x1) in (("l", (23, 41)), ("r", (656, 672))):
    for t, (y0, y1) in (("gpu", (25, 93)), ("mb", (258, 326))):
        front.append(bfeat(F, f"handle-{t}-{side}", "handle",
                           f"{'GPU' if t == 'gpu' else 'Motherboard'} tray release handle ({'left' if side == 'l' else 'right'})",
                           (x0, y0, x1, y1), on_ear=True, z_mm=20))
fzones = [
    zone(F, "z-gpu", "zone", "GPU tray (HGX H100/H200, air): vented front", (36, 14, 660, 240)),
    zone(F, "z-fans", "fan_zone", "Front fans 1-5", (40, 245, 658, 372)),
    zone(F, "z-mb", "drive_zone", "Motherboard tray: 19 drive bays + I/O panel", (40, 374, 658, 495)),
]

# ---- rear
R = Frame(W, H, (3, 0), (647, 0), (3, 500), (647, 500))
rear = []
for n, (x0, x1) in zip(range(6, 11), [(16, 142), (145, 266), (268, 389), (392, 513), (516, 639)]):
    rear.append(bfeat(R, f"fan{n}", "fan", f"Rear exhaust fan {n}", (x0, 3, x1, 124)))
for j, (x0, x1) in enumerate([(171, 324), (326, 479)]):
    rear.append(bfeat(R, f"fan-m{j + 1}", "fan", f"Rear exhaust fan (PSU row, callout {6 + j})", (x0, 129, x1, 250),
                      note="Fig 1-4 reuses callouts 6/7 for these two fan modules"))
    rear.append(bfeat(R, f"fan-m{j + 1}-handle", "handle", "Fan module handle (red)", (x0 + 145, 210, x0 + 153, 247),
                      colour="red"))
cols = [(16, 168), (171, 324), (326, 479), (482, 637)]
inl = [(132, 161), (287, 316), (442, 471), (600, 632)]
for n, c, (yb0, yb1), (iy0, iy1), (hy0, hy1) in [
        (1, 0, (379, 497), (405, 453), (458, 497)), (2, 1, (379, 497), (405, 453), (458, 497)),
        (3, 2, (379, 497), (405, 453), (458, 497)), (4, 3, (379, 497), (405, 453), (458, 497)),
        (5, 0, (129, 250), (153, 205), (210, 247)), (6, 3, (129, 250), (153, 205), (210, 247))]:
    lab = f"PSU {n}: combination PSU / fan (3000 W class)" + (" (callout 8)" if n == 6 else "")
    rear.append(bfeat(R, f"psu{n}", "psu", lab, (cols[c][0], yb0, cols[c][1], yb1), psu_slot=n,
                      note="Fig 1-4 numbers this upper-right module 8; taken as PSU 6 of six" if n == 6 else None))
    rear.append(bfeat(R, f"psu{n}-inlet", "power_inlet", f"PSU {n} AC inlet", (inl[c][0], iy0, inl[c][1], iy1),
                      note="inlet type not stated in MNL-2596; equipment YAML has no power_ports"))
    rear.append(bfeat(R, f"psu{n}-handle", "handle", f"PSU {n} release handle (red)",
                      (inl[c][1] - 11, hy0, inl[c][1], hy1), colour="red"))
for n, xc in zip(range(8, 0, -1), [226, 256, 286, 314, 343, 373, 402, 431]):
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: PCIe 5.0 x16 LP (PLX to GPUs)", (xc - 10.5, 263, xc + 10.5, 363),
                      slot=n))
for n, box, lab in [(9, (32, 255, 195, 310), "FHHL (optional NIC kit)"), (10, (32, 313, 195, 368), "FHHL (optional NIC kit)"),
                    (11, (458, 255, 626, 310), "FHHL"), (12, (458, 313, 626, 368), "FHHL")]:
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: PCIe 5.0 x16 {lab}", box, slot=n))
rzones = [
    zone(R, "z-fans", "fan_zone", "Exhaust fans 6-10", (16, 3, 639, 124)),
    zone(R, "z-psu-top", "psu_zone", "PSU 5, 2 fans, PSU 6", (16, 129, 637, 250)),
    zone(R, "z-exp", "io_zone", "Expansion tray: 8x LP + 4x FHHL", (20, 253, 640, 374)),
    zone(R, "z-psu", "psu_zone", "PSU 1-4", (16, 379, 637, 497)),
]

src = source("2596", "1.1", URL, ["SYS-821GE-TNHR"])
spec = {
    "id": "supermicro-sys-821ge-tnhr",
    "title": "Supermicro SYS-821GE-TNHR (8U air, HGX H100/H200, Intel Xeon 5th gen)",
    "lod": 300,
    "lod_note": ("Front and rear scaled from MNL-2596 Fig 1-1 (p10) and Fig 1-4 (p14) photos, I/O panel from Fig 1-2 (p11), "
                 "control panel from the Fig 1-3 drawing (p12) anchored on the photo's power button. Low-resolution photos "
                 "(~1.4 px/mm), height ~4 % compressed: rectified per axis, tol 5. Assumed: which NVMe bays need the NIC kit "
                 "(12-15), upper-right PSU (callout 8) = PSU 6. PSU inlet type not stated."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "equipment YAML (datasheet); scale reference"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 5,
            "figure": {"src": src["key"], "ref": "MNL-2596 rev 1.1 p10 Figure 1-1 Front View (photo 699 x 504 px); p11 Fig 1-2; p12 Fig 1-3",
                       "url": URL, "orthographic": True, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "body between ears 36..660 px = 437 mm; 12..497 px = 355.6 mm",
                       "check": (f"x {F.sx:.2f} vs y {F.sy:.2f} px/mm (4 %); drive pitch {24.8 / F.sx:.1f} mm (2.5in ~17); "
                                 f"fan module {121 / F.sx:.0f} mm")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 5,
            "figure": {"src": src["key"], "ref": "MNL-2596 rev 1.1 p14 Figure 1-4 Rear View (photo 650 x 502 px)",
                       "url": URL, "orthographic": True, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear body 3..647 px = 437 mm; 0..500 px = 355.6 mm",
                       "check": f"x {R.sx:.2f} vs y {R.sy:.2f} px/mm; LP slot pitch {29.3 / R.sx:.1f} mm (20.32)"},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
