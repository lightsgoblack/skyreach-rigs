#!/usr/bin/env python3
"""Build the community rig list (index.json) from a folder of .skyrig and .skydevice files.

Usage: python3 scripts/build_index.py . --out index.json [--out index.json]

Checks only what a host must: each file is JSON of the right kind, under the size limit, with a unique code
or id. Skyreach checks every entry again on the device (docs/rig-format.md), so this is not the safety net.
"""
import datetime, json, pathlib, re, sys

RESERVED = {"BOBSKY", "COLINSKY"}


def norm(code):
    return re.sub(r"[^A-Z0-9]", "", code.upper())


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = pathlib.Path(sys.argv[1])
    out = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else root / "index.json"
    rigs, devices, seen, bad = [], [], set(), []
    for path in sorted(root.rglob("*")):
        if path.suffix not in (".skyrig", ".skydevice"):
            continue
        try:
            raw = path.read_bytes()
            limit = 64 * 1024 if path.suffix == ".skyrig" else 32 * 1024
            assert len(raw) <= limit, "too large"
            doc = json.loads(raw)
            if path.suffix == ".skyrig":
                assert doc.get("skyreachRig") == 1, "skyreachRig must be 1"
                code = norm(doc.get("code", ""))
                assert 4 <= len(code) <= 24, "code must be 4 to 24 letters and digits"
                assert code not in RESERVED, "code is reserved"
                assert str(doc.get("title", "")).strip(), "title is missing"
                key = "rig:" + code
                rigs.append(doc)
            else:
                assert doc.get("skyreachDevice") == 1, "skyreachDevice must be 1"
                assert doc.get("kind") in ("focuser", "filterWheel"), "kind must be focuser or filterWheel"
                key = "device:" + str(doc.get("id", "")).lower()
                devices.append(doc)
            assert key not in seen, "duplicate " + key
            seen.add(key)
        except (AssertionError, ValueError) as e:
            bad.append(f"{path}: {e}")
    if bad:
        sys.exit("\n".join(bad))
    index = {"skyreachRigLibrary": 1, "updated": datetime.date.today().isoformat(), "rigs": rigs, "devices": devices}
    out.write_text(json.dumps(index, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(rigs)} rigs, {len(devices)} device add-ons -> {out}")


if __name__ == "__main__":
    main()
