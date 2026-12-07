"""Measurements for specs/supermicro-sys-422gs-nb3rt-lcc.yaml and specs/supermicro-as-4126gs-nb3rt-lcc.yaml
(writes both).

Sources: Supermicro Quick Reference Guides MNL-2917-QRG-100 (SYS-422GS-NB3RT-LCC) and MNL-2919-QRG-100
(AS-4126GS-NB3RT-LCC), https://www.supermicro.com/QuickRefs/superserver/4U/QRG-2917.pdf / QRG-2919.pdf,
accessed 2026-12-07. Each has a labelled front photo and a labelled rear photo, both taken from slightly above
(about 10 degrees), so each face was rectified from its four body corners (linear per row) and scaled by the
published body 448 x 174 mm. Pixel centres were read from the 422GS images (dark-blob detection with
scipy.ndimage, zoomed grid overlays). The 4126GS photos show the same chassis (same OSFP positions to 1 px after a
constant offset, same rear PSU/fan layout); the only visible difference is that its CPU-drawer coolant hoses
leave through the upper pair of grommet holes instead of the lower pair. Vendor images are not stored in the repo.

Run: ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-422gs-nb3rt-lcc.py
"""
import copy
import os
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
SPECS = os.path.join(os.path.dirname(HERE), "specs")
W, H, D = 448.0, 174.0, 896.8
ACC = "2026-12-07"


# front photo (QRG-2917 embedded image 1886 x 902 px): body corners TL (350,103) TR (1438,103) BL (357,515)
# BR (1430,515)
def fxy(px, py):
    t = (py - 103) / 412.0
    xl, xr = 350 + 7 * t, 1438 - 8 * t
    return round((px - xl) / (xr - xl) * W, 1), round((515 - py) / 412.0 * H, 1)


FSX, FSY = 1080.5 / W, 412 / H


def fs(wpx, hpx):
    return round(wpx / FSX, 1), round(hpx / FSY, 1)


# rear photo (QRG-2917 embedded image 1607 x 1071 px): TL (47,270) TR (1557,270) BL (57,848) BR (1550,848)
def rxy(px, py):
    t = (py - 270) / 578.0
    xl, xr = 47 + 10 * t, 1557 - 7 * t
    return round((px - xl) / (xr - xl) * W, 1), round((848 - py) / 578.0 * H, 1)


RSX, RSY = 1501.5 / W, 578 / H


def rs(wpx, hpx):
    return round(wpx / RSX, 1), round(hpx / RSY, 1)


def feat(id_, kind, label, xy, wh, **kw):
    f = {"id": id_, "kind": kind, "label": label, "x_mm": xy[0], "y_mm": xy[1], "w_mm": wh[0], "h_mm": wh[1]}
    f.update(kw)
    return f


def zone(id_, kind, label, xy, wh):
    return {"id": id_, "kind": kind, "label": label, "x_mm": xy[0], "y_mm": xy[1], "w_mm": wh[0], "h_mm": wh[1]}


front, rear = [], []
for i, px in enumerate([450, 574.5, 699.5, 825.5, 964, 1089, 1215, 1340]):
    front.append(feat(f"osfp{i + 1}", "port", f"OSFP {i + 1} (800G ConnectX-8 SuperNIC)", fxy(px, 163.5), fs(57, 24),
                      connector="osfp", port=f"ib{i}",
                      note="numbered 1-8 left to right as on the 8U sibling's silkscreen (not legible in this photo)"))
# GPU-drawer coolant hoses: four grommets, hoses (~0.6 m, QD-terminated) hang to the rack manifold
for i, px in enumerate([565, 660, 1135, 1230]):
    front.append(feat(f"lq-gpu{i + 1}", "liquid_connector", f"GPU-drawer coolant hose exit {i + 1}", fxy(px, 228),
                      (25, 25), shape="round", z_mm=40,
                      note=("flexible hose through a grommet, ending in a quick-disconnect coupling for the rack "
                            "manifold; supply/return not labelled in the QRG; QD type not published")))
# CPU-drawer: two grommet holes each side of the HHHL slots (upper ~21 mm, lower ~24 mm)
CPU_HOLES = {"upper": [(793.5, 386, 52), (1000, 386, 52)], "lower": [(793.5, 445, 59), (1000.5, 445, 61)]}


def cpu_holes(used):
    out = []
    for pos, holes in CPU_HOLES.items():
        for i, (px, py, d) in enumerate(holes):
            dmm = round(d / FSX, 1)
            if pos == used:
                out.append(feat(f"lq-cpu{i + 1}", "liquid_connector", f"CPU-drawer coolant hose exit {i + 1} ({pos} hole)",
                                fxy(px, py), (dmm, dmm), shape="round", z_mm=40,
                                note="hose through grommet to QD at the rack manifold; supply/return not labelled"))
            else:
                out.append(feat(f"cpu-hole-{pos}{i + 1}", "other", f"Unused coolant hose pass-through ({pos})",
                                fxy(px, py), (dmm, dmm), shape="round", colour=[0.12, 0.12, 0.13]))
    return out


front.append(feat("cpu-screw1", "latch", "Cold-plate cover thumbscrew (blue, left)", fxy(738.6, 412.7), (7, 7),
                  shape="round", colour="blue"))
front.append(feat("cpu-screw2", "latch", "Cold-plate cover thumbscrew (blue, right)", fxy(1056.8, 417), (7, 7),
                  shape="round", colour="blue"))
front.append(feat("pcie1", "pcie_slot", "PCIe slot 1: FHHL 5.0 x16 (left)", fxy(537, 368), fs(305, 100)))
front.append(feat("pcie2", "pcie_slot", "PCIe slot 2: FHHL 5.0 x16 (right)", fxy(1260, 368), fs(310, 100)))
for n, (px, py) in enumerate([(395, 372), (670, 374), (1123, 374), (1402, 373)]):
    front.append(feat(f"pcie-latch{n + 1}", "latch", "PCIe slot carrier latch", fxy(px, py), fs(22, 28)))
front.append(feat("hhhl1", "pcie_slot", "PCIe slot 3: HHHL 5.0 x16 (optional, left)", fxy(868, 400), fs(45, 150)))
front.append(feat("hhhl2", "pcie_slot", "PCIe slot 4: HHHL 5.0 x16 (optional, right; carries the optional VGA)", fxy(925, 400),
                  fs(45, 150)))
front.append(feat("vga", "video", "VGA (optional, on HHHL bracket)", fxy(924, 405.5), fs(20, 35), orient="vertical"))
for i, px in enumerate([453.5, 490]):
    front.append(feat(f"m2-{i}", "drive_bay", f"M.2 NVMe hot-swap bay {i + 8}", fxy(px, 464), fs(23, 77), form="M.2", bay=i + 8,
                      tol_mm=4, note="partly behind a hose in the photo"))
for i, px in enumerate([542, 581, 619.5, 658.5, 1134.5, 1173.5, 1212.5, 1251.5]):
    front.append(feat(f"bay{i}", "drive_bay", f"E1.S NVMe bay {i}", fxy(px, 471), fs(38, 88), form="E1.S", bay=i,
                      tol_mm=4, note="numbering 0-7 left to right per the product-page front callout figure; bays 0 and 5-7 partly behind hoses"))
front.append(feat("usb2", "usb", "USB 2.0 Type-A", fxy(1309.5, 434.5), fs(20, 15), orient="vertical"))
front.append(feat("minidp", "video", "Mini DisplayPort", fxy(1312, 460), fs(18, 11)))
front.append(feat("usb3", "usb", "USB 3.0 Type-A (blue)", fxy(1310, 490), fs(20, 15), colour="blue", tol_mm=5,
                  note="partly behind a callout arrow in the photo"))
front.append(feat("lan1", "port", "10GbE LAN 1 RJ45 (X710)", fxy(1346.5, 445), fs(31, 26), connector="rj45", port="eth0",
                  note="QRG 'LAN Ports' = stacked pair; upper = LAN1 assumed"))
front.append(feat("lan2", "port", "10GbE LAN 2 RJ45 (X710)", fxy(1346, 482), fs(31, 26), connector="rj45", port="eth1"))
front.append(feat("bmc", "port", "BMC 1GbE RJ45", fxy(1395.5, 487), fs(41, 26), connector="rj45", port="bmc"))
front.append(feat("vent-io", "vent", "Vent grille above BMC port", fxy(1395, 447), fs(40, 30)))
front.append(feat("service-tag", "label", "Service tag pull-out (BMC unique password)", fxy(1366, 511), fs(76, 7)))
# control panel (QRG-2917 'Control Panel' diagram: Power LED + Power button, NIC2 LED / UID-BMC-reset button / NIC1
# LED, Power Fail LED / Information LED, Supermicro badge). In the 4126GS QRG front photo the panel's lower half is
# visible between the hoses: badge centre at (424, 479) px there = (407.5, 492.5) px in the 422GS frame (4126 image
# is offset +16.5 / -13.5 px from the 422 image, from the OSFP centres) = (21.4, 9.5) mm. Cross-check: the badge of
# the same panel on the SYS-422GS-NB3RT-ALC product photo sits at x 20 mm, y 7 mm from the CPU-drawer corner. The other items are placed from the badge with the
# offsets measured on the same panel in the 8U SYS-822GS-NB3RT front photo (QRG-2867, 2.66 px/mm; the QRG diagrams
# of the two panels match: LED columns +-4.3 mm, power button 17.4 mm above the badge).
BX, BY = 21.4, 9.5
CP_NOTE = ("panel lower half visible in the AS-4126GS QRG photo (badge measured); items placed from the badge with the "
           "8U sibling panel's measured offsets (same panel per the QRG control-panel diagrams)")
front.append(feat("cp-badge", "label", "Control panel Supermicro badge", (BX, BY), (8, 3), tol_mm=4, note=CP_NOTE))
for id_, kind, lab, dx, dy, wh, col in [
        ("pwr", "button", "Power button", 0, 17.4, (6, 6), "red"),
        ("uid", "button", "UID button (hold: BMC reset)", 0, 10.6, (5, 5), "blue"),
        ("led-pwr", "led", "Power LED", -4.0, 17.4, (2.5, 2), "green"),
        ("led-nic2", "led", "NIC (LAN2) LED", -4.0, 10.9, (2.5, 2), "green"),
        ("led-nic1", "led", "NIC (LAN1) LED", 4.3, 10.9, (2.5, 2), "green"),
        ("led-pwrfail", "led", "Power Fail LED", -3.8, 4.1, (2.5, 2), "red"),
        ("led-info", "led", "Information LED", 4.7, 4.1, (2.5, 2), "red")]:
    front.append(feat(id_, kind, lab, (round(BX + dx, 1), round(BY + dy, 1)), wh,
                      shape="round", colour=col, tol_mm=5, note=CP_NOTE))
front.append(feat("handle-gpu-l", "handle", "GPU drawer handle (left)", fxy(315, 245), fs(60, 110), on_ear=True, z_mm=30))
front.append(feat("handle-gpu-r", "handle", "GPU drawer handle (right)", fxy(1475, 245), fs(60, 110), on_ear=True, z_mm=30))
front.append(feat("handle-cpu-l", "handle", "CPU drawer handle (left)", fxy(318, 365), fs(60, 90), on_ear=True, z_mm=30))
front.append(feat("handle-cpu-r", "handle", "CPU drawer handle (right)", fxy(1472, 365), fs(60, 90), on_ear=True, z_mm=30))
fzones = [
    zone("z-nic", "io_zone", "GPU drawer: CX-8 NIC bezel (8x OSFP)", fxy(894, 144), fs(1088, 82)),
    zone("z-gpu-lq", "zone", "GPU drawer: coolant hose exits", fxy(894, 243), fs(1088, 115)),
    zone("z-cpu", "io_zone", "CPU drawer: PCIe, drives, I/O, coolant hose exits", fxy(894, 410), fs(1080, 210)),
]

# ---- rear (QRG 'Rear Features': PSU 1-4 top row, FAN 1-4 bottom row)
for n, (x0, x1) in enumerate([(56, 431), (431, 800), (800, 1169), (1169, 1537)], start=1):
    rear.append(feat(f"psu{n}", "psu", f"PSU {n} (6600 W)", rxy((x0 + x1) / 2, 409.5), rs(x1 - x0 - 6, 281), psu_slot=n))
    ix = [109.5, 477, 846.5, 1217][n - 1]
    for k, (ab, iy) in enumerate([("A", 360), ("B", 480)]):
        rear.append(feat(f"psu{n}-inlet-{ab.lower()}", "power_inlet", f"PSU {n} AC inlet {ab} (C20)", rxy(ix, iy),
                         (24, 32), connector="c20", port=f"PSU{n}-{ab}",
                         note="two C20 inlets per PSU, stacked; upper = A assumed"))
    rear.append(feat(f"psu{n}-latch", "latch", f"PSU {n} release latch (red)", rxy(x1 - 30, 505), rs(24, 80), colour="red"))
    rear.append(feat(f"psu{n}-led", "led", f"PSU {n} status LED", rxy(x0 + 19, 287), (3, 3), shape="round",
                     colour="green", note="lamp top-left of each PSU face; colour not stated in the QRG"))
for n, (x0, x1) in enumerate([(225, 512), (512, 800), (800, 1094), (1094, 1381)], start=1):
    rear.append(feat(f"fan{n}", "fan", f"Fan {n}", rxy((x0 + x1) / 2, 703), rs(x1 - x0 - 4, 282)))
rear.append(feat("blank-l", "other", "Blank cover (left of fans)", rxy(140, 700), rs(165, 288), colour=[0.62, 0.63, 0.65]))
rear.append(feat("blank-r", "other", "Blank cover (right of fans)", rxy(1465, 700), rs(165, 288), colour=[0.62, 0.63, 0.65]))
rzones = [zone("z-psu", "psu_zone", "PSU bays (4x 6600 W, 2+2)", rxy(797, 409.5), rs(1485, 281)),
          zone("z-fans", "fan_zone", "Fans 1-4", rxy(803, 703), rs(1160, 282))]


def figure(qrg, which, img, px, ref, check):
    fig = "1-1 Front View" if which == "Front" else "1-3 Rear View"
    return {"src": f"mnl-{qrg}", "ref": f"MNL-{qrg} rev 1.0a Figure {fig} (= QRG-{qrg} {which} Features photo; px are the QRG embedded image {img})",
            "url": f"https://www.supermicro.com/QuickRefs/superserver/4U/QRG-{qrg}.pdf", "orthographic": False,
            "labelled": True, "px_per_mm": px, "scale_ref": ref, "check": check}


FRONT_CHECK = ("x/y scale differ 1.8 % (camera ~10 deg above); OSFP opening 23.6 x 10.1 mm (8U sibling 24.0 x 9.8); "
               "OSFP pitch 51.8 mm = 8U sibling 51.8 mm; residual keystone 1.4 % rectified linearly")
REAR_CHECK = ("x/y scale differ 0.9 %; PSU pitch 110.0 mm vs 111.6 mm on the 8U sibling (same 6600 W PSU); fan module "
              "86 x 85 mm vs 87 x 84 mm on the 8U sibling")


def spec_for(eid, title, qrg, model, used_hole, extra_note, front_img, rear_img, pp_img, pages):
    feats = copy.deepcopy(front) + cpu_holes(used_hole)
    return {
        "id": eid, "title": title, "lod": 300,
        "lod_note": ("All ports, bays, PSUs, inlets, fans, slots and coolant hose exits placed from the QRG photos at "
                     "tol 3-5 mm (rectified-photo). Control panel: badge measured where the AS-4126GS photo shows it between "
                     "the hoses, buttons/LEDs placed from it with the 8U sibling panel's offsets (tol 5). Bay (0-7 E1.S, "
                     "8-9 M.2) and slot (1-4) numbering from the product-page callout figures. "
                     "Coolant QD couplings hang on ~0.6 m hoses, so only the hose exits are positioned. " + extra_note),
        "body": {"w_mm": W, "d_mm": D, "h_mm": H, "note": "published (datasheet); scale reference for both faces"},
        "ears": {"w_mm": 14.5, "t_mm": 3, "tol_mm": 3, "note": "measured ~35 px in the front photo"},
        "sources": [
            {"key": "pp-front", "kind": "product_page", "title": f"{model} product page, 'Front View - System' callout figure "
             "(drive bay 0-9 and PCIe slot 1-4 numbering)", "url": pp_img, "accessed": ACC},
            {"key": f"qrg-{qrg}", "kind": "user_guide", "title": f"SuperServer {model} Quick Reference Guide (MNL-{qrg}-QRG-100)",
             "url": f"https://www.supermicro.com/QuickRefs/superserver/4U/QRG-{qrg}.pdf", "date": "2026", "accessed": ACC},
            {"key": f"mnl-{qrg}", "kind": "user_guide", "title": f"{model} User's Manual (MNL-{qrg}), Revision 1.0a",
             "url": f"https://www.supermicro.com/manuals/superserver/4U/MNL-{qrg}.pdf", "rev": "1.0a", "accessed": ACC,
             "note": (f"Figure 1-1 Front View p. {pages[0]}, Figure 1-2 Control Panel p. {pages[1]}, Figure 1-3 Rear View "
                      f"p. {pages[2]}: the same photographs as the QRG (manual images are the QRG images scaled 1/2.26 "
                      "front, 1/2.89 rear) and the same control-panel diagram, so the QRG pixels are used; the manual has "
                      "no line drawings or panel dimensions")},
        ],
        "faces": {
            "front": {"src": [f"qrg-{qrg}"], "conf": "derived", "method": "rectified-photo", "tol_mm": 3.5,
                      "figure": figure(qrg, "Front", front_img, {"x": round(FSX, 3), "y": round(FSY, 3)},
                                       "body corners TL (350,103) TR (1438,103) BL (357,515) BR (1430,515) px (QRG-2917 image) = 448 x 174 mm",
                                       FRONT_CHECK),
                      "zones": copy.deepcopy(fzones), "features": feats},
            "rear": {"src": [f"qrg-{qrg}"], "conf": "derived", "method": "rectified-photo", "tol_mm": 3.5,
                     "figure": figure(qrg, "Rear", rear_img, {"x": round(RSX, 3), "y": round(RSY, 3)},
                                      "body corners TL (47,270) TR (1557,270) BL (57,848) BR (1550,848) px (QRG-2917 image) = 448 x 174 mm",
                                      REAR_CHECK),
                     "zones": copy.deepcopy(rzones), "features": copy.deepcopy(rear)},
        },
    }


specs = {
    "supermicro-sys-422gs-nb3rt-lcc": spec_for(
        "supermicro-sys-422gs-nb3rt-lcc", "Supermicro SYS-422GS-NB3RT-LCC (4U liquid, HGX B300)", "2917",
        "SYS-422GS-NB3RT-LCC", "lower", "", "1886 x 902 px", "1607 x 1071 px",
        "https://www.supermicro.com/files_SYS/images/System/SYS-422GS-NB3RT-LCC_callout_front.jpg", (14, 15, 16)),
    "supermicro-as-4126gs-nb3rt-lcc": spec_for(
        "supermicro-as-4126gs-nb3rt-lcc", "Supermicro AS-4126GS-NB3RT-LCC (4U liquid, HGX B300, AMD)", "2919",
        "AS-4126GS-NB3RT-LCC", "upper",
        ("Layout reused from the SYS-422GS-NB3RT-LCC measurement: the QRG-2919 photos show the same chassis "
         "(chassis CSE-GP405LTS-R000NP per MNL-2919; OSFP centres agree to 1 px after a constant offset, rear PSU/fan "
         "layout identical); only the CPU-drawer hoses differ (upper holes used)."),
        "1886 x 869 px", "1922 x 1131 px",
        "https://www.supermicro.com/files_SYS/images/System/AS%20-4126GS-NB3RT-LCC_callout_front.jpg", (13, 14, 15)),
}
for eid, s in specs.items():
    p = os.path.join(SPECS, eid + ".yaml")
    with open(p, "w") as f:
        f.write("# Generated by measure/supermicro-sys-422gs-nb3rt-lcc.py: edit that script, not this file.\n")
        yaml.safe_dump(s, f, sort_keys=False, width=150, allow_unicode=True)
    print("wrote", p)
