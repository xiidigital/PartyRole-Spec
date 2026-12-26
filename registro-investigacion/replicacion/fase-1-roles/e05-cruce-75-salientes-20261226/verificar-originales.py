#!/usr/bin/env python3
"""Contraste privado de dos manifestaciones exactas; no imprime el texto bibliográfico."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import fitz

root = Path(__file__).resolve().parent
if len(sys.argv) != 3:
    raise SystemExit("Uso: verificar-originales.py W715.pdf W431.pdf")
a, b = map(Path, sys.argv[1:])
assert hashlib.sha256(a.read_bytes()).hexdigest() == "2ed6143e5bc306cb93a32cae842fa557a36c6f1d57d382ac244e767ef9613091"
assert hashlib.sha256(b.read_bytes()).hexdigest() == "134593c8700578fd35dd1e500643a600e466604ef4fce0f00769f50175bc71af"
with (root / "matriz-75.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
expected = {r["doi"].lower(): int(r["ref_no"]) for r in rows if r["source_w"] == "W4315491621" and r["doi"]}
with fitz.open(b) as p:
    mapped = {}
    ordinal = []
    for i in (15, 16, 17):
        page = p[i]
        heads = sorted((w[1], int(w[4][:-1])) for w in page.get_text("words") if re.fullmatch(r"\d+\.", w[4]) and abs(w[0] - 35.72) < 1 and 1 <= int(w[4][:-1]) <= 44)
        ordinal.extend(n for _, n in heads)
        for link in page.get_links():
            m = re.search(r"(?i)https?://(?:dx\.)?doi\.org/(10\..+)", link.get("uri", ""))
            if not m:
                continue
            prev = [(y, n) for y, n in heads if y <= link["from"].y0 + 2]
            assert prev
            mapped[m.group(1).lower().rstrip(").;")] = prev[-1][1]
    assert ordinal == list(range(1, 45))
    assert mapped == expected and len(mapped) == 35
s = subprocess.check_output(["pdftotext", "-f", "19", "-l", "20", "-layout", str(a), "-"]).decode("utf-8")
section = s.split("References\n")[-1]
entries = re.split(r"(?m)^\s*\[(\d+)\]\s*", section)
items = {int(entries[i]): " ".join(entries[i+1].split()) for i in range(1, len(entries), 2)}
assert list(items) == list(range(1, 32))
assert "2412.20942" in items[17] and "2201.11903" in items[30]
assert "10.1016/j.artmed.2017.07.002" in items[24]
assert "Unified foundational ontology" in items[22].replace("Ufo:", "UFO:")
print("OK: W431 44 ordinales, 35 DOI+ordinal exactos; W715 31 ordinales y sus identificadores comprobados.")
