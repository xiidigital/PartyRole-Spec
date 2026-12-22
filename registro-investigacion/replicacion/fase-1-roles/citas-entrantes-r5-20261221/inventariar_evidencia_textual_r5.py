#!/usr/bin/env python3
"""Inventario offline de resúmenes/textos ya archivados para las 383 obras R5.

Solo clasifica disponibilidad de evidencia y conserva las disposiciones existentes.
No consulta índices, no edita los insumos y no convierte metadatos en texto.
"""
import csv, hashlib, json, re, subprocess, unicodedata
from collections import Counter
from pathlib import Path

R=Path(__file__).resolve().parent
BASE=R.parent
ROOT=BASE.parents[2]

def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def normdoi(s): return re.sub(r'^https?://(?:dx\.)?doi\.org/','',(s or '').strip(),flags=re.I).lower().rstrip(' .')
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def loc(path,line): return f'{path.relative_to(ROOT)}:{line}'
def normtitle(s):
    s=unicodedata.normalize('NFKD',(s or '').casefold())
    return re.sub(r'[^a-z0-9]+','', ''.join(c for c in s if not unicodedata.combining(c)))

def build():
    disp_path=R/'disposicion-editorial-r5.csv'
    disp=read_csv(disp_path)
    by_id={x['citante_id']:x for x in disp}
    by_doi={}
    for x in disp:
        if x['doi']: by_doi.setdefault(normdoi(x['doi']),[]).append(x)
    eval_rows={x['citante_id']:x for x in read_csv(R/'evaluacion-titular-integral-r5.csv')}
    cross=read_csv(R/'cruce-r5-r1-r4-corregido.csv')
    cross_by_id={}
    for x in cross:
        if x['locators_citante_id_previo']:
            cross_by_id.setdefault(x['r5_citante_id'],set()).update(x['locators_citante_id_previo'].split(';'))
    r4_path=BASE/'citas-entrantes-r4-20261220/cribado-r4.csv'
    r4_rows=read_csv(r4_path)
    r4loc={}
    with r4_path.open(encoding='utf-8-sig',newline='') as f:
        for line_no,row in enumerate(csv.DictReader(f),2):
            r4loc.setdefault(row['citing_openalex_id'],[]).append((line_no,row))
    # Preserve every directed seed→citing appearance from the original screening table.
    # Editorial semicolon lists are not a reliable positional join.
    r5_occurrences={}
    r5_screening=read_csv(R/'cribado-r5.csv')
    for row in r5_screening:
        r5_occurrences.setdefault(row['citante_id'],[]).append((row['semilla_id'],row['pagina'],row['ordinal']))
    # Keep title-stage D records outside the editorial candidate denominator,
    # while listing their IDs/appearances so the 445-ID/464-edge capture reconciles.
    non_candidates=[]
    for cid,occurrences in sorted(r5_occurrences.items()):
        if cid in by_id: continue
        source_rows=[x for x in r5_screening if x['citante_id']==cid]
        assert all(x['decision_titular']=='D' for x in source_rows)
        first=source_rows[0]
        non_candidates.append({'citante_id':cid,'doi_normalizado':first['doi_normalizado'],'titulo':first['titulo'],'anio':first['anio'],'autor_inicial':first['autor_inicial'],'decision_original':'D','motivos_originales':' | '.join(dict.fromkeys(x['motivo'] for x in source_rows)),'apariciones':len(source_rows),'locators':' ; '.join(f"datos/{seed}-p{page}.json:results[{ordinal}]" for seed,page,ordinal in occurrences),'saldo_editorial':'Fuera de los 383 candidatos editoriales; etiqueta histórica D preservada.'})
    cotejo_path=R/'cotejo-prioridades-r5.csv'
    cotejo={x['id']:x for x in read_csv(cotejo_path)}

    # The 110-row R4 batch stores only abstract-presence, word count and hash;
    # it does not preserve the abstract text. Check its IDs against all 383.
    summary_ids=set(); summary_files=[]
    for p in sorted((BASE/'citas-entrantes-r4-20261220/resumenes').glob('*.json')):
        d=json.loads(p.read_text(encoding='utf-8')); summary_files.append(p)
        summary_ids.update(x['openalex_id'] for x in d.get('results',[]))

    # The previously archived Crossref response is an exact metadata record for
    # W2154107215, without an abstract field. It is not a text source.
    crossref_path=ROOT/'registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/crossref_role_conceptual_modelling_page1.json'
    crossref=json.loads(crossref_path.read_text(encoding='utf-8'))
    crossref_items=crossref.get('message',{}).get('items',[])
    crossref_meta={}
    for n,item in enumerate(crossref_items,1):
        doi=normdoi(item.get('DOI',''))
        for x in by_doi.get(doi,[]):
            crossref_meta.setdefault(x['citante_id'],[]).append(f'{loc(crossref_path,n)} [Crossref metadata; sin abstract]')

    # Audit all versioned text/JSON/CSV files that contain an exact R5 ID or DOI
    # outside this R5 package. Match only primary work IDs, or a DOI with title
    # agreement where the source row has title metadata. `related_works` is not
    # a primary record and cannot supply an abstract for its referenced work.
    terms=[]
    for x in disp:
        terms.append(x['citante_id'])
        if x['doi']: terms.append(x['doi'])
    grep=subprocess.run(['git','grep','-I','-l','-F','-f','-','HEAD','--','registro-investigacion','02-bibliografia','ref/pub',':!**/citas-entrantes-r5-*'],input='\n'.join(terms)+'\n',cwd=ROOT,text=True,capture_output=True,check=False)
    source_paths=[]
    for s in grep.stdout.splitlines():
        s=s[5:] if s.startswith('HEAD:') else s
        p=ROOT/s
        if p.is_file() and p.suffix.lower() in ('.json','.csv'):
            source_paths.append(p)
    primary_meta={}
    for p in source_paths:
        rel=loc(p,1)
        try:
            if p.suffix.lower()=='.json':
                d=json.loads(p.read_text(encoding='utf-8'))
                items=d.get('results',[]) if isinstance(d,dict) and isinstance(d.get('results'),list) else d.get('message',{}).get('items',[]) if isinstance(d,dict) else []
                for n,item in enumerate(items,1):
                    if not isinstance(item,dict): continue
                    vals=[item.get(k) for k in ('id','openalex_id','citing_openalex_id')]
                    if isinstance(item.get('ids'),dict): vals.append(item['ids'].get('openalex'))
                    ids={v.rsplit('/',1)[-1] for v in vals if isinstance(v,str) and (v.startswith('W') or '/W' in v)}
                    doi=normdoi(item.get('doi') or item.get('DOI') or '')
                    candidates=[by_id[i] for i in ids if i in by_id]
                    if doi: candidates.extend(x for x in by_doi.get(doi,[]) if x not in candidates)
                    for x in candidates:
                        cid=x['citante_id']; exact_id=cid in ids; exact_doi=bool(doi and x['doi'] and doi==normdoi(x['doi']))
                        if exact_id or exact_doi:
                            payload=bool(item.get('abstract') or item.get('abstract_inverted_index'))
                            primary_meta.setdefault(cid,[]).append({'locator':f'{loc(p,n)} [registro primario exacto por {"ID" if exact_id else "DOI"}]','abstract_payload':payload})
            else:
                with p.open(encoding='utf-8-sig',newline='') as f: table=list(csv.DictReader(f))
                for n,item in enumerate(table,2):
                    ids=set()
                    for k,v in item.items():
                        if k and v and ('openalex_id' in k.lower() or 'citing_openalex_id' in k.lower()) and 'seed' not in k.lower() and re.fullmatch(r'W\d+',v.strip()): ids.add(v.strip())
                    doi_values=[normdoi(v) for k,v in item.items() if k and v and 'doi' in k.lower()]
                    title=normtitle(item.get('title') or item.get('titulo') or item.get('citing_title') or '')
                    year=str(item.get('publication_year') or item.get('year') or item.get('anio') or '')
                    author=normtitle(item.get('author_initial') or item.get('autor_inicial') or item.get('citing_first_author') or '')
                    candidates=[by_id[i] for i in ids if i in by_id]
                    for dx in set(doi_values):
                        candidates.extend(x for x in by_doi.get(dx,[]) if x not in candidates)
                    for x in candidates:
                        cid=x['citante_id']; exact_id=cid in ids
                        title_ok=title==normtitle(x['titulo']) if title else False
                        year_ok=not year or year==str(x['anio'])
                        author_ok=not author or author==normtitle(x['autor_inicial']) or normtitle(x['autor_inicial']).startswith(author)
                        exact_doi=bool(x['doi'] and normdoi(x['doi']) in doi_values and title_ok and year_ok and author_ok)
                        if exact_id or exact_doi:
                            primary_meta.setdefault(cid,[]).append({'locator':f'{loc(p,n)} [metadata de fila exacta por {"ID" if exact_id else "DOI+título+año+autor"}]','abstract_payload':False})
        except (ValueError,UnicodeDecodeError,json.JSONDecodeError):
            continue

    # Exact bibliography mention: this identifies a cited work but does not
    # supply its abstract or full text.
    g_ufo=ROOT/'ref/pub/SRC-0007_gufo.ttl'
    bibliography_locator=''
    for n,line in enumerate(g_ufo.read_text(encoding='utf-8',errors='replace').splitlines(),1):
        if '10.3233/ao-150157' in line.lower(): bibliography_locator=f'{loc(g_ufo,n)} [referencia bibliográfica; no texto de la obra]'

    out=[]
    for d in disp:
        cid=d['citante_id']; ev=eval_rows.get(cid,{})
        prior=sorted(cross_by_id.get(cid,set()))
        old_r4=r4loc.get(cid,[])
        same_prior=bool(prior)
        editorial=d['disposicion_editorial']
        if same_prior:
            order=0; balance='YA_EXISTE_R1_R4_NO_ES_OBRA_NUEVA'
            proposal='E1_R4_REUTILIZADA' if cid=='W7130622159' else 'E1_R4_REUTILIZADA_VARIANTE'
            missing='No falta identidad para deduplicar: conservar la disposición E1 histórica por título con su locator; no abrir lectura como obra nueva salvo evidencia textual contraria.'
        elif editorial=='RESUMEN_TEXTO_NECESARIO':
            title_decision=ev.get('decision_titular_aditiva','')
            if title_decision=='P_TITULAR_A_RESUMEN':
                order=1; proposal='P_TITULAR_A_RESUMEN'
                missing='Falta el resumen textual guardado de la edición identificada; si no basta, falta texto de esa edición con página/sección que muestre party, identidad, rol/asignación, relación o participación.'
            elif title_decision=='E1_PROPUESTA_TITULAR':
                order=4; proposal='E1_TITULAR_PROPUESTA'
                missing='Falta adjudicar formalmente la propuesta E1 titular dentro de la selección; no consta resumen/texto local que cambie o confirme el dictamen.'
            else:
                order=3; proposal='AMBIGUA_A_RESUMEN_TEXTO'
                missing='Falta el resumen textual guardado de la edición identificada; si no resuelve pertinencia, falta texto con página/sección que confirme o descarte mecanismo formal de parties y roles.'
            balance='PENDIENTE_UNICO'
        elif editorial=='MECANISMO_TECNICO_POTENCIAL':
            order=2; balance='PENDIENTE_UNICO'; proposal=editorial
            missing=cotejo.get(cid,{}).get('dato_faltante','Falta cotejar resumen/texto de la edición indicada y un pasaje que confirme el mecanismo ya propuesto.')
        else:
            order=4; balance='PENDIENTE_UNICO'; proposal='E1_TITULAR_PROPUESTA'
            missing='Falta adjudicar formalmente la propuesta E1 titular dentro de la selección; no consta resumen/texto local que cambie o confirme el dictamen.'

        r5loc=[]
        for seed,page,ordinal in r5_occurrences.get(cid,[]):
            r5loc.append(f'datos/{seed}-p{page}.json:results[{ordinal}]')
        archive=ev.get('archivos_archivados','')
        archive_kind=ev.get('coincidencia_archivada','')
        r4_exact=[]
        for line_no,x in old_r4: r4_exact.append(f'{loc(r4_path,line_no)}; recibo results[{x["ordinal"]}]')
        primary=[x['locator'] for x in primary_meta.get(cid,[])]
        if r4_exact: primary.extend(r4_exact)
        primary.extend(crossref_meta.get(cid,[]))
        bib=bibliography_locator if cid=='W2252710622' else ''
        # No target identity has an archived abstract payload or target full text.
        out.append({
          'citante_id':cid,'doi_r5':normdoi(d.get('doi','')),'titulo':d['titulo'],'anio':d['anio'],'autor_inicial':d['autor_inicial'],
          'disposicion_original_383':editorial,'decision_titular_existente':proposal,'orden_prioridad':order,'saldo_unico':balance,
          'locators_r5_metadata':' ; '.join(r5loc),'locators_match_id_previo':' ; '.join(prior),
          'locators_r4_etapa1':' ; '.join(r4_exact),'locators_registros_metadata':' ; '.join(dict.fromkeys(primary)),
          'locators_archivo_identidad_cobertura':archive,'base_match_archivado':archive_kind,
          'locator_mencion_bibliografica':bib,'coincide_id_en_resumenes_r4':'sí' if cid in summary_ids else 'no',
          'resumen_textual_candidato_guardado':'sí' if any(x['abstract_payload'] for x in primary_meta.get(cid,[])) else 'no identificado en fuentes archivadas',
          'texto_completo_candidato_local':'no identificado por ID/DOI en el archivo versionado',
          'elemento_preciso_faltante':missing,
          'limite':'Inventario de material local; no recriba títulos, no modifica etiquetas R5, selección oficial ni E-05.'})

    with (R/'D-fuera-universo-editorial-r5.csv').open('w',encoding='utf-8',newline='') as f:
        fields_d=list(non_candidates[0]); w=csv.DictWriter(f,fieldnames=fields_d,lineterminator='\n'); w.writeheader(); w.writerows(non_candidates)

    fields=list(out[0])
    with (R/'inventario-evidencia-textual-r5.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(out)
    counts=Counter(x['decision_titular_existente'] for x in out if x['saldo_unico']=='PENDIENTE_UNICO')
    file_paths=[R/'disposicion-editorial-r5.csv',R/'cribado-r5.csv',R/'evaluacion-titular-integral-r5.csv',R/'cotejo-prioridades-r5.csv',R/'cruce-r5-r1-r4-corregido.csv',r4_path,*sorted((R/'datos').glob('W*-p*.json')),*sorted((BASE/'citas-entrantes-r4-20261220/datos').glob('W*-p*.json')),*summary_files,*source_paths,crossref_path,g_ufo]
    files=[]
    for p in dict.fromkeys(file_paths):
        files.append({'archivo':str(p.relative_to(ROOT)),'sha256':sha(p),'funcion':
          'captura/decisión R5' if p.parent==R else 'cribado o recibo R4' if 'citas-entrantes-r4-' in str(p) else 'exportación/registro anterior de metadatos o referencia bibliográfica'})
    result={'corte':'offline sobre los artefactos versionados en HEAD fceb381baec6ad65461cced6ee22708406e76d9c',
      'unidad':'IDs/obras por OpenAlex ID; DOI normalizado solo como corroboración, sin fusionar ediciones',
      'inventario':{'obras_editoriales_r5':len(out),'matches_exactos_r1_r4_reutilizados':sum(x['saldo_unico']!='PENDIENTE_UNICO' for x in out),'saldo_unico_pendiente':sum(x['saldo_unico']=='PENDIENTE_UNICO' for x in out),'saldo_por_disposicion_existente':dict(counts),
        'resumenes_textuales_guardados_en_candidatos':sum(x['resumen_textual_candidato_guardado']=='sí' for x in out),'textos_completos_candidatos_locales':sum(x['texto_completo_candidato_local']=='sí' for x in out),'IDs_en_lotes_resumen_R4':sum(x['coincide_id_en_resumenes_r4']=='sí' for x in out),
        'IDs_con_archivo_identidad_cobertura_en_matriz_373':sum(bool(x['locators_archivo_identidad_cobertura']) for x in out),'IDs_con_registro_primario_local_solo_metadatos':len({x['citante_id'] for x in out if x['locators_registros_metadata']}),'menciones_bibliograficas_sin_texto':sum(bool(x['locator_mencion_bibliografica']) for x in out),
        'captura_r5_apariciones':len(r5_screening),'captura_r5_ids_unicos':len(r5_occurrences),'IDs_fuera_de_383_con_D_historica':len(non_candidates),'apariciones_fuera_de_383_con_D_historica':sum(x['apariciones'] for x in non_candidates)},
      'nota_resumen_r4':'Los tres JSON por lote guardan abstract_available, abstract_words y abstract_sha256, pero no el texto. Ninguno de los 383 IDs aparece en esos 110 resultados.',
      'nota_fuentes':'R5 receipts guardan campos bibliográficos seleccionados, no abstracts. Los exports exactos recuperados por ID/DOI aportan metadata/crosswalk, no contenido abstract/text. No se cuentan listas related_works como registro del candidato.',
      'fuentes_auditadas':files}
    (R/'resumen-evidencia-textual-r5.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result['inventario'],ensure_ascii=False,indent=2))

if __name__=='__main__': build()
