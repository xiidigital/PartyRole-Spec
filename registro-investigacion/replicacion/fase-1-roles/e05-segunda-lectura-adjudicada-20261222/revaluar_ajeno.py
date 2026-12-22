#!/usr/bin/env python3
"""Reevalúa exactamente las propuestas AJENO que no quedaron en las 36 E1 previas."""
import csv, io, subprocess, sys, json
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
BASE="972e4dc55ff833672e90890c32ce9b83bddc5788"
OLD="d1a169a27a49b57583e4c54ac70acd9ff99e1fdf"
SRC="registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/registro-segunda-lectura.csv"
OLD_DEC="registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/decisiones-e1-titulo.csv"
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT))
import generar_y_verificar as g

def load(rev,path):
    s=subprocess.check_output(["git","show",f"{rev}:{path}"],cwd=ROOT,text=True,encoding="utf-8")
    return list(csv.DictReader(io.StringIO(s)))

def main():
    source=load(BASE,SRC); old=load(OLD,OLD_DEC)
    old_keys={r['clave_fila'] for r in old}
    rows=[r for r in source if r['propuesta_segunda_lectura']=='AJENO_TITULO' and r['clave_fila'] not in old_keys]
    assert len(old)==36 and len(rows)==501 and len({r['clave_fila'] for r in rows})==501

    e1={
      'Crossref-04/p1#2':('E1','Título: modelado de reactores nucleares; el objeto explícito es el funcionamiento de un artefacto/proceso físico, sin actor, party, identidad, asignación ni participación.'),
      'Crossref-04/p1#50':('E1','Título: modelado de normativa urbana (MODURB); el objeto explícito es regulación urbana, no representación de actores, parties, identidades o asignaciones.'),
      'Crossref-04/p1#90':('E1','Título: modelado tridimensional de vasijas y urnas; el objeto explícito son artefactos arqueológicos, no parties, identidades o relaciones de rol.'),
      'Crossref-06/p1#50':('E1','El título completo sitúa «Party Game» en un modelo de replicación biológica; party es parte de una analogía de juego sobre biología, no una organización ni actor con rol.'),
      'Crossref-06/p1#59':('E1','El título completo sitúa «Party Game» en un modelo de replicación biológica; party es parte de una analogía de juego sobre biología, no una organización ni actor con rol.'),
      'OpenAlex-05/p1#40':('E1','Título: demografía empresarial del sector minorista bajo plataformas digitales; objeto explícito es el cambio poblacional de un sector, sin modelo de party, rol, identidad o relación.'),
      'OpenAlex-Historico-modeling/p1#10':('E1','Título: modelo conceptual de histéresis; el objeto explícito es un fenómeno físico, sin mecanismo de party, actor, identidad, asignación o participación.'),
      'OpenAlex-Historico-modelling/p1#10':('E1','Título: modelo conceptual de histéresis; el objeto explícito es un fenómeno físico, sin mecanismo de party, actor, identidad, asignación o participación. ID exacto repetido desde la variante modeling; se preserva esta procedencia.'),
      'OpenAlex-Historico-modeling/p1#78':('E1','El título delimita un modelo de congruencia de roles de género y sesgos en la provisión de recursos; el objeto es expectativa social de género, sin mecanismo técnico de party, asignación organizacional o facultad. La razón es el objeto explícito completo, no la palabra género.'),
      'OpenAlex-Historico-modelling/p1#78':('E1','El título delimita un modelo de congruencia de roles de género y sesgos en la provisión de recursos; el objeto es expectativa social de género, sin mecanismo técnico de party, asignación organizacional o facultad. La razón es el objeto explícito completo, no la palabra género; procedencia duplicada.'),
      'OpenAlex-Historico-modeling/p2#150':('E1','El título modela la carga de múltiples roles sociales de mujeres como riesgo de cardiopatía; el objeto es una relación de roles sociales de género con riesgo sanitario, sin mecanismo técnico de parties/asignación/facultad. No se excluye por género aislado.'),
      'OpenAlex-Historico-modelling/p2#150':('E1','El título modela la carga de múltiples roles sociales de mujeres como riesgo de cardiopatía; el objeto es una relación de roles sociales de género con riesgo sanitario, sin mecanismo técnico de parties/asignación/facultad. No se excluye por género aislado; procedencia duplicada.'),
    }
    d={
      'Crossref-01':{'Crossref-01/p1#30','Crossref-01/p1#40','Crossref-01/p1#70'},
      'Crossref-07':{'Crossref-07/p1#80','Crossref-07/p1#90','Crossref-07/p1#100'},
      'OpenAlex-05':{'OpenAlex-05/p1#90','OpenAlex-05/p1#91'},
      'OpenAlex-06':{'OpenAlex-06/p1#100'},
      'OpenAlex-08':{'OpenAlex-08/p1#10','OpenAlex-08/p1#11','OpenAlex-08/p1#50','OpenAlex-08/p1#90','OpenAlex-08/p1#100'},
    }
    # IDs de las variantes históricas de modelado cuyos títulos exponen personas,
    # organizaciones, técnicas conceptuales o mecanismos de rol; el resultado es P,
    # no una inclusión, para someter el mecanismo al cotejo textual.
    hist_p={
      'W2028070292','W2905763413','W2603883017','W1566782475','W2496738780','W4385233672','W192229065','W4280628613','W2029239860','W2005941041','W2042315949','W1576761888','W2068168157','W2140934621','W4221037860','W2589717218','W2764130899','W2268823953','W2114707599','W4308207790','W4281295003','W1560829994','W1918077612','W4409780312','W7250199838','W2032033827','W4387519869'
    }
    social_p={'W2026002453','W7208523500','W2285185920','W7208755835','W4405824083','W4413477833','W2892719811','W3198499193','W4405883415','W7127120801','W4403256130','W4405285128','W4409288762','W4406077121','W3206845236'}

    p_general={
      'Crossref-01':'El título identifica roles profesionales/sociales o una ontología social/agencial; pasa a texto para comprobar si aporta un modelo de actor/rol, sin presumir equivalencia.',
      'Crossref-02':'El título trata identidad e individuación como conceptos explícitos; pasa a texto para comprobar su estructura y alcance, sin inferir un modelo de party.',
      'Crossref-03':'El título combina agente(s) con ontología o comunicación/alineación; es un mecanismo técnico transferible que requiere cotejo textual, no una inclusión automática.',
      'Crossref-04':'El título aborda identidad, ontología social o un modelo conceptual; pasa a texto para comprobar relación con identidad/asignación de actores.',
      'Crossref-05':'El título modela parties/organizaciones o relaciones entre proveedores/clientes; el homónimo político o logístico se preserva para verificar mecanismo, no se equipara de antemano.',
      'Crossref-06':'El título expone partidos como organizaciones/actores, roles políticos o role-play; pasa a texto para verificar estructuras transferibles, sin confundirlos con party biológica.',
      'Crossref-07':'El título expone ontología fundacional o participación; pasa a texto para verificar si contiene un modelo de participantes/relaciones y no por la palabra aislada.',
      'Crossref-08':'El título explicita ontología social, política, semántica o participación; pasa a texto para verificar el mecanismo conceptual pertinente.',
      'Crossref-Historico-modeling':'El título corresponde a modelado conceptual o semántica de rol; pasa a texto por su método/concepto explícito, sin concluir que un capítulo genérico sea elegible.',
      'Crossref-Historico-modelling':'El título corresponde a modelado conceptual o semántica de rol; pasa a texto por su método/concepto explícito, sin concluir que un capítulo genérico sea elegible.',
      'Crossref-Historico-social-roles':'El título aborda ontología social o roles sociales como conceptos; pasa a texto para comprobar mecanismo y conservar el corte sin extrapolar género o disciplina.',
      'OpenAlex-02':'El título trata identidad/individuación/ontología del sujeto; pasa a texto para revisar si el concepto se formaliza y puede informar identidad de parties.',
      'OpenAlex-03':'El título expone ontología organizacional, multiagente o arquitectura de información; el mecanismo técnico/organizacional puede transferirse y requiere texto.',
      'OpenAlex-05':'El título nombra relaciones entre partidos, stakeholders, organizaciones, clientes o coaliciones; pasa a texto para distinguir estructura relacional de una mención temática.',
      'OpenAlex-06':'El título nombra partidos, roles, conflicto, asociaciones de atención o mecanismos de gobernanza/software; pasa a texto para comprobar actores, asignación o relación.',
      'OpenAlex-07':'El título expone ontología, representación, roles o partes contractuales; pasa a texto para distinguir modelos transferibles de una aplicación de dominio.',
      'OpenAlex-08':'El título expone ontología, participación, sujetos colectivos, liderazgo o arquitectura técnica; pasa a texto si el mecanismo no está declarado de forma suficiente.',
    }
    p_hist='El título propone un modelo conceptual sobre personas, organizaciones, identidad, relaciones o actividad humana/organizacional; se conserva P para comprobar si modela roles/asignaciones y no solo un factor causal.'
    p_social='El título expone roles, identidad o relaciones sociales; se conserva P/D para cotejo textual porque el título no demuestra por sí solo un mecanismo de asignación Party–Role.'

    out=[]
    for r in rows:
      k=r['clave_fila']; c=r['celda']; title=r['titulo']; pid=r['id_proveedor'].rstrip('/').split('/')[-1]
      if k in e1:
        decision,reason=e1[k]
      elif k in d.get(c,set()):
        decision='D'; reason='El título completo no muestra estructura suficiente para P ni una exclusión temática inequívoca; conservo D y dejo el mecanismo por comprobar. No infiero falta de acceso.'
      elif c.startswith('OpenAlex-Historico-modeling') or c.startswith('OpenAlex-Historico-modelling'):
        if pid in hist_p:
          decision='P'; reason=p_hist
        else:
          decision='D'; reason='El título emplea “role” como factor/efecto de un modelo de dominio o es demasiado general; no prueba un rol asignado ni permite E1. Conservo D para cotejo textual.'
      elif c=='OpenAlex-Historico-social-roles':
        if pid in social_p:
          decision='P'; reason='El título explicita rol social, identidad, relación u ontología de agentes/organizaciones; pasa a texto para comprobar el mecanismo, sin excluir por género/disciplina.'
        else:
          decision='D'; reason='El título describe un contexto cultural, literario, religioso o identitario sin estructura de asignación suficientemente visible; conservo D, no E1 por disciplina o género.'
      elif c=='OpenAlex-08' and k not in d.get(c,set()):
        decision='P'; reason=p_general[c]
      elif c in p_general:
        decision='P'; reason=p_general[c]
      else:
        raise AssertionError((k,c,title))
      out.append({**r,'decision_revisada':decision,'motivo_revisado':reason})

    # Confirmación del universo finito, separación de las 36 anteriores y razones por decisión.
    assert len(out)==501 and {r['clave_fila'] for r in out}.isdisjoint(old_keys)
    assert {r['clave_fila'] for r in out if r['decision_revisada']=='E1'}==set(e1)
    assert len(e1)==12
    groups=g.ufind_groups(rows)
    group_for={}
    for n,grp in enumerate(groups,1):
      for i in grp: group_for[i]=(f'AJ-{n:03d}',grp)
    pilot=load(BASE,'registro-investigacion/piloto.csv')
    r4p=load('a08523be8bcb391db372c4a42a1079d923d974b9','registro-investigacion/replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv')
    e83=load(OLD,'registro-investigacion/replicacion/fase-1-roles/conciliacion-e1-r4-r5-20261222/matriz-e1-r4-r5.csv')
    for i,r in enumerate(out):
      gid,grp=group_for.get(i,(f'AJ-S-{i+1:04d}',[i])); root=min(grp)
      found=[]
      for name,target in [('PILOTO_37',pilot),('R4P_35',r4p),('E1_83_R4_R5',e83)]:
        hits=[t for t in target if g.matches(r,t)]
        if hits:
          ids=','.join(g.norm_id(t.get('id_openalex') or t.get('id') or t.get('id_proveedor','')) for t in hits)
          found.append(name+':'+ids)
          if name=='PILOTO_37':
            assert len(hits)==1 and g.norm_id(hits[0].get('id',''))=='w4405285128'
            r['decision_revisada']='P_DUPLICADO_PILOTO_EXISTENTE'
            r['motivo_revisado']='ID exacto W4405285128 ya está en piloto como P/A. Se conserva esa disposición y esta procedencia; no se crea otra obra ni se infiere acceso.'
          else:
            raise AssertionError((r['clave_fila'],found))
      r['grupo_identidad_exacta']=gid
      r['fila_raiz_grupo']=rows[root]['clave_fila']
      r['duplicado_de']='' if root==i else rows[root]['clave_fila']
      r['cruce_exacto_con']=';'.join(found)
    path=OUT/'reevaluacion-501-ajeno.csv'
    fields=list(rows[0])+['decision_revisada','motivo_revisado','grupo_identidad_exacta','fila_raiz_grupo','duplicado_de','cruce_exacto_con']
    with path.open('w',encoding='utf-8',newline='') as f:
      w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(out)
    excess=sum(len(x)-1 for x in groups)
    summary={'filas':len(out),'grupos_identidad_exacta':len(groups),'filas_en_grupos_duplicados':sum(map(len,groups)),'apariciones_excedentes':excess,'unidades_por_identidad':len(out)-excess,'cruces_exactos':{'PILOTO_37':sum(bool(r['cruce_exacto_con']) for r in out),'R4P_35':0,'E1_83_R4_R5':0},'decisiones':dict(Counter(r['decision_revisada'] for r in out)),'por_celda':{c:dict(Counter(r['decision_revisada'] for r in out if r['celda']==c)) for c in sorted({r['celda'] for r in out})}}
    (OUT/'resultado-501.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(summary)

if __name__=='__main__': main()
