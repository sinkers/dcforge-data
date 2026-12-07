"""Measurements for specs/supermicro-sys-422gs-nb3rt-alc.yaml (writes the spec).

Sources: User's Manual MNL-2871 rev 1.0a (Figure 1-1 Front View p. 14, Figure 1-2 Control Panel p. 15, Figure 1-3
Rear View p. 16; 833 px wide photos) and the product page callout figures (SYS-422GS-NB3RT-ALC_callout_front.jpg /
_callout_rear.jpg, 960 x 720 px, the same photos at higher resolution, with bay 0-9 and slot 1-2 numbering). Both
photos are taken from slightly above, so each face is rectified from its body corners (linear per row) and scaled by
the published body 448 x 174 mm. Pixel coordinates below are in the product-page images. Vendor images are not stored
in the repo.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-422gs-nb3rt-alc.py
"""
import os
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "specs", "supermicro-sys-422gs-nb3rt-alc.yaml")
W, H, D = 448.0, 174.0, 991.4
ACC = "2026-12-07"
MNL = "https://www.supermicro.com/manuals/superserver/4U/MNL-2871.pdf"
PPF = "https://www.supermicro.com/files_SYS/images/System/SYS-422GS-NB3RT-ALC_callout_front.jpg"
PPR = "https://www.supermicro.com/files_SYS/images/System/SYS-422GS-NB3RT-ALC_callout_rear.jpg"


# front: body corners TL (41,189) TR (909,189) BL (50,505) BR (902,505)
def fxy(px, py):
    t = (py - 189) / 316.0
    xl, xr = 41 + 9 * t, 909 - 7 * t
    return round((px - xl) / (xr - xl) * W, 1), round((505 - py) / 316.0 * H, 1)


FSX, FSY = 860 / W, 316 / H


def fs(w, h):
    return round(w / FSX, 1), round(h / FSY, 1)


# rear: body x 220..769, y 140..356 (straight on)
RSX, RSY = 549 / W, 216 / H


def rxy(px, py):
    return round((px - 220) / RSX, 1), round((356 - py) / RSY, 1)


def rs(w, h):
    return round(w / RSX, 1), round(h / RSY, 1)


def feat(id_, kind, label, xy, wh, **kw):
    f = {"id": id_, "kind": kind, "label": label, "x_mm": xy[0], "y_mm": xy[1], "w_mm": wh[0], "h_mm": wh[1]}
    f.update(kw)
    return f


def zone(id_, kind, label, xy, wh):
    return {"id": id_, "kind": kind, "label": label, "x_mm": xy[0], "y_mm": xy[1], "w_mm": wh[0], "h_mm": wh[1]}


front = []
for i, (px, py) in enumerate([(236, 228), (287, 228), (338.5, 228), (390, 228), (558, 227.5), (609.5, 227.5),
                              (661, 227.5), (712, 227.5)]):
    front.append(feat(f"osfp{i + 1}", "port", f"OSFP {i + 1} (800G ConnectX-8 SuperNIC)", fxy(px, py), fs(46, 19),
                      connector="osfp", port=f"ib{i}", note="numbered 1-8 left to right (two groups of four)"))
front.append(feat("pcie1", "pcie_slot", "PCIe slot 1: FHHL 5.0 x16 (left)", fxy(187, 391), fs(235, 82)))
front.append(feat("pcie2", "pcie_slot", "PCIe slot 2: FHHL 5.0 x16 (right)", fxy(772, 391), fs(245, 82)))
for n, px in enumerate([75.5, 296, 657, 881.5]):
    front.append(feat(f"pcie-latch{n + 1}", "latch", "PCIe slot carrier latch", fxy(px, 395), fs(15, 24)))
front.append(feat("vga", "video", "VGA", fxy(617, 412), fs(13, 30), orient="vertical"))
for i, px in enumerate([124, 153.5]):
    front.append(feat(f"m2-{i}", "drive_bay", f"M.2 NVMe hot-swap bay {i + 8}", fxy(px, 465), fs(24, 58), form="M.2",
                      bay=i + 8))
for i, px in enumerate([192.75, 224.25, 255.75, 287.25, 668.75, 700.25, 731.75, 763.25]):
    front.append(feat(f"bay{i}", "drive_bay", f"E1.S NVMe bay {i}", fxy(px, 471.5), fs(31, 67), form="E1.S", bay=i))
front.append(feat("usb2", "usb", "USB 2.0 Type-A", fxy(801.5, 444.5), fs(25, 11)))
front.append(feat("minidp", "video", "Mini DisplayPort", fxy(806, 466), fs(12, 9)))
front.append(feat("usb3", "usb", "USB 3.0 Type-A (blue)", fxy(799, 492), fs(25, 11), colour="blue"))
front.append(feat("lan1", "port", "10GbE LAN 1 RJ45 (X710)", fxy(838.5, 451.5), fs(25, 19), connector="rj45", port="eth0",
                  note="stacked pair; upper = LAN1 assumed"))
front.append(feat("lan2", "port", "10GbE LAN 2 RJ45 (X710)", fxy(838, 479.5), fs(25, 18), connector="rj45", port="eth1"))
front.append(feat("bmc", "port", "Dedicated IPMI / BMC RJ45", fxy(874.5, 484), fs(25, 18), connector="rj45", port="bmc"))
front.append(feat("vent-io", "vent", "Vent grille above BMC port", fxy(880, 452), fs(30, 25)))
# control panel: visible in the product-page photo; layout per MNL-2871 Figure 1-2
for id_, kind, lab, xy, wh, col in [
        ("pwr", "button", "Power button", (86, 457), (6, 6), "red"),
        ("uid", "button", "UID button (BMC reset)", (86, 469), (5, 5), "blue"),
        ("led-pwr", "led", "Power LED", (77, 457), (2.5, 2), "green"),
        ("led-nic2", "led", "NIC (LAN2) LED", (77, 469), (2.5, 2), "green"),
        ("led-pwrfail", "led", "Power Fail LED", (77, 481), (2.5, 2), "red"),
        ("led-nic1", "led", "NIC (LAN1) LED", (94, 469), (2.5, 2), "green"),
        ("led-info", "led", "Information LED", (94, 481), (2.5, 2), "red")]:
    front.append(feat(id_, kind, lab, fxy(*xy), wh, shape="round", colour=col, tol_mm=4))
front.append(feat("cp-badge", "label", "Control panel Supermicro badge", fxy(87, 492), (8, 3)))
for side, px in (("l", 20), ("r", 930)):
    front.append(feat(f"handle-gpu-{side}", "handle", f"GPU drawer handle ({side})", fxy(px, 290), fs(30, 80), on_ear=True,
                      z_mm=30))
    front.append(feat(f"handle-cpu-{side}", "handle", f"CPU drawer handle ({side})", fxy(px, 390), fs(30, 88), on_ear=True,
                      z_mm=30))
fzones = [zone("z-nic", "io_zone", "GPU drawer: CX-8 NIC bezel (8x OSFP)", fxy(475, 219), fs(868, 60)),
          zone("z-gpu", "zone", "GPU drawer air intake", fxy(475, 290), fs(868, 80)),
          zone("z-hhhl", "zone", "HHHL slot field (2 HHHL slots per MNL-2871; individual slot positions not marked)",
               fxy(460, 425), fs(290, 160)),
          zone("z-cpu", "io_zone", "CPU drawer: PCIe, drives, I/O", fxy(475, 422), fs(852, 165))]

rear = []
psus = {3: (222, 366, 141, 247), 1: (222, 366, 250, 356), 4: (625, 768, 141, 247), 2: (625, 768, 250, 356)}
inlet_x = {3: 337.5, 1: 337.5, 4: 750, 2: 750}
for n in (1, 2, 3, 4):
    x0, x1, y0, y1 = psus[n]
    rear.append(feat(f"psu{n}", "psu", f"PSU {n} (6600 W)", rxy((x0 + x1) / 2, (y0 + y1) / 2), rs(x1 - x0, y1 - y0 - 2),
                     psu_slot=n))
    for ab, dy in (("A", 34), ("B", 78)):
        rear.append(feat(f"psu{n}-inlet-{ab.lower()}", "power_inlet", f"PSU {n} AC inlet {ab} (C20)",
                         rxy(inlet_x[n], y0 + dy), (24, 30), connector="c20", port=f"PSU{n}-{ab}",
                         note="two C20 inlets per PSU, stacked on its right side; upper = A assumed"))
    rear.append(feat(f"psu{n}-latch", "latch", f"PSU {n} release latch (red)",
                     rxy(334 if n in (1, 3) else 703, y0 + 93), rs(28, 8), colour="red"))
    rear.append(feat(f"psu{n}-led", "led", f"PSU {n} status LED", rxy(331 if n in (1, 3) else 744, y0 + 6), (3, 3),
                     shape="round", colour="green", note="lamp at the top of the PSU face; colour not stated"))
for n, (x0, x1, y0, y1) in {3: (369, 472, 141, 247), 4: (519, 625, 141, 247), 1: (369, 472, 250, 356),
                            2: (519, 625, 250, 356)}.items():
    rear.append(feat(f"fan{n}", "fan", f"Fan {n}", rxy((x0 + x1) / 2, (y0 + y1) / 2), rs(x1 - x0 - 2, y1 - y0 - 2)))
rear.append(feat("lq-bundle", "liquid_connector", "Coolant hose bundle exit (4 hoses, QD-terminated)", rxy(495, 160),
                 (30, 30), shape="round", z_mm=40,
                 note=("four flexible hoses leave the centre channel between the fan columns and hang ~0.6 m to "
                       "quick-disconnect couplings for the rack manifold; individual hose exits are hidden in the "
                       "channel, supply/return not labelled")))
rzones = [zone("z-psu-l", "psu_zone", "PSU 3 (top) / PSU 1 (bottom)", rxy(294, 248), rs(144, 216)),
          zone("z-psu-r", "psu_zone", "PSU 4 (top) / PSU 2 (bottom)", rxy(696.5, 248), rs(143, 216)),
          zone("z-fans", "fan_zone", "Fans 1-4 with centre hose channel", rxy(497, 248), rs(256, 216))]

spec = {
    "id": "supermicro-sys-422gs-nb3rt-alc",
    "title": "Supermicro SYS-422GS-NB3RT-ALC (4U, HGX B300, liquid-to-air)",
    "lod": 300,
    "lod_note": ("Front and rear rectified from the product-page callout photos (same photos as MNL-2871 rev 1.0a "
                 "Fig. 1-1 / 1-3) and scaled by the published 448 x 174 mm body; every OSFP, bay, slot, I/O port, button, "
                 "LED, PSU, inlet and fan placed at tol <= 5 mm. Coolant hoses leave as one bundle from the rear centre "
                 "channel (modelled as one exit). Assumptions: LAN1/LAN2 order, PSU inlet A/B order, PSU LED colour; the "
                 "two HHHL slot positions within the bracket field are not identified."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "published (datasheet); scale reference for both faces"},
    "ears": {"w_mm": 17, "t_mm": 3, "tol_mm": 3, "note": "~33-41 px at 1.92 px/mm in the front photo"},
    "sources": [
        {"key": "mnl-2871", "kind": "user_guide", "title": "SYS-422GS-NB3RT-ALC User's Manual (MNL-2871), Revision 1.0a",
         "url": MNL, "rev": "1.0a", "accessed": ACC,
         "note": "Figure 1-1 Front View p. 14, Figure 1-2 Control Panel p. 15, Figure 1-3 Rear View p. 16 (PSU 1-4, FAN 1-4 labels)"},
        {"key": "pp-alc", "kind": "product_page", "title": "SYS-422GS-NB3RT-ALC product page callout figures (front, rear)",
         "url": "https://www.supermicro.com/en/products/system/gpu/4u/sys-422gs-nb3rt-alc", "accessed": ACC,
         "note": f"{PPF} ; {PPR} (960 x 720 px; bay 0-9 and slot 1-2 numbering)"},
    ],
    "faces": {
        "front": {"src": ["pp-alc", "mnl-2871"], "conf": "derived", "method": "rectified-photo", "tol_mm": 3.5,
                  "figure": {"src": "pp-alc", "ref": "Front View - System (product page; = MNL-2871 Figure 1-1 p. 14)",
                             "url": PPF, "orthographic": False, "labelled": True,
                             "px_per_mm": {"x": round(FSX, 3), "y": round(FSY, 3)},
                             "scale_ref": "body corners TL (41,189) TR (909,189) BL (50,505) BR (902,505) px = 448 x 174 mm",
                             "check": ("OSFP opening 23.9 x 10.5 mm (cage ~23 wide); x/y scale differ 5 % (camera ~18 deg "
                                       "above, vertical scale taken from the published height); control-panel badge at "
                                       "x 20 mm agrees with the 422GS-LCC panel (21.4 mm)")},
                  "zones": fzones, "features": front},
        "rear": {"src": ["pp-alc", "mnl-2871"], "conf": "derived", "method": "scaled-figure", "tol_mm": 4,
                 "figure": {"src": "pp-alc", "ref": "Rear View - System (product page; = MNL-2871 Figure 1-3 p. 16)",
                            "url": PPR, "orthographic": True, "labelled": True,
                            "px_per_mm": {"x": round(RSX, 3), "y": round(RSY, 3)},
                            "scale_ref": "body 549 x 216 px = 448 x 174 mm",
                            "check": "x/y scale differ 1.3 %; PSU face 118 x 87 mm, C20 inlets 24 x 30 mm"},
                 "zones": rzones, "features": rear},
    },
}
with open(OUT, "w") as f:
    f.write("# Generated by measure/supermicro-sys-422gs-nb3rt-alc.py: edit that script, not this file.\n")
    yaml.safe_dump(spec, f, sort_keys=False, width=150, allow_unicode=True)
print("wrote", OUT, len(front), "front", len(rear), "rear")
