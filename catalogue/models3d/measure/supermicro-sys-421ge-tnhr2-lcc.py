"""Measurements for specs/supermicro-sys-421ge-tnhr2-lcc.yaml (writes the spec).

Source: Supermicro SYS-421GE-TNHR2-LCC User's Manual MNL-2673 rev 1.0b, chapter 1.2 'System Features':
Figure 1-1 Front View (p10, photo 1954 x 1079 px, straight-on), Figure 1-2 Control Panel (p11, vector drawing),
Figure 1-3 Rear View (p13, photo 1939 x 804 px, straight-on), Figure 1-4 I/O panel detail (p14, photo 1591 x 324 px).
Pixel positions are in those embedded images (PyMuPDF extraction, read off zoomed grid overlays); images not stored.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-421ge-tnhr2-lcc.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, feat, source, write, zone  # noqa: E402

W, H, D = 449.0, 174.0, 895.35
URL = "https://www.supermicro.com/manuals/superserver/4U/MNL-2673.pdf"

# ---- front (p10): body between the ears x 143..1826 px, top 38, bottom 688; ears 80..143 / 1826..1890
F = Frame(W, H, (143, 38), (1826, 38), (143, 688), (1826, 688))
front = []
# coolant hose exits: 6 manifold plates (4 on the GPU tray, 2 on the CPU tray), each with a red-marked (left) and a
# blue-marked (right) grommet; hoses end in QD couplings hanging 100-450 mm lower (not positioned)
plates = [("gpu", 1, (445, 515), 202), ("gpu", 2, (762, 838), 202), ("gpu", 3, (1120, 1196), 202),
          ("gpu", 4, (1445, 1520), 202), ("cpu", 1, (620, 692), 553), ("cpu", 2, (1266, 1338), 553)]
for tray, n, (xr, xb), py in plates:
    for px, col in ((xr, "red"), (xb, "blue")):
        front.append(bfeat(F, f"lq-{tray}{n}-{col}", "liquid_connector",
                           f"{tray.upper()}-tray coolant hose exit, plate {n} ({col} triangle)",
                           (px - 32, py - 32, px + 32, py + 32), shape="round", z_mm=40, colour=col,
                           note="hose through a grommet in a manifold plate, ending in a QD coupling for the rack "
                                "manifold (red/blue marks; supply/return not stated in MNL-2673)"))
    front.append(bfeat(F, f"plate-{tray}{n}", "other", f"{tray.upper()}-tray manifold plate {n}",
                       (xr - 90, py - 110, xb + 90, py + 40)))
# 2.5in NVMe/SATA bays 0-3 (left group) and 4-7 (right group), numbered left to right (Fig 1-1 callouts)
for n, (x0, x1) in enumerate([(171, 238), (242, 308), (312, 377), (382, 445),
                              (1501, 1571), (1578, 1641), (1648, 1711), (1717, 1782)]):
    front.append(bfeat(F, f"bay{n}", "drive_bay", f"2.5in NVMe/SATA hot-swap bay {n}", (x0, 374, x1, 674),
                       form="U.2", bay=n))
front.append(bfeat(F, "service-tag", "label", "Service tag pull-out", (1285, 652, 1440, 668)))
# control panel on the left rack ear (photo), LED order from the Fig 1-2 drawing
front.append(bfeat(F, "cp", "other", "Control panel (on left ear)", (83, 210, 136, 405), on_ear=True))
front.append(bfeat(F, "pwr", "button", "Power button", (98, 219, 122, 243), shape="round", colour="red", on_ear=True))
front.append(bfeat(F, "led-uid", "led", "Universal Information (UID) LED", (106, 254, 114, 262), shape="round",
                   colour="blue", on_ear=True))
for i, (id_, lab, col) in enumerate([("led-pwr", "Power LED", "green"), ("led-hdd", "Drive activity LED", "green"),
                                     ("led-nic1", "NIC1 LED", "green"), ("led-nic2", "NIC2 LED", "green"),
                                     ("led-info", "Information LED", "red"), ("led-pwrfail", "Power fail LED", "red")]):
    y = 290 + 20 * i
    front.append(bfeat(F, id_, "led", lab, (121, y - 3, 131, y + 3), colour=col, on_ear=True))
fzones = [
    zone(F, "z-gpu", "zone", "GPU tray (HGX H100/H200, cold plates): vented front, 4 manifold plates", (143, 38, 1826, 345)),
    zone(F, "z-cpu", "zone", "CPU tray: 8 drive bays, 2 manifold plates, vented centre", (143, 345, 1826, 688)),
    zone(F, "z-drives-l", "drive_zone", "Bays 0-3", (171, 374, 445, 674)),
    zone(F, "z-drives-r", "drive_zone", "Bays 4-7", (1501, 374, 1782, 674)),
]

# ---- rear (p13): body x 108..1848, y 97..768
R = Frame(W, H, (108, 97), (1848, 97), (108, 768), (1848, 768))
rear = []
psu = {1: (115, 548), 2: (553, 973), 3: (978, 1398), 4: (1403, 1830)}
inlet = {1: (130, 230), 2: (558, 655), 3: (982, 1080), 4: (1408, 1502)}
handle = {1: 518, 2: 943, 3: 1370, 4: 1795}
for n, (x0, x1) in psu.items():
    rear.append(bfeat(R, f"psu{n}", "psu", f"PWS{n}: 5250 W Titanium PSU", (x0, 100, x1, 415), psu_slot=n))
    for ab, (y0, y1) in (("A", (135, 260)), ("B", (275, 400))):
        rear.append(bfeat(R, f"psu{n}-inlet-{ab.lower()}", "power_inlet", f"PWS{n} AC inlet {ab} (C20)",
                          (inlet[n][0], y0, inlet[n][1], y1), connector="c20", port=f"PSU{n}-{ab}",
                          note="two stacked C20 inlets per PSU; upper = A assumed"))
    rear.append(bfeat(R, f"psu{n}-handle", "handle", f"PWS{n} release handle (red)",
                      (handle[n] - 10, 315, handle[n] + 10, 418), colour="red"))
    rear.append(bfeat(R, f"psu{n}-led", "led", f"PWS{n} status LED", (inlet[n][0] + 35, 120, inlet[n][0] + 50, 132),
                      colour="green", note="green solid = on, amber = fault (MNL-2673 p14)"))
for n, (x0, x1) in zip(range(8, 0, -1), [(685, 740), (765, 818), (840, 895), (918, 975), (995, 1052),
                                         (1075, 1130), (1150, 1208), (1230, 1285)]):
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: PCIe 5.0 x16 LP (from PLX, GPU-linked NIC)",
                      (x0, 455, x1, 700), slot=n))
for n, box, opt in [(9, (200, 450, 620, 530), " (optional)"), (10, (200, 600, 620, 668), " (optional)"),
                    (11, (1325, 450, 1765, 530), ""), (12, (1325, 595, 1765, 665), "")]:
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: PCIe 5.0 x16 FHHL{opt}", box, slot=n))
# I/O panel (positions from Fig 1-3, detail proportions from Fig 1-4)
rear.append(bfeat(R, "bmc", "port", "Dedicated LAN/IPMI RJ45", (235, 690, 305, 735), connector="rj45", port="bmc"))
rear.append(bfeat(R, "usb1", "usb", "USB 3.0 Type-A (upper)", (315, 681, 366, 700), colour="blue"))
rear.append(bfeat(R, "usb2", "usb", "USB 3.0 Type-A (lower)", (315, 716, 366, 735), colour="blue"))
rear.append(bfeat(R, "vga", "video", "VGA (DE-15)", (415, 693, 476, 727)))
rear.append(bfeat(R, "uid", "button", "UID switch", (218, 719, 229, 727), shape="obround"))
rear.append(bfeat(R, "led-uid-rear", "led", "Rear UID LED", (208, 720, 214, 728), shape="round", colour="blue"))
rear.append(bfeat(R, "handle-l", "handle", "Rear tray handle (left)", (110, 470, 140, 625), z_mm=20))
rear.append(bfeat(R, "handle-r", "handle", "Rear tray handle (right)", (1812, 470, 1846, 625), z_mm=20))
rzones = [
    zone(R, "z-psu", "psu_zone", "PSU bays PWS1-4 (4x 5250 W, 2+2)", (115, 100, 1830, 415)),
    zone(R, "z-pcie", "io_zone", "Expansion: 8x LP (1-8), 4x FHHL (9-12), I/O panel", (190, 440, 1775, 750)),
]

src = source("2673", "1.0b", URL, ["SYS-421GE-TNHR2-LCC"])
spec = {
    "id": "supermicro-sys-421ge-tnhr2-lcc",
    "title": "Supermicro SYS-421GE-TNHR2-LCC (4U liquid, HGX H100/H200, Intel)",
    "lod": 300,
    "lod_note": ("Front and rear scaled from the straight-on photos in MNL-2673 Fig 1-1 (p10) and Fig 1-3 (p13); "
                 "control panel (on the left ear) LED order from Fig 1-2 (p11), I/O panel from Fig 1-4 (p14). Every "
                 "port, bay, slot, PSU, inlet, LED, button and coolant hose exit at tol <= 4 mm. QD couplings hang on "
                 "hoses (not positioned). Fig 1-3/1-4 show only one LAN/IPMI RJ45 at the rear: the equipment YAML's "
                 "eth0/eth1 (X710 10GbE) are not on either face in the manual, so they are not placed. Assumed: inlet "
                 "A upper. System fans are internal."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "published (datasheet / equipment YAML); scale reference"},
    "ears": {"w_mm": 16.8, "t_mm": 3, "tol_mm": 3, "note": "measured ~63 px = 16.8 mm in Fig 1-1; carries the control panel"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": src["key"], "ref": "MNL-2673 rev 1.0b p10 Figure 1-1 Front View (photo 1954 x 1079 px); "
                                                 "p11 Figure 1-2 Control Panel",
                       "url": URL, "orthographic": True, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "body between ears 143..1826 px = 449 mm",
                       "check": (f"height 38..688 px = {650 / F.sx:.1f} mm vs 174 (-0.6 %); drive carrier "
                                 f"{67 / F.sx:.1f} mm wide (2.5in vertical carrier ~17-18)")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": src["key"], "ref": "MNL-2673 rev 1.0b p13 Figure 1-3 Rear View (photo 1939 x 804 px); "
                                                 "p14 Figure 1-4 I/O panel",
                       "url": URL, "orthographic": True, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear body 108..1848 px = 449 mm",
                       "check": (f"height 97..768 px = {671 / R.sx:.1f} mm vs 174; LP slot pitch {78.0 / R.sx:.1f} mm "
                                 "(PCIe 20.32); PSU pitch 110 mm")},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
