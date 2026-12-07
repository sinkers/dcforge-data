"""Measurements for specs/supermicro-ars-121gl-nbo.yaml (writes the spec).

Source: Supermicro ARS-121GL-NBO-LCC User's Manual MNL-2846 rev 1.0, chapter 1.2 'System Features':
Figure 1-1 Front View (p9), Figure 1-5 Front I/O Panel (p11), Figure 1-7 Rear View (p13). The embedded images are
CMYK, so the figure areas were rendered from the page at 300 dpi (PyMuPDF clip: p9 72,196.3-538.2,274.3 pt ->
1943 x 326 px; p13 72,113.8-540,194.1 pt -> 1950 x 335 px); pixel positions are in those renders. Not stored here.
(index.json also maps MNL-2508 to ARS-121GL-NBO-LCC, but MNL-2508 rev 1.1b is the SYS-121H-TNR manual: not used.)

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-ars-121gl-nbo.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, source, write, zone  # noqa: E402

W, H, D = 438.4, 43.6, 766.0
URL = "https://www.supermicro.com/manuals/superserver/1U/MNL-2846.pdf"

# ---- front (photo from slightly above; face 31..1914 x 112..302 px)
F = Frame(W, H, (31, 112), (1914, 112), (31, 302), (1914, 302))
front = []
for side, (rj, leds, q1, q2, o1, o2) in {
        "l": ((150, 134, 215, 180), (240, 266), (292, 377), (385, 473), (104, 212), (300, 404)),
        "r": ((1441, 139, 1514, 185), (1532, 1555), (1586, 1682), (1686, 1782), (1400, 1509), (1595, 1705))}.items():
    pos = "left" if side == "l" else "right"
    front.append(bfeat(F, f"bf3{side}-mgmt", "port", f"BlueField-3 DPU ({pos}) 1GbE OOB RJ45", rj, connector="rj45"))
    for k, x in enumerate(leds):
        front.append(bfeat(F, f"bf3{side}-led{k + 1}", "led", f"BlueField-3 ({pos}) {'LAN' if k == 0 else 'BF-3'} LED",
                           (x - 7, 163, x + 7, 177), shape="round", colour="green"))
    for k, (x0, x1) in enumerate((q1, q2)):
        front.append(bfeat(F, f"bf3{side}-q{k + 1}", "port", f"BlueField-3 ({pos}) 400G QSFP112 port {k + 1}",
                           (x0, 142, x1, 185), connector="qsfp112"))
    for k, (x0, x1) in enumerate((o1, o2)):
        front.append(bfeat(F, f"cx7{side}-{k + 1}", "port", f"ConnectX-7 OSFP card ({pos}) 400G OSFP port {k + 1}",
                           (x0, 228, x1, 276), connector="osfp"))
front.append(bfeat(F, "lan1g", "port", "1GbE LAN port (NIC card)", (469, 226, 550, 280), connector="rj45"))
for i in range(8):
    x0 = 615 + 68 * i
    front.append(bfeat(F, f"bay{i}", "drive_bay", f"E1.S PCIe 5.0 hot-swap bay {i}", (x0 + 2, 118, x0 + 66, 298),
                       form="E1.S", bay=i))
front.append(bfeat(F, "io", "other", "Front I/O panel", (1168, 116, 1318, 303)))
front.append(bfeat(F, "pwr", "button", "Power button", (1188, 159, 1202, 173), shape="round"))
front.append(bfeat(F, "led-uid", "led", "UID LED", (1233, 159, 1247, 173), shape="round", colour="blue"))
front.append(bfeat(F, "reset", "button", "BMC reset button", (1276, 159, 1290, 173), shape="round"))
front.append(bfeat(F, "bmc", "port", "Dedicated BMC LAN RJ45", (1182, 180, 1255, 225), connector="rj45"))
front.append(bfeat(F, "led-bmc1", "led", "BMC LAN LED (left)", (1182, 182, 1190, 188), colour="green"))
front.append(bfeat(F, "led-bmc2", "led", "BMC LAN LED (right)", (1241, 182, 1249, 188), colour="amber"))
front.append(bfeat(F, "usb", "usb", "USB 3.0 Type-A", (1182, 239, 1250, 262), colour="blue"))
front.append(bfeat(F, "microusb", "usb", "Micro USB", (1264, 180, 1305, 194)))
front.append(bfeat(F, "led-nvl", "led", "NVLink LED", (1289, 206, 1301, 218), shape="round"))
front.append(bfeat(F, "led-fault", "led", "System fault LED", (1289, 224, 1301, 236), shape="round", colour="red"))
front.append(bfeat(F, "minidp", "video", "Mini DisplayPort", (1268, 244, 1295, 266)))
fzones = [
    zone(F, "z-net-l", "io_zone", "BlueField-3 (upper) + CX-7 OSFP card and 1G NIC (lower), left", (40, 118, 570, 300)),
    zone(F, "z-drives", "drive_zone", "E1.S bays 0-7", (615, 116, 1160, 300)),
    zone(F, "z-net-r", "io_zone", "BlueField-3 (upper) + CX-7 OSFP card (lower), right", (1330, 118, 1905, 300)),
]

# ---- rear (face 45..1900 x 106..290 px)
R = Frame(W, H, (45, 106), (1900, 106), (45, 290), (1900, 290))
rear = []
for side, xc in (("l", 95), ("r", 1849)):
    rear.append(bfeat(R, f"lq-{side}", "liquid_connector",
                      f"Liquid cooling connection ({'left' if side == 'l' else 'right'})", (xc - 45, 138, xc + 45, 228),
                      shape="round", note="blind-mate QD to the rack manifold; supply/return and QD type not stated in MNL-2846"))
for n, (x0, x1) in enumerate([(237, 500), (553, 805), (1138, 1402), (1454, 1723)], start=1):
    rear.append(bfeat(R, f"nvlink{n}", "port", f"NVLink spine connection {n} (2 cable-cartridge connectors)",
                      (x0, 204, x1, 267)))
rear.append(bfeat(R, "busbar", "power_inlet", "48 VDC busbar connection", (924, 135, 1033, 280),
                  note="blind-mate busbar clip"))
rzones = [zone(R, "z-nvl", "io_zone", "NVLink connections 1-4 + busbar", (230, 120, 1730, 285))]

src = source("2846", "1.0", URL, ["ARS-121GL-NBO-LCC"])
spec = {
    "id": "supermicro-ars-121gl-nbo",
    "title": "Supermicro ARS-121GL-NBO(-LCC) (1U GB200 NVL72 compute tray)",
    "lod": 300,
    "lod_note": ("Front and rear scaled from MNL-2846 Fig 1-1 (p9) and Fig 1-7 (p13), front I/O from Fig 1-5 (p11); "
                 "rendered from the page at 300 dpi. Every port, bay, button, LED, liquid and busbar connection at "
                 "tol 4 mm (photos taken from slightly above; height scale checked against 43.6 mm). Fans are internal "
                 "(8x 40 mm, not on a face). Equipment YAML has no interfaces/liquid_ports, so nothing is linked."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "equipment YAML; scale reference"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 4,
            "figure": {"src": src["key"], "ref": "MNL-2846 rev 1.0 p9 Figure 1-1 System: Front View; p11 Figure 1-5 Front I/O Panel",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "front face 31..1914 px = 438.4 mm (300 dpi page render)",
                       "check": (f"height 112..302 px = {190 / F.sx:.1f} mm vs 43.6; E1.S pitch {68 / F.sx:.1f} mm "
                                 f"(15 mm carrier + wall); OSFP cage {108 / F.sx:.1f} mm wide incl. bezel")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 4,
            "figure": {"src": src["key"], "ref": "MNL-2846 rev 1.0 p13 Figure 1-7 System: Rear View",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear face 45..1900 px = 438.4 mm; 106..290 px = 43.6 mm",
                       "check": f"x {R.sx:.2f} vs y {R.sy:.2f} px/mm; NVLink pair pitch symmetric about the busbar (+/- 2 mm)"},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
