#!/usr/bin/env python3
"""Valida localmente procedencia, identidad y conciliación de la tanda; no usa red."""
import argparse, csv, json, re, sys
from pathlib import Path
EXPECTED = {
 'W2121939662': ('Abstract vs. social roles – Towards a general theoretical account of roles','Frank Loebe','10.3233/apo-2007-031',2007),
 'W2099405401': ('The ontological properties of social roles in multi-agent systems: definitional dependence, powers and roles playing roles','Guido Boella','10.1007/s10506-007-9030-8',2007),
 'W2760571717': ('Urban Artefacts and Their Social Roles: Towards an Ontology of Social Practices','Alessia Calafiore','10.4230/lipics.cosit.2017.6',2017),
 'W2804814898': ('Ontology Modeling of Social Roles of Users in Mobile Computing Environments','Daniel Ekpenyong Asuquo','10.25046/aj030235',2018),
}
def norm_doi(s):
    if not s: return ''
    return re.sub(r'^https?://(dx\.)?doi\.org/','',(s or '').strip().lower())
def norm_title(s): return ''.join(ch for ch in (s or '').casefold() if ch.isalnum())
def dedup_key(r):
    doi=norm_doi(r.get('doi'))
    if doi: return 'doi:'+doi
    first=((r.get('authors') or [''])[0] or '').strip().casefold()
    title=norm_title(r.get('title')); year=r.get('publication_year')
    if title and first and year is not None: return f'fallback:{title}|{first}|{year}'
    return 'openalex:'+r['citing_openalex_id']
def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--repo',required=True); args=ap.parse_args()
    root=Path(__file__).resolve().parent; repo=Path(args.repo)
    meta=json.loads((root/'metadata-verificacion.json').read_text(encoding='utf-8'))
    queries=json.loads((root/'consultas-cites-ronda1.json').read_text(encoding='utf-8'))
    summary=json.loads((root/'resumen-ronda1.json').read_text(encoding='utf-8'))
    pilot=read_csv(repo/'registro-investigacion/piloto.csv'); close=read_csv(repo/'registro-investigacion/piloto-cierre-fase-0.csv')
    bib=read_csv(repo/'registro-investigacion/replicacion/fase-1-roles/openalex-metadatos.csv')
    pby={r['id']:r for r in pilot}; cby={r['id_openalex']:r for r in close}; bby={r['id_indice']:r for r in bib}
    assert set(EXPECTED)=={r['openalex_id'] for r in meta}, 'metadata IDs no corresponden al bloque'
    assert set(EXPECTED)=={q['seed_id'] for q in queries}, 'consultas no corresponden al bloque'
    for wid,(title,author,doi,year) in EXPECTED.items():
        p=pby[wid]; c=cby[wid]; b=bby[wid]; m=next(x for x in meta if x['openalex_id']==wid)
        authors=m.get('authors') or []
        assert (p['etapa1'],p['etapa2'])==('P','I'), f'{wid}: piloto no P/I'
        assert (c['primera_etapa'],c['segunda_etapa'])==('P','I'), f'{wid}: cierre piloto no P/I'
        assert (b['titulo'],b['autor_inicial'],int(b['anio']))==(title,author,year), f'{wid}: exportación bibliográfica previa no coincide'
        assert norm_doi(b.get('doi',''))==doi, f'{wid}: DOI previo no coincide'
        assert m['http_status']==200 and m['id'].endswith('/'+wid), f'{wid}: metadato OpenAlex no verificado'
        assert (m['title'],m['publication_year'])==(title,year), f'{wid}: título/año OpenAlex no coincide'
        assert norm_doi(m.get('doi',''))==doi and authors and authors[0]['display_name']==author, f'{wid}: DOI/autor OpenAlex no coincide'
        q=next(x for x in queries if x['seed_id']==wid)
        assert q.get('http_status')==200 and q.get('filter_cites_seed_id')==wid, f'{wid}: consulta cites no HTTP 200 o semilla incorrecta'
        assert q.get('publication_cutoff')=='to_publication_date:2026-12-12' and (q.get('page'),q.get('per_page'))==(1,100), f'{wid}: filtro/corte/página incorrecto'
        assert q.get('returned_rows')==len(q.get('results',[]))==q.get('declared_total'), f'{wid}: conteo de página inconsistente'
    pairs=[]; byid={}
    for q in queries:
        for r in q['results']:
            assert r.get('eligibility_stage')=='no evaluada; cribado pendiente', 'se introdujo decisión de elegibilidad no autorizada'
            pairs.append((q['seed_id'],r['citing_openalex_id']))
            if r['citing_openalex_id'] not in byid: byid[r['citing_openalex_id']]=dict(r,seed_ids=[])
            byid[r['citing_openalex_id']]['seed_ids'].append(q['seed_id'])
    assert len(pairs)==len(set(pairs)), 'hay pares idénticos duplicados en la misma semilla'
    keys={dedup_key(r) for r in byid.values()}
    doi_keys={dedup_key(r) for r in byid.values() if norm_doi(r.get('doi'))}
    fallback={dedup_key(r) for r in byid.values() if not norm_doi(r.get('doi'))}
    assert (len(pairs),len(byid),len(keys),len(doi_keys),len(fallback))==(167,163,163,115,48), 'conteos por par, ID o clave de deduplicación no concilian'
    repeats={wid:sorted(set(r['seed_ids'])) for wid,r in byid.items() if len(set(r['seed_ids']))>1}
    assert len(repeats)==4 and all(seeds==['W2099405401','W2121939662'] for seeds in repeats.values()), 'pares repetidos entre semillas cambiaron'
    unique_rows=read_csv(root/'obras-citantes-unicas.csv')
    assert len(unique_rows)==163 and {r['citing_openalex_id'] for r in unique_rows}==set(byid), 'inventario de obras únicas no concilia'
    assert all(r['estado_elegibilidad']=='no evaluada; cribado pendiente' for r in unique_rows), 'hay decisiones de inclusión en inventario'
    assert summary['seed_citer_pairs']==167 and summary['unique_citing_openalex_ids']==163 and summary['deduplicated_citing_work_keys']==163, 'resumen no concilia'
    assert summary['http_200']==4 and summary['e08_status'].startswith('sin ratificar') and summary['new_inclusion_decisions']==0, 'estado de lote incorrecto'
    assert all(q.get('next_cursor')=='not retained or reported' for q in queries), 'cambió política de cursor'
    print('OK: 4 IDs, título/primer autor/año/DOI cotejados; decisiones de piloto P/I; 4/4 HTTP 200.')
    print('OK: 167 pares, 163 IDs y claves únicas; 115 DOI únicos + 48 claves sin DOI; 4 asociaciones repetidas entre semillas.')
    print('OK: citas no cribadas, cero nuevas inclusiones; corte, página y no retención de cursores verificados.')
    # El cribado nuevo es por obra única; el archivo de pares y la exportación cruda no se colapsan.
    screening=read_csv(root/'cribado-163-obras.csv')
    assert len(screening)==163 and {r['openalex_id'] for r in screening}==set(byid), 'cribado no cubre las 163 obras únicas'
    for row in screening:
        source=byid[row['openalex_id']]
        assert int(row['pair_count'])==len(set(source['seed_ids'])), f"{row['openalex_id']}: procedencia/pair_count no coincide"
        assert set(row['seed_openalex_ids'].split(';'))==set(source['seed_ids']), f"{row['openalex_id']}: perdió procedencia de semilla"
    assert all(r['stage1_label'] in {'D','E1','P'} for r in screening), 'etiqueta fuera del protocolo de etapa 1'
    assert all(r['stage1_reason'].strip() and r['stage2_state'].strip() for r in screening), 'falta motivo por obra o estado de etapa 2'
    assert all(r['e08_decision'].startswith('no ratificada') for r in screening), 'se introdujo decisión E-08'
    sc={r['openalex_id']:r for r in screening}
    expected_d={
      'W1522799395':'Crossref E-05 2026-12-16 p.1, fila 96, DOI 10.3233/apo-2007-043',
      'W3208105654':'OpenAlex 2026-12-12 p.1, fila 46, ID W3208105654',
      'W2195035250':'02-bibliografia/fuentes.csv, SRC-0144, DOI 10.3233/AO-150148',
      'W3135634956':'02-bibliografia/fuentes.csv, SRC-0003, DOI 10.3233/AO-210244',
    }
    assert {wid for wid,r in sc.items() if r['stage1_label']=='D'}==set(expected_d), 'decisiones D no corresponden a cotejos exactos documentados'
    assert all(sc[wid]['duplicate_of']==loc for wid,loc in expected_d.items()), 'falta ancla directa del duplicado'
    # Reproduce de forma local las dos coincidencias con lotes previos y dos con el catálogo.
    prior_cross=read_csv(repo/'registro-investigacion/exportaciones/2026-12-16-crossref-roles-e05-pagina-1.csv')
    prior_oa=read_csv(repo/'registro-investigacion/exportaciones/2026-12-12-openalex-social-roles-ontology-pagina-1.csv')
    source_rows=read_csv(repo/'02-bibliografia/fuentes.csv')
    assert any(norm_doi(x.get('doi',''))=='10.3233/apo-2007-043' and x.get('titulo')=='A common ontology of agent communication languages: Modeling mental attitudes and social commitments using roles' for x in prior_cross), 'no se reproduce el duplicado Crossref de W152'
    assert any(x.get('id_openalex')=='W3208105654' and x.get('titulo')=='How an Aggregate View of Social Roles Meets Dispositions' for x in prior_oa), 'no se reproduce duplicado OpenAlex de W320'
    src={x['id']:x for x in source_rows}
    assert norm_doi(src['SRC-0144']['doi'])=='10.3233/ao-150148' and norm_doi(src['SRC-0003']['doi'])=='10.3233/ao-210244', 'duplicados de catálogo no concuerdan con fichas DOI'
    assert sum(r['stage1_label']=='E1' for r in screening)==12 and sum(r['stage1_label']=='P' for r in screening)==147, 'conteos de cribado no concilian'
    assert len(read_csv(root/'duplicados-corpus-y-lotes-previos.csv'))==4, 'faltan conciliaciones de duplicados previos/corpus'
    variants=read_csv(root/'posibles-variantes-sin-fusionar.csv')
    assert len(variants)==3 and all('No fusionar' in r['decision'] for r in variants), 'variantes dudosas se fusionaron o faltan'
    assert all(wid in sc and sc[wid]['stage1_label'] in {'P','D'} for row in variants for wid in row['work_ids'].split(';')), 'variante dudosa fue excluida o colapsada'
    assert sc['W3003503245']['stage1_label']=='P' and sc['W3135634956']['stage1_label']=='D', 'relación Toyoshima no conserva estado distinto del duplicado a SRC-0003'
    priority_ids={'W2652434462','W1895539387','W2793643377','W2033588051','W1949805628','W4312790423','W7163952518'}
    assert all(sc[wid]['stage1_label']=='P' and sc[wid]['priority_and_mechanism'].startswith('Posible') for wid in priority_ids), 'faltan prioridades técnicas o se excluyeron'
    assert all(sc[wid]['stage2_state'].startswith('Pendiente') for wid in priority_ids), 'prioridad fue confundida con lectura/inclusión'
    print('OK: cribado por obra: 4 D (2 lotes previos + 2 registros existentes), 12 E1, 147 P; 7 filas prioritarias sin lectura atribuida.')
    print('OK: variantes posibles se conservan separadas; 167 pares mantienen procedencia; E-08 sigue sin ratificar.')
if __name__=='__main__':
    try: main()
    except (AssertionError, KeyError, OSError, ValueError) as e:
        print(f'FALLO: {e}',file=sys.stderr); sys.exit(1)
