#!/usr/bin/env python3
"""Comprueba las copias privadas sin copiar ni publicar documentos."""
import argparse, hashlib, json, pathlib
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("directorio_privado",type=pathlib.Path)
a=p.parse_args()
m=json.loads(pathlib.Path(__file__).with_name("custodia-privada.json").read_text(encoding="utf-8"))
assert [int(x["ordinal"]) for x in m["copies"]]==[142,143]
for x in m["copies"]:
    path=a.directorio_privado/x["filename"]
    raw=path.read_bytes()
    assert len(raw)==x["bytes"] and hashlib.sha256(raw).hexdigest()==x["sha256"], f"copia distinta: {x['ordinal']}"
print("2/2 copias privadas: bytes y SHA-256 coinciden")
