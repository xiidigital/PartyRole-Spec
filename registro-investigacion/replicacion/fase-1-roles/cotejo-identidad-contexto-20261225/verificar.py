#!/usr/bin/env python3
from pathlib import Path
import csv
import hashlib
import io
import json
import re
import subprocess
import sys

BASE = "fa0da1a35fbdca0e257a3721204ff9ef36d0ee55"
PILOTO = "registro-investigacion/piloto.csv"
FUENTES = "02-bibliografia/fuentes.csv"
BIB = "02-bibliografia/referencias.bib"
PKG = Path(__file__).resolve().parent
ROOT = PKG.parents[3]
MANIFEST = PKG / "manifest.json"
CHECKSUMS = PKG / "SHA256SUMS"
CHECKSUM_PATHS = {
    "README.md",
    "STATUS.md",
    "incidencias/indice.md",
    "registro-investigacion/bitacora-sesiones.md",
    PILOTO,
    FUENTES,
    BIB,
    "02-bibliografia/SRC-0279.md",
    "02-bibliografia/SRC-0280.md",
    "registro-investigacion/replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/README.md",
    "registro-investigacion/replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/decisiones.csv",
    "registro-investigacion/replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/manifest.json",
    "registro-investigacion/replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/verificar.py",
    "registro-investigacion/replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/pruebas.py",
}
NEW_ROWS = {
    "W3205241569": {
        "source_id": "SRC-0279",
        "doi": "10.1109/tpwrs.2021.3120195",
        "title": "Adaptive Coalition Formation-Based Coordinated Voltage Regulation in Distribution Networks",
        "url": "https://arxiv.org/abs/2110.15390v1",
        "localizer": "§III",
    },
    "SRC-S-0772": {
        "source_id": "SRC-0280",
        "doi": "10.65643/nazariyat.11.2.m0257en",
        "title": "The Ontology of Individualization in Avicenna in the Context of Identity and Differentiation",
        "url": "https://nazariyat.org/content/5-sayilar/23-cilt-11-sayi-2/1-kubra-b-tiryaki/1_kubra_bilgin_tiryaki_en.pdf",
        "localizer": "pp. 38–40",
    },
}
EXPECTED_DECISIONS = {"W3205241569", "W7115949444", "W3029173285", "SRC-137"}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def git_blob(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT)


def rows(blob):
    return list(csv.DictReader(io.StringIO(blob.decode("utf-8-sig"), newline="")))


def row_for(data, key, value):
    matches = [row for row in data if row.get(key) == value]
    require(len(matches) == 1, f"se esperaba una fila única para {key}={value}; hay {len(matches)}")
    return matches[0]


def validate(candidate_pilot, candidate_sources, candidate_bib, decisions_blob,
             manifest_blob=None, base_pilot=None, base_sources=None, base_bib=None):
    base_pilot = git_blob(PILOTO) if base_pilot is None else base_pilot
    base_sources = git_blob(FUENTES) if base_sources is None else base_sources
    base_bib = git_blob(BIB) if base_bib is None else base_bib
    require(candidate_pilot.startswith(base_pilot), "piloto.csv no conserva el prefijo binario de main")
    require(candidate_sources.startswith(base_sources), "fuentes.csv no conserva el prefijo binario de main")
    require(candidate_bib.startswith(base_bib), "referencias.bib no conserva el prefijo binario de main")

    bp, cp = rows(base_pilot), rows(candidate_pilot)
    bs, cs = rows(base_sources), rows(candidate_sources)
    ds = rows(decisions_blob)
    require(len(bp) == 674 and len(cp) == 676, f"filas piloto base/candidato incorrectas: {len(bp)}/{len(cp)}")
    require(len(bs) == 263 and len(cs) == 265, f"filas fuentes base/candidato incorrectas: {len(bs)}/{len(cs)}")

    base_ids = [row["id"] for row in bp]
    candidate_ids = [row["id"] for row in cp]
    require(len(base_ids) == len(set(base_ids)), "ID duplicado en piloto base")
    require(len(candidate_ids) == len(set(candidate_ids)), "ID duplicado en piloto candidato")
    require({row["id"] for row in cp[-2:]} == set(NEW_ROWS), "las dos altas del piloto cambiaron")
    require(not (set(NEW_ROWS) & set(base_ids)), "una identidad propuesta ya está en piloto base")
    expected_reasons = {
        "W3205241569": ["SRC-0279", "10.1109/TPWRS.2021.3120195", "§III", "§IV-A", "p. 11"],
        "SRC-S-0772": ["SRC-0280", "W7115949444", "10.65643/nazariyat.11.2.m0257en", "pp. 38–40"],
    }
    for row in cp[-2:]:
        identity = row["id"]
        expected = NEW_ROWS[identity]
        require(row["etapa1"] == "P" and row["etapa2"] == "I", f"categoría incorrecta para {identity}")
        require(row["pendiente"] == "" and row["duplicado_de"] == "", f"pendiente/duplicado indebido para {identity}")
        for needle in expected_reasons[identity]:
            require(needle.casefold() in row["motivo_etapa2"].casefold(), f"localizador/DOI/registro ausente para {identity}: {needle}")

    require(sum(row["etapa2"] == "I" for row in bp) == 169, "base no contiene 169 I")
    require(sum(row["etapa2"] == "I" for row in cp) == 171, "candidato no contiene 171 I")
    require(row_for(bp, "id", "SRC-097")["etapa2"] == "I", "SRC-097 ya integrada dejó de ser I")

    base_source_ids = [row["id"] for row in bs]
    candidate_source_ids = [row["id"] for row in cs]
    require(len(base_source_ids) == len(set(base_source_ids)), "ID duplicado en fuentes base")
    require(len(candidate_source_ids) == len(set(candidate_source_ids)), "ID duplicado en fuentes candidato")
    expected_source_ids = {"SRC-0279", "SRC-0280"}
    require({row["id"] for row in cs[-2:]} == expected_source_ids, "las dos altas del catálogo cambiaron")
    require(not (expected_source_ids & set(base_source_ids)), "un SRC nuevo ya existía en la base")
    source_by_id = {row["id"]: row for row in cs[-2:]}
    expected_catalog = {
        "SRC-0279": ("10.1109/tpwrs.2021.3120195", NEW_ROWS["W3205241569"]["title"], NEW_ROWS["W3205241569"]["url"]),
        "SRC-0280": ("10.65643/nazariyat.11.2.m0257en", NEW_ROWS["SRC-S-0772"]["title"], NEW_ROWS["SRC-S-0772"]["url"]),
    }
    old_dois = {row["doi"].strip().casefold() for row in bs if row.get("doi", "").strip()}
    new_dois = set()
    for source_id, (doi, title, url) in expected_catalog.items():
        row = source_by_id[source_id]
        require(row["doi"].strip().casefold() == doi, f"DOI discordante para {source_id}")
        require(row["title"] == title, f"título discordante para {source_id}")
        require(row["url"] == url, f"URL de versión discordante para {source_id}")
        require(row["status"] == "Incluida etapa 2", f"estado bibliográfico incorrecto para {source_id}")
        require("cotejo-identidad-contexto-20261225/decisiones.csv" in row["notes"], f"falta enlace de evidencia para {source_id}")
        new_dois.add(doi)
    require(len(new_dois) == 2 and not (old_dois & new_dois), "DOI duplicado o convergente en el catálogo")

    bib_text = candidate_bib.decode("utf-8")
    bib_expected = {
        "SRC0279": (NEW_ROWS["W3205241569"]["title"], "10.1109/TPWRS.2021.3120195"),
        "SRC0280": (NEW_ROWS["SRC-S-0772"]["title"], "10.65643/nazariyat.11.2.m0257en"),
    }
    for key, (title, doi) in bib_expected.items():
        require(bib_text.count("{" + key + ",") == 1, f"entrada BibTeX ausente o duplicada: {key}")
        require(title in bib_text and doi in bib_text, f"título o DOI bibliográfico discordante: {key}")

    require(len(ds) == 6, "el expediente debe conservar seis filas trazables")
    decision_map = {row["identidad_indice"]: row for row in ds}
    require(set(decision_map) == EXPECTED_DECISIONS | {"W7242598674", "SRC-S-0198"}, "identidades del expediente cambiaron")
    for identity in ("W3205241569", "W7115949444"):
        require(decision_map[identity]["decision_en_bloque"] == "Incluida etapa 2; etapa 1 P", f"decisión de {identity} cambió")
        require(decision_map[identity]["doi"].casefold() == NEW_ROWS[identity if identity in NEW_ROWS else "SRC-S-0772"]["doi"], f"DOI de decisión discordante para {identity}")
        require(decision_map[identity]["localizador"], f"falta localizador para {identity}")
    require(decision_map["W3029173285"]["decision_en_bloque"].startswith("I sin cambio"), "la I integrada de W302 cambió")
    require(decision_map["SRC-137"]["decision_en_bloque"] == "P sin cambio", "SRC-137 se promovió sin texto completo")
    require("CC BY-NC-ND 4.0" in decision_map["W7115949444"]["licencia_y_custodia"], "falta licencia de W711")
    require("no se afirma lectura completa" in decision_map["SRC-137"]["limite"].lower(), "límite de SRC-137 ausente")
    require(decision_map["W7242598674"]["decision_en_bloque"] == "Equivalencia documental comprobada; no se formaliza D", "cruce gUFO formalizado improcedentemente")
    require(decision_map["SRC-S-0198"]["decision_en_bloque"] == "P sin cambio; propuesta I no formalizada en este paquete", "SRC-S-0198 promovido sin cotejo del texto")
    require("no se verificó el manuscrito en este entorno" in decision_map["SRC-S-0198"]["limite"].lower(), "falta límite de lectura para SRC-S-0198")

    # E-05 requires a D target to be another retained pilot row; the source artifact exists only in sources.csv.
    require("SRC-0007" not in set(base_ids) and "SRC-0007" not in set(candidate_ids), "SRC-0007 no debe insertarse indirectamente en el piloto")
    row_for(bs, "id", "SRC-0007")
    source_blob = subprocess.check_output(["git", "show", f"{BASE}:ref/pub/SRC-0007_gufo.ttl"], cwd=ROOT)
    require(len(source_blob) == 101109, "tamaño local de gUFO cambió")
    require(subprocess.check_output(["git", "hash-object", "--stdin"], input=source_blob, cwd=ROOT).decode().strip() == "a1e4bece9ac9e61c5fd7aa5fe4a8db38f810c1ac", "blob local de gUFO no coincide con el ancla declarada")
    require(decision_map["W7242598674"]["id_catalogo"] == "SRC-0007", "destino de equivalencia gUFO sustituido")
    require(decision_map["W7242598674"]["doi"] == "10.4230/artifacts.28361", "DOI de artefacto gUFO sustituido")
    require(decision_map["SRC-S-0198"]["doi"] == "10.4018/jismd.2010040101", "DOI de SRC-S-0198 sustituido")
    for path, needle in [("02-bibliografia/SRC-0279.md", "W3205241569"), ("02-bibliografia/SRC-0280.md", "W7115949444")]:
        content = (ROOT / path).read_text(encoding="utf-8")
        require(needle in content and "cotejo-identidad-contexto-20261225" in content, f"ficha incompleta: {path}")

    if manifest_blob is None:
        manifest_blob = MANIFEST.read_bytes()
    manifest = json.loads(manifest_blob)
    require(manifest["base_main"] == BASE, "main base del manifest fue sustituido")
    require(manifest["prefijos"] == {"piloto_base": 674, "piloto_candidato": 676, "fuentes_base": 263, "fuentes_candidato": 265}, "conteos de manifest discordantes")
    require(manifest["seleccion"]["i_base"] == 169 and manifest["seleccion"]["i_candidato"] == 171, "I del manifest discordantes")
    require(manifest["seleccion"]["definitivas_base"] == 621 and manifest["seleccion"]["definitivas_candidato"] == 623, "decisiones definitivas del manifest discordantes")
    require(manifest["seleccion"]["pendientes_candidato"] == 1723, "pendientes del manifest discordantes")
    require(manifest.get("controles", {}).get("negativos") == 15, "conteo de controles negativos del manifest discordante")
    sin_cambio = manifest.get("sin_cambio", [])
    by_identity = {item.get("identidad"): item for item in sin_cambio}
    require(by_identity.get("W7242598674", {}).get("decision") == "Sin D formal", "manifest formaliza D contra un registro fuera del piloto")
    require(by_identity.get("SRC-S-0198", {}).get("decision") == "P sin cambio", "manifest promueve SRC-S-0198")


    if CHECKSUMS.exists():
        validate_checksum_manifest(CHECKSUMS.read_bytes())

    return {"base_piloto": len(bp), "candidato_piloto": len(cp), "base_fuentes": len(bs),
            "candidato_fuentes": len(cs), "altas_I": 2, "I_candidato": 171,
            "definitivas_candidato": 623, "pendientes_candidato": 1723,
            "SRC_097_duplicado": False, "SRC_137": "P", "manifiesto": "OK", "sha256": "OK" if CHECKSUMS.exists() else "pendiente"}


def validate_checksum_manifest(checksum_blob):
    entries = []
    for line in checksum_blob.decode("utf-8").splitlines():
        if not line.strip():
            continue
        require("  " in line, "línea de SHA256SUMS mal formada")
        expected, relative = line.split("  ", 1)
        require(re.fullmatch(r"[0-9a-f]{64}", expected) is not None, f"hash mal formado: {relative}")
        entries.append((relative, expected))
    paths = [relative for relative, _ in entries]
    require(len(paths) == len(set(paths)), "ruta duplicada en SHA256SUMS")
    require(set(paths) == CHECKSUM_PATHS, "SHA256SUMS omitió o agregó un archivo del alcance")
    for relative, expected in entries:
        path = ROOT / relative
        require(path.is_file(), f"archivo de checksum ausente: {relative}")
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        require(actual == expected, f"SHA-256 discordante: {relative}")


def main():
    result = validate((ROOT / PILOTO).read_bytes(), (ROOT / FUENTES).read_bytes(),
                      (ROOT / BIB).read_bytes(), (PKG / "decisiones.csv").read_bytes())
    print("OK", result)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
