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


def append_rows(prefix, rows, fields):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator="\n")
    writer.writerows(rows)
    return prefix + out.getvalue().encode("utf-8")


def expect_failure(name, pilot, sources, bib, decisions, expected, manifest=None):
    try:
        verificar.validate(pilot, sources, bib, decisions, manifest)
    except AssertionError as error:
        if expected not in str(error):
            raise AssertionError(f"{name}: rechazo por razón inesperada: {error}") from error
        print("OK negativo:", name, "→", expected)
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
    base_pilot = verificar.git_blob(verificar.PILOTO)
    base_sources = verificar.git_blob(verificar.FUENTES)
    new_pilot_rows = [dict(row) for row in p_rows[-2:]]
    new_source_rows = [dict(row) for row in s_rows[-2:]]

    expect_failure(
        "omisión de W711",
        append_rows(base_pilot, new_pilot_rows[:-1], p_fields), sources, bib, decisions,
        "filas piloto base/candidato incorrectas", manifest)

    changed = [dict(row) for row in new_pilot_rows]
    changed[-1]["id"] = "W0000000000"
    expect_failure(
        "sustitución de ID",
        append_rows(base_pilot, changed, p_fields), sources, bib, decisions,
        "las dos altas del piloto cambiaron", manifest)

    duplicate = [dict(row) for row in new_pilot_rows] + [dict(new_pilot_rows[-1])]
    expect_failure(
        "duplicación de identidad",
        append_rows(base_pilot, duplicate, p_fields), sources, bib, decisions,
        "filas piloto base/candidato incorrectas", manifest)

    changed = [dict(row) for row in new_pilot_rows]
    changed[-1]["etapa2"] = "P"
    expect_failure(
        "cambio de categoría",
        append_rows(base_pilot, changed, p_fields), sources, bib, decisions,
        "categoría incorrecta para SRC-S-0772", manifest)

    changed = [dict(row) for row in new_pilot_rows]
    changed[0]["motivo_etapa2"] = "Localizador sustituido"
    expect_failure(
        "localizador sustituido",
        append_rows(base_pilot, changed, p_fields), sources, bib, decisions,
        "localizador/DOI/registro ausente para W3205241569", manifest)

    changed = [dict(row) for row in new_source_rows]
    changed[0]["doi"] = "10.1109/TPWRS.2021.0000000"
    expect_failure(
        "DOI sustituido",
        pilot, append_rows(base_sources, changed, s_fields), bib, decisions,
        "DOI discordante para SRC-0279", manifest)

    changed = [dict(row) for row in new_source_rows]
    changed[-1]["id"] = "SRC-0999"
    expect_failure(
        "ID de fuente sustituido",
        pilot, append_rows(base_sources, changed, s_fields), bib, decisions,
        "las dos altas del catálogo cambiaron", manifest)

    changed = [dict(row) for row in d_rows]
    next(row for row in changed if row["identidad_indice"] == "W3029173285")["decision_en_bloque"] = "P"
    expect_failure(
        "regresión de W302 ya integrado", pilot, sources, bib, write_rows(changed, d_fields),
        "la I integrada de W302 cambió", manifest)

    changed = [dict(row) for row in d_rows]
    next(row for row in changed if row["identidad_indice"] == "SRC-137")["decision_en_bloque"] = "E1"
    expect_failure(
        "exclusión E1 injustificada de SRC-137", pilot, sources, bib, write_rows(changed, d_fields),
        "SRC-137 se promovió sin texto completo", manifest)

    expect_failure(
        "prefijo histórico alterado", b"X" + pilot[1:], sources, bib, decisions,
        "piloto.csv no conserva el prefijo binario de main", manifest)

    expect_failure(
        "DOI bibliográfico sustituido", pilot, sources,
        bib.replace(b"10.65643/nazariyat.11.2.m0257en", b"10.65643/nazariyat.11.2.bad"),
        decisions, "título o DOI bibliográfico discordante: SRC0280", manifest)

    changed_manifest = manifest.replace(b'"pendientes_candidato": 1723', b'"pendientes_candidato": 1724')
    expect_failure(
        "saldo del manifest sustituido", pilot, sources, bib, decisions,
        "pendientes del manifest discordantes", changed_manifest)

    changed = [dict(row) for row in d_rows]
    next(row for row in changed if row["identidad_indice"] == "W7242598674")["decision_en_bloque"] = "D formal"
    expect_failure(
        "D contra SRC-0007 fuera del piloto", pilot, sources, bib, write_rows(changed, d_fields),
        "cruce gUFO formalizado improcedentemente", manifest)

    changed = [dict(row) for row in d_rows]
    next(row for row in changed if row["identidad_indice"] == "SRC-S-0198")["decision_en_bloque"] = "Incluida etapa 2; etapa 1 P"
    expect_failure(
        "I de manuscrito no cotejado", pilot, sources, bib, write_rows(changed, d_fields),
        "SRC-S-0198 promovido sin cotejo del texto", manifest)

    checksum_lines = (PKG / "SHA256SUMS").read_bytes().splitlines()
    try:
        verificar.validate_checksum_manifest(b"\n".join(checksum_lines[:-1]) + b"\n")
    except AssertionError as error:
        if "SHA256SUMS omitió o agregó un archivo del alcance" not in str(error):
            raise AssertionError(f"omisión de SHA256SUMS: rechazo por razón inesperada: {error}") from error
        print("OK negativo: omisión de archivo en SHA256SUMS")
    else:
        raise AssertionError("el control aceptó SHA256SUMS incompleto")

    print("OK: 15 controles negativos con motivo de rechazo esperado")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
