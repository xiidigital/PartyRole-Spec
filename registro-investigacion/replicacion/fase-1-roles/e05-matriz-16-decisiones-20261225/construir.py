#!/usr/bin/env python3
"""Construye el delta E-05 desde bytes base fijados y protege todo desvío."""
from __future__ import annotations
import csv, hashlib, io, json, re, subprocess
from pathlib import Path

BASE = "c50e5d4ef3aafe07570e967e844a1cc33e988a97"
PILOT = "registro-investigacion/piloto.csv"
CATALOG = "02-bibliografia/fuentes.csv"
BIB = "02-bibliografia/referencias.bib"
PACKAGE = Path(__file__).resolve().parent
PILOT_FIELDS = ["fecha", "responsable", "id", "etapa1", "motivo", "etapa2", "pendiente", "duplicado_de", "motivo_etapa2"]
SOURCE_FIELDS = ["id", "authors", "year", "title", "source_type", "doi", "url", "accessed_on", "access_level", "status", "related_rq", "notes"]
DECISION_OUTCOMES = {
    "W4381888725": "I", "SRC-S-0196": "I", "SRC-S-0246": "E2",
    "SRC-S-0282": "I", "SRC-S-0314": "I", "SRC-S-0136": "I",
    "SRC-S-1028": "I", "W7239690225": "I", "W7161129002": "I",
    "W7213994258": "I", "W127870036": "I", "W2106046707": "I",
    "W4235234849": "I", "W4283727054": "I", "W4399357471": "I",
    "W4391660785": "I",
}
IDENTITY_MAP = {
    "W4381888725": ("W4381888725", "10.1093/oso/9780197574799.001.0001", "SRC-0293"),
    "SRC-S-0196": ("", "10.1007/978-3-319-13704-9_18", "SRC-0291"),
    "SRC-S-0246": ("W4406978847", "10.31637/epsir-2025-1397", "SRC-0292"),
    "SRC-S-0282": ("", "10.12960/TSH.2023.0015", "SRC-0294"),
    "SRC-S-0314": ("", "10.15174/cj.v5i1.177", "SRC-0295"),
    "SRC-S-0136": ("W7215567094", "", "SRC-0296"),
    "SRC-S-1028": ("W2766479452", "10.6092/unibo/amsdottorato/8267", "SRC-0297"),
    "W7239690225": ("W7239690225", "", "SRC-0298"),
    "W7161129002": ("W7161129002", "10.22430/21457778.3700", "SRC-0299"),
    "W7213994258": ("W7213994258", "", "SRC-0300"),
    "W127870036": ("W127870036", "", "SRC-0301"),
    "W2106046707": ("W2106046707", "", "SRC-0302"),
    "W4235234849": ("W4235234849", "10.37693/pjos.2011.3.8834", "SRC-0303"),
    "W4283727054": ("W4283727054", "10.48550/arxiv.2206.13658", "SRC-0304"),
    "W4399357471": ("W4399357471", "10.48550/arxiv.2406.00537", "SRC-0305"),
    "W4391660785": ("W4391660785", "10.33968/9783966270502-00", "SRC-0306"),
}
PUBLIC_FILES = {
    "ref/pub/SRC-0298_toyoshima-jansen-malfunctioning-artifacts.pdf": "CC BY 4.0, licencia impresa en PDF",
    "ref/pub/SRC-0300_sartor-francesconi-wyner-legal-rule-ontologies.pdf": "CC BY 4.0, licencia impresa en PDF",
}
PUBLIC_FILE_SHA256 = {
    "ref/pub/SRC-0298_toyoshima-jansen-malfunctioning-artifacts.pdf": "6bd8dadda297052dae70d84149a81578f4bfd87b6cef3142aef4aab9be358a03",
    "ref/pub/SRC-0300_sartor-francesconi-wyner-legal-rule-ontologies.pdf": "3bc3124a5b39562038dccf0dd6aa5adc444366d8b9251897e41998884148a23a",
}
ROOT_FILES = ["README.md", "STATUS.md", "incidencias/indice.md", "registro-investigacion/bitacora-sesiones.md"]
MASTER_FILES = [PILOT, CATALOG, BIB]
PACKAGE_FILES = ["README.md", "custodia-local.md", "decisiones.csv", "fuentes_delta.csv", "piloto_delta.csv", "transiciones.csv", "referencias_delta.bib", "preflight.csv", "reservas.csv", "construir.py", "verificar.py", "manifest.json"]
SUM_PATHS = sorted(ROOT_FILES + MASTER_FILES + [str(PACKAGE.relative_to(PACKAGE.parents[3]) / x) for x in PACKAGE_FILES] + list(PUBLIC_FILES))

def root() -> Path:
    return PACKAGE.parents[3]

def git_bytes(repo: Path, spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", spec])

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def validate_public_file_bytes(repo: Path) -> None:
    if set(PUBLIC_FILES) != set(PUBLIC_FILE_SHA256):
        raise ValueError("el conjunto de PDFs públicos y sus huellas históricas no coincide")
    for rel, expected_sha in PUBLIC_FILE_SHA256.items():
        path = repo / rel
        if not path.is_file():
            raise ValueError(f"PDF público ausente: {rel}")
        data = path.read_bytes()
        if len(data) < 1000 or sha(data) != expected_sha:
            raise ValueError(f"PDF público distinto de la copia CC BY 4.0 fijada: {rel}")

def bib_keys(raw: bytes) -> list[str]:
    text = raw.decode("utf-8")
    return re.findall(r"(?im)^\s*@\w+\s*[({]\s*([^,\s]+)\s*,", text)

def validate_bibliography(base_bib: bytes, delta_bib: bytes, source_delta: list[dict[str, str]]) -> list[str]:
    expected = {row["id"].replace("-", "") for row in source_delta}
    keys = bib_keys(delta_bib)
    if len(keys) != 16 or len(set(keys)) != 16 or set(keys) != expected:
        raise ValueError("referencias_delta.bib debe tener una entrada única por cada una de las 16 fuentes")
    base_keys = bib_keys(base_bib)
    if any(key in base_keys for key in expected):
        raise ValueError("el delta bibliográfico duplica una clave que ya existe en la base")
    return keys

def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f"encabezado inválido: {path}")
        rows = list(reader)
    if any(None in row for row in rows):
        raise ValueError(f"registro CSV con columnas sobrantes: {path}")
    return rows

def encode_rows(rows: list[dict[str, str]], fields: list[str]) -> bytes:
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, extrasaction="raise", lineterminator="\n")
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")

def replace_exact_csv_row(raw: bytes, key: str, expected_before: dict[str, str], after: dict[str, str]) -> bytes:
    text = raw.decode("utf-8-sig")
    physical = text.splitlines(keepends=True)
    reader = csv.DictReader(physical)
    if reader.fieldnames != PILOT_FIELDS:
        raise ValueError("encabezado piloto inesperado")
    start_line = reader.line_num
    found = 0
    begin = end = None
    line_start = 2
    for row in reader:
        end_line = reader.line_num
        if row["id"] == key:
            found += 1
            if row != expected_before:
                raise ValueError(f"snapshot histórico de {key} no coincide")
            begin, end = line_start, end_line
        line_start = end_line + 1
    if found != 1 or begin is None or end is None:
        raise ValueError(f"se esperaba una sola fila histórica para {key}; halladas {found}")
    prefix = "".join(physical[:begin-1]).encode("utf-8")
    suffix = "".join(physical[end:]).encode("utf-8")
    # The replaced row is newly serialized; LF prevents a CR being reported as trailing whitespace.
    delim = "\n"
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=PILOT_FIELDS, extrasaction="raise", lineterminator=delim)
    writer.writerow(after)
    return prefix + out.getvalue().encode("utf-8") + suffix

def expected(repo: Path):
    base_pilot = git_bytes(repo, f"{BASE}:{PILOT}")
    base_catalog = git_bytes(repo, f"{BASE}:{CATALOG}")
    base_bib = git_bytes(repo, f"{BASE}:{BIB}")
    transitions = read_rows(PACKAGE / "transiciones.csv")
    if len(transitions) != 1 or transitions[0]["id"] != "W4381888725":
        raise ValueError("transiciones.csv debe contener solamente W4381888725")
    t = transitions[0]
    transitioned = replace_exact_csv_row(base_pilot, t["id"], json.loads(t["base_row_json"]), json.loads(t["candidate_row_json"]))
    pilot_delta = read_rows(PACKAGE / "piloto_delta.csv")
    source_delta = read_rows(PACKAGE / "fuentes_delta.csv")
    candidate_pilot = transitioned + encode_rows(pilot_delta, PILOT_FIELDS)
    candidate_catalog = base_catalog + encode_rows(source_delta, SOURCE_FIELDS)
    bib_delta = (PACKAGE / "referencias_delta.bib").read_bytes()
    if not bib_delta.endswith(b"\n"):
        bib_delta += b"\n"
    validate_bibliography(base_bib, bib_delta, source_delta)
    candidate_bib = base_bib + (b"\n" if base_bib and not base_bib.endswith(b"\n\n") else b"") + bib_delta
    return base_pilot, base_catalog, base_bib, candidate_pilot, candidate_catalog, candidate_bib, pilot_delta, source_delta, transitioned

def safe_write(path: Path, base: bytes, candidate: bytes) -> None:
    current = path.read_bytes()
    if current not in (base, candidate):
        raise ValueError(f"se protege contenido divergente; no se sobrescribe {path}")
    if current != candidate:
        path.write_bytes(candidate)

def safe_write_bibliography(path: Path, base: bytes, candidate: bytes, delta: bytes) -> None:
    current = path.read_bytes()
    separator = b"\n" if base and not base.endswith(b"\n\n") else b""
    legacy_marker = b"@article{SRC0294,"
    marker = delta.find(legacy_marker)
    if marker < 0:
        raise ValueError("no se encontró el límite del snapshot bibliográfico anterior")
    legacy = base + separator + delta[:marker].rstrip(b"\n") + b"\n"
    allowed = {base, candidate, legacy}
    if current not in allowed:
        raise ValueError(f"se protege contenido bibliográfico divergente; no se sobrescribe {path}")
    if current != candidate:
        path.write_bytes(candidate)

def make_manifest(repo: Path, vals) -> dict:
    base_pilot, base_catalog, base_bib, candidate_pilot, candidate_catalog, candidate_bib, pilot_delta, source_delta, transitioned = vals
    tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{BASE}^{{tree}}"], text=True).strip()
    decisions = read_rows(PACKAGE / "decisiones.csv")
    bib_keys_delta = validate_bibliography(base_bib, (PACKAGE / "referencias_delta.bib").read_bytes(), source_delta)
    return {
        "schema": "e05-matriz-16-decisiones-v1",
        "base_commit": BASE,
        "base_tree": tree,
        "cohort_denominator": 2346,
        "base_historical_definitive": 655,
        "candidate_historical_definitive": 671,
        "candidate_historical_pending": 1675,
        "decisions_total": 16,
        "decisions_stage2_i": 15,
        "decisions_stage2_e2": 1,
        "all_stage1": "P",
        "base_pilot_rows": 708,
        "candidate_pilot_rows": 723,
        "base_source_rows": 273,
        "candidate_source_rows": 289,
        "base_stage2_i": 178,
        "candidate_stage2_i": 193,
        "base_stage2_e2": 16,
        "candidate_stage2_e2": 17,
        "base_stage2_a": 13,
        "candidate_stage2_a": 12,
        "new_pilot_rows": [x["id"] for x in pilot_delta],
        "new_source_rows": [x["id"] for x in source_delta],
        "bibliography_entry_count": len(bib_keys_delta),
        "bibliography_keys": sorted(bib_keys_delta),
        "decisions": {x["identidad_historica"]: x["decision_etapa2"] for x in decisions},
        "source_mapping": {x["identidad_historica"]: x["source_id"] for x in decisions},
        "transition": "W4381888725: P/A→P/I on existing row, no duplicate",
        "pending_reservations": [x["identidad_historica"] for x in read_rows(PACKAGE / "reservas.csv")],
        "public_cc_by_files": {p: {"license": PUBLIC_FILES[p], "sha256": PUBLIC_FILE_SHA256[p]} for p in sorted(PUBLIC_FILES)},
        "private_originals_in_repository_diff": 0,
        "base_pilot_sha256": sha(base_pilot),
        "candidate_pilot_sha256": sha(candidate_pilot),
        "base_source_sha256": sha(base_catalog),
        "candidate_source_sha256": sha(candidate_catalog),
        "base_bib_sha256": sha(base_bib),
        "candidate_bib_sha256": sha(candidate_bib),
        "preflight_sha256": sha((PACKAGE / "preflight.csv").read_bytes()),
        "decision_ledger_sha256": sha((PACKAGE / "decisiones.csv").read_bytes()),
        "reservation_ledger_sha256": sha((PACKAGE / "reservas.csv").read_bytes()),
        "summary_files_sha256": {p: sha((repo / p).read_bytes()) for p in ROOT_FILES},
        "review_refs": sorted({x["referencia"] for x in decisions}),
        "scope": "16 propuestas etapa 2; 15 I parciales y 1 E2; todas P en etapa 1; 15 altas y una transición existente; 2 originales CC BY 4.0 redistribuibles; otros originales privados; no nuevas consultas ni recibos.",
    }

def build() -> None:
    repo = root()
    # Verify against fixed, previously reviewed source hashes before writing any master or manifest.
    validate_public_file_bytes(repo)
    vals = expected(repo)
    base_pilot, base_catalog, base_bib, candidate_pilot, candidate_catalog, candidate_bib, pilot_delta, source_delta, transitioned = vals
    safe_write(repo / PILOT, base_pilot, candidate_pilot)
    safe_write(repo / CATALOG, base_catalog, candidate_catalog)
    safe_write_bibliography(repo / BIB, base_bib, candidate_bib, (PACKAGE / "referencias_delta.bib").read_bytes())
    manifest = make_manifest(repo, vals)
    (PACKAGE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sums = "".join(f"{sha((repo / path).read_bytes())}  {path}\n" for path in SUM_PATHS)
    (PACKAGE / "SHA256SUMS").write_text(sums, encoding="utf-8")
    print("OK: candidato reproducido; 16 decisiones, 15 filas nuevas, transición Witt y 2 PDFs CC BY 4.0.")

if __name__ == "__main__":
    build()
