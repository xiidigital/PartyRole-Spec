#!/usr/bin/env python3
"""Extrae localizadores y valores seleccionados de CCL 16B sin recalcular XLS."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import xlrd

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "ref/src/UN-CCL/CCL16B 13SEP16.xls"
TARGETS = {
    ("CC", "Trade Agreement. Buyer. Party"): "buyer_core",
    ("CC", "Trade Settlement. Payee. Party"): "payee_core",
    (
        "Message-BIE",
        "CIIH_ Supply Chain_ Trade Agreement. Buyer. CI_ Trade_ Party",
    ): "buyer_cii_header",
    (
        "Message-BIE",
        "CIIH_ Supply Chain_ Trade Settlement. Payee. CI_ Trade_ Party",
    ): "payee_cii_header",
    ("Message-BIE", "CI_ Trade_ Party. Details"): "ci_trade_party_definition",
    ("Reference BIE", "CI_ Trade_ Party. Details"): "ci_trade_party_reference",
}
TYPE_COL = 2
DEN_COL = 3
UID_COL = 1
TYPE_COUNTS = {
    "CC": {"ACC": 557, "BCC": 4774, "ASCC": 2158},
    "Message-BIE": {"ABIE": 876, "BBIE": 4615, "ASBIE": 2057},
    "Message-qDT": {"DT": 161},
    "qDT": {"DT": 161},
    "uDT": {"DT": 20},
}
FIELDS = {
    "UN_ASSIGNED_ID": 1,
    "BIE_CC_TYPE": 2,
    "DICTIONARY_ENTRY_NAME": 3,
    "DEFINITION": 4,
    "OBJECT_CLASS_QUALIFIER": 7,
    "OBJECT_CLASS": 8,
    "PROPERTY_QUALIFIER": 9,
    "PROPERTY": 10,
    "ASSOCIATED_CLASS_QUALIFIER": 14,
    "ASSOCIATED_CLASS": 15,
    "SEQUENCE_NUMBER": 18,
    "OCCURRENCE_MIN": 19,
    "OCCURRENCE_MAX": 20,
    "BUSINESS_PROCESS": 21,
    "PRODUCT": 24,
    "INDUSTRY": 27,
    "BIE_CC_DT_VERSION": 61,
    "REF_COMPONENT_UN_ID": 64,
    "PUBLICATION_REFS_SOURCE": 77,
}


def cell_payload(sheet, rowx: int, colx: int) -> dict[str, object]:
    cell = sheet.cell(rowx, colx)
    value = cell.value
    if value == "":
        value = None
    return {
        "cell": f"{xlrd.colname(colx)}{rowx + 1}",
        "value": value,
        "xlrd_type": cell.ctype,
    }


def main() -> None:
    wb = xlrd.open_workbook(str(SOURCE), on_demand=True, ragged_rows=True)
    if xlrd.__version__ != "2.0.1":
        raise SystemExit(f"Versión esperada xlrd 2.0.1; encontrada {xlrd.__version__}")
    if wb.sheet_names() != [
        "Introduction", "CC", "Message-BIE", "Message-qDT",
        "Reference BIE", "qDT", "uDT",
    ]:
        raise SystemExit(f"Orden/nombres de hojas inesperados: {wb.sheet_names()}")

    counts: dict[str, dict[str, int]] = {}
    for sheet_name, expected in TYPE_COUNTS.items():
        sheet = wb.sheet_by_name(sheet_name)
        actual: dict[str, int] = {}
        for rowx in range(sheet.nrows):
            row = sheet.row_values(rowx)
            if len(row) <= TYPE_COL or len(row) <= UID_COL:
                continue
            component_type = row[TYPE_COL]
            uid = row[UID_COL]
            if uid and component_type in expected:
                actual[component_type] = actual.get(component_type, 0) + 1
        if actual != expected:
            raise SystemExit(
                f"Recuento distinto en {sheet_name}: esperado {expected}, observado {actual}"
            )
        counts[sheet_name] = actual

    found: dict[str, dict[str, object]] = {}
    for (sheet_name, den), key in TARGETS.items():
        sheet = wb.sheet_by_name(sheet_name)
        hits = [
            rowx for rowx in range(sheet.nrows)
            if len(sheet.row_values(rowx)) > DEN_COL
            and sheet.row_values(rowx)[DEN_COL] == den
        ]
        if len(hits) != 1:
            raise SystemExit(f"{sheet_name}: se esperaba 1 fila para {den!r}; hay {len(hits)}")
        rowx = hits[0]
        found[key] = {
            "sheet": sheet_name,
            "excel_row": rowx + 1,
            "cells": {
                field: cell_payload(sheet, rowx, colx)
                for field, colx in FIELDS.items()
            },
        }

    result = {
        "reader": {"name": "xlrd", "version": xlrd.__version__, "mode": "read-only"},
        "source": {
            "path_in_repository": "ref/src/UN-CCL/CCL16B 13SEP16.xls",
            "bytes": SOURCE.stat().st_size,
            "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        },
        "workbook": {
            "sheet_names": wb.sheet_names(),
            "sheet_count": len(wb.sheet_names()),
            "component_counts": counts,
        },
        "matches": found,
        "safety": {
            "macros_executed": False,
            "external_links_refreshed": False,
            "formula_recalculation": False,
            "conversion_or_resave": False,
        },
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    wb.release_resources()


if __name__ == "__main__":
    main()
