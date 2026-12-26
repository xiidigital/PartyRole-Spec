#!/usr/bin/env python3
"""Reproduce la diferencia de claves I usando los dos commits locales."""
import csv
import io
import subprocess
from pathlib import Path

OLD = "3e471356f3840765fb40b3f8fbabc4f1097e3ae8"
NEW = "8b32e5469558a36e2c0423b3f31625da3ea7b07e"
PILOT = "registro-investigacion/piloto.csv"
EXPECTED = {
    "W3003391406": 730,
    "SRC-0179": 731,
    "SRC-0190": 732,
    "W2098162728": 733,
    "W2166117557": 734,
    "W3003503245": 735,
    "SRC-029": 736,
    "W50216991": 737,
    "W1866502857": 738,
    "W2159513987": 739,
    "W7213344942": 740,
    "W2461318465": 741,
    "W3078252257": 742,
    "W7204132066": 743,
    "W7212292950": 745,
    "W3089998448": 746,
    "W3048956412": 747,
    "W7202167234": 748,
    "W7157077791": 752,
    "W4315491621": 755,
}

def keys(commit):
    data = subprocess.check_output(["git", "show", f"{commit}:{PILOT}"]).decode("utf-8")
    reader = csv.DictReader(io.StringIO(data))
    result = {}
    for row in reader:
        if row["etapa2"] == "I":
            key = row["id"]
            assert key not in result, key
            result[key] = reader.line_num
    return result

old, new = keys(OLD), keys(NEW)
assert len(old) == 198
assert len(new) == 218
assert old.keys() <= new.keys()
delta = {k: new[k] for k in new.keys() - old.keys()}
assert delta == EXPECTED, (delta, EXPECTED)
document = Path(__file__).with_name("adenda-20i-posteriores-354-20261226.md").read_text(encoding="utf-8")
for key, line in EXPECTED.items():
    link = f"[{key}](https://github.com/xiidigital/PartyRole-Spec/blob/{NEW}/{PILOT}#L{line})"
    assert document.count(link) == 1, key
print(f"{len(old)} anteriores + {len(delta)} nuevas = {len(new)} I; claves y filas exactas.")
