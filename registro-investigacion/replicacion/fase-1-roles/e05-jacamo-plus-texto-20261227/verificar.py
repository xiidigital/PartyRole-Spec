#!/usr/bin/env python3
"""Verifica el expediente público de JaCaMo+ contra la base congelada #434."""
from __future__ import annotations
import argparse, csv, hashlib, io, json, re, subprocess, tarfile
from pathlib import Path

BASE = "274842c07f7c04e6f1862b9830baabdc11da4745"
FOLDER = Path("registro-investigacion/replicacion/fase-1-roles/e05-jacamo-plus-texto-20261227")
PILOT = Path("registro-investigacion/piloto.csv")
SOURCES = Path("02-bibliografia/fuentes.csv")
P23 = Path("registro-investigacion/replicacion/fase-1-roles/e05-salientes-indexadas-198-20261226/p23-local-abstract-audit.csv")
EXPECTED_PDF_BYTES = 577404
EXPECTED_PDF_SHA256 = "7b096a3a77e1c5bfdc3187f97551a69d88493b37d64a0236f5a87214da17f6a5"
EXPECTED_PATHS = {
    "02-bibliografia/fuentes.csv",
    "STATUS.md",
    "registro-investigacion/bitacora-sesiones.md",
    "registro-investigacion/piloto.csv",
    str(FOLDER / "README.md"),
    str(FOLDER / "SHA256SUMS.txt"),
    str(FOLDER / "controles.csv"),
    str(FOLDER / "dictamen.json"),
    str(FOLDER / "manifest.json"),
    str(FOLDER / "verificar.py"),
}

def digest(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def check(ok: bool, message: str) -> None:
    if not ok:
        raise SystemExit("FAIL: " + message)
    print("OK: " + message)

def rows_bytes(data: bytes):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))

def git_show(repo: Path, rel: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{rel}"])

def archive_tree(repo: Path):
    raw = subprocess.check_output(["git", "-C", str(repo), "archive", "--format=tar", BASE])
    result = {}
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as archive:
        for member in archive.getmembers():
            if member.isfile():
                stream = archive.extractfile(member)
                if stream is not None:
                    result[member.name] = stream.read()
    return result

ap = argparse.ArgumentParser()
ap.add_argument("--repo", default=".", help="checkout with the frozen #434 commit")
ap.add_argument("--tree", default=".", help="candidate snapshot rooted at the repository tree")
a = ap.parse_args()
repo, tree = Path(a.repo).resolve(), Path(a.tree).resolve()
folder = tree / FOLDER
manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
check(manifest["base_commit"] == BASE, "manifest pins exact #434 base")

# Compare the full candidate tree with a local archive of the frozen commit.
base_tree = archive_tree(repo)
candidate_tree = {}
for p in tree.rglob("*"):
    if p.is_file():
        candidate_tree[p.relative_to(tree).as_posix()] = p.read_bytes()
changed = {path for path in set(base_tree) | set(candidate_tree) if base_tree.get(path) != candidate_tree.get(path)}
check(changed == EXPECTED_PATHS, "candidate differs from #434 only in the 10 declared paths")

for rel, expected in manifest["base_inputs"].items():
    check(digest(git_show(repo, rel)) == expected, "frozen input hash " + rel)

source_rows = rows_bytes((tree / SOURCES).read_bytes())
base_source_rows = rows_bytes(git_show(repo, str(SOURCES)))
new_source = [r for r in source_rows if r["id"] == "SRC-0420"]
check(len(source_rows) == len(base_source_rows) + 1 and len(new_source) == 1, "one source record added")
check([r for r in source_rows if r["id"] != "SRC-0420"] == base_source_rows, "all prior source rows unchanged")
src = new_source[0]
check(src["title"] == "Programming with Commitments and Goals in JaCaMo+ (Extended Abstract)", "exact JaCaMo+ source identity")
check(src["doi"] == "" and src["url"].endswith("2318/1551728"), "DOI stays blank; institutional handle retained")
check(EXPECTED_PDF_SHA256 in src["access_level"] and "redistribución" in src["access_level"], "source-PDF hash and redistribution limit retained")

pilot_rows = rows_bytes((tree / PILOT).read_bytes())
base_pilot_rows = rows_bytes(git_show(repo, str(PILOT)))
check(len(pilot_rows) == len(base_pilot_rows) == 875, "pilot row count unchanged")
old_w226 = [r for r in base_pilot_rows if r["id"] == "W2268617385"]
w226 = [r for r in pilot_rows if r["id"] == "W2268617385"]
check(len(old_w226) == len(w226) == 1 and old_w226[0]["etapa1"] == "P" and w226[0]["etapa1"] == "P" and w226[0]["etapa2"] == "I", "only W226 stage 2 changes; stage 1 remains P")
check([r for r in pilot_rows if r["id"] != "W2268617385"] == [r for r in base_pilot_rows if r["id"] != "W2268617385"], "all other pilot rows unchanged")
w225 = [r for r in pilot_rows if r["id"] == "W2250713304"]
check(len(w225) == 1 and w225[0]["etapa1"] == "D" and w225[0]["duplicado_de"] == "W2268617385", "W225 remains D as the duplicate")
p23 = rows_bytes((tree / P23).read_bytes())
w712 = [r for r in p23 if r.get("work_id") == "W7124158316"]
check(len(w712) == 1 and w712[0]["status"].startswith("P") and w712[0]["doi"] == "10.65109/pjpt6607", "W712 remains P; no DOI transfer")
check(len(pilot_rows) == 875 and sum(r["etapa2"] == "I" for r in pilot_rows) == 293, "pilot 875 rows / 293 stage-2 I")
check(len(source_rows) == 403, "catalog 403 records")

sm = manifest["source_manifestation"]
check(set(sm) == {"id", "doi", "handle", "pdf_bytes", "pdf_sha256", "second_reader_confirmation"}, "source manifest has only public identity and PDF fields")
check(sm["pdf_bytes"] == EXPECTED_PDF_BYTES and sm["pdf_sha256"] == EXPECTED_PDF_SHA256, "source-PDF fingerprint retained")
counts = manifest["counts"]
check(counts["fixed_definitive"] == ["797/2346", "798/2346"] and counts["fixed_P_A"] == [1549, 1548], "fixed-cohort delta is +1 definitive and -1 P/A")
check(counts["pilot_rows"] == [875, 875] and counts["stage2_I"] == [292, 293] and counts["catalog_rows"] == [402, 403], "manifest counts match the one-row decision delta")

# The added dossier is text-only and contains no private storage locator.
files = [p for p in folder.rglob("*") if p.is_file()]
check(not any(p.suffix.lower() in {".pdf", ".zip"} for p in files), "no PDF or ZIP in public dossier")
data_contents = []
for p in files:
    b = p.read_bytes()
    check(b"\0" not in b, "text-only bytes " + p.name)
    text = b.decode("utf-8")
    if p.name != "verificar.py":
        data_contents.append(text)
joined = "\n".join(data_contents).lower()
check("libfile_" not in joined and not re.search(r"file_[0-9a-f]{20,}", joined), "no Library or backing-file identifier in public data")
check(not re.search(r"(?i)(?:library|archive)[_-](?:id|sha256|bytes)", joined), "no private storage metadata in public data")

expected_outputs = {
    "02-bibliografia/fuentes.csv",
    "registro-investigacion/piloto.csv",
    "STATUS.md",
    "registro-investigacion/bitacora-sesiones.md",
    str(FOLDER / "README.md"),
    str(FOLDER / "dictamen.json"),
    str(FOLDER / "controles.csv"),
    str(FOLDER / "verificar.py"),
}
check(set(manifest["repository_output_sha256"]) == expected_outputs, "manifest output hash set exact")
for rel, expected in manifest["repository_output_sha256"].items():
    check(digest((tree / rel).read_bytes()) == expected, "public output hash " + rel)

sum_lines = (folder / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
checksums = {}
for line in sum_lines:
    parts = line.split(maxsplit=1)
    check(len(parts) == 2 and re.fullmatch(r"[0-9a-f]{64}", parts[0]) is not None, "checksum line syntax")
    checksums[parts[1].strip()] = parts[0]
check(len(checksums) == 9 and str(FOLDER / "SHA256SUMS.txt") not in checksums, "checksum list covers all other public changed files")
for rel, expected in checksums.items():
    check((tree / rel).is_file() and digest((tree / rel).read_bytes()) == expected, "checksum " + rel)
print("PASS: exact public delta, identity, scope, counts, privacy, and checksums")
