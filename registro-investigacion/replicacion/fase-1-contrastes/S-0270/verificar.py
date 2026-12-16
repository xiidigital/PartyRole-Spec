#!/usr/bin/env python3
"""Control determinista de afirmaciones y huella de SRC-0178; no recodifica el estudio."""
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PDF = ROOT / "ref/pub/pdf/SRC-0178_friedrichs-sommer-2025-role-conception-change.pdf"
NOTE = ROOT / "02-bibliografia/SRC-0178.md"
TEXT = ROOT / "registro-investigacion/replicacion/fase-1-contrastes/S-0270/README.md"
EXPECTED = "265d2b50da3675d6e30d43597f55db8effe6582f69a5837bbe8fe5bb34476994"

def main():
    digest = sha256(PDF.read_bytes()).hexdigest()
    assert digest == EXPECTED, (digest, EXPECTED)
    note, text = NOTE.read_text(), TEXT.read_text()
    required = ["CC BY 4.0", "Published Version", "10.1177/13540661241304533"]
    assert all(term in note for term in required)
    assert "15 conclusiones" in text and "235 comunicados" in text
    assert "2015-02-15–2023-07-31" in text
    assert "adjustment" in text and "transformation" in text
    assert "p. 4; pp. 9–10" in text and "pp. 8, 17" in text
    assert "no mide directamente" in text
    print(f"OK: SHA-256 {digest}; 7 controles de contenido/procedencia")

if __name__ == "__main__":
    main()
