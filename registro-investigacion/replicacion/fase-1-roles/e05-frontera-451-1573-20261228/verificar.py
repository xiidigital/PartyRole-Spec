import argparse,collections,csv,hashlib,importlib.util,io,json,pathlib,re,subprocess,tempfile
P=pathlib.Path(__file__).resolve().parent;BASE="df77eba01871808b9c13bf47de0ac020d885a45e";OLD="826783a76a406978c77278b7c9c72c1c0920b987";DIR="registro-investigacion/replicacion/fase-1-roles/"
def blob(b):return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode(),newline="")))
def ids_from(b):return set(re.findall(rb"(?<![A-Za-z0-9_])W[0-9]{5,}(?![A-Za-z0-9_])",b))
def main():
 ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument("--repo",type=pathlib.Path);g.add_argument("--base-dir",type=pathlib.Path);ap.add_argument("--candidate-dir",required=True,type=pathlib.Path);ap.add_argument("--historicos",type=pathlib.Path);ap.add_argument("--anterior",type=pathlib.Path);ap.add_argument("--anterior444",type=pathlib.Path);ap.add_argument("--anterior446",type=pathlib.Path);ap.add_argument("--anterior449",type=pathlib.Path);ap.add_argument("--privado",type=pathlib.Path);a=ap.parse_args()
 def git(path,ref=BASE):return subprocess.check_output(["git","-C",str(a.repo),"show",ref+":"+path])
 manifest=json.loads((P/"frontera.json").read_text());assert manifest["base"]==BASE
 for n,h in manifest["archivos"].items():assert sha((P/n).read_bytes())==h,n
 insumos=json.loads((P/"insumos-exclusion.json").read_text());assert len(insumos)==12
 excl=set((P/"exclusion-ids.txt").read_text().splitlines());assert len(excl)==3958
 if a.repo:
  es=set()
  for doc in insumos:
   raw=git(doc["path"]);assert blob(raw)==doc["sha"],doc["path"];found={v.decode() for v in ids_from(raw)};assert len(found)==doc["ids"],doc["path"];es|=found
  assert es==excl
 else:print("Modo local: conjunto de exclusión ya calculado de blobs anclados; usar --repo para recalcular los 12.")
 # Exact history #439, then subsequent pairs #441/#444/#446/#449.
 pp=DIR+"e05-citas-propias-diez-nuevas-20261227/"
 pv=a.anterior if a.base_dir else a.repo/pp
 vp=pv/"verificar.py";assert blob(vp.read_bytes())=="b4f4ef7e4acb37a0ec952c6a1b7549ff91e7af19"
 mi=(pv/"insumos-historicos.json").read_bytes();assert blob(mi)=="967aaa05684869be9e5316cdfb57931343b8c4b5"
 spec=importlib.util.spec_from_file_location("v439",vp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 hist=set(mod.history(json.loads(mi),lambda x:(a.historicos/f"{x['i']}.blob").read_bytes() if a.base_dir else git(x["path"],OLD)))
 previous=[
 ((pv/"pares.csv").read_bytes(),"f5c8336b795750be97cb377b568ac758e3c6ad4c"),
 ((pv/"pares-441.csv").read_bytes() if a.base_dir else git(DIR+"e05-citas-propias-obaapp-20261227/pares.csv"),"06527ab867cabbc8301337e8b5b5b80c11043792"),
 (a.anterior444.read_bytes() if a.base_dir else git(DIR+"e05-citas-propias-dos-443-20261228/pares.csv"),"9c02acf38f1692f2ab5c01e5261f85ffc54892c6"),
 (a.anterior446.read_bytes() if a.base_dir else git(DIR+"e05-citas-propias-tres-445-20261228/pares.csv"),"7d80d8fc38030f94d0069cac416098bc62fb09e0"),
 (a.anterior449.read_bytes() if a.base_dir else git(DIR+"e05-citas-propias-dos-448-20261228/pares.csv"),"d60022d3597baa2a3507c05857d552735535672d")]
 for b,h in previous:
  assert blob(b)==h;hist|={(x["origen"],x["destino"]) for x in rows(b)}
 assert len(hist)==24219
 end={w for r in hist for w in r};assert len(end)==20519
 b=(a.base_dir/"pares-451.csv").read_bytes() if a.base_dir else git(DIR+"e05-citas-propias-w2799899844-20261228/pares.csv");assert blob(b)=="8167632046a5155aa731828253cc3074b04be114"
 actual=rows(b);assert len(actual)==1632
 ctr={x[k] for x in actual for k in ["origen","destino"]}-{"W2799899844"};assert len(ctr)==1632 and len(ctr&end)==59 and len((ctr-end)&excl)==0
 seeds=(P/"semillas.txt").read_text().splitlines();assert len(seeds)==len(set(seeds))==1573 and set(seeds)==ctr-end-excl
 rec=[json.loads(l) for l in (P/"recibos-minimos.jsonl").read_text().splitlines()];assert len(rec)==16
 requested=[]
 for i,r in enumerate(rec,1):
  assert r["lote"]==i and r["http"]==200 and r["estado"]=="TERMINAL" and r["devueltos"]+r["no_devueltos"]==len(r["solicitados"]);requested+=r["solicitados"]
 assert requested==seeds and sum(r["devueltos"] for r in rec)==1572
 cr=rows((P/"criba-titular.csv").read_bytes());assert len(cr)==len({r["W"] for r in cr})==1573 and {r["W"] for r in cr}==set(seeds)
 assert collections.Counter(r["categoria_titular"] for r in cr)==manifest["grupos"]
 q=rows((P/"prioridades-directas.csv").read_bytes());assert q==[r for r in cr if r["categoria_titular"]=="DIRECTA_TITULAR"] and len(q)==4
 for r in cr:
  if r["categoria_titular"]=="DIRECTA_TITULAR":assert sha(r["titulo_solo_directa"].encode())==r["sha256_titulo_utf8"]
  else:assert not r["titulo_solo_directa"]
  if r["categoria_titular"].startswith("RESERVA"):assert not r["doi"]
 if a.privado:
  assert sha((a.privado/"proyecciones-metadatos.jsonl").read_bytes())==manifest["privado_proyeccion_sha256"]
  with tempfile.TemporaryDirectory() as temp:
   out=pathlib.Path(temp)/"repro";subprocess.check_call(["python",str(P/"criba.py"),"--captura-privada",str(a.privado),"--salida",str(out)])
   for n in ["criba-titular.csv","prioridades-directas.csv"]:assert (out/n).read_bytes()==(P/n).read_bytes()
 else:print("Sin captura privada: se verifica frontera, recibos, censo y huellas de titulos directos, no se reconstruye la criba completa.")
 # Two I are external and all historical master rows remain intact.
 pm={
 "piloto.csv":("registro-investigacion/piloto.csv","1a15a20f51165180959cc7badfd5d2b401d6b111"),
 "fuentes.csv":("02-bibliografia/fuentes.csv","6bfe63d6ef5b51a96137a5465523201c0900a221"),
 "cohorte.csv":(DIR+"e05-cruce-5757-adenda52-20261227/salida/cohorte.csv","ac24b233a437b583fae6a0570648c9b300e6c3c5")}
 raw={n:(a.base_dir/n).read_bytes() if a.base_dir else git(path) for n,(path,h) in pm.items()}
 for n,(_,h) in pm.items():assert blob(raw[n])==h,n
 co=rows(raw["cohorte.csv"]);keys={r["identidad"] for r in co};ws={"W4308856034","W7221748380"};assert len(co)==len(keys)==2346 and not ws&keys and all(w.encode() not in raw["cohorte.csv"] for w in ws)
 pilot=rows(raw["piloto.csv"]);cat=rows(raw["fuentes.csv"]);assert len(pilot)==895 and sum(r["etapa2"]=="I" for r in pilot)==311 and len(cat)==423
 assert not ws&{r["id"] for r in pilot} and all(w.encode() not in raw["fuentes.csv"] for w in ws)
 d=json.loads((P/"decision.json").read_text());assert d["base"]==BASE and d["delta_fijo"]==0 and d["delta_I_global"]==2 and set(d["propuestas"])==ws
 assert set(r["W"] for r in q)==ws|set(d["prioridades_P"])
 out={n:((a.candidate_dir/path).read_bytes() if (a.candidate_dir/path).is_file() else (a.candidate_dir/n).read_bytes()) for n,(path,h) in pm.items()}
 assert out["cohorte.csv"]==raw["cohorte.csv"]
 for n in ["piloto.csv","fuentes.csv"]:
  assert out[n].startswith(raw[n]);rr=rows(out[n]);assert rr[:-2]==rows(raw[n]);m=d["archivos"][n];assert m["filas_nuevas"]==rr[-2:] and m["git_blob"]==blob(out[n]) and m["sha256"]==sha(out[n])
 pp=rows(out["piloto.csv"]);ff=rows(out["fuentes.csv"]);assert len(pp)==897 and sum(r["etapa2"]=="I" for r in pp)==313 and {r["id"] for r in pp[-2:]}==ws and all(r["etapa1"]=="P" and r["etapa2"]=="I" for r in pp[-2:]);assert len(ff)==425
 print("OK: 1573 contrapartes nuevas relativas a historial excluido, 1572 metadatos, 4 directas, 2 I externas, 815/2346 fijas intactas.")
if __name__=="__main__":main()
