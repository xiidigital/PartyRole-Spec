#!/usr/bin/env python3
"""Verifica integridad y vuelve a ejecutar las réplicas incluidas (solo stdlib)."""
from pathlib import Path
import hashlib, subprocess, sys

ROOT = Path(__file__).resolve().parent
manifest = ROOT / "MANIFEST.sha256"
sidecar = ROOT / "MANIFEST.sha256.sha256"
if not manifest.exists() or not sidecar.exists():
    raise SystemExit("FALLO: falta MANIFEST.sha256 o su checksum")
sidecar_fields = sidecar.read_text().split()
manifest_digest = hashlib.sha256(manifest.read_bytes()).hexdigest()
failures = []
if len(sidecar_fields) != 2 or sidecar_fields[0] != manifest_digest or sidecar_fields[1] != "MANIFEST.sha256":
    failures.append("checksum de MANIFEST.sha256 no coincide")
for line in manifest.read_text().splitlines():
    digest, rel = line.split("  ", 1)
    path = ROOT / rel
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != digest:
        failures.append(f"hash: {rel}: esperado {digest}; observado {actual}")
commands = [
    ("tests/85/replica.py", "tests/85"),
    ("tests/90/source-snippet.py", "tests/90"),
    ("tests/95/source-snippet.py", "tests/95"),
    ("tests/96/source-snippet.py", "tests/96"),
    ("tests/97/source-snippet.py", "tests/97"),
    ("99/control.py", "tests/99"),
]
for script, logdir in commands:
    d = ROOT / logdir
    p = subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT,
                       text=True, capture_output=True)
    expected_out = (d / "run-01-stdout.txt").read_text()
    expected_err = (d / "run-01-stderr.txt").read_text()
    expected_rc = int((d / "run-01-exit-code.txt").read_text().strip())
    if (p.stdout, p.stderr, p.returncode) != (expected_out, expected_err, expected_rc):
        failures.append(f"replay: {script}: salida/err/rc diferentes")
    else:
        print(f"OK {script}: rc={p.returncode}, stdout={len(p.stdout.encode())} bytes, stderr={len(p.stderr.encode())} bytes")
if failures:
    for item in failures: print("FAIL", item, file=sys.stderr)
    raise SystemExit(1)
print(f"OK {len(commands)} ejecuciones y todos los hashes del manifest")
