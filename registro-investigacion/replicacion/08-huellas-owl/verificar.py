#!/usr/bin/env python3
"""Réplica de integridad binaria para el cotejo estático de DOLCE/DnS."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

PIN = "3753a0f098484992dc6bd8131936692466ca979b"
SPECS = (
    ("SRC-0142_DOLCE-Lite.owl", "e14a8adaafa83eadcdcb6dd2a25fe211a8a107c915b55e2a2ba8fba4282d3140"),
    ("SRC-0143_ExtendedDnS.owl", "70a4d5097427498e18e734a216a4e3c22843f52d2b18fdb4e32ec992c2d5b1ef"),
)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--repo", type=Path, help="Clon que ya contiene el commit fijado")
    group.add_argument("--input-dir", type=Path, help="Carpeta con los dos archivos originales sin conversión")
    args = parser.parse_args()
    outcomes = []
    for name, expected in SPECS:
        location = f"ref/pub/{name}"
        try:
            if args.repo is not None:
                raw = subprocess.run(
                    ["git", "-C", str(args.repo), "show", f"{PIN}:{location}"],
                    check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                ).stdout
            else:
                raw = (args.input_dir / name).read_bytes()
        except (OSError, subprocess.CalledProcessError):
            outcomes.append({"path": location, "state": "unavailable", "expected_sha256": expected})
            continue
        observed = hashlib.sha256(raw).hexdigest()
        outcomes.append({
            "path": location, "bytes": len(raw), "expected_sha256": expected,
            "observed_sha256": observed, "state": "match" if observed == expected else "mismatch",
        })
    print(json.dumps({"reference_commit": PIN, "checks": outcomes}, indent=2))
    if any(row["state"] == "unavailable" for row in outcomes):
        return 2
    return int(any(row["state"] != "match" for row in outcomes))

if __name__ == "__main__":
    raise SystemExit(main())
