#!/usr/bin/env python3
import csv
import io
import sys
import verificar

ROOT = verificar.ROOT
PKG = verificar.PKG


def read(path):
    return (ROOT / path).read_bytes()


def csv_rows(blob):
    return list(csv.DictReader(io.StringIO(blob.decode("utf-8-sig"), newline="")))


def write_rows(rows, fields):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def expect_failure(name, pilot, sources, bib, decisions, manifest=None):
    try:
        verificar.validate(pilot, sources, bib, decisions, manifest)
    except (AssertionError, KeyError, ValueError):
        print("OK negativo:", name)
        return
    raise AssertionError("el control aceptó el negativo: " + name)


def main():
    pilot = read(verificar.PILOTO)
    sources = read(verificar.FUENTES)
    bib = read(verificar.BIB)
    decisions = (PKG / "decisiones.csv").read_bytes()
    manifest = (PKG / "manifest.json").read_bytes()
    verificar.validate(pilot, sources, bib, decisions, manifest)
    print("OK positivo: prefijos, dos I exactas, SRC-097 sin duplicación, SRC-137/SRC-S-0198 P, gUFO sin D formal, manifest y hashes")

    p_rows, s_rows, d_rows = csv_rows(pilot), csv_rows(sources), csv_rows(decisions)
    p_fields, s_fields, d_fields = list(p_rows[0]), list(s_rows[0]), list(d_rows[0])
    expect_failure("omisión de W711", write_rows(p_rows[:-1], p_fields), sources, bib, decisions, manifest)
    changed = [dict(row) for row in p_rows]
    changed[-1]["id"] = "W0000000000"
    expect_failure("sustitución de ID", write_rows(changed, p_fields), sources, bib, decisions, manifest)
    duplicate = [dict(row) for row in p_rows] + [dict(p_rows[-1])]
    expect_failure("duplicación de identidad", write_rows(duplicate, p_fields), sources, bib, decisions, manifest)
    changed = [dict(row) for row in p_rows]
    changed[-1]["etapa2"] = "P"
    expect_failure("cambio de categoría", write_rows(changed, p_fields), sources, bib, decisions, manifest)
    changed = [dict(row) for row in p_rows]
    changed[-2]["motivo_etapa2"] = "Localizador sustituido"
    expect_failure("localizador sustituido", write_rows(changed, p_fields), sources, bib, decisions, manifest)
    changed = [dict(row) for row in s_rows]
    changed[-2]["doi"] = "10.1109/TPWRS.2021.0000000"
    expect_failure("DOI sustituido", pilot, write_rows(changed, s_fields), bib, decisions, manifest)
    changed = [dict(row) for row in s_rows]
    changed[-1]["id"] = "SRC-0999"
    expect_failure("ID de fuente sustituido", pilot, write_rows(changed, s_fields), bib, decisions, manifest)
    changed = [dict(row) for row in d_rows]
    next(row for row in changed if row["identidad_indice"] == "W3029173285")["decision_en_bloque"] = "P"
    expect_failure("regresión de W302 ya integrado", pilot, sources, bib, write_rows(changed, d_fields), manifest)
    changed = [dict(row) for row in d_rows]
    next(row for row in changed if row["identidad_indice"] == "SRC-137")["decision_en_bloque"] = "E1"
    expect_failure("exclusión E1 injustificada de SRC-137", pilot, sources, bib, write_rows(changed, d_fields), manifest)
    expect_failure("prefijo histórico alterado", b"X" + pilot[1:], sources, bib, decisions, manifest)
    expect_failure("DOI bibliográfico sustituido", pilot, sources, bib.replace(b"10.65643/nazariyat.11.2.m0257en", b"10.65643/nazariyat.11.2.bad"), decisions, manifest)
    changed_manifest = manifest.replace(b'"pendientes_candidato": 1723', b'"pendientes_candidato": 1724')
    expect_failure("saldo del manifest sustituido", pilot, sources, bib, decisions, changed_manifest)
    changed = [dict(row) for row in d_rows]
    next(row for row in changed if row["identidad_indice"] == "W7242598674")["decision_en_bloque"] = "D formal"
    expect_failure("D contra SRC-0007 fuera del piloto", pilot, sources, bib, write_rows(changed, d_fields), manifest)
    changed = [dict(row) for row in d_rows]
    next(row for row in changed if row["identidad_indice"] == "SRC-S-0198")["decision_en_bloque"] = "Incluida etapa 2; etapa 1 P"
    expect_failure("I de manuscrito no cotejado", pilot, sources, bib, write_rows(changed, d_fields), manifest)
    checksum_lines = (PKG / "SHA256SUMS").read_bytes().splitlines()
    try:
        verificar.validate_checksum_manifest(b"\n".join(checksum_lines[:-1]) + b"\n")
    except AssertionError:
        print("OK negativo: omisión de archivo en SHA256SUMS")
    else:
        raise AssertionError("el control aceptó SHA256SUMS incompleto")
    print("OK: 15 controles negativos")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
