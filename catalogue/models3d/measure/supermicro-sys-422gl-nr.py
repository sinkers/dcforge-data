"""Measurements for specs/supermicro-sys-422gl-nr.yaml (writes the spec).

Source: Supermicro SYS-422GL-NR User's Manual MNL-2804 rev 1.0, chapter 1.1 'System Features':
Figure 1-1 Front View (p15, photo 2500 x 1516 px, camera slightly above), Figure 1-2 Control Panel (p16, close-up
photo 1806 x 829 px), Figure 1-3 Rear View (p18, photo 2500 x 1125 px, camera slightly above). Pixel positions are
in those embedded images (PyMuPDF extraction, zoomed grid overlays). Images are not stored here.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-422gl-nr.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import Frame, bfeat, source, write, zone  # noqa: E402

W, H, D = 438.4, 176.0, 800.0
URL = "https://www.supermicro.com/manuals/superserver/4U/MNL-2804.pdf"

# ---- front: face corners (top edge = where the bezel meets the lid lip)
F = Frame(W, H, (20, 300), (2450, 300), (28, 1262), (2442, 1262))
front = []
for n, (x0, x1) in enumerate([(40, 505), (515, 985), (990, 1460), (1470, 1940), (1945, 2420)], start=1):
    front.append(bfeat(F, f"fan{n}", "fan", f"Fan module {n} (8-cm counter-rotating pair)", (x0, 795, x1, 1250)))
for n, (x0, x1) in enumerate([(980, 1060), (1065, 1148), (1152, 1232), (1240, 1322), (1330, 1410), (1415, 1495),
                              (1500, 1580), (1585, 1665)], start=1):
    front.append(bfeat(F, f"bay{n}", "drive_bay", f"E1.S NVMe hot-swap bay {n}", (x0, 575, x1, 770), form="E1.S",
                       bay=n))
# control panel: Fig 1-2 close-up (panel 612..1310 x 200..572 px) mapped onto the photo panel 1080..1245 x 380..465
front.append(bfeat(F, "cp", "other", "Control panel", (1080, 380, 1245, 465)))


def cp(fx, fy, dx, dy):
    x, y = 1080 + (fx - 612) * 165 / 698.0, 380 + (fy - 200) * 85 / 372.0
    return (x - dx / 2, y - dy / 2, x + dx / 2, y + dy / 2)


for id_, lab, fx, fy, col in [("led-pwrfail", "Power fail LED", 677, 272, "red"), ("led-nic2", "NIC2 LED", 775, 272, "green"),
                              ("led-pwr", "Power LED", 870, 272, "green"), ("led-info", "Information LED", 677, 510, "red"),
                              ("led-nic1", "NIC1 LED", 775, 510, "green"), ("led-hdd", "Drive activity LED", 870, 510, "green")]:
    front.append(bfeat(F, id_, "led", lab, cp(fx, fy, 9, 13), colour=col))
front.append(bfeat(F, "uid", "button", "UID button", cp(1015, 393, 13, 13), shape="round"))
front.append(bfeat(F, "pwr", "button", "Power button", cp(1180, 393, 35, 35), shape="round", colour="red"))
front.append(bfeat(F, "service-tag", "label", "Pull-out service/asset tag (BMC password)", (968, 330, 984, 520)))
fzones = [
    zone(F, "z-vent-l", "zone", "Vented air-intake panels (left)", (30, 320, 950, 775)),
    zone(F, "z-cp", "io_zone", "Control panel module", (985, 325, 1690, 530)),
    zone(F, "z-drives", "drive_zone", "E1.S bays 1-8", (975, 570, 1670, 775)),
    zone(F, "z-vent-r", "zone", "Vented air-intake panels (right)", (1700, 320, 2440, 775)),
    zone(F, "z-fans", "fan_zone", "Front fan modules 1-5", (35, 790, 2425, 1255)),
]

# ---- rear
R = Frame(W, H, (40, 205), (1975, 205), (45, 960), (1972, 960))
rear = []
for n, xc in [(8, 161), (7, 339), (6, 518), (5, 698), (4, 878), (3, 1060), (2, 1238), (1, 1417), (9, 1511)]:
    lab = "PCIe 5.0 x16 FHFL (PLX switch-1, CPU1)" if n <= 4 or n == 9 else "PCIe 5.0 x16 FHFL (PLX switch-2, CPU2)"
    rear.append(bfeat(R, f"pcie{n}", "pcie_slot", f"Slot {n}: {lab}", (xc - 40, 245, xc + 40, 712), slot=n,
                      note=None if n == 9 else "outline = one bracket; a double-width GPU also covers the bracket to its right"))
rear.append(bfeat(R, "pcie12", "pcie_slot", "Slot 12: PCIe 5.0 x16 FHFL (PLX switch-2, CPU2)", (131, 779, 576, 823), slot=12))
rear.append(bfeat(R, "pcie13", "pcie_slot", "Slot 13: PCIe 5.0 x16 FHFL (PLX switch-2, CPU2)", (131, 868, 576, 923), slot=13))
rear.append(bfeat(R, "pcie11", "pcie_slot", "Slot 11: PCIe 5.0 x16 FHFL (CPU1)", (720, 868, 1170, 923), slot=11))
rear.append(bfeat(R, "blank-11u", "other", "Unnumbered vented bracket above slot 11", (720, 779, 1170, 823)))
rear.append(bfeat(R, "pcie10", "pcie_slot", "Slot 10: PCIe 5.0 x16 LP (PLX switch-1, CPU1)", (1300, 790, 1583, 846), slot=10))
rear.append(bfeat(R, "bmc", "port", "Dedicated IPMI RJ45", (1317, 873, 1389, 929), connector="rj45", port="bmc"))
rear.append(bfeat(R, "usb", "usb", "USB 3.0 Type-A (vertical)", (1406, 862, 1433, 929), orient="vertical", colour="blue"))
rear.append(bfeat(R, "minidp", "video", "Mini DisplayPort (unlabelled in Fig 1-3; identified by shape)", (1273, 901, 1294, 927),
                  note="port position measured; function not stated in MNL-2804 Fig 1-3"))
for n, (y0, y1) in enumerate([(207, 373), (388, 562), (573, 751), (768, 957)], start=1):
    rear.append(bfeat(R, f"psu{n}", "psu", f"PSU {n}: 3200 W Titanium", (1617, y0, 1946, y1), psu_slot=n,
                      note="numbered top to bottom (assumed; the manual labels the group only)"))
    rear.append(bfeat(R, f"psu{n}-inlet", "power_inlet", f"PSU {n} AC inlet", (1806, y0 + 12, 1911, y1 - 15),
                      note="one IEC inlet per PSU; connector type not stated in MNL-2804 (outline measured)"))
    rear.append(bfeat(R, f"psu{n}-handle", "handle", f"PSU {n} release handle", (1922, y0 + 60, 1944, y1 - 5),
                      colour="red"))
rzones = [
    zone(R, "z-gpu", "io_zone", "GPU/expansion slots 1-9 (FHFL, double-width)", (55, 240, 1590, 750)),
    zone(R, "z-low", "io_zone", "Slots 10-13, IPMI, USB", (55, 770, 1595, 955)),
    zone(R, "z-psu", "psu_zone", "PSU 1-4 (4x 3200 W)", (1610, 205, 1960, 958)),
]

src = source("2804", "1.0", URL, ["SYS-422GL-NR"])
spec = {
    "id": "supermicro-sys-422gl-nr",
    "title": "Supermicro SYS-422GL-NR (4U air, 8x PCIe GPU, Intel Xeon 6900)",
    "lod": 300,
    "lod_note": ("Front and rear rectified from the Fig 1-1 (p15) and Fig 1-3 (p18) photos of MNL-2804 (camera slightly "
                 "above: height scale 2-3 % lower than width, rectified per axis), control panel from the Fig 1-2 close-up "
                 "(p16). Every fan module, E1.S bay, slot, PSU, inlet, port, LED and button positioned at tol 4-5 mm. "
                 "Assumed: PSU numbering top to bottom; mini-DP identity of the unlabelled port. PSU inlet type not "
                 "published (equipment YAML has no power_ports, so inlets are not linked)."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "equipment YAML (datasheet); scale reference"},
    "sources": [src],
    "faces": {
        "front": {
            "src": [src["key"]], "conf": "derived", "method": "rectified-photo", "tol_mm": 5,
            "figure": {"src": src["key"], "ref": "MNL-2804 rev 1.0 p15 Figure 1-1 Front View (photo 2500 x 1516 px); "
                                                 "p16 Figure 1-2 Control Panel",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": F.px_per_mm(),
                       "scale_ref": "face corners TL (20,300) TR (2450,300) BL (28,1262) BR (2442,1262) = 438.4 x 176 mm",
                       "check": ("x 5.53 vs y 5.47 px/mm after taking the face top at y 300 (lid lip 285-318 ambiguous); "
                                 "E1.S carrier 14.5 mm wide (15 mm form factor); fan module 84 mm (8-cm fans)")},
            "zones": fzones, "features": front},
        "rear": {
            "src": [src["key"]], "conf": "derived", "method": "rectified-photo", "tol_mm": 4,
            "figure": {"src": src["key"], "ref": "MNL-2804 rev 1.0 p18 Figure 1-3 Rear View (photo 2500 x 1125 px)",
                       "url": URL, "orthographic": False, "labelled": True, "px_per_mm": R.px_per_mm(),
                       "scale_ref": "rear corners TL (40,205) TR (1975,205) BL (45,960) BR (1972,960) = 438.4 x 176 mm",
                       "check": (f"x {R.sx:.2f} vs y {R.sy:.2f} px/mm; double-width slot pitch {179 / R.sx:.1f} mm "
                                 "(2 x 20.32 = 40.6); RJ45 16 x 13 mm")},
            "zones": rzones, "features": rear},
    },
}
write(__file__, spec)
