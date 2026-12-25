#!/usr/bin/env python3
"""Verificación local y sin red de copias derivadas de dos fuentes ya registradas."""
import argparse, csv, hashlib, io, json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def git_blob(b): return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def check(b,rec):
    assert len(b)==rec["bytes"], f"Tamaño discrepante: {rec['ruta']}"
    assert hashlib.sha256(b).hexdigest()==rec["sha256"], f"SHA256 discrepante: {rec['ruta']}"
    assert git_blob(b)==rec["blob_git"],f"Blob discrepante: {rec['ruta']}"
def verificar(raiz, base=None, m=None):
    m=m or json.loads((HERE/"manifiesto.json").read_text())
    artefactos=[]
    assert m["nuevas_decisiones"]==m["nuevos_cierres_texto"]==m["nuevas_fuentes_catalogo"]==0
    assert [(r["ordinal_r2"],r["estado"]) for r in m["registros"]]==[(105,"P"),(374,"I ya formal")]
    for rec in m["registros"]:
        for key in ["derivado","atribucion"]:
            r=rec[key]; b=(raiz/r["ruta"]).read_bytes(); check(b,r); artefactos.append(r["ruta"])
    prefijos=[]
    for r in m["seguimiento_append_only"]:
        b=(raiz/r["ruta"]).read_bytes(); n=r["base_bytes"]
        # El agregado queda fijado; el prefijo se verifica por SHA-256 y blob Git de la base.
        assert len(b)==r["candidato_bytes"] and hashlib.sha256(b).hexdigest()==r["candidato_sha256"] and git_blob(b)==r["candidato_blob_git"],f"Seguimiento discrepante: {r['ruta']}"
        assert hashlib.sha256(b[:n]).hexdigest()==r["base_sha256"] and git_blob(b[:n])==r["base_blob_git"],f"Prefijo base discrepante: {r['ruta']}"
        assert len(b)-n==r["delta_bytes"]
        if base: assert (base/r["ruta"]).read_bytes()==b[:n]
        prefijos.append(r["ruta"])
    anclas=[]
    for r in m["anclas_sin_cambio"]:
        p=raiz/r["ruta"]
        # Candidato aislado puede omitir los dos CSV intactos. En checkout completo se verifican en raíz.
        if not p.exists() and base: p=base/r["ruta"]
        b=p.read_bytes(); assert git_blob(b)==r["blob_git"],f"Ancla modificada: {r['ruta']}"
        n=len(list(csv.reader(io.StringIO(b.decode("utf-8-sig")))))-1
        assert n==r["filas_sin_encabezado"]
        anclas.append({"ruta":r["ruta"],"filas":n,"blob_git":r["blob_git"]})
    # Resultado de reproducción declara verificaciones de los dos derivados, no sustituye la reproducción.
    rr=json.loads((HERE/"resultado-reproduccion.json").read_text())
    for r in rr:
        assert r["deterministic_bytes"] and not r["bad"]
        assert all(p["changed_outside_regions"]==0 and p["text_identical_except_contact"] for p in r["pages_report"])
    assert sorted(r["sha256"] for r in rr)==sorted(r["derivado"]["sha256"] for r in m["registros"])
    return {"base_fijada":m["base_fijada"],"artefactos_verificados":artefactos,"prefijos_intactos":prefijos,"anclas_intactas":anclas,"nuevas_decisiones":0,"nuevos_cierres_texto":0,"nuevas_fuentes_catalogo":0,"traza_de_reproduccion_concuerda":True,"resultado":"PASS"}
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raiz",type=Path,default=HERE.parents[3])
    ap.add_argument("--base",type=Path,help="Base local exacta para comprobación adicional de prefijos; opcional.")
    a=ap.parse_args()
    print(json.dumps(verificar(a.raiz.resolve(),a.base.resolve() if a.base else None),ensure_ascii=False,indent=2))
