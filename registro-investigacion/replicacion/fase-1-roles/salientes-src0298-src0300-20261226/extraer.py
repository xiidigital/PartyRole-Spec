#!/usr/bin/env python3
"""Reconstruye las 68 referencias y su cruce con insumos Git fijados; sin red."""
import argparse, csv, hashlib, io, json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASE = "3216065e3304241f4d1c43ae3d82985fe0a4ccc7"
PR241 = "6093728e483ad3fd536e83bd4a4c5f724cd58051"
PHASE = "registro-investigacion/replicacion/fase-1-roles/"
SOURCES = {
    "SRC-0298": {"file": "ref/pub/SRC-0298_toyoshima-jansen-malfunctioning-artifacts.pdf", "sha256": "6bd8dadda297052dae70d84149a81578f4bfd87b6cef3142aef4aab9be358a03", "work_id": "W7239690225"},
    "SRC-0300": {"file": "ref/pub/SRC-0300_sartor-francesconi-wyner-legal-rule-ontologies.pdf", "sha256": "3bc3124a5b39562038dccf0dd6aa5adc444366d8b9251897e41998884148a23a", "work_id": "W7213994258"},
}
INPUTS = {
    "catalog": {"commit": BASE, "path": "02-bibliografia/fuentes.csv", "git_blob": "ea7bddb34a78367dd49b1d5d8cdff3ea7003273c", "sha256": "b00b6adf054e13861c2f2b258b7d5c8304ff444518a290a0dd80123b72bf73b9"},
    "salientes43": {"commit": BASE, "path": PHASE + "salientes-43-nuevas-20261222/pares-salientes-unicos.csv", "git_blob": "ffb0b0030a1f450791668fd48359ca5ef515fb3d", "sha256": "c8700d1fe7ec4c204c0aa6533371533a82ebb71b03d48abaf65bb7de8bae604f"},
    "pr241_references": {"commit": PR241, "path": PHASE + "salientes-30i-20261221/referencias-dirigidas.csv", "git_blob": "131e609c9a84014370b8aad6176d0e986f59a760", "sha256": "0e89a883d224b3d8d02efe6a569f61d453563c750f6c9fe0edf87a6307c35d38"},
    "pr241_adenda12": {"commit": PR241, "path": PHASE + "salientes-30i-20261221/adenda-12-pares-documentales.md", "git_blob": "eb74a0d26a43fe320da55b9adbb01dd4977f0db7", "sha256": "af7d6d2cb2c2cce866f918bbd382bde59e8bffafef662842106d893e5522d310"},
    "pr241_adenda6": {"commit": PR241, "path": PHASE + "salientes-30i-20261221/adenda-seis-origenes.md", "git_blob": "35b78df0d383721fdd424eda5317300555474967", "sha256": "aee16e05f1d440636021c8a5ec966cd5c4f9455b706536e1cb123793fe77d402"},
    "pr241_adenda2": {"commit": PR241, "path": PHASE + "salientes-30i-20261221/adenda-dos-origenes-finales.md", "git_blob": "c7cfae62cdda9caf802f14069ae00fd07243121a", "sha256": "6849a87a9b0824c61fdc99d7c7f75ae78c6833a59584b977cec8d374a32a3d85"},
}
# Valores impresos en 30 entradas. La comparación compacta elimina solo saltos/espacios de maquetación.
DOI = {
 ('SRC-0300','1'):'10.1145/261618.261646',('SRC-0300','2'):'10.1111/j.1749-6632.1984.tb16513.x',('SRC-0300','3'):'10.1016/j.clsr.2025.106165',('SRC-0300','4'):'10.1016/j.eswa.2023.122836',('SRC-0300','5'):'10.48550/arxiv.2510.25386',('SRC-0300','6'):'10.1016/j.aap.2024.107620',('SRC-0300','8'):'10.1145/5689.5920',('SRC-0300','9'):'10.48550/arxiv.2506.08899',('SRC-0300','10'):'10.1787/3afe6ba5-en',('SRC-0300','11'):'10.4204/eptcs.371.5',('SRC-0300','12'):'10.1007/978-3-319-66845-1_4',('SRC-0300','13'):'10.1007/s12626-023-00147-x',('SRC-0300','14'):'10.1007/s10506-006-0002-1',('SRC-0300','15'):'10.1007/978-0-387-71611-4_13',('SRC-0300','16'):'10.1007/s10506-019-09252-1',('SRC-0300','17'):'10.1017/9781316761380',('SRC-0300','18'):'10.1007/s10506-022-09317-8',('SRC-0300','19'):'10.3233/ao-210256',('SRC-0300','20'):'10.1007/978-3-031-36819-6_27',('SRC-0300','21'):'10.1016/j.robot.2004.07.020',('SRC-0300','22'):'10.1109/icas.2008.10',('SRC-0300','23'):'10.1109/ivs.2014.6856556',('SRC-0300','24'):'10.1109/acirs.2019.8935984',('SRC-0300','25'):'10.1109/ivs.2011.5940415',('SRC-0300','26'):'10.1109/iavvc61942.2025.11219515',('SRC-0300','27'):'10.1007/978-3-031-47240-4_22',('SRC-0300','28'):'10.1016/j.knosys.2024.112940',('SRC-0300','29'):'10.3390/electronics14142863',('SRC-0300','30'):'10.3233/978-1-60750-981-3-113',('SRC-0300','32'):'10.1007/978-3-031-77792-9_17'
}
CROSS_FIELDS = ["source_id","source_work_id","artifact","input_paths","input_git_blob_shas","input_sha256s","pinned_commits","artifact_rows","doi_comparison","exact_doi_matches","exact_origin_id_matches","exact_destination_id_matches","scope_note"]

def norm_doi(value):
    return re.sub(r"\s+", "", (value or "")).strip().lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/").removeprefix("doi:")

def git_blob(rev, path):
    return subprocess.check_output(["git", "show", f"{rev}:{path}"], cwd=ROOT)

def read_csv_bytes(raw):
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))

def catalog_match_ids(doi, catalog_index):
    matches = catalog_index.get(norm_doi(doi), set())
    if len(matches) > 1:
        raise ValueError(f"Identidad DOI ambigua en catálogo: {doi}")
    return matches

def csv_bytes(records, fields):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
    writer.writeheader(); writer.writerows(records)
    return stream.getvalue().encode("utf-8")

def extract_references():
    rows = []
    footnotes = []
    for source, spec in SOURCES.items():
        pdf = ROOT / spec["file"]
        data = pdf.read_bytes()
        if hashlib.sha256(data).hexdigest() != spec["sha256"]:
            raise ValueError(f"La huella del PDF no coincide: {source}")
        text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True, errors="replace")
        active = False
        current = None
        for page_no, page in enumerate(text.split("\f"), 1):
            skip_footnote = False
            for line in page.splitlines():
                if not active and re.match(r"^\s*References\s*$", line):
                    active = True
                    continue
                if not active:
                    continue
                if source == "SRC-0300" and page_no == 14 and re.fullmatch(r"\s*5\s*", line):
                    skip_footnote = True
                    footnotes.append({"source": source, "page_pdf": page_no, "marker": "5", "text": "", "reason": "pie de página del texto principal; no es entrada numerada de References"})
                    continue
                if skip_footnote:
                    if line.strip():
                        footnotes[-1]["text"] = (footnotes[-1]["text"] + " " + line.strip()).strip()
                    continue
                match = re.match(r"^\s*\[(\d+)\]\s*(.*)$", line)
                if match:
                    if current:
                        rows.append(current)
                    current = {"source": source, "ordinal": match.group(1), "page_pdf": str(page_no), "raw_reference": match.group(2).strip()}
                elif current and line.strip():
                    current["raw_reference"] += " " + line.strip()
        if current:
            rows.append(current)
    for row in rows:
        key = (row["source"], row["ordinal"])
        doi = DOI.get(key, "").lower()
        compact = re.sub(r"\s+", "", row["raw_reference"]).lower()
        if doi and doi not in compact:
            raise ValueError(f"DOI no aparece literalmente en la referencia compactada: {key} {doi}")
        row["doi_normalizado"] = doi
        row["identity_basis"] = "DOI impreso" if doi else "referencia bibliográfica (título/autoría/venue)"
    if len(rows) != 68 or sum(r["source"] == "SRC-0298" for r in rows) != 34 or sum(r["source"] == "SRC-0300" for r in rows) != 34:
        raise ValueError("El PDF no produjo 34+34 entradas")
    if len(footnotes) != 1 or footnotes[0]["source"] != "SRC-0300":
        raise ValueError("La separación del pie de página no produjo el registro esperado")
    return rows, footnotes

def parse_pr241_pairs():
    raw = git_blob(PR241, INPUTS["pr241_references"]["path"])
    pairs = []
    for line_no, row in enumerate(read_csv_bytes(raw), 2):
        pairs.append((row["origen_id"], row["destino_id"]))
    counts = {"pr241_references": len(pairs)}
    for name in ("pr241_adenda12", "pr241_adenda6", "pr241_adenda2"):
        text = git_blob(PR241, INPUTS[name]["path"]).decode("utf-8")
        found = []
        for line in text.splitlines():
            match = re.match(r"^\|\s*`?(W\d+|SRC-\d+)`?\s*\|\s*`?(W\d+|SRC-\d+)`?\s*\|", line)
            if match:
                found.append((match.group(1), match.group(2)))
        expected = {"pr241_adenda12": 12, "pr241_adenda6": 9, "pr241_adenda2": 4}[name]
        if len(found) != expected:
            raise ValueError(f"La fuente de #241 {name} tiene {len(found)} pares; se esperaban {expected}")
        counts[name] = len(found)
        pairs.extend(found)
    if len(pairs) != 38 or len(set(pairs)) != 38:
        raise ValueError("La reconstrucción de #241 no produce 38 pares únicos")
    return pairs, counts

def verify_input_pins():
    actual = {}
    for name, spec in INPUTS.items():
        raw = git_blob(spec["commit"], spec["path"])
        git_sha = subprocess.check_output(["git", "rev-parse", f"{spec['commit']}:{spec['path']}"], cwd=ROOT, text=True).strip()
        actual[name] = {"commit": spec["commit"], "path": spec["path"], "git_blob": git_sha, "sha256": hashlib.sha256(raw).hexdigest()}
        if git_sha != spec["git_blob"] or actual[name]["sha256"] != spec["sha256"]:
            raise ValueError(f"Huella distinta para insumo fijado: {name}")
    return actual

def build_cross(rows):
    catalog = read_csv_bytes(git_blob(INPUTS["catalog"]["commit"], INPUTS["catalog"]["path"]))
    pairs43 = read_csv_bytes(git_blob(INPUTS["salientes43"]["commit"], INPUTS["salientes43"]["path"]))
    pairs241, source_counts = parse_pr241_pairs()
    if len(catalog) != 291 or len(pairs43) != 58:
        raise ValueError("Denominador de catálogo o salientes-43 distinto del corte fijado")
    catalog_by_doi = {}
    for row in catalog:
        doi = norm_doi(row.get("doi", ""))
        if doi:
            catalog_by_doi.setdefault(doi, set()).add(row.get("id", ""))
    source_groups = {source: [r for r in rows if r["source"] == source] for source in SOURCES}
    pair43_dois = {norm_doi(r.get("destination_doi", "")) for r in pairs43 if norm_doi(r.get("destination_doi", ""))}
    fixed_specs = [
        ("catalog", [INPUTS["catalog"]], catalog, "doi del catálogo", "El catálogo tiene ID SRC/DOI; solo DOI exacto comparable."),
        ("salientes-43", [INPUTS["salientes43"]], pairs43, "DOI de cita contra destination_doi; ID W contra origen/destino", "58 pares dirigidos de salientes-43-nuevas-20261222."),
        ("PR-241-38", [INPUTS[x] for x in ("pr241_references","pr241_adenda12","pr241_adenda6","pr241_adenda2")], pairs241, "ID W exacto contra origen/destino; el artefacto de 38 pares no guarda DOI", "13+12+9+4 pares reconstruidos de las fuentes versionadas de #241."),
    ]
    cross = []
    summary = {"catalog_rows": len(catalog), "salientes43_pairs": len(pairs43), "pr241_pairs": len(pairs241), "pr241_source_counts": source_counts, "citation_dois": sum(bool(r["doi_normalizado"]) for r in rows), "citation_doi_matches_catalog": 0, "citation_doi_matches_salientes43": 0, "source_ids_in_salientes43_origin": 0, "source_ids_in_salientes43_destination": 0, "source_ids_in_pr241_origin": 0, "source_ids_in_pr241_destination": 0, "pr241_doi_comparison": "not available in 38-pair artifact"}
    for source, source_spec in SOURCES.items():
        work_id = source_spec["work_id"]
        ref_dois = {r["doi_normalizado"] for r in source_groups[source] if r["doi_normalizado"]}
        catalog_matches = sorted(doi for doi in ref_dois if catalog_match_ids(doi, catalog_by_doi))
        pair_matches = sorted(ref_dois & pair43_dois)
        origin43 = sum(r.get("origin_id") == work_id for r in pairs43)
        destination43 = sum(r.get("destination_id") == work_id for r in pairs43)
        origin241 = sum(a == work_id for a, _ in pairs241)
        destination241 = sum(b == work_id for _, b in pairs241)
        summary["citation_doi_matches_catalog"] += len(catalog_matches)
        summary["citation_doi_matches_salientes43"] += len(pair_matches)
        summary["source_ids_in_salientes43_origin"] += origin43
        summary["source_ids_in_salientes43_destination"] += destination43
        summary["source_ids_in_pr241_origin"] += origin241
        summary["source_ids_in_pr241_destination"] += destination241
        for name, specs, content, basis, note in fixed_specs:
            paths = [spec["path"] for spec in specs]
            blobs = [spec["git_blob"] for spec in specs]
            hashes = [spec["sha256"] for spec in specs]
            commits = [spec["commit"] for spec in specs]
            if name == "catalog":
                n = len(catalog_matches); org = dest = ""
            elif name == "salientes-43":
                n = len(pair_matches); org = str(origin43); dest = str(destination43)
            else:
                n = ""; org = str(origin241); dest = str(destination241)
            cross.append({"source_id": source, "source_work_id": work_id, "artifact": name, "input_paths": ";".join(paths), "input_git_blob_shas": ";".join(blobs), "input_sha256s": ";".join(hashes), "pinned_commits": ";".join(commits), "artifact_rows": str(len(content)), "doi_comparison": basis, "exact_doi_matches": str(n), "exact_origin_id_matches": org, "exact_destination_id_matches": dest, "scope_note": note})
    if source_counts != {"pr241_references": 13, "pr241_adenda12": 12, "pr241_adenda6": 9, "pr241_adenda2": 4}:
        raise ValueError("Conteo de procedencias #241 distinto")
    return cross, summary

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--pdf-root", type=Path)
    args = ap.parse_args()
    global ROOT
    if args.pdf_root:
        # Test-only root for exact archived PDFs while code and inputs remain in the checkout.
        for source, spec in SOURCES.items():
            spec["file"] = str(args.pdf_root / Path(spec["file"]).name)
    refs, footnotes = extract_references()
    cross, summary = build_cross(refs)
    (OUT / "referencias.csv").write_bytes(csv_bytes(refs, ["source","ordinal","page_pdf","doi_normalizado","identity_basis","raw_reference"]))
    (OUT / "cruce-preexistente.csv").write_bytes(csv_bytes(cross, CROSS_FIELDS))
    print(json.dumps({"references": len(refs), "doi_literal_verified": sum(bool(r["doi_normalizado"]) for r in refs), "footnote_separated": footnotes, "cross": summary}, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
