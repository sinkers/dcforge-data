"""Spec for supermicro-as-8125gs-tnhr, derived from the SYS-821GE-TNHR measurement (sibling chassis).

Basis: no AS-8125GS-TNHR manual is in vendor-docs/supermicro/index.json. AS-8125GS-TNHR and SYS-821GE-TNHR share
chassis CSE-GP801TS (equipment YAMLs; MNL-2596 and the AS-8125GS-TNMR2 manual MNL-2671 both name CSE-GP801TS), so
the chassis-fixed features measured from MNL-2596 (GPU tray, front fans 1-5, tray handles, rear fans, PSUs) keep
their measured tolerance. The motherboard tray differs (AMD H13DSG-O-CPU-D vs Intel X13DEG-OAD), so front drive bays,
I/O panel, control panel and the rear expansion tray are estimates (tol 10). Inventory per the AS-8125GS-TNHR YAML:
16 NVMe + 2 SATA bays (bay 18 dropped).

Run after measure/supermicro-sys-821ge-tnhr.py:
  ~/.venvs/xl/bin/python catalogue/models3d/measure/supermicro-as-8125gs-tnhr.py
"""
import copy
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _smc_manual import SPECS, write  # noqa: E402

base = yaml.safe_load(open(os.path.join(SPECS, "supermicro-sys-821ge-tnhr.yaml")))
spec = copy.deepcopy(base)
spec["id"] = "supermicro-as-8125gs-tnhr"
spec["title"] = "Supermicro AS-8125GS-TNHR (8U air, HGX H100/H200, AMD EPYC)"
spec["lod"] = 200
spec["lod_note"] = ("Sibling-chassis basis: no AS-8125GS-TNHR manual available; chassis CSE-GP801TS is shared with SYS-821GE-TNHR, "
                    "whose MNL-2596 rev 1.1 figures (p10 Fig 1-1, p11 Fig 1-2, p12 Fig 1-3, p14 Fig 1-4) were measured. GPU tray, "
                    "fans, tray handles and PSUs keep tol 5; motherboard-tray front (drive bays, I/O panel, control panel) and the "
                    "rear expansion tray are estimates (tol 10) because the AMD motherboard tray is not shown in any available "
                    "manual. LOD 200 until an AS-8125GS-TNHR figure is measured.")
EST = "position from the SYS-821GE-TNHR (same CSE-GP801TS chassis) motherboard tray; the AMD tray may differ"
for fname, prefixes in (("front", ("bay", "io", "bmc", "usb", "vga", "led-", "uid", "service-tag", "cp", "pwr")),
                        ("rear", ("pcie",))):
    out = []
    for f in spec["faces"][fname]["features"]:
        if fname == "front" and f["id"] == "bay18":
            continue
        if f["id"].startswith(prefixes):
            f["conf"], f["tol_mm"], f["note"] = "estimate", 10, EST
        if fname == "front" and f["id"] in ("bay12", "bay13", "bay14", "bay15"):
            f["label"] = f["label"].replace(" (needs optional NIC kit)", "")
        out.append(f)
    spec["faces"][fname]["features"] = out
spec["faces"]["front"]["zones"][-1]["label"] = "Motherboard tray (estimate from sibling): 18 drive bays + I/O panel"
for face in spec["faces"].values():
    face["figure"]["ref"] = "SIBLING SYS-821GE-TNHR: " + face["figure"]["ref"]
spec["sources"][0]["note"] = "sibling-chassis source (CSE-GP801TS shared with SYS-821GE-TNHR); " + spec["sources"][0].get("note", "")
write(__file__, spec)
