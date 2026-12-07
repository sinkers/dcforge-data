"""Measurements for specs/supermicro-sys-822gs-nb3rt.yaml (writes the spec).

Source: Supermicro SYS-822GS-NB3RT Quick Reference Guide MNL-2867-QRG-100
(https://www.supermicro.com/QuickRefs/superserver/8U/QRG-2867.pdf, accessed 2026-12-07). Its two embedded
photographs (pdfimages: front 1308 x 944 px, rear 1340 x 1042 px) are straight-on front/rear views. Pixel
centres below were read from those images (dark-blob detection with scipy.ndimage for ports/bays/inlets, 4x
zoomed grid overlays for edges, buttons and LEDs). Vendor images are not stored in the repo.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-822gs-nb3rt.py
"""
import os
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "specs", "supermicro-sys-822gs-nb3rt.yaml")
W, H, D = 449.0, 356.0, 950.0

# ---- front photo: body between the rack ears x 56..1253 px (1197 px = 449 mm), image height 944 px = 356 mm
FSX, FX0 = 1197 / 449.0, 56.0
FSY, FYB = 944 / 356.0, 944.0


def fxy(px, py):
    return round((px - FX0) / FSX, 1), round((FYB - py) / FSY, 1)


def fs(wpx, hpx):
    return round(wpx / FSX, 1), round(hpx / FSY, 1)


# ---- rear photo: body corners TL (9,8) TR (1330,8) BL (24,1030) BR (1326,1030): mild keystone, rectified
# linearly per row (x) and by height (y)
def rxy(px, py):
    t = (py - 8) / 1022.0
    xl, xr = 9 + 15 * t, 1330 - 4 * t
    return round((px - xl) / (xr - xl) * W, 1), round((1030 - py) / 1022.0 * H, 1)


RSX, RSY = 1312 / 449.0, 1022 / 356.0


def rs(wpx, hpx):
    return round(wpx / RSX, 1), round(hpx / RSY, 1)


def feat(id_, kind, label, xy, wh, **kw):
    f = {"id": id_, "kind": kind, "label": label, "x_mm": xy[0], "y_mm": xy[1], "w_mm": wh[0], "h_mm": wh[1]}
    f.update(kw)
    return f


front, rear = [], []
# OSFP cages (inner openings 63-64 x 26 px), numbered 1-8 left to right on the bezel silkscreen
for i, (px, py) in enumerate([(167.5, 131), (302.5, 130), (439, 129), (576, 128), (727, 128), (865, 128),
                              (1002, 128), (1139, 128)]):
    front.append(feat(f"osfp{i + 1}", "port", f"OSFP {i + 1} (800G ConnectX-8 SuperNIC)", fxy(px, py), fs(64, 26),
                      connector="osfp", port=f"ib{i}", note="w/h = measured dark cage opening"))
# M.2 hot-swap carriers (green callouts 0, 1)
for i, px in enumerate([185.0, 224.5]):
    front.append(feat(f"m2-{i}", "drive_bay", f"M.2 NVMe hot-swap bay {i}", fxy(px, 860), fs(32, 88), form="M.2",
                      bay=i))
# E1.S bays 0-7 (orange callouts; 0-3 left group, 4-7 right group, left to right)
for i, px in enumerate([276, 318, 360, 402, 913.25, 955.75, 998.25, 1040.75]):
    front.append(feat(f"bay{i}", "drive_bay", f"E1.S NVMe bay {i}", fxy(px, 868), fs(42, 93), form="E1.S", bay=i))
# FHHL PCIe slots (left: card fitted in the QRG photo; right: blank bracket)
front.append(feat("pcie1", "pcie_slot", "FHHL PCIe 5.0 x16 slot (left, N-S NIC / BlueField-3)", fxy(264, 747),
                  fs(320, 96), note="slot opening incl. bracket; the photo shows a NIC fitted, ports not modelled"))
front.append(feat("pcie2", "pcie_slot", "FHHL PCIe 5.0 x16 slot (right, N-S NIC / BlueField-3)", fxy(1050, 746),
                  fs(320, 96)))
for n, (px, py) in enumerate([(119, 755.5), (414.5, 760.5), (900.5, 760), (1202.5, 755.5)]):
    front.append(feat(f"pcie-latch{n + 1}", "latch", "PCIe slot carrier latch", fxy(px, py), fs(24, 36)))
front.append(feat("vent-mid", "vent", "Centre vented cover (CPU tray)", fxy(658, 818), fs(330, 190)))
front.append(feat("vga", "video", "VGA", fxy(845.5, 789), fs(21, 46), orient="vertical",
                  note="vertical DE-15 on a slot bracket"))
front.append(feat("usb2", "usb", "USB 2.0 Type-A", fxy(1094.5, 825), fs(35, 12)))
front.append(feat("minidp", "video", "Mini DisplayPort", fxy(1106, 853), fs(20, 12)))
front.append(feat("usb3", "usb", "USB 3.0 Type-A (blue)", fxy(1091.5, 893.5), fs(33, 13), colour="blue"))
front.append(feat("lan1", "port", "10GbE LAN 1 RJ45 (X710)", fxy(1141.5, 837.5), fs(36, 30), connector="rj45",
                  port="eth0", note="QRG labels the stacked pair 'RJ45 Ports'; upper = LAN1 assumed"))
front.append(feat("lan2", "port", "10GbE LAN 2 RJ45 (X710)", fxy(1141.5, 877), fs(36, 30), connector="rj45",
                  port="eth1", note="lower = LAN2 assumed"))
front.append(feat("bmc", "port", "IPMI / BMC 1GbE RJ45", fxy(1194, 883), fs(44, 28), connector="rj45", port="bmc"))
front.append(feat("vent-io", "vent", "Vent grille above BMC port", fxy(1194, 832), fs(44, 34)))
front.append(feat("service-tag", "label", "Service tag pull-out (BMC unique password)", fxy(1148, 911.5),
                  fs(112, 9)))
# control panel (QRG 'Control Panel' detail): left column LEDs, power and UID buttons in the centre
front.append(feat("cp", "other", "Control panel bezel", fxy(133, 856), fs(58, 84)))
front.append(feat("pwr", "button", "Power button", fxy(132.5, 838.8), (6, 6), shape="round", colour="red"))
front.append(feat("uid", "button", "UID button", fxy(132.5, 857), (5, 5), shape="round", colour="blue"))
for id_, lab, px, py, col in [("led-pwr", "Power LED", 121.8, 838.8, "green"),
                              ("led-nic2", "NIC2 LED", 121.8, 856, "green"),
                              ("led-nic1", "NIC1 LED", 144, 856, "green"),
                              ("led-pwrfail", "Power Fail LED", 122.5, 874, "red"),
                              ("led-info", "Information LED", 145, 874, "red")]:
    front.append(feat(id_, "led", lab, fxy(px, py), (2.5, 2), colour=col))
# handles (proud of the face) on the GPU drawer (on the ears) and the CPU tray (inside the body outline)
front.append(feat("handle-gpu-l", "handle", "GPU drawer handle (left)", fxy(40, 515), fs(48, 265), on_ear=True,
                  z_mm=30))
front.append(feat("handle-gpu-r", "handle", "GPU drawer handle (right)", fxy(1272, 515), fs(48, 265), on_ear=True,
                  z_mm=30))
front.append(feat("handle-cpu-l", "handle", "CPU tray handle (left)", fxy(78, 868), fs(22, 140), z_mm=25))
front.append(feat("handle-cpu-r", "handle", "CPU tray handle (right)", fxy(1238, 868), fs(22, 140), z_mm=25))

fzones = [
    {"id": "z-nic", "kind": "io_zone", "label": "CX-8 NIC tray (8x OSFP)", **dict(zip(("x_mm", "y_mm"), fxy(654.5, 140))),
     **dict(zip(("w_mm", "h_mm"), fs(1197, 250)))},
    {"id": "z-gpu", "kind": "zone", "label": "GPU tray (HGX B300) air intake", **dict(zip(("x_mm", "y_mm"), fxy(654.5, 478))),
     **dict(zip(("w_mm", "h_mm"), fs(1197, 405)))},
    {"id": "z-cpu", "kind": "io_zone", "label": "CPU / motherboard tray: PCIe, drives, I/O",
     **dict(zip(("x_mm", "y_mm"), fxy(654.5, 812))), **dict(zip(("w_mm", "h_mm"), fs(1197, 245)))},
]

# ---- rear
fan_x = [(35, 290), (290, 545), (545, 800), (800, 1050), (1050, 1305)]
for row, (y0, y1, first) in enumerate([(10, 252, 6), (262, 505, 1)]):
    for i, (x0, x1) in enumerate(fan_x):
        n = first + i
        rear.append(feat(f"fan{n}", "fan", f"Fan {n}", rxy((x0 + x1) / 2, (y0 + y1) / 2), rs(x1 - x0 - 4, y1 - y0 - 4)))
psu_rows = {3: (22, 335, 522, 775), 4: (345, 662, 522, 775), 5: (672, 992, 522, 775), 6: (1000, 1322, 522, 775),
            1: (22, 335, 782, 1025), 2: (1000, 1322, 782, 1025)}
inlet_x = {3: 62.5, 4: 385, 5: 712, 6: 1041, 1: 66.5, 2: 1039.5}
inlet_y = {3: (612, 716), 4: (612, 716), 5: (612, 716), 6: (612, 716), 1: (856, 956), 2: (858, 956)}
for n in sorted(psu_rows):
    x0, x1, y0, y1 = psu_rows[n]
    rear.append(feat(f"psu{n}", "psu", f"PSU {n} (6600 W)", rxy((x0 + x1) / 2, (y0 + y1) / 2), rs(x1 - x0, y1 - y0),
                     psu_slot=n))
    for k, ab in enumerate("AB"):
        rear.append(feat(f"psu{n}-inlet-{ab.lower()}", "power_inlet", f"PSU {n} AC inlet {ab} (C20)",
                         rxy(inlet_x[n], inlet_y[n][k]), (24, 32), connector="c20", port=f"PSU{n}-{ab}",
                         note="two C20 inlets per PSU, stacked; upper = A assumed"))
    rear.append(feat(f"psu{n}-latch", "latch", f"PSU {n} release latch (red)", rxy(x1 - 20, y1 - 45), rs(22, 80),
                     colour="red"))
    rear.append(feat(f"psu{n}-led", "led", f"PSU {n} status LED", rxy(x0 + 14, y0 + 26), (3, 3), shape="round",
                     colour="green", note="small lamp top-left of each PSU face; colour not stated in the QRG"))
for n, (x0, x1) in zip("AB", [(350, 668), (678, 995)]):
    rear.append(feat(f"fan{n.lower()}", "fan", f"Fan {n} (in PSU-size cage)", rxy((x0 + x1) / 2, 903.5),
                     rs(x1 - x0, 243)))
rzones = [
    {"id": "z-fans", "kind": "fan_zone", "label": "Fan wall (Fans 1-10)", **dict(zip(("x_mm", "y_mm"), rxy(670, 257))),
     **dict(zip(("w_mm", "h_mm"), rs(1300, 497)))},
    {"id": "z-psu", "kind": "psu_zone", "label": "PSU bays (6x 6600 W, 3+3) + Fans A/B",
     **dict(zip(("x_mm", "y_mm"), rxy(672, 773))), **dict(zip(("w_mm", "h_mm"), rs(1300, 505)))},
]

ACC = "2026-12-07"
spec = {
    "id": "supermicro-sys-822gs-nb3rt",
    "title": "Supermicro SYS-822GS-NB3RT (8U air, HGX B300)",
    "lod": 300,
    "lod_note": ("Front and rear scaled from the straight-on photographs in the User's Manual MNL-2867 rev 1.0a (Fig. 1-1, 1-3; "
                 "same photos as QRG MNL-2867-QRG-100); "
                 "every port, bay, PSU, inlet, fan, button and LED placed at tol <= 5 mm. Assumptions (not tolerance): "
                 "LAN1/LAN2 order, PSU inlet A/B order, PSU LED colour. Optional FHHL NIC ports not modelled."),
    "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "published (datasheet); scale reference for both faces"},
    "ears": {"w_mm": 20.5, "t_mm": 3, "tol_mm": 3,
             "note": "measured 54-56 px = 20-21 mm each side in the front photo (outer edge may be cropped)"},
    "sources": [
        {"key": "qrg-2867", "kind": "user_guide", "title": "SuperServer SYS-822GS-NB3RT Quick Reference Guide (MNL-2867-QRG-100)",
         "url": "https://www.supermicro.com/QuickRefs/superserver/8U/QRG-2867.pdf", "date": "2025", "accessed": ACC},
        {"key": "mnl-2867", "kind": "user_guide", "title": "SYS-822GS-NB3RT User's Manual (MNL-2867), Revision 1.0a",
         "url": "https://www.supermicro.com/manuals/superserver/8U/MNL-2867.pdf", "rev": "1.0a", "accessed": ACC,
         "note": ("Figure 1-1 Front View (p. 15), Figure 1-2 Control Panel (p. 17), Figure 1-3 Rear View (p. 19): the same "
                  "photographs as the QRG at 2500 px (front = QRG image x 1.2903, OSFP centres agree to < 0.6 px); the "
                  "rear figure labels confirm FAN1-10, FANA/B and PSU1-6 numbering used here. MNL-2878 (listed for this "
                  "product) is the SYS-822GS-NBRT (HGX B200, no OSFP tray) and was not used.")},
    ],
    "faces": {
        "front": {
            "src": ["mnl-2867", "qrg-2867"], "conf": "derived", "method": "scaled-figure", "tol_mm": 3,
            "figure": {"src": "mnl-2867", "ref": "MNL-2867 rev 1.0a Figure 1-1 Front View, p. 15 (= QRG-2867 Front Features photo; px below are QRG 1308 x 944 px, x 1.2903 for the manual image)",
                       "url": "https://www.supermicro.com/QuickRefs/superserver/8U/QRG-2867.pdf",
                       "orthographic": True, "labelled": True,
                       "px_per_mm": {"x": round(FSX, 3), "y": round(FSY, 3)},
                       "scale_ref": "body between ears 1197 px = 449 mm (published width); image height 944 px = 356 mm",
                       "check": ("sx/sy differ 0.5 %; OSFP opening 24.0 x 9.8 mm (cage ~23 mm wide); OSFP pitch 51.8 mm, "
                                 "same as the 4U LCC front (125.5 px / 2.42 px/mm = 51.8 mm)")},
            "zones": fzones, "features": front},
        "rear": {
            "src": ["mnl-2867", "qrg-2867"], "conf": "derived", "method": "rectified-photo", "tol_mm": 4,
            "figure": {"src": "mnl-2867", "ref": "MNL-2867 rev 1.0a Figure 1-3 Rear View, p. 19 (= QRG-2867 Rear Features photo; px below are QRG 1340 x 1042 px)",
                       "url": "https://www.supermicro.com/QuickRefs/superserver/8U/QRG-2867.pdf",
                       "orthographic": False, "labelled": True,
                       "px_per_mm": {"x": round(RSX, 3), "y": round(RSY, 3)},
                       "scale_ref": "body corners TL (9,8) TR (1330,8) BL (24,1030) BR (1326,1030) px = 449 x 356 mm; rows rectified linearly",
                       "check": ("sx/sy differ 1.8 % (keystone); PSU pitch 111.6 mm vs 110 mm in the 4U LCC rear (same 6600 W "
                                 "PSU); fan module 87 x 84 mm vs 86 x 85 mm in the 4U LCC rear")},
            "zones": rzones, "features": rear},
    },
}
with open(OUT, "w") as f:
    f.write("# Generated by measure/supermicro-sys-822gs-nb3rt.py: edit that script, not this file.\n")
    yaml.safe_dump(spec, f, sort_keys=False, width=150, allow_unicode=True)
print("wrote", OUT, len(front), "front", len(rear), "rear features")

# ---- AS-8126GS-NB3RT: same 8U chassis. MNL-2865 rev 1.0a Figure 1-1 (p. 14, 2500 x 1587 px) is a different photo of
# the same front: its OSFP centres map onto the 822GS manual photo by x' = 1.01498 x - 33.1 with residual < 1 px, the
# y scale agrees (1.0144), and LAN1 lands within 0.6 px; Figure 1-3 (p. 18) shows the same fan/PSU wall. The 822GS
# layout is therefore reused; bay/slot numbering (E1.S 0-7, M.2 8-9, PCIe 1 left / 2 right) is from the MNL-2865 callouts.
import copy
s8 = copy.deepcopy(spec)
s8["id"] = "supermicro-as-8126gs-nb3rt"
s8["title"] = "Supermicro AS-8126GS-NB3RT (8U air, HGX B300, AMD EPYC)"
s8["lod_note"] = ("Same chassis as SYS-822GS-NB3RT, verified on the MNL-2865 rev 1.0a figures (front Fig. 1-1 p. 14: OSFP "
                  "centres and LAN1 agree with the 822GS photo to < 1 px after scaling; rear Fig. 1-3 p. 18: identical "
                  "10-fan / 6-PSU / 2-dummy-fan wall). Layout and tolerances taken from the 822GS measurement. "
                  "Assumptions: LAN1/LAN2 order, PSU inlet A/B order, PSU LED colour.")
s8["sources"] = [
    {"key": "mnl-2865", "kind": "user_guide", "title": "AS -8126GS-NB3RT User's Manual (MNL-2865), Revision 1.0a",
     "url": "https://www.supermicro.com/manuals/superserver/8U/MNL-2865.pdf", "rev": "1.0a", "accessed": ACC,
     "note": "Figure 1-1 Front View p. 14, Figure 1-2 Control Panel p. 16, Figure 1-3 Rear View p. 18"},
    {"key": "mnl-2867", "kind": "user_guide", "title": "SYS-822GS-NB3RT User's Manual (MNL-2867), Revision 1.0a (same chassis; measured)",
     "url": "https://www.supermicro.com/manuals/superserver/8U/MNL-2867.pdf", "rev": "1.0a", "accessed": ACC},
]
for fn, ref in (("front", "MNL-2865 rev 1.0a Figure 1-1 Front View p. 14 (check) + MNL-2867 Figure 1-1 p. 15 (measured)"),
                ("rear", "MNL-2865 rev 1.0a Figure 1-3 Rear View p. 18 (check) + MNL-2867 Figure 1-3 p. 19 (measured)")):
    s8["faces"][fn]["src"] = ["mnl-2865", "mnl-2867"]
    s8["faces"][fn]["figure"]["src"] = "mnl-2865"
    s8["faces"][fn]["figure"]["ref"] = ref
    s8["faces"][fn]["figure"]["url"] = "https://www.supermicro.com/manuals/superserver/8U/MNL-2865.pdf"
    s8["faces"][fn]["figure"]["check"] += ("; 8126GS photo vs 822GS photo: OSFP x residual < 1 px (0.3 mm), y scale "
                                            "1.0144 vs x 1.0150, LAN1 0.6 px" if fn == "front" else "; same wall layout in MNL-2865 Fig. 1-3")
for f in s8["faces"]["front"]["features"]:
    if f["id"].startswith("m2-"):
        n = int(f["id"][3:]) + 8
        f["label"] = f"M.2 NVMe slot {n}"
        f["bay"] = n
    if f["id"] == "pcie1":
        f["label"] = "PCIe slot 1: FHHL 5.0 x16 (left, N-S)"
    if f["id"] == "pcie2":
        f["label"] = "PCIe slot 2: FHHL 5.0 x16 (right, N-S)"
OUT8 = os.path.join(os.path.dirname(HERE), "specs", "supermicro-as-8126gs-nb3rt.yaml")
with open(OUT8, "w") as f:
    f.write("# Generated by measure/supermicro-sys-822gs-nb3rt.py: edit that script, not this file.\n")
    yaml.safe_dump(s8, f, sort_keys=False, width=150, allow_unicode=True)
print("wrote", OUT8)
