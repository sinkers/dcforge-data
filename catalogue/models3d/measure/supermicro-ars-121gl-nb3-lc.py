"""Measurements for specs/supermicro-ars-121gl-nb3-lc.yaml (writes the spec).

Supermicro publishes no figure, manual or dimensions for the GB300 NVL72 compute tray ARS-121GL-NB3-LC (product
page, SRS-GB300-NVL72 page and manual index checked 2026-12-07). Its sibling, the ARS-121GL-NBO-LCC NVL72 compute
tray (Quick Reference Guide MNL-2846-QRG-100, https://www.supermicro.com/QuickRefs/superserver/1U/QRG-2846.pdf),
has straight-on front (1943 x 326 px) and rear (1950 x 335 px) photographs. The rear (liquid QDs, 50 V busbar clip,
4x2 NVLink cartridge connectors) is the MGX NVL72 blind-mate interface fixed by the rack, shared by GB200 and
GB300 trays; it agrees with the NVIDIA reference-tray positions to 1-3 mm, so it is used as measured (tol 4). The
front is the sibling's layout (2 BlueField-3, 4 OSFP, 8 E1.S, front I/O panel), which matches the GB300 tray's
published inventory but is not confirmed for this SKU, so front features are conf: estimate, tol 10.
Body: the rear photo's body aspect 1836 x 182 px = 10.09 agrees with the assumed 438 x 43.6 mm (10.05, 0.4 %).

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-ars-121gl-nb3-lc.py
"""
import os
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "specs", "supermicro-ars-121gl-nb3-lc.yaml")
W, H, D = 438.4, 43.6, 766.0
ACC = "2026-12-07"
QRG = "https://www.supermicro.com/QuickRefs/superserver/1U/QRG-2846.pdf"

# rear photo: body x 62..1898 px, y 108..290 px
RSX, RSY = 1836 / W, 182 / H


def rxy(px, py):
    return round((px - 62) / RSX, 1), round((290 - py) / RSY, 1)


def rs(w, h):
    return round(w / RSX, 1), round(h / RSY, 1)


# front photo: body x 35..1905 px, y 118..298 px (camera slightly above: sx/sy differ 3 %)
FSX, FSY = 1870 / W, 180 / H


def fxy(px, py):
    return round((px - 35) / FSX, 1), round((298 - py) / FSY, 1)


def fs(w, h):
    return round(w / FSX, 1), round(h / FSY, 1)


def feat(id_, kind, label, xy, wh, **kw):
    f = {"id": id_, "kind": kind, "label": label, "x_mm": xy[0], "y_mm": xy[1], "w_mm": wh[0], "h_mm": wh[1]}
    f.update(kw)
    return f


EST = {"conf": "estimate", "tol_mm": 10,
       "note": "position from the sibling ARS-121GL-NBO-LCC front photo (QRG-2846); GB300 tray front not published"}

front = []
for i, px in enumerate([153, 350, 1453, 1650]):
    front.append(feat(f"osfp{i + 1}", "port", f"OSFP {i + 1} (ConnectX-8 800G)", fxy(px, 255), fs(100, 50),
                      connector="osfp", **EST))
for side, rj, q1, q2 in (("1", (180, 160), (337, 160), (430, 160)), ("2", (1478, 160), (1635, 158), (1729, 158))):
    front.append(feat(f"bf3-{side}-p1", "port", f"BlueField-3 DPU {side} port 1 (QSFP112)", fxy(*q1), fs(87, 46),
                      connector="qsfp112", **EST))
    front.append(feat(f"bf3-{side}-p2", "port", f"BlueField-3 DPU {side} port 2 (QSFP112)", fxy(*q2), fs(87, 46),
                      connector="qsfp112", **EST))
    front.append(feat(f"bf3-{side}-oob", "port", f"BlueField-3 DPU {side} OOB 1GbE RJ45", fxy(*rj), fs(74, 46),
                      connector="rj45", **EST))
front.append(feat("lan", "port", "LAN port (RJ45, on the left OSFP card bracket)", fxy(508, 255), fs(71, 50),
                  connector="rj45", **EST))
for i, px in enumerate([655, 724.5, 795, 864.5, 933, 1002, 1071.5, 1139.5]):
    front.append(feat(f"bay{i}", "drive_bay", f"E1.S NVMe bay {i}", fxy(px, 208), fs(64, 170), form="E1.S", bay=i, **EST))
for id_, kind, lab, xy, wh, extra in [
        ("pwr", "button", "Power button", (1197, 140), (5, 5), {"shape": "round", "colour": "green"}),
        ("uid", "button", "UID button / LED", (1241, 140), (5, 5), {"shape": "round", "colour": "blue"}),
        ("reset", "button", "Reset button", (1284, 140), (5, 5), {"shape": "round"}),
        ("led-bmc1", "led", "BMC LED", (1192, 187), (2.5, 2), {"colour": "green"}),
        ("led-bmc2", "led", "BMC LED", (1244, 187), (2.5, 2), {"colour": "amber"}),
        ("bmc", "port", "BMC 1GbE RJ45", (1213, 212), fs(54, 42), {"connector": "rj45"}),
        ("usb", "usb", "USB 3.0 Type-A", (1213, 254), fs(54, 20), {"colour": "blue"}),
        ("micro-usb", "usb", "Micro-USB (console)", (1280, 187), (8, 3.5), {}),
        ("led-nvl", "led", "NVLink LED", (1291, 208), (2.5, 2.5), {"shape": "round", "colour": "green"}),
        ("led-fault", "led", "System fault LED", (1291, 227), (2.5, 2.5), {"shape": "round", "colour": "amber"}),
        ("minidp", "video", "Mini DisplayPort", (1282, 258), fs(30, 22), {})]:
    front.append(feat(id_, kind, lab, fxy(*xy), wh, **extra, **EST))
fzones = [{"id": z, "kind": k, "label": lab, "x_mm": xy[0], "y_mm": xy[1], "w_mm": wh[0], "h_mm": wh[1]}
          for z, k, lab, xy, wh in [
              ("z-left", "io_zone", "Left: BlueField-3 (top) + OSFP card (bottom)", fxy(320, 208), fs(570, 180)),
              ("z-drives", "drive_zone", "8x E1.S", fxy(897, 208), fs(560, 180)),
              ("z-fio", "io_zone", "Front I/O panel", fxy(1245, 208), fs(160, 180)),
              ("z-right", "io_zone", "Right: BlueField-3 (top) + OSFP card (bottom)", fxy(1600, 208), fs(590, 180))]]

rear = [
    feat("lq-return", "liquid_connector", "Liquid QD out (return, red ring)", rxy(136, 186), (20, 20), shape="round",
         z_mm=33, note="blind-mate QD to the rack manifold; reference tray 16.9, 27.1"),
    feat("lq-supply", "liquid_connector", "Liquid QD in (supply, blue ring)", rxy(1820, 188), (20, 20), shape="round",
         z_mm=33, note="reference tray 420.2, 27.8"),
    feat("busbar-clip", "other", "Bus bar clip (50 V DC)", rxy(970.5, 206), rs(101, 148),
         note="reference tray 217.7, 25.5; photo is slightly from above, so y may read low"),
]
for g, gx in enumerate([369, 682, 1273.5, 1588]):
    for k, dx in enumerate((-68, 68)):
        n = g * 2 + k + 1
        rear.append(feat(f"nvlink{n}", "port", f"NVLink cartridge connector {n}", rxy(gx + dx, 233), rs(128, 57)))
        rear.append(feat(f"nvlink{n}-guide", "latch", f"NVLink connector {n} guide/latch block",
                         rxy(gx + (-84 if k == 0 else 76), 167), rs(50, 60)))
rzones = [{"id": "z-nvlink", "kind": "io_zone", "label": "NVLink spine connectors (4x2)", "x_mm": 216.5, "y_mm": 22,
           "w_mm": 360, "h_mm": 35}]

spec = {
    "id": "supermicro-ars-121gl-nb3-lc",
    "title": "Supermicro ARS-121GL-NB3-LC (1U GB300 NVL72 compute tray)",
    "lod": 200,
    "lod_note": ("Rear (QDs, busbar clip, 8 NVLink connectors) measured from Supermicro's sibling NVL72 tray "
                 "ARS-121GL-NBO-LCC rear photo (QRG-2846): same MGX blind-mate interface, agrees with the NVIDIA "
                 "reference tray to 1-3 mm, tol 4. Front laid out from the sibling's front photo (conf estimate, tol 10): "
                 "Supermicro publishes no figure, manual or dimensions for the NB3-LC itself, and the sibling (MNL-2846) "
                 "is a GB200 tray with ConnectX-7 OSFP cards, so its front is not confirmed for the GB300/CX-8 tray: LOD 200."),
    "estimated": True,
    "body": {"w_mm": W, "d_mm": D, "h_mm": H,
             "note": ("not published for the NB3-LC; taken from the sibling GB200 NVL72 tray ARS-121GL-NBO-LCC, MNL-2846 rev 1.0 "
                      "Appendix B 'Form Factor 1U: 438.4 x 43.6 x 766 mm (W x H x D)', chassis CSE-MG104TS-R000NDFP; equals the "
                      "MGX reference tray envelope; W/H agree with the rear photo aspect (10.09 vs 10.06)")},
    "ears": {"w_mm": 22.3, "t_mm": 2},
    "sources": [
        {"key": "mnl-2846", "kind": "user_guide",
         "title": "ARS-121GL-NBO-LCC User's Manual (MNL-2846), Revision 1.0: sibling GB200 NVL72 compute tray",
         "url": "https://www.supermicro.com/manuals/superserver/1U/MNL-2846.pdf", "rev": "1.0", "accessed": ACC,
         "note": ("Figure 1-1 System: Front View p. 9 and Figure 1-7 System: Rear View p. 13 (the same photographs as QRG-2846); "
                  "Appendix B form factor. Basis for this spec. Not used: MNL-2508 (indexed under ARS-121GL-NBO-LCC but shows a "
                  "1U 2.5-inch-bay Grace server) and MNL-2880 (ARS-121GL-NB2B-LCC, standalone GB200 NVL4 1U)")},
        {"key": "qrg-2846", "kind": "user_guide",
         "title": "SuperServer ARS-121GL-NBO-LCC Quick Reference Guide (MNL-2846-QRG-100), sibling NVL72 tray", "url": QRG,
         "date": "2026", "accessed": ACC},
        {"key": "mgx-ref", "kind": "other",
         "title": "Reference GB300 tray dimensions and rear layout via specs/nvidia-gb300-compute-tray.yaml (Lenovo LP2357)",
         "url": "https://lenovopress.lenovo.com/lp2357.pdf", "accessed": ACC},
    ],
    "faces": {
        "front": {"src": ["mnl-2846", "qrg-2846"], "conf": "estimate", "method": "rectified-photo", "tol_mm": 10,
                  "figure": {"src": "qrg-2846", "ref": "MNL-2846 rev 1.0 Figure 1-1 System: Front View p. 9 (sibling ARS-121GL-NBO-LCC; = QRG-2846 photo, 1943 x 326 px)",
                             "url": QRG, "orthographic": False, "labelled": True,
                             "px_per_mm": {"x": round(FSX, 3), "y": round(FSY, 3)},
                             "scale_ref": "body 1870 x 180 px = 438 x 43.6 mm",
                             "check": "OSFP cage 23.4 mm wide (OSFP ~23); sx/sy differ 3 % (camera above)"},
                  "zones": fzones, "features": front},
        "rear": {"src": ["mnl-2846", "qrg-2846", "mgx-ref"], "conf": "derived", "method": "scaled-figure", "tol_mm": 4,
                 "figure": {"src": "qrg-2846", "ref": "MNL-2846 rev 1.0 Figure 1-7 System: Rear View p. 13 (sibling ARS-121GL-NBO-LCC; = QRG-2846 photo, 1950 x 335 px)",
                            "url": QRG, "orthographic": True, "labelled": True,
                            "px_per_mm": {"x": round(RSX, 3), "y": round(RSY, 3)},
                            "scale_ref": "body 1836 px = 438 mm; 182 px = 43.6 mm",
                            "check": ("sx/sy differ 0.4 %; QD centres 17.7 / 419.6 mm vs reference tray 16.9 / 420.2; busbar "
                                      "216.7 vs 217.7 mm")},
                 "zones": rzones, "features": rear},
    },
}
with open(OUT, "w") as f:
    f.write("# Generated by measure/supermicro-ars-121gl-nb3-lc.py: edit that script, not this file.\n")
    yaml.safe_dump(spec, f, sort_keys=False, width=150, allow_unicode=True)
print("wrote", OUT, len(front), "front", len(rear), "rear")
