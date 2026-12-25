"""Controles negativos de la consolidación; sólo copias temporales."""
import argparse,importlib.util,json,shutil,tempfile
from pathlib import Path

p=argparse.ArgumentParser();p.add_argument("--repo",type=Path,required=True);p.add_argument("--expediente",type=Path,required=True);p.add_argument("--piloto-corte109",type=Path);args=p.parse_args()
spec=importlib.util.spec_from_file_location("verificar",args.expediente/"verificar.py");v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
tests={}
for kind in ["duplicar_I","alterar_snapshot","inventar_cero_ECGI","convertir_edicion_W","adjudicacion_exhaustiva","fusionar_indice_y_documental","alterar_ancla","omitir_ordinal","publicar_reserva","falso_nuevo_doi","cruce_inventado","duplicar_inventarios","huella_inventario_acotado","huella_captura_previa","mutacion_inventario_rehash","permutar_cruce_11_DOI","permutar_sin_DOI"]:
    with tempfile.TemporaryDirectory() as t:
        d=Path(t)/"expediente";shutil.copytree(args.expediente,d)
        f=d/"matriz-cobertura-122.json"; m=json.loads(f.read_text()); rr=m["filas"]
        if kind=="duplicar_I":rr[1]["pilot_id"]=rr[0]["pilot_id"]
        elif kind=="alterar_snapshot":rr[0]["snapshot109"]["estado_saliente"]="B"
        elif kind=="inventar_cero_ECGI":next(x for x in rr if x["pilot_id"]=="SRC-003")["entrada"]["estado_W"]="TERMINAL"
        elif kind=="convertir_edicion_W":next(x for x in rr if x["pilot_id"]=="W7152552949")["entrada"]["estado_edicion"]="INEQUIVOCA"
        elif kind=="adjudicacion_exhaustiva":rr[0]["adjudicacion_exhaustiva"]=True
        elif kind=="fusionar_indice_y_documental":next(x for x in rr if x["clase_saliente"]=="A")["clase_saliente"]="B"
        elif kind=="duplicar_inventarios":m["resumen"]["actual"]["inventarios_entradas"]+=40
        elif kind=="alterar_ancla":
            g=d/"anclas-salientes.json";z=json.loads(g.read_text());z[0]["blob"]="0"*40;g.write_text(json.dumps(z))
        elif kind=="omitir_ordinal":
            g=d/"inventario-B-4-ediciones.json";z=json.loads(g.read_text());z["sources"][0]["references"].pop();g.write_text(json.dumps(z))
        elif kind=="publicar_reserva":
            g=d/"inventario-B-4-ediciones.json";z=json.loads(g.read_text());r=next(r for s in z["sources"] for r in s["references"] if r["estado"]=="RESERVA_SENSIBLE_NO_AMPLIAR");r["titulo"]="dato reservado";g.write_text(json.dumps(z))
        elif kind=="falso_nuevo_doi":
            g=d/"inventario-dos-ediciones.json";z=json.loads(g.read_text());z["sources"][0]["references"][0]["doi_printed"]="10.0/falso";g.write_text(json.dumps(z))
        elif kind=="cruce_inventado":
            g=d/"inventario-B-4-ediciones.json";z=json.loads(g.read_text());r=next(r for s in z["sources"] for r in s["references"] if r["doi"] and not any(r["cruce_exacto"].values()));r["cruce_exacto"]["piloto"]=[{"clave":"falsa"}];g.write_text(json.dumps(z))
        elif kind in {"huella_inventario_acotado","huella_captura_previa","mutacion_inventario_rehash","permutar_cruce_11_DOI","permutar_sin_DOI"}:
            import hashlib
            g=d/"cruce-11-doi.json"; z=json.loads(g.read_text())
            if kind=="huella_inventario_acotado":z["input"]["sha256"]="0"*64
            elif kind=="huella_captura_previa":z["input"]["sha256_captura_previa"]="0"*64
            elif kind=="mutacion_inventario_rehash":
                h=d/"inventario-2-acotado.json"; a=json.loads(h.read_text()); a["sources"][0]["references"][0]["title"]="Título alterado"; h.write_text(json.dumps(a,ensure_ascii=False,indent=2)+"\n",encoding="utf-8"); z["input"]["sha256"]=hashlib.sha256(h.read_bytes()).hexdigest()
            elif kind=="permutar_cruce_11_DOI":z["results"][0]["ref"],z["results"][1]["ref"]=z["results"][1]["ref"],z["results"][0]["ref"]
            elif kind=="permutar_sin_DOI":z["noDOI"][0]["ref"],z["noDOI"][1]["ref"]=z["noDOI"][1]["ref"],z["noDOI"][0]["ref"]
            g.write_text(json.dumps(z,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        f.write_text(json.dumps(m))
        try:v.verify(args.repo,d,args.piloto_corte109)
        except (ValueError,KeyError,IndexError) as e:tests[kind]={"rechazado":True,"motivo":str(e)}
        else:raise RuntimeError("Aceptó mutación "+kind)
print(json.dumps(tests,ensure_ascii=False,sort_keys=True,indent=2))
