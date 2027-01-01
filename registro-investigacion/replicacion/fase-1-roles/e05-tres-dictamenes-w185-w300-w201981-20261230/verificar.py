#!/usr/bin/env python3
import argparse, csv, hashlib, io, json, pathlib, subprocess

BASE_TREE = "bd4a085be1c8bd626495c9f6dd7a3cc5bbb8cd5e"
BASE_COMMIT = "16d0140c15a1dbea464b32d1a7859cb4a27c92a4"
CANDIDATE_HEAD = "59a8e8905fd266cd1413f0744716142801be85d2"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
HERE = pathlib.Path(__file__).resolve().parent
EXPECTED_IDS = {"W1853045484", "W3008751917", "W2019818855"}
EXPECTED_STAGE = {"W1853045484": ("P", "I"), "W3008751917": ("E1", ""), "W2019818855": ("E1", "")}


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
    if subprocess.check_output(["git", "-C", str(repo), "rev-parse", BASE_COMMIT + "^{tree}"], text=True).strip() != BASE_TREE:
        fail("el commit base real no produce el árbol declarado")
    subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", BASE_COMMIT, CANDIDATE_HEAD], check=True)
    for path, expected in manifest["base_files"].items():
        data = gitshow(repo, BASE_TREE + ":" + path)
        if len(data) != expected["bytes"] or sha(data) != expected["sha256"] or git_blob(data) != expected["git_blob"]:
            fail("objeto del predecesor alterado: " + path)
    current_pilot = (repo / PILOT).read_bytes()
    current_sources = (repo / SOURCES).read_bytes()
    candidate_pilot = gitshow(repo, CANDIDATE_HEAD + ":" + PILOT)
    candidate_sources = gitshow(repo, CANDIDATE_HEAD + ":" + SOURCES)
    base_pilot = gitshow(repo, BASE_TREE + ":" + PILOT)
    base_sources = gitshow(repo, BASE_TREE + ":" + SOURCES)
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
        "candidate_head": CANDIDATE_HEAD, "local_head": head, "base_is_ancestor": True,
        "identities": sorted(EXPECTED_IDS), "pilot_rows": len(pilot), "stage1_E1": 481,
        "stage2_I": 333, "catalog_sources": len(sources), "source_files_or_private_traces": False,
        "integrated": False, "negative_mutations_rejected": rejected}, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
