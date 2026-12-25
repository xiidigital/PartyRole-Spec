import collections
import csv
import hashlib
import io
import pathlib
import re
import subprocess
import sys

head = "465404299015010c2c24b6c63ab327fb311614a5"
root = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/"
files = {
    "screening-batch-05.csv": "1bda246b89e0cc440745881443870afec27c5ff2",
    "screening-batch-06.csv": "a07c2a66310d2dba6f81f5876febb99fd88b086f",
    "screening-batch-07.csv": "00b156dc4e6f3da1db5985b7c821dd3349d483fa",
    "screening-batch-08.csv": "1a533123f5d5527aac1fc26c2734630e96fab188"
}
rows = []
for name, expected in files.items():
    raw = subprocess.check_output(["git", "show", f"{head}:{root}{name}"])
    blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    assert blob == expected, (name, blob)
    source = csv.DictReader(io.StringIO(raw.decode("utf-8")))
    rows.extend(r for r in source if 211 <= int(r["canonical_ordinal"]) <= 394)
ordinals = list(range(211, 395))
assert [int(r["canonical_ordinal"]) for r in rows] == ordinals
assert collections.Counter(r["decision_stage1"] for r in rows) == {"P": 182, "E1": 2}
assert [int(r["canonical_ordinal"]) for r in rows if r["decision_stage1"] == "E1"] == [256, 369]
assert all(r["formal_inclusion"].replace("_", " ") == "not decided" for r in rows)
table = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
assert [int(n) for n in re.findall(r"^\| (\d{3}) \|", table, re.M)] == ordinals
print("184 ordinales; P=182; E1=2; inclusión formal decidida=0")
