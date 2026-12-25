"""Mutaciones independientes de la matriz y las anclas en copias temporales."""
import hashlib,importlib.util,json,shutil,tempfile
from pathlib import Path
spec=importlib.util.spec_from_file_location("verificar",Path(__file__).with_name("verificar.py"));v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
a=v.arguments();tests={}
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for kind in ("huella_matriz","duplicar_I","omitir_I","permutar_posicion","alta_SRC_inventada","ficha_colision_SRC0182","grupo_con_D_Otra_I","DOI_inventado","huella_ancla","ordinal_metadata","custodia_publica_falsa","comentario_hash","prefijo_alterado","acta_historica_faltante","acta_historica_modificada","acta_historica_mapeo_erroneo"):
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp);exp=t/"paquete";shutil.copytree(a.expediente,exp)
        p=exp/"matriz-vinculos-69.json";q=exp/"anclas.json";m=json.loads(p.read_text());m0=json.loads(q.read_text());rr=m["filas"]
        candidate=a.candidato or a.repo
        if kind=="huella_matriz":m0["sha256_matriz_vinculos"]="0"*64
        elif kind=="duplicar_I":rr[1]["id_piloto"]=rr[0]["id_piloto"]
        elif kind=="omitir_I":rr.pop()
        elif kind=="permutar_posicion":rr[0]["posicion_I"],rr[1]["posicion_I"]=rr[1]["posicion_I"],rr[0]["posicion_I"]
        elif kind=="alta_SRC_inventada":rr[0]["vinculo_maestro_exacto"]=["SRC-0999"]
        elif kind=="ficha_colision_SRC0182":next(r for r in rr if r["id_piloto"]=="W7138911676")["ficha_historica"]["identificador_historico"]="SRC-0182"
        elif kind=="grupo_con_D_Otra_I":
            gr=[r for r in rr if r["grupo_instrumental"]]
            gr[0]["grupo_instrumental"],gr[1]["grupo_instrumental"]=gr[1]["grupo_instrumental"],gr[0]["grupo_instrumental"]
        elif kind=="DOI_inventado":rr[0]["doi_documentado"]="10.0000/no-existe"
        elif kind=="huella_ancla":
            old=m0["archivos"][0];chosen=(old["ref"],old["path"],old["blob"])
            old["blob"]="0"*40
            for r in rr:
                for z in r["anclas"]:
                    if (z["ref"],z["path"],z["blob"])==chosen:z["blob"]="0"*40
        elif kind=="ordinal_metadata":
            next(z for z in rr[0]["anclas"] if z["tipo"]=="identidad_bibliografica")["localizador"]="L1"
        elif kind=="custodia_publica_falsa":next(x for x in rr if x["custodia_clase"]=="IMPEDIMENTO_CAPTURA_HISTORICA")["custodia_clase"]="PUBLICA_VERSIONADA"
        elif kind=="comentario_hash":m0["comentarios"][0]["sha256_body_utf8"]="0"*64
        elif kind=="acta_historica_faltante":
            (exp/next(iter(v.ACTAS_CONSERVADAS.values()))).unlink()
        elif kind=="acta_historica_modificada":
            f=exp/next(iter(v.ACTAS_CONSERVADAS.values()));f.write_bytes(f.read_bytes()+b"\nX")
        elif kind=="acta_historica_mapeo_erroneo":
            z=next(x for x in m0["archivos"] if "copia_conservada" in x);z["copia_conservada"]="actas-conservadas/otra.md"
        elif kind=="prefijo_alterado":
            candidate=t/"candidato";candidate.mkdir()
            for x in m0["seguimientos_base"]:
                f=candidate/x["path"];f.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile((a.candidato or a.repo)/x["path"],f)
            f=candidate/"STATUS.md";f.write_bytes(b"X"+f.read_bytes()[1:])
        dump(p,m)
        if kind!="huella_matriz":m0["sha256_matriz_vinculos"]=hashlib.sha256(p.read_bytes()).hexdigest()
        dump(q,m0)
        try:v.verify(a.repo,exp,a.replica,a.lista,candidate,a.base_seguimientos,a.comentarios)
        except (ValueError,KeyError,IndexError) as exc:tests[kind]={"rechazado":True,"motivo":str(exc)}
        else:
            if kind=="comentario_hash" and a.comentarios is None:tests[kind]={"rechazado":None,"motivo":"requiere captura local de comentarios"}
            else:raise RuntimeError("Aceptó mutación "+kind)
print(json.dumps(tests,ensure_ascii=False,sort_keys=True,indent=2))
