#!/usr/bin/env python3
"""Verifica la capa editorial R5 sin escribir ni cambiar evidencia."""
import csv
import hashlib
from pathlib import Path

R = Path(__file__).resolve().parent
ROOT = R.parents[3]
SOURCE = R / "disposicion-editorial-r5.csv"
OUT = R / "evaluacion-titular-integral-r5.csv"
SOURCE_SHA = "83e329bb17c00c7c2059f1be7fc574d91dea695c54156703c0aa3398039f459a"
MATCHED = {
    "W1538830215", "W166516301", "W2016310468", "W2125615283", "W2154107215",
    "W2159238073", "W2252710622", "W2528271325", "W4243668134", "W4312833281",
    "W4387636659", "W4402170307", "W4403793604", "W4403793639", "W7130622159", "W938974310",
}
E1 = {
    "W1489344808", "W1524616072", "W1537278682", "W1562857857", "W1570376067", "W1870449140",
    "W1961999596", "W1974636474", "W1999502867", "W2000861765", "W2008814601", "W2027426835",
    "W2060640309", "W2090124836", "W2223449523", "W2249812142", "W2294941583", "W2662725",
    "W2737814077", "W2789880791", "W2910701250", "W2972564846", "W3110324995", "W3183471112",
    "W4240430559", "W4387627259", "W4388555827", "W4409418953", "W4409521072", "W4411614679",
    "W4413518319", "W4413680168", "W4415369499", "W4415584801", "W4415727275", "W4416148489",
    "W4416148550", "W4416665968", "W4414647764", "W7130622159", "W7131117440", "W7139962046", "W7141531196",
    "W7152533562", "W7153315843", "W7155171902", "W7162413334", "W7165110032", "W7167098610",
    "W7167806904", "W7170089580", "W7196985574", "W7197011458", "W7203565745", "W7203788056",
    "W7204083777", "W7210035215", "W7213455835", "W7214152392", "W7214658866", "W7221749373",
    "W7222275395", "W7226018768", "W7239573396", "W7239659522", "W7240209020", "W7250545197",
}
P = {
    "W1591703124", "W1598846611", "W1751493610", "W1967415000", "W1975495902", "W1987823353",
    "W2022138333", "W2029781600", "W2075514678", "W2148584286", "W2222225726", "W2257198024",
    "W2523020607", "W2606728753", "W2776146009", "W2792930145", "W4243668134", "W4246608295",
    "W4414985106", "W4416361313", "W4416414570", "W4417170182", "W54407795", "W7141548799",
    "W7197693621", "W7208725494", "W7239533292", "W7242604840", "W80044280",
}

def read(path):
    return list(csv.DictReader(path.open(encoding="utf-8-sig")))

def check(rows):
    ids = [r["citante_id"] for r in rows]
    assert len(rows) == 373, f"filas {len(rows)} != 373"
    assert len(ids) == len(set(ids)), "ID duplicado"
    assert {r["citante_id"] for r in rows if r["archivos_archivados"]} == MATCHED, "omisión/cambio de cruce archivado"
    assert all(r["motivo_titular"] and r["disposicion_previa_archivada"] for r in rows)
    for r in rows:
        i = r["citante_id"]
        assert r["fecha_revision_cdmx"] == "2026-12-21"
        expected = "E1_REUTILIZADA_R4" if i == "W7130622159" else "E1_PROPUESTA_TITULAR" if i in E1 else "P_TITULAR_A_RESUMEN" if i in P else "AMBIGUA_A_RESUMEN_TEXTO"
        assert r["decision_titular_aditiva"] == expected, f"dictamen alterado: {i}"
        assert r["limite"] == "Capa editorial no oficial; no modifica cribado, recibos, selección ni E-05."
        for f in filter(None, r["archivos_archivados"].split(";")):
            assert (ROOT / f).is_file(), f"locator inexistente {f}"
    return True

def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA, "la entrada editorial original cambió"
    rows = read(OUT)
    check(rows)
    # Negativos en memoria; no escriben evidencia.
    for bad in (rows[:-1], rows + [rows[0]]):
        try: check(bad)
        except AssertionError: pass
        else: raise AssertionError("control negativo de omisión/duplicidad no detectó el cambio")
    altered = [dict(r) for r in rows]
    altered[0]["decision_titular_aditiva"] = "E1_PROPUESTA_TITULAR"
    try: check(altered)
    except AssertionError: pass
    else: raise AssertionError("control negativo no detectó cambio de decisión")
    print("OK: 373 IDs únicos; 66 E1 titulares propuestas + 1 E1 reutilizada; 29 pases a resumen; 277 ambigüedades; 16 cruces archivados; negativos omisión/duplicidad/decisión detectados; entrada original intacta")

if __name__ == "__main__":
    main()
