#!/usr/bin/env python3
from pathlib import Path
import csv
import io
import subprocess
import sys

BASE = "0ef76c5233a7e7d3b3fe6632fb0e36ac4e111744"
PILOTO = "registro-investigacion/piloto.csv"
FUENTES = "02-bibliografia/fuentes.csv"
BIB = "02-bibliografia/referencias.bib"
PKG = Path(__file__).resolve().parent
PILOT_IDS = {"W137437123", "SRC-S-0316", "SRC-S-0332"}
SOURCE_IDS = {"SRC-0267", "SRC-0268", "SRC-0269"}
DOIS = {
    "SRC-0267": "",
    "SRC-0268": "10.22201/iifs.18704905e.2009.919",
    "SRC-0269": "10.55555/IS.32.714",
}
PRIOR_IDS = {"W1498444112", "W1711794216", "SRC-S-0920", "SRC-S-0638", "SRC-S-0921", "SRC-S-0657"}
NINE_IDS = {
    "SRC-S-1004 / W2615603399",
    "SRC-S-0944",
    "SRC-S-0945",
    "SRC-S-0992",
    "SRC-S-0991",
    "SRC-S-0969",
    "SRC-S-0985",
    "SRC-S-1000",
    "SRC-S-0924",
}

def base_blob(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=PKG.parents[3])

def parse_csv(blob):
    text = blob.decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(text, newline="")))

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def validate(base_pilot, candidate_pilot, base_sources, candidate_sources, base_bib, candidate_bib, decisions, nine, prior):
    require(candidate_pilot.startswith(base_pilot), "piloto.csv no conserva el prefijo binario de main")
    require(candidate_sources.startswith(base_sources), "fuentes.csv no conserva el prefijo binario de main")
    require(candidate_bib.startswith(base_bib), "referencias.bib no conserva el prefijo binario de main")

    bp, cp = parse_csv(base_pilot), parse_csv(candidate_pilot)
    bs, cs = parse_csv(base_sources), parse_csv(candidate_sources)
    require(len(bp) == 662, f"base piloto esperada 662, observada {len(bp)}")
    require(len(cp) == 665, f"candidato piloto esperado 665, observado {len(cp)}")
    require(len(bs) == 251, f"base fuentes esperada 251, observada {len(bs)}")
    require(len(cs) == 254, f"candidato fuentes esperado 254, observado {len(cs)}")

    base_ids = [r["id"] for r in bp]
    cand_ids = [r["id"] for r in cp]
    require(len(base_ids) == len(set(base_ids)), "base piloto tiene ID duplicado")
    require(len(cand_ids) == len(set(cand_ids)), "candidato piloto tiene ID duplicado")
    new_rows = cp[-3:]
    require({r["id"] for r in new_rows} == PILOT_IDS, "el conjunto de tres altas del piloto cambió")
    require(not (PILOT_IDS & set(base_ids)), "alguna alta propuesta ya existe en el prefijo del piloto")
    for r in new_rows:
        require(r["etapa1"] == "P" and r["etapa2"] == "I", f"categoría incorrecta para {r['id']}")
        require(r["pendiente"] == "" and r["duplicado_de"] == "", f"estado pendiente/duplicado indebido para {r['id']}")
        source_link = {"W137437123":"SRC-0267","SRC-S-0316":"SRC-0268","SRC-S-0332":"SRC-0269"}[r["id"]]
        require(r["motivo_etapa2"].startswith(source_link + ";"), f"vínculo SRC incorrecto para {r["id"]}")
        require("copia privada" in r["motivo_etapa2"].lower() or "copia no publicada" in r["motivo_etapa2"].lower(), f"límite de custodia ausente para {r['id']}")
    require(sum(r["etapa2"] == "I" for r in bp) == 158, "base piloto no contiene 158 I")
    require(sum(r["etapa2"] == "I" for r in cp) == 161, "candidato piloto no contiene 161 I")

    source_ids = [r["id"] for r in bs]
    candidate_source_ids = [r["id"] for r in cs]
    require(len(source_ids) == len(set(source_ids)), "base fuentes tiene ID duplicado")
    require(len(candidate_source_ids) == len(set(candidate_source_ids)), "candidato fuentes tiene ID duplicado")
    require({r["id"] for r in cs[-3:]} == SOURCE_IDS, "el conjunto de altas de fuentes cambió")
    require(not (SOURCE_IDS & set(source_ids)), "alguna fuente nueva ya existe en la base")
    for r in cs[-3:]:
        require(r["doi"] == DOIS[r["id"]], f"DOI discordante para {r['id']}")
        require(r["status"] == "Propuesta de inclusión, etapa 2", f"estado documental incorrecto para {r['id']}")
        require("no redistribuido" in r["access_level"].lower() or "no redistribu" in r["access_level"].lower(), f"límite de redistribución ausente para {r['id']}")
        require("segunda-lectura-otras-20261226/decisiones.csv" in r["notes"], f"fuente {r['id']} no enlaza expediente de evidencia")
    existing_dois = {r["doi"].casefold() for r in bs if r["doi"]}
    for doi in DOIS.values():
        if doi:
            require(doi.casefold() not in existing_dois, f"DOI nuevo ya existía en fuentes base: {doi}")

    for key in ["SRC0267", "SRC0268", "SRC0269"]:
        bib_text=candidate_bib.decode("utf-8")
        require((f"@inproceedings{{{key}," in bib_text or f"@article{{{key}," in bib_text), f"falta entrada BibTeX {key}")
        require(bib_text.count("{" + key + ",") == 1, f"entrada BibTeX duplicada para {key}")
    require(len(decisions) == 4, "el expediente debe evaluar cuatro textos")
    require({r["identidad"] for r in decisions} == PILOT_IDS | {"SRC-S-0196"}, "identidades del expediente cambiaron")
    p_row = next(r for r in decisions if r["identidad"] == "SRC-S-0196")
    require(p_row["decision_base"] == "P" and p_row["decision_propuesta"] == "P", "SRC-S-0196 no conserva P")
    require("versión" in p_row["limite"].lower(), "SRC-S-0196 no identifica el impedimento de versión")
    require(len(nine) == 9 and {r["identidad"] for r in nine} == NINE_IDS, "el lote de nueve identidades no coincide")
    no_pilot = {"SRC-S-0196","W1498444112","W1711794216","SRC-S-0920","SRC-S-0638","SRC-S-0921","SRC-S-0657","SRC-S-1004","W2615603399","SRC-S-0944","SRC-S-0945","SRC-S-0992","SRC-S-0991","SRC-S-0969","SRC-S-0985","SRC-S-1000","SRC-S-0924"}
    require(not (no_pilot & set(cand_ids)), "un candidato P del expediente aparece indebidamente como fila del piloto")
    require(all(r["estado_previo"] == "P" and r["decision_en_este_pr"] == "P (sin cambio)" for r in nine), "alguna de las nueve identidades cambió de decisión")
    require(len(prior) == 6 and {r["identidad"] for r in prior} == PRIOR_IDS, "propuestas previas pendientes no coinciden")
    require(all(r["decision_en_este_pr"] == "P (sin cambio)" for r in prior), "alguna propuesta previa cambió de decisión")
    return {"base_piloto":len(bp),"candidato_piloto":len(cp),"base_fuentes":len(bs),"candidato_fuentes":len(cs),"altas_I":3,"I_candidato":161,"definitivas_proyectadas":612,"pendientes_proyectadas":1734,"otras_pendientes_proyectadas":162}

def main():
    root = PKG.parents[3]
    base_pilot = base_blob(PILOTO)
    base_sources = base_blob(FUENTES)
    base_bib = base_blob(BIB)
    current_pilot = (root / PILOTO).read_bytes()
    current_sources = (root / FUENTES).read_bytes()
    current_bib = (root / BIB).read_bytes()
    decisions = parse_csv((PKG / "decisiones.csv").read_bytes())
    nine = parse_csv((PKG / "otras-nueve.csv").read_bytes())
    prior = parse_csv((PKG / "pendientes-previas.csv").read_bytes())
    result = validate(base_pilot,current_pilot,base_sources,current_sources,base_bib,current_bib,decisions,nine,prior)
    print("OK", result)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
