"""Measurements for specs/supermicro-as-5126gs-tnrt.yaml (writes the spec).

Source: Supermicro AS-5126GS-TNRT/TNRT2 User's Manual MNL-2767 rev 1.0c, chapter 1.2 'System Features':
Figure 1-1 AS-5126GS-TNRT Front View (p15, photo 2500 x 1879 px, camera slightly above), Figure 1-4 Control Panel
(p19, close-up), Figure 1-5 AS-5126GS-TNRT Rear View (p21, straight-on photo 2500 x 1333 px; PSU names from the
page's callouts). Pixel positions are in those embedded images (PyMuPDF extraction, zoomed grid overlays). Images
are not stored here.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-as-5126gs-tnrt.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, source, write, zone  # noqa: E402

W, H, D = 438.0, 222.5, 786.1
URL = "https://www.supermicro.com/manuals/superserver/5U/MNL-2767.pdf"

# ---- front
F = Frame(W, H, (147, 402), (2358, 402), (147, 1480), (2358, 1480))
front = []
for n, (x0, x1) in enumerate([(158, 588), (593, 1028), (1034, 1469), (1475, 1910), (1910, 2350)], start=1):
    front.append(bfeat(F, f"fan{n}", "fan", f"Heavy-duty fan module {n}", (x0, 405, x1, 785),
                       note="module numbering left to right assumed"))
front.append(bfeat(F, "vent-mid", "vent", "Vented panel (GPU air intake)", (160, 797, 2345, 1051)))
for i in range(24):
    xc = 243 + 87.7 * i
    if i <= 3:
        lab, form = f"2.5in NVMe hot-swap bay {i}", "U.2"
    elif i in (20, 21):
        lab, form = f"2.5in SATA hot-swap bay {i}", "2.5in SATA"
    else:
        lab, form = f"2.5in bay {i} (blank tray on TNRT; 8-15 NVMe on TNRT2)", "2.5in"
    front.append(bfeat(F, f"bay{i}", "drive_bay", lab, (xc - 37, 1074, xc + 37, 1463), form=form, bay=i))
front.append(bfeat(F, "service-tag", "label", "Pull-out service/asset tag (BMC password)", (165, 1190, 190, 1420)))
front.append(bfeat(F, "cp", "other", "Control panel (left ear)", (48, 1215, 125, 1478), on_ear=True))
front.append(bfeat(F, "pwr", "button", "Power button", (64, 1227, 90, 1253), shape="round", colour="red", on_ear=True))
front.append(bfeat(F, "reset", "button", "Reset / UID button", (71, 1267, 83, 1279), shape="round", on_ear=True))
for i, (id_, lab, col) in enumerate([("led-pwr", "Power LED", "green"), ("led-hdd", "Drive activity LED", "green"),
                                     ("led-nic1", "NIC (LAN1) LED", "green"), ("led-nic2", "NIC (LAN2) LED", "green"),
                                     ("led-info", "Information LED", "red"), ("led-pwrfail", "Power fail LED", "red")]):
    y = 1318 + 28.8 * i
    front.append(bfeat(F, id_, "led", lab, (92, y - 3, 110, y + 3), colour=col, on_ear=True))
front.append(bfeat(F, "handle-l", "handle", "Hand grip (left)", (42, 400, 140, 850), on_ear=True, z_mm=30))
front.append(bfeat(F, "handle-r", "handle", "Hand grip (right)", (2365, 400, 2470, 850), on_ear=True, z_mm=30))
fzones = [
    zone(F, "z-fans", "fan_zone", "Front fan modules 1-5", (155, 402, 2355, 790)),
    zone(F, "z-drives", "drive_zone", "24 bay positions (TNRT: 0-3 NVMe, 20-21 SATA)", (200, 1070, 2305, 1468)),
]

# ---- rear (straight-on)
R = Frame(W, H, (238, 18), (2268, 18), (238, 1050), (2268, 1050))
rear = []
for n, xc in [(12, 505), (11, 687), (10, 878), (9, 1065), (8, 1160), (6, 1347), (4, 1627), (3, 1822), (2, 2013), (1, 2200)]:
    lab = "PCIe 5.0 x16 FHFL" + (" (lanes depend on NVMe config)" if n == 8 else "")
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: {lab}", (xc - 46, 95, xc + 46, 600), slot=n,
                      note="centred on the manual's callout; double-width GPUs cover the neighbouring bracket"))
for i, (x0, x1) in enumerate([(290, 350), (1225, 1290), (1420, 1480)], start=1):
    rear.append(bfeat(R, f"slot-blank{i}", "other", "Slot cover (unused on TNRT)", (x0, 95, x1, 600)))
psus = {6: (247, 647, 587, 827), 4: (247, 833, 587, 1027), 3: (593, 833, 940, 1027),
        5: (1913, 647, 2253, 827), 2: (1560, 833, 1907, 1027), 1: (1913, 833, 2253, 1027)}
inlets = {6: (427, 653, 553, 807), 4: (427, 853, 553, 1013), 3: (800, 853, 920, 1013),
          5: (2107, 653, 2227, 807), 2: (1753, 853, 1867, 1013), 1: (2107, 853, 2227, 1013)}
handles = {6: (553, 747, 587, 833), 4: (553, 947, 587, 1033), 3: (913, 947, 947, 1033),
           5: (2233, 747, 2266, 833), 2: (1867, 947, 1907, 1033), 1: (2233, 947, 2266, 1033)}
for n in sorted(psus):
    rear.append(bfeat(R, f"psu{n}", "psu", f"PSU{n}: 2700 W Titanium", psus[n], psu_slot=n))
    rear.append(bfeat(R, f"psu{n}-inlet", "power_inlet", f"PSU{n} AC inlet", inlets[n], port=f"PSU{n}"))
    rear.append(bfeat(R, f"psu{n}-handle", "handle", f"PSU{n} release handle", handles[n], colour="red"))
rear.append(bfeat(R, "psu-blank-l", "other", "Vented PSU-bay blank (above PSU3)", (593, 647, 940, 827)))
rear.append(bfeat(R, "psu-blank-r", "other", "Vented PSU-bay blank (above PSU2)", (1560, 647, 1907, 827)))
rear.append(bfeat(R, "vent-io", "vent", "Vented I/O-tray cover", (960, 645, 1545, 820)))
rear.append(bfeat(R, "lan1", "port", "LAN1 RJ45", (1000, 840, 1047, 900), connector="rj45", port="eth0"))
rear.append(bfeat(R, "lan2", "port", "LAN2 RJ45", (1067, 840, 1120, 900), connector="rj45", port="eth1"))
rear.append(bfeat(R, "usb1", "usb", "USB 3.0 Type-A (left)", (1004, 927, 1033, 1000), orient="vertical", colour="blue"))
rear.append(bfeat(R, "usb2", "usb", "USB 3.0 Type-A (right)", (1043, 927, 1073, 1000), orient="vertical", colour="blue"))
rear.append(bfeat(R, "bmc", "port", "Dedicated BMC LAN (IPMI) RJ45", (1084, 933, 1133, 987), connector="rj45", port="bmc"))
rear.append(bfeat(R, "com", "serial", "COM port (DB9)", (1193, 867, 1267, 913)))
rear.append(bfeat(R, "vga", "video", "VGA port", (1387, 867, 1467, 907)))
rear.append(bfeat(R, "aiom", "ocp_slot", "AIOM (OCP 3.0) bay (slot 14 on TNRT2; NIC fitted in Fig 1-5)",
                  (1150, 940, 1500, 1020)))
rzones = [
    zone(R, "z-pcie", "io_zone", "PCIe slots (FHFL, double-width GPUs)", (245, 90, 2260, 635)),
    zone(R, "z-psu-l", "psu_zone", "PSU6, PSU4, PSU3", (245, 645, 945, 1035)),
    zone(R, "z-io", "io_zone", "LAN, USB, BMC, COM, VGA, AIOM", (955, 830, 1550, 1035)),
    zone(R, "z-psu-r", "psu_zone", "PSU2, PSU5, PSU1", (1555, 645, 2265, 1035)),
]

src = source("2767", "1.0c", URL, ["AS-5126GS-TNRT", "AS-5126GS-TNRT2"])
spec = {
    "id": "supermicro-as-5126gs-tnrt",
    "title": "Supermicro AS-5126GS-TNRT (5U air, 10 PCIe GPU, AMD)",
    "lod": 300,
    "lod_note": ("Front scaled from the Fig 1-1 photo (MNL-2767 p15; camera slightly above, rectified per axis), control "
                 "panel from Fig 1-4 (p19), rear from the straight-on Fig 1-5 photo (p21) with the page's PSU1-6 callouts. "
                 "Every fan, bay, slot, PSU, inlet, port, LED and button positioned at tol 3-5 mm. Modelled as the TNRT SKU "
                 "(NVMe 0-3, SATA 20-21, other bays blank; slots 1-4, 6, 8-12). Assumed: fan-module numbering."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "equipment YAML (datasheet); scale reference"},
    "ears": {"w_mm": 22, "t_mm": 3, "tol_mm": 5, "note": "hand-grip ears; clamped to the EIA panel width"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "rectified-photo", "tol_mm": 5,
            "figure": {"src": src["key"], "ref": "MNL-2767 rev 1.0c p15 Figure 1-1 AS-5126GS-TNRT Front View (photo 2500 x 1879 px); "
                                                 "p19 Figure 1-4 Control Panel",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "body between ears 147..2358 px = 438 mm; height 402..1480 px = 222.5 mm",
                       "check": (f"x {F.sx:.2f} vs y {F.sy:.2f} px/mm (4 %, camera above, rectified per axis); drive pitch "
                                 f"{87.7 / F.sx:.1f} mm; fan module {435 / F.sx:.0f} mm")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": src["key"], "ref": "MNL-2767 rev 1.0c p21 Figure 1-5 AS-5126GS-TNRT Rear View (photo 2500 x 1333 px)",
                       "url": URL, "orthographic": True, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear body 238..2268 px = 438 mm",
                       "check": (f"height 18..1050 px = {1032 / R.sx:.1f} mm vs 222.5 (+0.1 %); double-width slot pitch "
                                 f"{190 / R.sx:.1f} mm (40.6); RJ45 {50 / R.sx:.1f} mm wide")},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
