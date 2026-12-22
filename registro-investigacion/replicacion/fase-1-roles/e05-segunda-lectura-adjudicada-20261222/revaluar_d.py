#!/usr/bin/env python3
"""Revisa las 560 D por título, identidad exacta y cola documental existente."""
import csv, io, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
BASE='972e4dc55ff833672e90890c32ce9b83bddc5788'
R4P='a08523be8bcb391db372c4a42a1079d923d974b9'
HEAD='d1a169a27a49b57583e4c54ac70acd9ff99e1fdf'
PKG='registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/'
SRC='registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/registro-segunda-lectura.csv'
PILOT='registro-investigacion/piloto.csv'
R4='registro-investigacion/replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv'
E83='registro-investigacion/replicacion/fase-1-roles/conciliacion-e1-r4-r5-20261222/matriz-e1-r4-r5.csv'
OLDCSV=PKG+'decisiones-e1-titulo.csv'
NEWCSV=PKG+'reevaluacion-501-ajeno.csv'
sys.path.insert(0,str(Path(__file__).resolve().parent))
import generar_y_verificar as g

def blob(rev,path): return subprocess.check_output(['git','show',f'{rev}:{path}'],cwd=ROOT,text=True,encoding='utf-8')
def rows(rev,path): return list(csv.DictReader(io.StringIO(blob(rev,path))))

def main():
    source=rows(BASE,SRC)
    D=[r for r in source if r['propuesta_segunda_lectura']=='DUDOSO_TITULO']
    pilot=rows(BASE,PILOT); r4=rows(R4P,R4); e83=rows(HEAD,E83)
    old=rows(HEAD,OLDCSV); new=list(csv.DictReader((Path(__file__).resolve().parent/'reevaluacion-501-ajeno.csv').open(encoding='utf-8')))
    assert len(D)==560 and len(pilot)==37 and len(r4)==35 and len(e83)==83 and len(old)==36 and len(new)==501
    assert len({r['clave_fila'] for r in D})==560
    # Exact titles too bare to distinguish a role/identity model from a mention,
    # plus generic foundations and a building-design model, remain D.
    d_keys={
      'Crossref-07/p1#80','Crossref-07/p1#90','Crossref-07/p1#100',
      'OpenAlex-07/p1#15',
      'OpenAlex-08/p1#10','OpenAlex-08/p1#11','OpenAlex-08/p1#50','OpenAlex-08/p1#90','OpenAlex-08/p1#100',
      'OpenAlex-Historico-social-roles/p1#69',
    }
    # A one-word/underspecified identity title is not silently passed or excluded.
    d_keys |= {r['clave_fila'] for r in D if r['celda']=='Crossref-04' and len(g.norm_text(r['titulo']).split())<=3}
    d_reasons={
      'Crossref-07':'«Foundational Ergonomics», «Foundational Invocations» y «Foundational Basics» no exponen actor/rol/identidad o estructura ontológica suficiente para P; quedan D, sin excluir por disciplina.',
      'OpenAlex-07':'El título de modelado funcional para diseño de edificios no expone asignación de actor/party/rol; queda D hasta verificar el mecanismo.',
      'OpenAlex-08':'El título nombra un tema cultural/filosófico general o no identificable por el título, sin mecanismo de actor/party/rol; conservo D y no infiero exclusión por disciplina.',
      'OpenAlex-Historico-social-roles':'«Qua Objects and Their Limits» no expone mecanismo de party/rol/identidad; se conserva D hasta texto, no E1 por su tema filosófico.',
      'Crossref-04':'Título de una a tres palabras sobre identidad sin objeto/mecanismo visible; se conserva D para distinguir lectura/identidad de party, no se ratifica E1 por falta de detalle.',
    }
    groups=g.ufind_groups(D)
    group_for={}
    for i,grp in enumerate(groups,1):
      gid=f'DX-{i:03d}'
      for j in grp: group_for[j]=(gid,grp)
    result=[]
    for i,r in enumerate(D):
      key=r['clave_fila']; gid,grp=group_for.get(i,(f'DX-S-{i+1:04d}',[i]))
      primary=min(grp)
      pilot_matches=[t for t in pilot if g.matches(r,t)]
      r4_matches=[t for t in r4 if g.matches(r,t)]
      e83_matches=[t for t in e83 if g.matches(r,t)]
      old_matches=[t for t in old if g.matches(r,t)]
      new_matches=[t for t in new if g.matches(r,t)]
      if key in d_keys:
        disposition='D_PENDIENTE_TEXTO'
        reason=d_reasons.get(r['celda'],'El título no acredita estructura suficiente para P ni una exclusión temática inequívoca; mantengo D hasta el nivel textual. No infiero falta de acceso.')
      else:
        disposition='P_REEVALUADO_TITULO'
        reason='El título completo expone una entidad/rol/identidad/ontología/participación/relación o técnica de agentes con posible pertinencia; pasa a revisión textual para verificar estructura y transferencia. No es inclusión I.'
      if pilot_matches:
        # El único cruce queda absorbido por el estado P/A preexistente del piloto.
        disposition='P_DUPLICADO_PILOTO_EXISTENTE'
        reason='ID exacto W4381888725 ya presente en piloto como P/A (pendiente de acceso). Se conserva esta procedencia, no se añade una obra ni se adjudica el acceso.'
      exact_tags=[]
      for label,items in [('PILOTO_MAIN',pilot_matches),('R4P_35',r4_matches),('E1_83',e83_matches),('E1_36_PREV',old_matches),('E1_AJENO_NUEVA',new_matches)]:
        if items: exact_tags.append(label+':'+','.join(g.norm_id(x.get('id_openalex') or x.get('id') or x.get('id_proveedor','')) for x in items))
      result.append({**r,'disposicion_revisada':disposition,'grupo_identidad_exacta':gid,'fila_raiz_grupo':D[primary]['clave_fila'],'duplicado_de': '' if primary==i else D[primary]['clave_fila'],'cruce_exacto_con':';'.join(exact_tags),'motivo_revisado':reason})
      assert not r4_matches and not e83_matches and not old_matches and not new_matches
      if pilot_matches: assert len(pilot_matches)==1 and g.norm_id(pilot_matches[0]['id'])=='w4381888725'
    assert len(result)==560
    path=Path(__file__).resolve().parent/'reevaluacion-560-d.csv'
    fields=list(D[0])+['disposicion_revisada','grupo_identidad_exacta','fila_raiz_grupo','duplicado_de','cruce_exacto_con','motivo_revisado']
    with path.open('w',encoding='utf-8',newline='') as f:
      w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(result)
    counts=Counter(r['disposicion_revisada'] for r in result)
    matched=sum(bool(r['cruce_exacto_con']) for r in result)
    bycell={c:dict(Counter(r['disposicion_revisada'] for r in result if r['celda']==c)) for c in sorted({r['celda'] for r in result})}
    summary={'filas_D':560,'grupos_identidad_exacta':len(groups),'filas_en_grupos_duplicados':sum(map(len,groups)),'apariciones_excedentes':sum(len(x)-1 for x in groups),'unidades_por_identidad':560-sum(len(x)-1 for x in groups),'coincidencias_piloto':sum(bool(r['cruce_exacto_con']) for r in result),'coincidencias_R4P':0,'coincidencias_E1_83':0,'coincidencias_E1_36_previas':0,'coincidencias_E1_nuevas_501':0,'decisiones':dict(counts),'por_celda':bycell}
    (Path(__file__).resolve().parent/'resultado-d.json').write_text(__import__('json').dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(summary)
if __name__=='__main__': main()
