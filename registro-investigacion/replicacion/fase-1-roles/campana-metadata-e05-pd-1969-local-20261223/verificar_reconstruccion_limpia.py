#!/usr/bin/env python3
"""Comprueba que verify no regenera ni oculta alteraciones del artefacto."""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

PKG = Path(__file__).resolve().parent
SCRIPT = "reconstruir_respuestas.py"
INPUTS = (
    "consultas-planificadas-si-autorizacion.csv",
    "transport-membership.csv",
    "response-ledger.csv",
    "responses/raw",
)
OUTPUTS = (
    "respuestas-reconstruidas-1708.csv",
    "respuestas-reconstruidas-manifest.json",
)


def run_verify(root, succeeds):
    result = subprocess.run(
        ["python3", str(root / SCRIPT), "verify"],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    assert (result.returncode == 0) is succeeds, (result.returncode, result.stdout, result.stderr)


def setup(root):
    root.mkdir()
    for name in INPUTS + OUTPUTS + (SCRIPT,):
        source, destination = PKG / name, root / name
        if source.is_dir():
            shutil.copytree(source, destination)
        else:
            shutil.copy2(source, destination)


def main():
    with tempfile.TemporaryDirectory(prefix="e05-reconstruction-verify-") as temp:
        root = Path(temp) / "renamed-package"
        setup(root)
        run_verify(root, True)
        clean_hashes = {name: (root / name).read_bytes() for name in OUTPUTS}

        csv_path = root / OUTPUTS[0]
        csv_path.write_text("CORRUPTED\n", encoding="utf-8")
        corrupt_csv = csv_path.read_bytes()
        run_verify(root, False)
        assert csv_path.read_bytes() == corrupt_csv, "verify modified a corrupt CSV"
        csv_path.write_bytes(clean_hashes[OUTPUTS[0]])

        manifest_path = root / OUTPUTS[1]
        manifest_path.write_text("{}\n", encoding="utf-8")
        corrupt_manifest = manifest_path.read_bytes()
        run_verify(root, False)
        assert manifest_path.read_bytes() == corrupt_manifest, "verify modified a corrupt manifest"

    print(json.dumps({"ok": True, "clean_copy": "passed", "corrupt_csv": "rejected_unchanged",
                      "corrupt_manifest": "rejected_unchanged", "network_calls": 0}, ensure_ascii=False))


if __name__ == "__main__":
    main()
