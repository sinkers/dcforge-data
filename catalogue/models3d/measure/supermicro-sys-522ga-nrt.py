"""Measurements for specs/supermicro-sys-522ga-nrt.yaml (writes the spec).

Source: Supermicro SYS-522GA-NRT User's Manual MNL-2769 rev 1.0a, chapter 1.2 'System Features':
Figure 1-1 Front View (p15, photo 2500 x 1420 px), Figure 1-3 Control Panel (p17, close-up 506 x 567 px),
Figure 1-4 Rear View (p19, photo 2500 x 1745 px, camera well above: vertical foreshortened ~7 %). Pixel positions
are in those embedded images (PyMuPDF extraction, zoomed grid overlays). Images are not stored here.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-522ga-nrt.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, source, write, zone  # noqa: E402

W, H, D = 438.0, 222.5, 786.1
URL = "https://www.supermicro.com/manuals/superserver/5U/MNL-2769.pdf"

# ---- front: body between the handle ears 116..2385 px, top 190 (fan-tray top edge), bottom 1302
F = Frame(W, H, (116, 190), (2385, 190), (116, 1302), (2385, 1302))
front = []
for n, (x0, x1) in enumerate([(145, 578), (590, 1023), (1035, 1468), (1480, 1913), (1925, 2360)], start=1):
    front.append(bfeat(F, f"fan{n}", "fan", f"Fan module {n} (2 hot-swap fans)", (x0, 195, x1, 615),
                       note="10 fans as 5 front modules; module numbering left to right assumed"))
for i in range(24):
    xc = 220 + 89.6 * i
    cpu = "CPU1" if i < 8 else ("CPU2" if i < 16 else "PLX")
    front.append(bfeat(F, f"bay{i}", "drive_bay", f"2.5in Gen5 NVMe bay {i} ({cpu})", (xc - 38, 885, xc + 38, 1275),
                       form="U.2", bay=i))
front.append(bfeat(F, "vent-mid", "vent", "Vented panel (GPU/PCIe air intake)", (135, 640, 2365, 835)))
front.append(bfeat(F, "service-tag", "label", "Pull-out service tag", (118, 1150, 135, 1230)))
# control panel on the left ear; LED rows from the Fig 1-3 close-up spacing (50 px there = 25 px here)
front.append(bfeat(F, "cp", "other", "Control panel (left ear)", (22, 1018, 100, 1300), on_ear=True))
front.append(bfeat(F, "pwr", "button", "Power button", (47, 1032, 73, 1058), shape="round", colour="red", on_ear=True))
front.append(bfeat(F, "reset", "button", "UID / BMC reset button", (56, 1074, 68, 1086), shape="round", on_ear=True))
for i, (id_, lab, col) in enumerate([("led-pwr", "Power LED", "green"), ("led-hdd", "Drive LED", "green"),
                                     ("led-nic1", "NIC (LAN1) LED", "green"), ("led-nic2", "NIC (LAN2) LED", "green"),
                                     ("led-info", "Information LED", "red"), ("led-pwrfail", "Power fail LED", "red")]):
    y = 1126 + 24.5 * i
    front.append(bfeat(F, id_, "led", lab, (80, y - 4, 94, y + 4), colour=col, on_ear=True))
front.append(bfeat(F, "handle-l", "handle", "Chassis handle (left)", (10, 195, 100, 670), on_ear=True, z_mm=30))
front.append(bfeat(F, "handle-r", "handle", "Chassis handle (right)", (2400, 195, 2490, 670), on_ear=True, z_mm=30))
fzones = [
    zone(F, "z-fans", "fan_zone", "Fan modules (10 fans)", (140, 195, 2365, 620)),
    zone(F, "z-drives", "drive_zone", "24x 2.5in NVMe bays", (175, 880, 2330, 1280)),
]

# ---- rear (rectified; strong vertical foreshortening)
R = Frame(W, H, (16, 278), (2496, 278), (38, 1424), (2474, 1424))
rear = []
slots = [(13, 118), (12, 234), (11, 452), (10, 681), (9, 905), (8, 1128), (7, 1245), (6, 1360), (5, 1477), (4, 1697),
         (3, 1927), (2, 2151), (1, 2378)]
for n, xc in slots:
    by = "CPU1 via PLX" if n <= 6 else ("CPU1 direct" if n == 7 else "CPU2 via PLX")
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: PCIe 5.0 x16 FHFL ({by})", (xc - 55, 294, xc + 55, 872),
                      slot=n, note="centred on the manual's callout; double-width GPUs cover the neighbouring bracket"))
psus = {8: (40, 940, 427, 1174), 4: (40, 1190, 427, 1416), 3: (460, 1190, 879, 1416),
        5: (2048, 940, 2460, 1174), 2: (1629, 1190, 2040, 1416), 1: (2048, 1190, 2460, 1416)}
inlets = {8: (266, 956, 403, 1142), 4: (266, 1210, 403, 1390), 3: (694, 1210, 839, 1390),
          5: (2274, 956, 2419, 1142), 2: (1847, 1210, 1992, 1390), 1: (2274, 1210, 2419, 1390)}
handles = {8: (411, 1077, 435, 1182), 4: (405, 1320, 430, 1416), 3: (855, 1320, 879, 1416),
           5: (2427, 1045, 2460, 1182), 2: (2000, 1300, 2024, 1416), 1: (2435, 1300, 2468, 1416)}
for n in sorted(psus):
    rear.append(bfeat(R, f"psu{n}", "psu", f"PSU{n} (hot-swap, redundant)", psus[n], psu_slot=n))
    rear.append(bfeat(R, f"psu{n}-inlet", "power_inlet", f"PSU{n} AC inlet", inlets[n],
                      note="one IEC inlet per PSU; type not stated in MNL-2769 (outline measured)"))
    rear.append(bfeat(R, f"psu{n}-handle", "handle", f"PSU{n} release handle", handles[n], colour="red"))
rear.append(bfeat(R, "psu-blank-l", "other", "Vented PSU-bay blank (above PSU3)", (460, 940, 879, 1174)))
rear.append(bfeat(R, "psu-blank-r", "other", "Vented PSU-bay blank (above PSU2)", (1613, 940, 2040, 1174)))
rear.append(bfeat(R, "vent-io", "vent", "Vented I/O-tray cover", (900, 940, 1560, 1170)))
rear.append(bfeat(R, "lan1", "port", "LAN port 1 (10GbE RJ45)", (944, 1182, 1008, 1247), connector="rj45", port="eth0"))
rear.append(bfeat(R, "lan2", "port", "LAN port 2 (10GbE RJ45)", (1024, 1182, 1081, 1247), connector="rj45", port="eth1"))
rear.append(bfeat(R, "usb1", "usb", "USB 3.0 Type-A (left)", (948, 1287, 977, 1376), orient="vertical", colour="blue"))
rear.append(bfeat(R, "usb2", "usb", "USB 3.0 Type-A (right)", (997, 1287, 1026, 1376), orient="vertical", colour="blue"))
rear.append(bfeat(R, "bmc", "port", "BMC LAN port (RJ45)", (1040, 1287, 1097, 1368), connector="rj45",
                  note="equipment YAML lists no bmc interface; not linked"))
rear.append(bfeat(R, "com", "serial", "COM port (optional, DB9)", (1185, 1206, 1290, 1255)))
rear.append(bfeat(R, "vga", "video", "VGA port", (1411, 1215, 1492, 1279)))
rear.append(bfeat(R, "aiom", "ocp_slot", "A1: AIOM (OCP 3.0) PCIe 5.0 slot (CPU2)", (1134, 1303, 1548, 1406), slot="A1"))
rzones = [
    zone(R, "z-pcie", "io_zone", "PCIe slots 1-13 (FHFL)", (30, 285, 2480, 880)),
    zone(R, "z-psu-l", "psu_zone", "PSU8, PSU4, PSU3", (40, 935, 880, 1420)),
    zone(R, "z-io", "io_zone", "LAN, USB, BMC, COM, VGA, AIOM", (900, 1175, 1560, 1415)),
    zone(R, "z-psu-r", "psu_zone", "PSU2, PSU1, PSU5", (1610, 935, 2470, 1420)),
]

src = source("2769", "1.0a", URL, ["SYS-522GA-NRT"])
spec = {
    "id": "supermicro-sys-522ga-nrt",
    "title": "Supermicro SYS-522GA-NRT (5U air, up to 10 PCIe GPU, Intel Xeon 6900)",
    "lod": 300,
    "lod_note": ("Front scaled from the Fig 1-1 photo (MNL-2769 p15), control panel from Fig 1-3 (p17), rear rectified "
                 "from the Fig 1-4 photo (p19, camera well above, vertical foreshortening corrected per axis). Every "
                 "fan module, bay, slot, PSU, inlet, port, LED and button positioned at tol 4-5 mm. PSU labels as in "
                 "the figure (PSU1-5, PSU8; two vented blanks). Assumed: fan-module numbering. PSU inlet type not "
                 "published and the equipment YAML has no power_ports/bmc interface, so those are not linked."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "equipment YAML (datasheet); scale reference"},
    "ears": {"w_mm": 22, "t_mm": 3, "tol_mm": 5, "note": "handle ears ~90 px; clamped to the EIA panel width"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 4,
            "figure": {"src": src["key"], "ref": "MNL-2769 rev 1.0a p15 Figure 1-1 Front View (photo 2500 x 1420 px); "
                                                 "p17 Figure 1-3 Control Panel",
                       "url": URL, "orthographic": True, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "body between ears 116..2385 px = 438 mm; height 190..1302 px = 222.5 mm",
                       "check": (f"x {F.sx:.2f} vs y {F.sy:.2f} px/mm (3.5 %, camera slightly above); drive pitch "
                                 f"{89.6 / F.sx:.1f} mm (2.5in carrier ~17); fan module {433 / F.sx:.0f} mm")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "rectified-photo", "tol_mm": 5,
            "figure": {"src": src["key"], "ref": "MNL-2769 rev 1.0a p19 Figure 1-4 Rear View (photo 2500 x 1745 px)",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear corners TL (16,278) TR (2496,278) BL (38,1424) BR (2474,1424) = 438 x 222.5 mm",
                       "check": (f"x {R.sx:.2f} vs y {R.sy:.2f} px/mm (foreshortened); double-width slot pitch "
                                 f"{224 / R.sx:.1f} mm (2 x 20.32 = 40.6); RJ45 {60 / R.sx:.1f} mm wide")},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
