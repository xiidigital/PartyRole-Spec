#!/usr/bin/env python3
"""Validador local para el registro B1; no hace consultas de red."""
import json
from pathlib import Path

p = Path(__file__).resolve().parent
rows = json.loads((p / "evidencia-b1.json").read_text(encoding="utf-8"))
assert len(rows) == 8, f"Se esperaban 8 filas, hay {len(rows)}"
assert len({r["openalex_id"] for r in rows}) == 8, "IDs OpenAlex duplicados"
assert len({r["doi"].lower() for r in rows}) == 8, "DOI duplicados"
required = {"openalex_id", "doi", "title", "authors", "edition", "primary_source", "source_kind", "locator", "access", "evidence", "dimensions", "next_text_check", "stage1", "formal_inclusion"}
dims = {"bearer", "role_type", "assignment", "context", "exercise", "validity", "authority"}
for r in rows:
    assert required.issubset(r), f"Campos ausentes: {r.get('openalex_id')}"
    assert all(isinstance(r[k], str) and r[k].strip() for k in required - {"dimensions"}), f"Campo vacío: {r['openalex_id']}"
    assert set(r["dimensions"]) == dims, f"Dimensiones incompletas: {r['openalex_id']}"
    assert all(isinstance(v, str) and v.strip() for v in r["dimensions"].values())
    assert r["formal_inclusion"] == "not_decided", f"Inclusión prematura: {r['openalex_id']}"
    assert r["stage1"] == "P_provisional_abstract", f"Estado no esperado: {r['openalex_id']}"
    assert r["primary_source"].startswith("https://"), f"Localizador no HTTPS: {r['openalex_id']}"
for f in p.iterdir():
    assert f.is_file(), f"No se admite subdirectorio o binario: {f.name}"
    assert (f.name == "SHA256SUMS" or f.suffix.lower() in {".md", ".json", ".py", ".txt"}), f"Extensión no documental: {f.name}"
    if f.name not in {"SHA256SUMS", "verify.py"}:
        content = f.read_text(encoding="utf-8")
        assert not any(part in content for part in ("/tmp/", "/private/", "/workspace/PartyRole-Spec/")), "Ruta privada en contenido publicado"
print("OK: 8/8 filas; IDs y DOI únicos; 7 dimensiones completas; 8/8 P provisionales; 0 inclusiones formales; sin binarios ni rutas privadas.")
