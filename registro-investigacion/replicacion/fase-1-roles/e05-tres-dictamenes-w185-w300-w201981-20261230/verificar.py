#!/usr/bin/env python3
import argparse, csv, hashlib, io, json, pathlib, subprocess

BASE_TREE = "4c61f4fefe9581ed65e9ed8365a05bfdd392761c"
BASE_COMMIT = "0c7d9268058ff9d4802b5bc8622d37a8c055f029"
CANDIDATE_HEAD = "3b70eb18459ba2ee5b6cfb5254dc47ad5248c803"
REAL_PREDECESSOR = "0c7d9268058ff9d4802b5bc8622d37a8c055f029"
REAL_PREDECESSOR_TREE = "4c61f4fefe9581ed65e9ed8365a05bfdd392761c"
REAL_CANDIDATE = "f09a712b5c9181b6d168e5287983b57f2744721d"
REAL_CANDIDATE_TREE = "1cbd1a30eb6130f1fafbeb758a39a06cd84b2a30"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
HERE = pathlib.Path(__file__).resolve().parent
EXPECTED_IDS = {"W1853045484", "W3008751917", "W2019818855"}
EXPECTED_STAGE = {"W1853045484": ("P", "I"), "W3008751917": ("E1", ""), "W2019818855": ("E1", "")}
PUBLISHED_PR473_HEAD = "0a98ddc3883def0b27d83d2940611f2b3243f358"


def fail(message):
    raise AssertionError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def gitshow(repo, spec):
    return subprocess.check_output(["git", "-C", str(repo), "show", spec])


def csv_rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def validate_content(pilot_bytes, source_bytes, base_pilot_bytes, base_source_bytes, head_pilot_bytes, head_source_bytes):
    # Guard exact candidate blobs first: this catches unrelated or silently edited rows.
    if pilot_bytes != head_pilot_bytes:
        fail("piloto actual difiere del blob candidato exacto; posible cambio ajeno")
    if source_bytes != head_source_bytes:
        fail("catálogo actual difiere del blob candidato exacto; posible cambio ajeno")
    pilot, sources = csv_rows(pilot_bytes), csv_rows(source_bytes)
    bp, bs = csv_rows(base_pilot_bytes), csv_rows(base_source_bytes)
    if pilot[:len(bp)] != bp:
        fail("el piloto altera filas del predecesor")
    if sources[:len(bs)] != bs:
        fail("el catálogo altera filas del predecesor")
    if len(pilot) != len(bp) + 3 or len(sources) != len(bs) + 1:
        fail("deltas del candidato no son exactamente tres filas y una fuente")
    added = pilot[len(bp):]
    if {row.get("id") for row in added} != EXPECTED_IDS or len(added) != 3:
        fail("filas añadidas de piloto no son exactamente las tres identidades esperadas")
    for row in added:
        stage1, stage2 = EXPECTED_STAGE[row["id"]]
        if row.get("etapa1") != stage1 or (row.get("etapa2") or "") != stage2 or row.get("pendiente") or row.get("duplicado_de"):
            fail("etapa/campos pendientes incorrectos para " + row["id"])
    added_sources = sources[len(bs):]
    if len(added_sources) != 1 or added_sources[0].get("id") != "SRC-0474":
        fail("la única fuente añadida debe ser SRC-0474")
    src = added_sources[0]
    if src.get("doi") != "10.1007/0-387-34224-9_31" or "W1853045484" not in src.get("notes", ""):
        fail("SRC-0474 no identifica únicamente la fuente de W1853045484")
    if len(pilot) != 947 or sum(r.get("etapa2") == "I" for r in pilot) != 333 or sum(r.get("etapa1") == "E1" for r in pilot) != 481:
        fail("recuentos de piloto no coinciden con las tres adendas")
    if len(sources) != 453:
        fail("recuento de catálogo inesperado")
    return pilot, sources


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=pathlib.Path, default=None)
    ap.add_argument("--pruebas", action="store_true")
    args = ap.parse_args()
    repo = args.repo.resolve() if args.repo else pathlib.Path(subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], text=True).strip()).resolve()
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("base_tree") != BASE_TREE or manifest.get("integrated"):
        fail("árbol predecesor o estado del expediente inesperado")
    head = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", CANDIDATE_HEAD, head], check=True)
    if subprocess.check_output(["git", "-C", str(repo), "rev-parse", REAL_PREDECESSOR + "^{tree}"], text=True).strip() != REAL_PREDECESSOR_TREE:
        fail("el árbol del predecesor local real no coincide")
    if subprocess.check_output(["git", "-C", str(repo), "rev-parse", REAL_CANDIDATE + "^{tree}"], text=True).strip() != REAL_CANDIDATE_TREE:
        fail("el árbol del merge local #474 no coincide")
    parents = subprocess.check_output(["git", "-C", str(repo), "rev-list", "--parents", "-n", "1", REAL_CANDIDATE], text=True).split()[1:]
    if parents != [REAL_PREDECESSOR, CANDIDATE_HEAD]:
        fail("padres del merge local #474 no coinciden con el predecesor y head publicados")
    if subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", REAL_CANDIDATE, head]).returncode != 0:
        fail("el merge candidato #474 no es ancestro del HEAD local")
    expected_changed_paths = manifest["verification"]["local_reconciliation"].get("changed_paths", [])
    actual_changed_paths = subprocess.check_output(["git", "-C", str(repo), "diff", "--name-only", REAL_PREDECESSOR, REAL_CANDIDATE], text=True).splitlines()
    if not expected_changed_paths or sorted(expected_changed_paths) != actual_changed_paths:
        fail("la lista de archivos del delta local #473→#474 no coincide")
    if subprocess.check_output(["git", "-C", str(repo), "rev-parse", BASE_COMMIT + "^{tree}"], text=True).strip() != BASE_TREE:
        fail("el commit base real no produce el árbol declarado")
    if subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", BASE_COMMIT, CANDIDATE_HEAD]).returncode == 0:
        fail("el candidato reencadenado #473 no debe ser ancestro del head público #474")
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", PUBLISHED_PR473_HEAD, CANDIDATE_HEAD], check=True)
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", BASE_COMMIT, REAL_CANDIDATE], check=True)
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", CANDIDATE_HEAD, REAL_CANDIDATE], check=True)
    for path, expected in manifest["base_files"].items():
        data = gitshow(repo, BASE_TREE + ":" + path)
        if len(data) != expected["bytes"] or sha(data) != expected["sha256"] or git_blob(data) != expected["git_blob"]:
            fail("objeto del predecesor alterado: " + path)
    current_pilot = (repo / PILOT).read_bytes()
    current_sources = (repo / SOURCES).read_bytes()
    candidate_pilot = gitshow(repo, REAL_CANDIDATE + ":" + PILOT)
    candidate_sources = gitshow(repo, REAL_CANDIDATE + ":" + SOURCES)
    if candidate_pilot != gitshow(repo, CANDIDATE_HEAD + ":" + PILOT) or candidate_sources != gitshow(repo, CANDIDATE_HEAD + ":" + SOURCES):
        fail("el merge local #474 no conserva los masters exactos del head publicado")
    base_pilot = gitshow(repo, REAL_PREDECESSOR + ":" + PILOT)
    base_sources = gitshow(repo, REAL_PREDECESSOR + ":" + SOURCES)
    pilot, sources = validate_content(current_pilot, current_sources, base_pilot, base_sources, candidate_pilot, candidate_sources)
    controls = manifest["public_content_controls"]
    if any(controls.values()):
        fail("el manifiesto indica contenido no permitido en el paquete público")
    expected_files = {"README.md", "manifest.json", "verificar.py", "SHA256SUMS"}
    if {p.name for p in HERE.iterdir()} != expected_files:
        fail("el expediente debe contener solo README, manifest, verificador y sumas")
    for line in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        target = HERE / name
        if not target.is_file() or sha(target.read_bytes()) != digest:
            fail("huella local incorrecta: " + name)
    rejected = 0
    if args.pruebas:
        def reject(mutated_pilot, mutated_sources):
            nonlocal rejected
            try:
                validate_content(mutated_pilot, mutated_sources, base_pilot, base_sources, candidate_pilot, candidate_sources)
            except AssertionError:
                rejected += 1
                return
            fail("mutación negativa aceptada")
        reject(current_pilot.replace(b"C\xc3\xa9sar Benjam\xc3\xadn", b"otro", 1), current_sources)
        reject(current_pilot + b"\n", current_sources)
        reject(current_pilot, current_sources.replace(b"SRC-0474", b"SRC-0001", 1))
        if rejected != 3:
            fail("no se rechazaron las tres mutaciones negativas")
    print(json.dumps({"result": "OK", "base_tree": BASE_TREE, "base_commit": BASE_COMMIT,
        "candidate_head": CANDIDATE_HEAD, "published_pr473_head": PUBLISHED_PR473_HEAD, "local_head": head,
        "published_pr473_head_in_published_pr474_ancestry": True, "reanchored_pr473_candidate_in_published_pr474_ancestry": False,
        "reanchored_pr473_candidate_in_local_chain": True,
        "real_predecessor": REAL_PREDECESSOR, "real_predecessor_tree": REAL_PREDECESSOR_TREE,
        "real_candidate_merge": REAL_CANDIDATE, "real_candidate_tree": REAL_CANDIDATE_TREE,
        "identities": sorted(EXPECTED_IDS), "pilot_rows": len(pilot), "stage1_E1": 481,
        "stage2_I": 333, "catalog_sources": len(sources), "source_files_or_private_traces": False,
        "integrated": False, "negative_mutations_rejected": rejected}, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
