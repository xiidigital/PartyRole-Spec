"""Verificación offline de vínculos documentales; no representa nueva adjudicación."""
import argparse,csv,hashlib,io,json,re,subprocess,unicodedata
from collections import Counter
from pathlib import Path

BASE="70e2433fe151035ccb880a4fec028c3eb882cd8d"
EVID="a036045cab1782ec3911da692e2622310029a046"
PILOT="c00734783dbb7ffc678584397042ef3ada5c95a7"
SOURCES="80d19973c126d4c9b467e3cf7ffdec021c060507"
LIST="4f0f79cdd20c4cdeb2567e94ce644e58bce9dd2d"
LISTPATH="registro-investigacion/replicacion/fase-1-roles/adenda-cobertura-citas-122-20261224/matriz-cobertura-122.json"
R="registro-investigacion/replicacion/fase-1-roles/"
FORM=R+"formalizacion-e05-247-20261222/adjudicacion-formal-210.csv"
FINAL=R+"consolidado-907-propuestas-20261222/adjudicacion-final.csv"
ACTAS_CONSERVADAS={('67d5f3b176ef7b57b5e87da506b89079543aaf28', 'registro-investigacion/replicacion/fase-1-roles/seguimiento-etapa-2-W7241990778-383.md', 'd395d136ae2715a312e94bece081b938e8faa101'): 'actas-conservadas/seguimiento-etapa-2-W7241990778-383.md', ('6b917fb98b2663e56b7e4abe1af6aa8ae6c3f6e8', 'registro-investigacion/replicacion/fase-1-roles/seguimiento-etapa-2-W4404868183-392.md', 'a6602970d29e1c80a31a8900d67b74127b3e4370'): 'actas-conservadas/seguimiento-etapa-2-W4404868183-392.md', ('8e27b3e66c3b2365509aa384faefd8a78515f516', 'registro-investigacion/replicacion/fase-1-roles/seguimiento-etapa-2-W7134900205-372.md', 'b9c55ad03af6215e7bb835d1abea6c3aac90f9ad'): 'actas-conservadas/seguimiento-etapa-2-W7134900205-372.md', ('e65e0d30963921bea158188890512877289e973b', 'registro-investigacion/replicacion/fase-1-roles/seguimiento-etapa-2-W7138911676-374.md', '1874ae2b236b19c51b1fd985515921dc1cc587d4'): 'actas-conservadas/seguimiento-etapa-2-W7138911676-374.md'}
TYPE={"ACTA_LECTURA_HISTORICA":51,"FICHA_PUBLICA_NO_MAESTRO":2,"GRUPO_INSTRUMENTAL_SRC_S_NO_MAESTRO":16}
CUST={"PUBLICA_VERSIONADA":3,"PRIVADA_HISTORICA_NO_REVALIDADA":4,"COPIA_INTEGRA_HISTORICA_NO_REVALIDADA":4,"HUELLA_HISTORICA_NO_REVALIDADA":6,"SIN_COPIA_SEGUN_REGISTRO":7,"IMPEDIMENTO_CAPTURA_HISTORICA":1,"LECTURA_HISTORICA_SIN_BINARIO_ACTUAL_ACREDITADO":44}
def check(v,msg):
    if not v:raise ValueError(msg)
def obj(p):return json.loads(p.read_text(encoding="utf-8"))
def gitblob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def sha256(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig"))))
def normtitle(s):return " ".join("".join(c if c.isalnum() else " " for c in unicodedata.normalize("NFC",str(s)).casefold()).split())
def doi(s):return re.sub(r"^https?://(?:dx\.)?doi\.org/","",str(s or "").strip().casefold())
def contains(token,fields):return bool(token) and bool(re.search(r"(?<![a-z0-9])"+re.escape(token.casefold())+r"(?![a-z0-9])"," ".join(fields).casefold()))
def key(a):return a["ref"],a["path"],a["blob"]
def valid_path(path):return isinstance(path,str) and not path.startswith("/") and ".." not in Path(path).parts and not path.startswith("ref/priv/")
def verify(repo,exp,replica=None,lista=None,candidato=None,base_seguimientos=None,comentarios=None):
    manifest=obj(exp/"anclas.json");md=obj(exp/"matriz-vinculos-69.json");rr=md["filas"];summary=md["resumen"]
    check(md["base"]==BASE and md["corte_evidencia"]==EVID,"base exacta")
    check(sha256((exp/"matriz-vinculos-69.json").read_bytes())==manifest["sha256_matriz_vinculos"],"huella exacta matriz")
    check(md["piloto_blob"]==manifest["piloto_blob"]==PILOT and md["fuentes_blob"]==manifest["fuentes_blob"]==SOURCES,"anclas maestro/piloto")
    check(md["lista_122_path"]==manifest["lista_path"]==LISTPATH and md["lista_122_blob"]==manifest["lista_blob"]==LIST and manifest["lista_ref"]==BASE,"lista exacta")
    def read(ref,path,h):
        check(valid_path(path) and re.fullmatch(r"[0-9a-f]{40}",ref) and re.fullmatch(r"[0-9a-f]{40}",h),"localizador público válido")
        historical=(ref,path,h)
        if historical in ACTAS_CONSERVADAS:
            p=exp/ACTAS_CONSERVADAS[historical]
            check(p.is_file(),"acta histórica conservada faltante "+path)
            b=p.read_bytes()
        elif replica:
            check(ref in {EVID,BASE},"ref histórico sin acta conservada")
            b=(replica/path).read_bytes()
        else:
            check(ref in {EVID,BASE},"ref histórico sin acta conservada")
            b=subprocess.check_output(["git","-C",str(repo),"show",ref+":"+path])
        check(gitblob(b)==h,"blob "+path);return b
    # Los instrumentos no cambian en el repositorio candidato.
    candidate=candidato or repo
    if replica:
        pp=read(EVID,"registro-investigacion/piloto.csv",PILOT);ff=read(EVID,"02-bibliografia/fuentes.csv",SOURCES)
    else:
        pp=(repo/"registro-investigacion/piloto.csv").read_bytes();ff=(repo/"02-bibliografia/fuentes.csv").read_bytes()
        check(gitblob(pp)==PILOT and gitblob(ff)==SOURCES,"instrumentos intactos")
    p=rows(pp);f=rows(ff)
    check(len(p)==574 and len(f)==217,"574 filas / 217 fuentes")
    lb=lista.read_bytes() if lista else read(BASE,LISTPATH,LIST)
    check(gitblob(lb)==LIST,"lista 122 congelada")
    lm=json.loads(lb)["filas"];check(len(lm)==122 and [e["posicion"] for e in lm]==list(range(1,123)),"122 posiciones")
    actual=[(i,x["id"]) for i,x in enumerate(p,2) if (x["etapa2"] or x["etapa1"])=="I"]
    check(len(actual)==122 and [(x["pilot_registro_logico"],x["pilot_id"]) for x in lm]==actual,"122 I exactas frente al piloto")
    missing=[x for x in lm if not x["fuente_maestra_exacta"]];linked=[x for x in lm if x["fuente_maestra_exacta"]]
    check(len(missing)==69 and len(linked)==53,"partición 69/53")
    check(len(rr)==69 and [r["ordinal_69"] for r in rr]==list(range(1,70)) and len({r["id_piloto"] for r in rr})==69,"69 únicas sin duplicados")
    check([(r["posicion_I"],r["id_piloto"],r["registro_piloto"],r["W_indice"]) for r in rr]==[(r["posicion"],r["pilot_id"],r["pilot_registro_logico"],r["W_indice"]) for r in missing],"alineación exacta 69")
    check(all(r["vinculo_maestro_exacto"]==[] for r in rr),"sin altas maestro")
    check(Counter(r["tipo_vinculo_documental"] for r in rr)==TYPE==summary["por_tipo_vinculo_documental"],"clasificación documental exacta")
    check(Counter(r["custodia_clase"] for r in rr)==CUST==summary["por_indicador_custodia_exclusiva"],"indicadores custodia exclusivos")
    for k,v in {"I_total":122,"vinculos_maestros_exactos_existentes_corte122":53,"sin_vinculo_exacto_maestro":69,"lectura_documentada_en_expedientes_o_fichas":69,"vinculos_maestros_nuevos":0,"altas_SRC":0,"decisiones_nuevas":0,"consultas_nuevas":0}.items():check(summary[k]==v,"recuento "+k)
    anchors=manifest["archivos"];ks={key(a) for a in anchors};expected={key(a) for r in rr for a in r["anclas"]}
    check(len(ks)==len(anchors)==39 and ks==expected,"39 anclas únicas sin sobrantes ni faltantes")
    retained={key(a):a["copia_conservada"] for a in anchors if "copia_conservada" in a}
    check(retained==ACTAS_CONSERVADAS,"mapeo exacto de cuatro actas conservadas")
    check({p.name for p in (exp/"actas-conservadas").iterdir()}=={Path(p).name for p in retained.values()},"inventario exacto de actas conservadas")
    cache={key(a):read(*key(a)) for a in anchors}
    # Las filas formalizadas verifican el vínculo exacto al grupo instrumental, no al maestro.
    form=rows(next(v for k,v in cache.items() if k[1]==FORM));final=rows(next(v for k,v in cache.items() if k[1]==FINAL))
    gform={x["id_piloto"]:x for x in form};gfinal={x["grupo"]:x for x in final}
    check(len(form)==210 and len(final)==907,"matrices #247")
    check(len({r["grupo_instrumental"] for r in rr if r["grupo_instrumental"]})==16,"16 grupos únicos")
    for r in rr:
        check(bool(r["anclas"]) and all(a["localizador"] for a in r["anclas"]),"cada inclusión tiene ancla y localizador")
        check(bool(r["manifestacion"] and r["localizador"] and r["limite"]),"límites de edición y custodia por fila")
        text_anchors="\n".join(cache[key(a)].decode("utf-8-sig") for a in r["anclas"] if a["path"].endswith((".md",".csv",".json",".jsonl")))
        tokens=[r["id_piloto"],r["W_indice"],r["doi_documentado"]]
        check(any(v and v.casefold() in text_anchors.casefold() for v in tokens),"identidad registrada en ancla")
        if r["doi_documentado"]:check(r["doi_documentado"].casefold() in text_anchors.casefold(),"DOI registrado en ancla")
        if r["ordinal_69"]<=23:
            aa=[a for a in r["anclas"] if a["tipo"]=="identidad_bibliografica"]
            check(len(aa)==1 and re.fullmatch(r"L[0-9]+",aa[0]["localizador"]),"localizador metadata exacto")
            a=aa[0];line=int(a["localizador"][1:]);ls=cache[key(a)].decode("utf-8-sig").splitlines()
            check(1<=line<=len(ls),"línea metadata")
            record=ls[line-1].casefold()
            check(r["id_piloto"].casefold() in record and (not r["doi_documentado"] or r["doi_documentado"].casefold() in record),"identidad/DOI de metadata por línea")

        for token in (r["id_piloto"],r["W_indice"],r["doi_documentado"],r["grupo_instrumental"]):
            check(not any(contains(token,list(x.values())) for x in f),"coincidencia maestro no declarada "+r["id_piloto"])
        check(not any(normtitle(r["titulo_bibliografico"])==normtitle(x["title"]) for x in f),"título exacto maestro "+r["id_piloto"])
        if r["tipo_vinculo_documental"]=="GRUPO_INSTRUMENTAL_SRC_S_NO_MAESTRO":
            z=gform[r["id_piloto"]];q=gfinal[r["grupo_instrumental"]]
            check(z["grupo"]==q["grupo"]==r["grupo_instrumental"] and z["decision_final"]==q["decision_final"]=="I","grupo SRC-S exacto")
            check(doi(z["doi"])==doi(q["doi"])==doi(r["doi_documentado"]),"DOI grupo exacto")
            check(z["id_proveedor"]==q["id_proveedor"] and z["sha256_archivo"]==q["sha256_archivo"]==r["huella_sha256_historica_registrada"],"proveedor/huella histórica grupo exactos")
            check(r["ficha_historica"] is None,"grupo instrumental no ficha maestra")
            for path,record in [(FORM,form.index(z)+2),(FINAL,final.index(q)+2)]:
                check(any(a["path"]==path and a["localizador"].startswith("registro lógico "+str(record)+" ") for a in r["anclas"]),"localizador lógico grupo")
        else:check(r["grupo_instrumental"] is None,"acta/ficha no grupo nuevo")
    fiches={r["id_piloto"]:r["ficha_historica"] for r in rr if r["ficha_historica"] is not None}
    check(set(fiches)=={"W7138911676","W3204449497"} and fiches["W7138911676"]["identificador_historico"]=="SRC-0191" and fiches["W3204449497"]["identificador_historico"]=="W3204449497","fichas exactas no colisión SRC")
    cm=manifest["comentarios"];ids={x["id"] for x in cm};expected_cm={c["id"] for r in rr for c in r["comentarios"]}
    check(ids==expected_cm and len(cm)==len(ids)==10,"10 comentarios documentales exactos")
    for c in cm:check(c["url"].endswith("issuecomment-"+str(c["id"])) and re.fullmatch(r"[0-9a-f]{64}",c["sha256_body_utf8"]) and bool(c["updated_at"]),"ancla comentario completa")
    ncom=0
    if comentarios:
        snapshots=obj(comentarios);byid={c["id"]:c for c in snapshots};check(len(snapshots)==len(byid)==10 and set(byid)==ids,"capturas comentarios exactas")
        for c in cm:
            snap=byid[c["id"]]
            check(snap["url"]==c["url"] and snap["updated_at"]==c["updated_at"] and sha256(snap["body"].encode("utf-8"))==c["sha256_body_utf8"],"huella comentario")
        for r in rr:
            for c in r["comentarios"]:
                body=byid[c["id"]]["body"].casefold()
                check(r["id_piloto"].casefold() in body or (r["W_indice"] and r["W_indice"].casefold() in body),"identidad comentario")
                check(all(1<=n<=len(body.splitlines()) for n in c["lineas"]),"localizador comentario")
        ncom=10
    fups=manifest["seguimientos_base"]
    check(len(fups)==3 and {a["path"] for a in fups}=={"STATUS.md","incidencias/indice.md","registro-investigacion/bitacora-sesiones.md"},"seguimientos exactos")
    for a in fups:
        if base_seguimientos:
            b=(base_seguimientos/a["path"]).read_bytes();check(gitblob(b)==a["blob"] and len(b)==a["bytes"],"base seguimiento")
        else:
            b=read(BASE,a["path"],a["blob"]);check(len(b)==a["bytes"],"longitud base")
        check((candidate/a["path"]).read_bytes().startswith(b),"prefijo exacto "+a["path"])
    return {"PASS":True,"I":122,"vinculos_maestro_existentes":53,"I_sin_vinculo_maestro_exacto":69,"lectura_documentada":69,"fuentes":217,"anclas_fisicas_verificadas":39,"actas_historicas_conservadas_verificadas":4,"comentarios_referenciados":10,"capturas_comentarios_verificadas":ncom,"grupos_SRC_S_instrumentales":16,"fichas_no_maestro":2,"actas_historicas":51,"clases_custodia":CUST,"seguimientos_prefijos_exactos":3,"nuevas_altas_SRC":0,"nuevos_vinculos_maestro":0,"nuevas_decisiones":0,"nuevas_consultas":0}
def arguments():
    p=argparse.ArgumentParser();p.add_argument("--repo",type=Path,required=True);p.add_argument("--expediente",type=Path,required=True);p.add_argument("--replica",type=Path);p.add_argument("--lista",type=Path);p.add_argument("--candidato",type=Path);p.add_argument("--base-seguimientos",type=Path);p.add_argument("--comentarios",type=Path);return p.parse_args()
if __name__=="__main__":
    a=arguments();print(json.dumps(verify(a.repo,a.expediente,a.replica,a.lista,a.candidato,a.base_seguimientos,a.comentarios),ensure_ascii=False,sort_keys=True,indent=2))
