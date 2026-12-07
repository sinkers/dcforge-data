"""Spec for supermicro-sys-a21ge-nbrt, derived from the AS-A126GS-TNBR measurement (sibling chassis).

Basis: no SYS-A21GE-NBRT manual is in vendor-docs/supermicro/index.json. Both systems use chassis
CSE-GP1001TS-R000NPF (equipment YAMLs), so the chassis-fixed features measured from MNL-2800 (front fans 1-5, GPU
drawer, rear fans 6-15, PSUs 1-6, LPIO drawer with 8 LP slots, LAN/IPMI) are reused at their measured tolerance.
The front motherboard-tray band differs by motherboard (X13DEG-D here vs H14DSG-OD), so its features (FHHL slots,
drive trays, M.2, USB, VGA, control panel) are kept as estimates (tol 10) and the E1.S bays (not in the A21GE
inventory) are dropped; the 8 NVMe + 2 SATA trays become 10 U.2 bays per the A21GE inventory.

Run after measure/supermicro-as-a126gs-tnbr.py:
  ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-sys-a21ge-nbrt.py
"""
import copy
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import SPECS, write  # noqa: E402

base = yaml.safe_load(open(os.path.join(SPECS, "supermicro-as-a126gs-tnbr.yaml")))
spec = copy.deepcopy(base)
spec["id"] = "supermicro-sys-a21ge-nbrt"
spec["title"] = "Supermicro SYS-A21GE-NBRT (10U air, HGX B200, Intel Xeon 5th gen)"
spec["lod"] = 200
spec["lod_note"] = ("Sibling-chassis basis: no SYS-A21GE-NBRT manual available; chassis CSE-GP1001TS-R000NPF is shared with "
                    "AS-A126GS-TNBR, whose MNL-2800 rev 1.00 figures (p15 Fig 1-1, p16 Fig 1-2, p17 Fig 1-3) were measured. "
                    "Chassis-fixed features (fans, PSUs, LPIO drawer, LAN/IPMI) keep tol 4-5; the front motherboard-tray band "
                    "(FHHL slots, 10 drive trays, M.2, USB, VGA, control panel) is an estimate (tol 10) because the X13DEG-D "
                    "tray is not shown in any available manual. LOD 200 until a SYS-A21GE-NBRT figure is measured.")
band = ("pcie2", "pcie3", "m2-", "nvme", "sata", "usb", "vga", "cp", "led-", "uid", "pwr")
feats = []
for f in spec["faces"]["front"]["features"]:
    if f["id"].startswith("e1s"):
        continue
    if f["id"].startswith(band):
        f["conf"] = "estimate"
        f["tol_mm"] = 10
        f["note"] = ("position from the AS-A126GS-TNBR (same chassis) motherboard tray; the SYS-A21GE-NBRT X13DEG-D tray "
                     "may differ")
        if f["id"].startswith("nvme"):
            f["label"] = f["label"].replace("2.5in NVMe hot-swap tray", "2.5in U.2 NVMe hot-swap bay")
        if f["id"].startswith("sata"):
            n = 8 + int(f["id"][4:])
            f["id"], f["label"], f["bay"], f["form"] = f"nvme{n}", f"2.5in U.2 NVMe hot-swap bay {n}", n, "U.2"
    feats.append(f)
spec["faces"]["front"]["features"] = feats
for z in spec["faces"]["front"]["zones"]:
    if z["id"] == "z-io":
        z["label"] = "Motherboard tray (estimate from sibling): 2x FHHL, 10x U.2, M.2, USB, VGA, CP"
for face in spec["faces"].values():
    face["figure"]["ref"] = "SIBLING AS-A126GS-TNBR: " + face["figure"]["ref"]
    face["conf"] = "derived"
spec["sources"][0]["note"] = ("sibling-chassis source (CSE-GP1001TS-R000NPF shared with AS-A126GS-TNBR); "
                              + spec["sources"][0].get("note", ""))
write(__file__, spec)
