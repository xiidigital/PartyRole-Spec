#!/usr/bin/env python3
"""Valida límites y estructura de tres propuestas científicas no integradas."""
import json, re
from pathlib import Path
root=Path(__file__).resolve().parent
p=json.loads((root/"propuestas.json").read_text(encoding="utf8"))
i=json.loads((root/"adenda-maestros-pendiente.json").read_text(encoding="utf8"))
expected={"W1506846451","W2528111572","W2761999636"}
assert p["schema_version"]==1 and p["state"]=="propuesta_no_integrada"
assert p["masters_modified"] is False and p["source_ids_assigned"] is False
assert {x["work_id"] for x in p["proposals"]}==expected and len(p["proposals"])==3
assert all(x["stage1_previous"]=="P" and x["stage2_proposal"]["decision"]=="I parcial" for x in p["proposals"])
assert all(x["source_record_id"] is None and x["integrated"] is False for x in p["proposals"])
assert i["applied"] is False and i["state"]=="pendiente_de_reconciliacion"
for name in ("README.md","propuestas.json","adenda-maestros-pendiente.json"):
    text=(root/name).read_text(encoding="utf8")
    assert not re.search(r"(?i)ref/priv/|acquisition[_ -]?url|download_url|watermark",text)
    assert not re.search(r"(?i)\b[0-9a-f]{64}\b",text)
assert not list(root.rglob("*.pdf"))
print("OK: 3 propuestas, P histórica, I parciales no integradas, sin IDs SRC ni material original")
