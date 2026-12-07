"""Measurements for specs/supermicro-as-4126gs-nbr-lcc.yaml (writes the spec).

Source: Supermicro AS-4126GS-NBR/NMR-LCC User's Manual MNL-2801 rev 1.0, chapter 1.2 'System Features':
Figure 1-1 Front View (p15, embedded rendered photo 2500 x 679 px), Figure 1-2 Control Panel (p16, line drawing
1666 x 1204 px), Figure 1-3 Rear View (p17, photo 1645 x 789 px, taken from slightly above). Pixel positions below
are in those embedded images (extracted with PyMuPDF, read off 2x zoomed grid overlays). Images are not stored here.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-as-4126gs-nbr-lcc.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, feat, source, write, zone  # noqa: E402

W, H, D = 449.0, 174.0, 895.35
URL = "https://www.supermicro.com/manuals/superserver/4U/MNL-2801.pdf"

# ---- front (p15 image): body between the ears x 652..1848 px, top 58, bottom 522 (ears 605..652 / 1848..1898)
F = Frame(W, H, (652, 58), (1848, 58), (652, 522), (1848, 522))
front = []
# coolant hose exits (rubber elbow boots); each hose drops to a QD coupling with a red or blue collar
for i, (px, py, col) in enumerate([(826, 162, "red"), (985, 162, "red"), (1520, 162, "blue"), (1675, 162, "blue")]):
    front.append(bfeat(F, f"lq-gpu{i + 1}", "liquid_connector", f"GPU-drawer coolant hose exit {i + 1} ({col} collar)",
                       (px - 37, py - 37, px + 37, py + 37), shape="round", z_mm=40, colour=col,
                       note="hose through an elbow boot, ending ~70-110 mm lower in a QD coupling for the rack manifold; "
                            "the figure marks collars red/blue but does not say which is supply; QD type not published"))
for i, (px, col) in enumerate([(1103, "red"), (1200, "red"), (1297, "blue"), (1395, "blue")]):
    front.append(bfeat(F, f"lq-mid{i + 1}", "liquid_connector", f"Mid-tray coolant hose exit {i + 1} ({col} collar)",
                       (px - 36, 295, px + 36, 365), shape="round", z_mm=40, colour=col,
                       note="hose drops to a QD coupling below the chassis bottom edge; supply/return not labelled"))
# FHHL PCIe slots 9 (CPU2, blue) and 10 (CPU1, red) and their release tabs
front.append(bfeat(F, "pcie9", "pcie_slot", "Slot 9: PCIe 5.0 x16 FHHL (N-S, from PLX switch, CPU2)",
                   (672, 292, 1015, 395), slot=9))
front.append(bfeat(F, "pcie10", "pcie_slot", "Slot 10: PCIe 5.0 x16 FHHL (N-S, from PLX switch, CPU1)",
                   (1478, 292, 1825, 395), slot=10))
front.append(bfeat(F, "pcie9-latch", "latch", "Slot 9 carrier release tab", (688, 325, 706, 360)))
front.append(bfeat(F, "pcie10-latch", "latch", "Slot 10 carrier release tab", (1801, 328, 1819, 363)))
# 2.5in NVMe bays 0-7: four columns of two, top row 1/3/5/7, bottom row 0/2/4/6
cols = [(862, 1052), (1060, 1248), (1255, 1442), (1450, 1640)]
for c, (x0, x1) in enumerate(cols):
    for n, (y0, y1) in ((2 * c + 1, (405, 452)), (2 * c, (455, 502))):
        front.append(bfeat(F, f"bay{n}", "drive_bay", f"2.5in NVMe hot-swap bay {n}", (x0, y0, x1, y1),
                           form="U.2", bay=n))
# M.2 carriers 8 and 9 (partly hidden behind the callout circles: full panel height assumed)
for n, (x0, x1) in ((8, (762, 788)), (9, (800, 825))):
    front.append(bfeat(F, f"m2-{n}", "drive_bay", f"Serviceable M.2 NVMe slot {n}", (x0, 405, x1, 505), form="M.2",
                       bay=n, note="carrier partly hidden behind the manual's callout circle; height = I/O band"))
# control panel: bezel measured in the photo; LEDs/buttons placed with the Figure 1-2 drawing's proportions
# (drawing panel 533 x 1200 px mapped onto the photo bezel 687..737 x 405..505 px, 0.0833 photo px per drawing px)
front.append(bfeat(F, "cp", "other", "Control panel bezel", (687, 405, 737, 505)))
s = 100 / 1200.0


def cp(fx, fy):
    return F.xy(687 + fx * s, 405 + fy * s)


for id_, lab, (fx, fy), col in [("led-pwr", "Power On / Overheat LED", (188, 150), "green"),
                                ("led-uid", "Unit ID (UID) LED", (188, 298), "blue"),
                                ("led-lan", "LAN activity LED", (188, 447), "green")]:
    front.append(feat(id_, "led", lab, cp(fx, fy), (2.3, 2.3), shape="round", colour=col))
front.append(feat("uid", "button", "Unit ID / Reset button (hold 3 s = hard reset)", cp(204, 765), (2.5, 2.5),
                  shape="round"))
front.append(feat("pwr", "button", "Main power button", cp(290, 1012), (5.6, 5.6), shape="round", colour="red"))
# right-hand I/O
front.append(bfeat(F, "usb1", "usb", "USB 3.0 Type-A (upper)", (1700, 430, 1735, 445), colour="blue"))
front.append(bfeat(F, "usb2", "usb", "USB 3.0 Type-A (lower)", (1700, 455, 1735, 470), colour="blue"))
front.append(bfeat(F, "vga", "video", "VGA (DE-15, vertical)", (1792, 432, 1815, 475), orient="vertical"))
front.append(bfeat(F, "service-tag", "label", "Service tag pull-out", (1660, 487, 1775, 496)))
fzones = [
    zone(F, "z-gpu", "zone", "GPU drawer (HGX B200, cold plates): vented front", (652, 58, 1848, 285)),
    zone(F, "z-mid", "io_zone", "Mid tray: 2x FHHL N-S slots + coolant hose exits", (652, 285, 1848, 400)),
    zone(F, "z-io", "io_zone", "Front I/O: control panel, M.2, 8x 2.5in NVMe, USB, VGA", (652, 400, 1848, 522)),
    zone(F, "z-drives", "drive_zone", "2.5in NVMe bays 0-7", (862, 405, 1640, 502)),
]

# ---- rear (p17 photo, camera slightly above): rear-face corners rectified linearly
R = Frame(W, H, (232, 213), (1622, 213), (240, 745), (1615, 745))
rear = []
psu = {1: (240, 575), 2: (582, 918), 3: (924, 1260), 4: (1266, 1605)}
inlet_x = {1: (252, 328), 2: (590, 666), 3: (930, 1006), 4: (1271, 1347)}
handle_x = {1: 555, 2: 897, 3: 1243, 4: 1585}
for n, (x0, x1) in psu.items():
    rear.append(bfeat(R, f"psu{n}", "psu", f"PWS{n}: 6600 W Titanium PSU", (x0, 218, x1, 470), psu_slot=n))
    for ab, (y0, y1) in (("A", (250, 338)), ("B", (355, 455))):
        rear.append(bfeat(R, f"psu{n}-inlet-{ab.lower()}", "power_inlet", f"PWS{n} AC inlet {ab} (C20)",
                          (inlet_x[n][0], y0, inlet_x[n][1], y1), connector="c20", port=f"PSU{n}-{ab}",
                          note="two stacked C20 inlets per PSU; upper = A assumed"))
    rear.append(bfeat(R, f"psu{n}-handle", "handle", f"PWS{n} release handle (red)",
                      (handle_x[n] - 11, 380, handle_x[n] + 11, 472), colour="red"))
# LP PCIe slots 1-8 (numbered right to left as seen from the rear; 1-4 CPU2 blue, 5-8 CPU1 red)
for n, (x0, x1) in zip(range(8, 0, -1), [(670, 715), (750, 795), (828, 873), (905, 952), (984, 1030),
                                         (1062, 1108), (1140, 1185), (1218, 1263)]):
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: PCIe 5.0 x16 LP (from PLX, GPU-attached NIC)",
                      (x0, 490, x1, 680), slot=n))
for i, x0 in enumerate([595, 1295]):
    rear.append(bfeat(R, f"blank{i + 1}", "other", "Unused slot filler", (x0, 495, x0 + 40, 680)))
rear.append(bfeat(R, "lan1", "port", "10GbE LAN1 RJ45 (Intel X710)", (518, 510, 558, 545), connector="rj45",
                  port="eth0", note="stacked pair; upper = LAN1 assumed"))
rear.append(bfeat(R, "lan2", "port", "10GbE LAN2 RJ45 (Intel X710)", (518, 552, 558, 587), connector="rj45",
                  port="eth1"))
rear.append(bfeat(R, "bmc", "port", "Dedicated IPMI/BMC 1GbE RJ45", (520, 610, 560, 645), connector="rj45", port="bmc"))
rear.append(bfeat(R, "handle-l", "handle", "LPIO drawer handle (left)", (430, 590, 460, 705), z_mm=20))
rear.append(bfeat(R, "handle-r", "handle", "LPIO drawer handle (right)", (1395, 590, 1425, 705), z_mm=20))
rzones = [
    zone(R, "z-psu", "psu_zone", "PSU bays PWS1-4 (4x 6600 W, 2+2)", (240, 218, 1605, 470)),
    zone(R, "z-lpio", "io_zone", "LPIO drawer: 8x LP PCIe 5.0 x16, LAN, IPMI", (420, 478, 1440, 740)),
]

src = source("2801", "1.0", URL, ["AS-4126GS-NBR-LCC", "AS-4126GS-NMR-LCC"])
spec = {
    "id": "supermicro-as-4126gs-nbr-lcc",
    "title": "Supermicro AS-4126GS-NBR-LCC (4U liquid, HGX B200, AMD)",
    "lod": 300,
    "lod_note": ("Front scaled from the rendered front view (MNL-2801 Fig 1-1, p15), rear rectified from the rear photo "
                 "(Fig 1-3, p17); control-panel LEDs/buttons placed with the Fig 1-2 drawing proportions. Every port, bay, "
                 "slot, PSU, inlet, button, LED and coolant hose exit at tol <= 5 mm. Assumptions (not tolerance): LAN1 "
                 "upper, inlet A upper, M.2 carrier height (partly hidden by callouts). QD couplings hang on the hoses, "
                 "only hose exits are positioned. The 5 system fans are internal (no rear fans in Fig 1-3)."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "published (datasheet / equipment YAML); scale reference for both faces"},
    "ears": {"w_mm": 17.6, "t_mm": 3, "tol_mm": 3, "note": "measured 47 px each side in Fig 1-1"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": src["key"], "ref": "MNL-2801 rev 1.0 p15 Figure 1-1 Front View (rendered photo 2500 x 679 px); "
                                                 "p16 Figure 1-2 Control Panel (drawing)",
                       "url": URL, "orthographic": True, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "body between ears 652..1848 px = 449 mm (published width)",
                       "check": (f"height 58..522 px = {464 / F.sx:.1f} mm vs 174 published (+0.1 mm); 2.5in carrier "
                                 f"{190 / F.sx:.1f} x {47 / F.sx:.1f} mm (SFF-8201 carrier ~70 x 17)")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "rectified-photo", "tol_mm": 4,
            "figure": {"src": src["key"], "ref": "MNL-2801 rev 1.0 p17 Figure 1-3 Rear View (photo 1645 x 789 px)",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear-face corners TL (232,213) TR (1622,213) BL (240,745) BR (1615,745) px = 449 x 174 mm",
                       "check": (f"x/y scale differ {abs(R.sx / R.sy - 1) * 100:.1f} %; PSU pitch {342 / R.sx:.1f} mm "
                                 "(same 6600 W PSU 110-112 mm in the 4U LCC / 8U siblings); RJ45 cage 12.9 mm")},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
