#!/usr/bin/env python3
"""Schema checks for every catalogue file (run by CI; needs PyYAML and jsonschema).

    python3 scripts/check_schema.py [--root .]

- catalogue/architectures/*.yaml  against schema/<version>/architecture.schema.json
- catalogue/equipment/*.yaml      against schema/<version>/equipment.schema.json (lean seed items)
- every equipment item's category (seed items and catalogue/models/**) is in schema/<version>/categories.yaml;
- every YAML and JSON file under catalogue/ and sources/ parses; ids are unique; file name matches id where the
  convention applies; no item is marked public: false (private data belongs in a private project overlay)
(catalogue/models/** is checked by the equipment@0.2 validator in sd-dc: dcforge/equipment/tools/validate.py.)
"""
import argparse
import json
import pathlib
import sys

import yaml


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    root = pathlib.Path(a.root)
    version = (root / "schema" / "VERSION").read_text().split()[0]
    sdir = root / "schema" / version
    errors = []
    try:
        import jsonschema
    except ImportError:
        sys.exit("pip install jsonschema")

    def schema_check(glob, schema_file):
        schema = json.loads((sdir / schema_file).read_text())
        v = jsonschema.Draft202012Validator(schema)
        n = 0
        for p in sorted(root.glob(glob)):
            d = yaml.safe_load(p.read_text())
            for e in v.iter_errors(json.loads(json.dumps(d, default=str))):
                errors.append(f"{p}: {'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message[:200]}")
            if d.get("id") != p.stem:
                errors.append(f"{p}: id {d.get('id')!r} does not match the file name")
            n += 1
        return n

    cats = yaml.safe_load((sdir / "categories.yaml").read_text())
    allowed = set(cats["categories"])

    na = schema_check("catalogue/architectures/*.yaml", "architecture.schema.json")
    ne = schema_check("catalogue/equipment/*.yaml", "equipment.schema.json")
    nf, ids = 0, {}
    for p in sorted(list(root.glob("catalogue/**/*.yaml")) + list(root.glob("sources/*.yaml"))
                    + list(root.glob("catalogue/**/*.json"))):
        try:
            d = json.loads(p.read_text()) if p.suffix == ".json" else yaml.safe_load(p.read_text())
        except Exception as ex:  # noqa: BLE001
            errors.append(f"{p}: does not parse: {ex}")
            continue
        nf += 1
        if isinstance(d, dict):
            if d.get("public") is False:
                errors.append(f"{p}: marked public: false; private data goes in a project overlay, not here")
            if p.parts[-3:-1] in (("catalogue", "equipment"),) or "models" in p.parts[:-1] and "models3d" not in p.parts:
                i = d.get("id")
                i = i.get("v") if isinstance(i, dict) else i
                group = "seed" if "equipment" in p.parts else "models"   # a model may override a seed item by id
                c = d.get("category")
                c = c.get("v") if isinstance(c, dict) else c
                if c not in allowed:
                    errors.append(f"{p}: category {c!r} is not in schema/{version}/categories.yaml")
                if i:
                    if (group, i) in ids:
                        errors.append(f"{p}: id {i} also in {ids[(group, i)]}")
                    ids.setdefault((group, i), p)
    for e in errors:
        print("ERR", e)
    print(f"{na} architectures, {ne} seed items, {nf} files parsed; {len(errors)} errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
