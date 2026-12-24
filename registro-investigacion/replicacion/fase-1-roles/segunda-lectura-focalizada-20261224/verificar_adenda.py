#!/usr/bin/env python3
"""Verifica el piloto candidato y su prefijo histórico exacto sin modificarlo."""
import argparse, csv, hashlib, io, json
from collections import Counter
from pathlib import Path

BLOB_BASE = "3a7ad77ecd838da95968882bbf6f720ede76823f"
E1 = {"W7120497295", "W3122888072", "W4404816453", "W4404938648"}

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def verify(candidate, proposals, dictamenes):
    body = proposals.split(b"\n", 1)[1]
    require(bool(body) and candidate.endswith(body), "adenda exacta no presente")
    base = candidate[:-len(body)]
    require(blob(base) == BLOB_BASE, "prefijo base alterado")
    old, new = rows(base), rows(proposals)
    require(len(old) == 517 and len(new) == 4, "denominadores base/adenda")
    require(len(dictamenes) == 176 and len({r["identidad"] for r in dictamenes}) == 176, "matriz distinta")
    require(Counter(r["propuesta"] for r in dictamenes) == Counter({"P":172,"E1":4}), "saldo no autorizado")
    expected = {r["identidad"]:r["motivo_individual"] for r in dictamenes if r["propuesta"] == "E1"}
    require(set(expected) == E1 and {r["id"]:r["motivo"] for r in new} == expected, "identidades/motivos no autorizados")
    require(all(r["etapa1"] == "E1" and r["responsable"] == "César Benjamín" and r["fecha"] == "2026-12-24" and not any(r[k] for k in ("etapa2","pendiente","duplicado_de","motivo_etapa2")) for r in new), "decisión distinta a E1 de etapa 1")
    require(not ({r["id"] for r in old} & E1), "solape histórico")
    parsed = rows(candidate)
    require(parsed == old + new and len(parsed) == 521 and len({r["id"] for r in parsed}) == 521, "filas/identidad distintas")
    count = Counter(r["etapa2"] or r["etapa1"] for r in parsed)
    require(count == Counter({"E1":415,"I":83,"E2":7,"D":3,"A":13}), "categorías distintas")
    return {"estado":"candidato_validado","filas_base":len(old),"filas_candidato":len(parsed),
            "blob_base":blob(base),"blob_candidato":blob(candidate),
            "sha256_prefijo":hashlib.sha256(base).hexdigest(),"prefijo_base_intacto":True,
            "sha256_adenda":hashlib.sha256(proposals).hexdigest(),"categorias":dict(count),
            "definitivas":508,"pendientes":1838,"universo_trazado":2346}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("piloto", type=Path, help="piloto de la rama candidata con las cuatro E1")
    ap.add_argument("--negativos", action="store_true")
    args = ap.parse_args()
    folder = Path(__file__).resolve().parent
    candidate = args.piloto.read_bytes()
    proposal = (folder / "adenda-piloto-propuesta.csv").read_bytes()
    dictamenes = rows((folder / "dictamenes-176.csv").read_bytes())
    result = verify(candidate, proposal, dictamenes)
    if args.negativos:
        body = proposal.split(b"\n",1)[1]
        base = candidate[:-len(body)]
        tests = {
            "prefijo_alterado": bytes([base[0]^1]) + base[1:] + body,
            "E1_alterada": base + body.replace(b",E1,",b",P,",1),
            "quinta_fila": candidate + body.splitlines(keepends=True)[0],
            "sin_adenda": base,
        }
        checks = {}
        for key,bad in tests.items():
            try: verify(bad, proposal, dictamenes)
            except ValueError: checks[key] = "rechazado"
            else: raise ValueError("mutación aceptada: " + key)
        result["controles_negativos_adenda"] = checks
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))

if __name__ == "__main__":
    main()
