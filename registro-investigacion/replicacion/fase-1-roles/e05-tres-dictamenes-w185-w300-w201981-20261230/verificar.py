#!/usr/bin/env python3
import argparse, csv, hashlib, json, pathlib, sys, subprocess

BASE_TREE = "bd4a085be1c8bd626495c9f6dd7a3cc5bbb8cd5e"
HERE = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("--repo", help="raíz del repositorio a verificar")
args = ap.parse_args()
if args.repo:
    root = pathlib.Path(args.repo).resolve()
else:
    root = next((p for p in (HERE, *HERE.parents) if (p / "registro-investigacion" / "piloto.csv").is_file()), None)
if root is None or not (root / "registro-investigacion" / "piloto.csv").is_file():
    raise SystemExit("No se encuentra la raíz del repositorio; ejecute desde un checkout o pase --repo.")
manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
if manifest.get("base_tree") != BASE_TREE or manifest["integrated"]:
    raise SystemExit("Árbol predecesor o estado del expediente inesperado.")
for path, expected in manifest["base_files"].items():
    data = subprocess.check_output(["git", "-C", str(root), "show", f"{BASE_TREE}:{path}"])
    git_blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if len(data) != expected["bytes"] or hashlib.sha256(data).hexdigest() != expected["sha256"] or git_blob != expected["git_blob"]:
        raise SystemExit(f"Predecesor alterado: {path}.")
pilot = list(csv.DictReader((root / "registro-investigacion" / "piloto.csv").open(encoding="utf-8-sig", newline="")))
byid = {}
for row in pilot:
    if row.get("id") in {"W1853045484", "W3008751917", "W2019818855"}:
        byid.setdefault(row["id"], []).append(row)
if set(byid) != {"W1853045484", "W3008751917", "W2019818855"} or any(len(v) != 1 for v in byid.values()):
    raise SystemExit("Debe existir exactamente una fila de piloto por cada una de las tres identidades.")
expected = {"W1853045484": ("P", "I"), "W3008751917": ("E1", ""), "W2019818855": ("E1", "")}
for identity, (stage1, stage2) in expected.items():
    row = byid[identity][0]
    if row.get("etapa1") != stage1 or (row.get("etapa2") or "") != stage2 or row.get("pendiente") or row.get("duplicado_de"):
        raise SystemExit(f"Etapas o campos pendientes incorrectos para {identity}.")
sources = list(csv.DictReader((root / "02-bibliografia" / "fuentes.csv").open(encoding="utf-8-sig", newline="")))
src = [r for r in sources if r.get("id") == "SRC-0474"]
if len(src) != 1 or src[0].get("doi") != "10.1007/0-387-34224-9_31" or "W1853045484" not in src[0].get("notes", ""):
    raise SystemExit("SRC-0474 no identifica únicamente la fuente de W1853045484.")
if len(pilot) != 947 or sum(r.get("etapa2") == "I" for r in pilot) != 333 or sum(r.get("etapa1") == "E1" for r in pilot) != 481:
    raise SystemExit("Recuentos de piloto no coinciden con las tres adendas.")
if len(sources) != 453:
    raise SystemExit(f"Recuento de catálogo inesperado: {len(sources)}.")
controls = manifest["public_content_controls"]
if any(controls.values()):
    raise SystemExit("El manifiesto indica contenido no permitido en el paquete público.")
expected_files = {"README.md", "manifest.json", "verificar.py", "SHA256SUMS"}
if {p.name for p in HERE.iterdir()} != expected_files:
    raise SystemExit("El expediente debe contener solo README, manifest, verificador y sumas.")
for line in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    digest, name = line.split("  ", 1)
    target = HERE / name
    if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Huella local incorrecta: {name}.")
print(json.dumps({"result":"OK","base_tree":BASE_TREE,"identities":sorted(byid),"pilot_rows":len(pilot),"stage1_E1":481,"stage2_I":333,"catalog_sources":len(sources),"source_files_or_private_traces":False,"integrated":False},ensure_ascii=False,indent=2))
