"""Measurements for specs/supermicro-sys-822gs-nbrt.yaml (writes the spec).

Source: Supermicro SYS-822GS-NBRT User's Manual MNL-2878 rev 1.00 (index.json lists it under SYS-822GS-NB3RT, but
its title page and figures are SYS-822GS-NBRT), chapter 1.2: Figure 1-1 Front View (p15, photo 2500 x 1541 px),
Figure 1-2 Control Panel (p17, drawing), Figure 1-3 Rear View (p19, photo 2500 x 1612 px). Both photos are taken
from slightly above, so faces are rectified per axis. Front I/O band read from zoomed grids in native px; the
large items (drawer, fans, PSUs) were read on a 0.98x / 0.95x preview and are scaled back (DF, DR). Images not stored.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-822gs-nbrt.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, feat, source, write, zone  # noqa: E402

W, H, D = 449.0, 356.0, 950.0
URL = "https://www.supermicro.com/manuals/superserver/8U/MNL-2878.pdf"
DF, DR = 1.02, 1.05        # preview -> native px for the front / rear photo


def s(box, k):
    return tuple(v * k for v in box)


# ---- front
F = Frame(W, H, (383, 100), (1905, 100), (383, 1290), (1905, 1290))
front = []
front.append(bfeat(F, "pcie9", "pcie_slot", "Slot 9: PCIe 5.0 x16 FHHL (CPU1)", (426, 992, 847, 1097), slot=9))
front.append(bfeat(F, "pcie10", "pcie_slot", "Slot 10: PCIe 5.0 x16 FHHL (CPU2; NIC fitted in Fig 1-1)",
                   (1445, 992, 1877, 1097), slot=10, note="card ports not modelled"))
for n, (x0, x1) in enumerate([(432, 458), (816, 842), (1450, 1476), (1840, 1866)], start=1):
    front.append(bfeat(F, f"pcie-latch{n}", "latch", "FHHL carrier release tab", (x0, 1028, x1, 1070)))
for n, (x0, x1) in enumerate([(884, 932), (953, 1000), (1021, 1068), (1089, 1137), (1151, 1198), (1219, 1266),
                              (1287, 1335), (1356, 1403)], start=1):
    cpu = "CPU1" if n <= 4 else "CPU2"
    front.append(bfeat(F, f"pcie{n}", "pcie_slot", f"Slot {n}: PCIe 5.0 x16 LP (from PLX, GPU-linked NIC; {cpu})",
                       (x0, 1002, x1, 1223), slot=n))
for n, xc in enumerate([647, 700, 758, 811, 1477, 1529, 1587, 1640]):
    front.append(bfeat(F, f"bay{n}", "drive_bay", f"E1.S NVMe hot-swap bay {n}", (xc - 26, 1139, xc + 26, 1265),
                       form="E1.S", bay=n))
for n, (x0, x1) in ((8, (505, 547)), (9, (563, 605))):
    front.append(bfeat(F, f"m2-{n}", "drive_bay", f"M.2 NVMe hot-swap bay {n}", (x0, 1135, x1, 1250), form="M.2",
                       bay=n, note="carriers partly hidden behind the callouts; left = 8 assumed"))
# control panel: bezel measured; elements placed with the Fig 1-2 drawing offsets scaled to the photo
# (power button -> UID button 248 drawing px = 24 photo px)
front.append(bfeat(F, "cp", "other", "Control panel", (442, 1128, 489, 1240)))
k = 24 / 248.0
P = (463, 1165)
for id_, lab, dx, dy, kind, col, wh in [
        ("pwr", "Power button", 0, 0, "button", "red", (230, 230)),
        ("uid", "UID button", 0, 248, "button", None, (80, 80)),
        ("led-pwr", "Power LED", -159, 0, "led", "green", (64, 48)),
        ("led-nic2", "NIC2 LED", -159, 248, "led", "green", (64, 48)),
        ("led-nic1", "NIC1 LED", 159, 248, "led", "green", (64, 48)),
        ("led-pwrfail", "Power fail LED", -159, 496, "led", "red", (64, 48)),
        ("led-info", "Information LED", 159, 496, "led", "red", (64, 48))]:
    x, y = P[0] + dx * k, P[1] + dy * k
    front.append(bfeat(F, id_, kind, lab, (x - wh[0] * k / 2, y - wh[1] * k / 2, x + wh[0] * k / 2, y + wh[1] * k / 2),
                       colour=col, shape="round" if kind == "button" else None))
front.append(bfeat(F, "usb2", "usb", "USB 2.0 Type-A", (1682, 1144, 1729, 1165)))
front.append(bfeat(F, "minidp", "video", "Mini DisplayPort", (1703, 1176, 1729, 1207)))
front.append(bfeat(F, "usb3", "usb", "USB 3.0 Type-A (blue)", (1682, 1232, 1729, 1253), colour="blue"))
front.append(bfeat(F, "lan1", "port", "10GbE LAN1 RJ45", (1745, 1149, 1787, 1192), connector="rj45", port="eth0",
                   note="stacked pair; upper = LAN1 assumed"))
front.append(bfeat(F, "lan2", "port", "10GbE LAN2 RJ45", (1745, 1202, 1787, 1239), connector="rj45", port="eth1"))
front.append(bfeat(F, "bmc", "port", "Dedicated IPMI RJ45", (1803, 1207, 1850, 1244), connector="rj45", port="bmc"))
front.append(bfeat(F, "handle-l", "handle", "GPU drawer handle (left)", s((310, 600, 385, 940), DF), on_ear=True, z_mm=30))
front.append(bfeat(F, "handle-r", "handle", "GPU drawer handle (right)", s((1870, 600, 1935, 940), DF), on_ear=True, z_mm=30))
fzones = [
    zone(F, "z-gpu", "zone", "GPU drawer (HGX B200, air): vented front", s((380, 122, 1860, 945), DF)),
    zone(F, "z-io", "io_zone", "Motherboard tray: 2x FHHL, 8x LP, 8x E1.S, 2x M.2, CP, USB, mDP, LAN, IPMI",
         (400, 980, 1880, 1270)),
]

# ---- rear (preview coordinates x DR)
R = Frame(W, H, (548, 134), (2186, 134), (572, 1386), (2168, 1386))
rear = []
cols = [(550, 850), (855, 1150), (1158, 1452), (1458, 1755), (1760, 2058)]
n = 1
for (y0, y1) in [(130, 415), (437, 722)]:
    for (x0, x1) in cols:
        rear.append(bfeat(R, f"fan{n}", "fan", f"Hot-swap fan module {n}", s((x0, y0, x1, y1), DR),
                          note="fan numbering (row by row, left to right) assumed; Fig 1-3 labels the group only"))
        n += 1
for (x0, x1) in [(925, 1295), (1310, 1680)]:
    rear.append(bfeat(R, f"fan{n}", "fan", f"Hot-swap fan module {n} (PSU-row)", s((x0, 1035, x1, 1310), DR),
                      note="fan numbering assumed"))
    n += 1
psus = [(535, 745, 910, 1030), (918, 745, 1295, 1030), (1305, 745, 1682, 1030), (1690, 745, 2065, 1030),
        (545, 1035, 912, 1315), (1690, 1035, 2065, 1315)]
for i, (x0, y0, x1, y1) in enumerate(psus, start=1):
    rear.append(bfeat(R, f"psu{i}", "psu", f"PSU {i}: 6600 W Titanium", s((x0, y0, x1, y1), DR), psu_slot=i,
                      note="PSU numbering (top row left to right, then bottom) assumed; Fig 1-3 labels the group only"))
    ys = [(y0 + 30, y0 + 145), (y0 + 155, y0 + 270)]
    for ab, (a, b) in zip("AB", ys):
        rear.append(bfeat(R, f"psu{i}-inlet-{ab.lower()}", "power_inlet", f"PSU {i} AC inlet {ab} (C20)",
                          s((x0 + 12, a, x0 + 92, b), DR), connector="c20", port=f"PSU{i}-{ab}",
                          note="two stacked inlets per PSU; upper = A assumed"))
    rear.append(bfeat(R, f"psu{i}-handle", "handle", f"PSU {i} release handle (red)", s((x1 - 35, y1 - 95, x1 - 10, y1 + 5), DR),
                      colour="red"))
rzones = [
    zone(R, "z-fans", "fan_zone", "Fan modules 1-10", s((550, 130, 2058, 722), DR)),
    zone(R, "z-psu", "psu_zone", "PSU 1-6 (6600 W) + fans 11-12", s((535, 745, 2065, 1315), DR)),
]

src = source("2878", "1.00", URL, ["SYS-822GS-NBRT"])
spec = {
    "id": "supermicro-sys-822gs-nbrt",
    "title": "Supermicro SYS-822GS-NBRT (8U air, HGX B200, Intel Xeon 6700)",
    "lod": 300,
    "lod_note": ("Front and rear rectified from MNL-2878 Fig 1-1 (p15) and Fig 1-3 (p19) photos (camera slightly above), "
                 "control panel from Fig 1-2 (p17). Every slot, bay, port, PSU, inlet, fan, button and LED positioned at "
                 "tol 4-5 mm. Assumed (not tolerance): fan and PSU numbering (figure labels groups only), LAN1 upper, "
                 "inlet A upper, M.2 8/9 order. NIC in slot 10 not modelled."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "equipment YAML (datasheet); scale reference"},
    "ears": {"w_mm": 17, "t_mm": 3, "tol_mm": 5, "note": "clamped to the EIA panel width"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "rectified-photo", "tol_mm": 4,
            "figure": {"src": src["key"], "ref": "MNL-2878 rev 1.00 p15 Figure 1-1 Front View (photo 2500 x 1541 px); p17 Figure 1-2",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "body between ears 383..1905 px = 449 mm; 100..1290 px = 356 mm",
                       "check": (f"x {F.sx:.2f} vs y {F.sy:.2f} px/mm; LP slot pitch {68 / F.sx:.1f} mm (20.32); "
                                 f"E1.S carrier {52 / F.sx:.1f} mm (15)")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "rectified-photo", "tol_mm": 5,
            "figure": {"src": src["key"], "ref": "MNL-2878 rev 1.00 p19 Figure 1-3 Rear View (photo 2500 x 1612 px)",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear corners TL (548,134) TR (2186,134) BL (572,1386) BR (2168,1386) = 449 x 356 mm",
                       "check": (f"x {R.sx:.2f} vs y {R.sy:.2f} px/mm; PSU pitch {387 * DR / R.sx:.1f} mm "
                                 "(6600 W PSU 110-112 mm in the 8U NB3RT sibling); fan module ~86 mm")},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
