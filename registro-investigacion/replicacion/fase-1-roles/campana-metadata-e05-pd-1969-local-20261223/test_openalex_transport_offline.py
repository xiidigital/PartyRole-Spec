#!/usr/bin/env python3
"""Synthetic transport fixtures only; this module makes no HTTP calls."""
import json,subprocess,sys,pathlib
from openalex_transport_runner import reconcile_member,reconcile_call_members,validate_id_batch,validate_doi_batch,authorization_ok,MANIFEST,get_url

def member(wid='W1',doi=''):
 return {'call_id':'T','cohorte':'R6','identidad':wid or doi,'id_openalex':wid,'doi':doi,'clave_consulta':'oa:'+wid if wid else 'doi:'+doi,'titulo':'fixture'}
def id_call():return {'call_id':'T','transport':'OPENALEX_ID_LIST','select':'id,doi,locations'}
def doi_call():return {'call_id':'D','transport':'DOI_LIST','select':'id,doi,locations'}
def expect(label,fn):
 try:fn()
 except (AssertionError,ValueError):return
 raise AssertionError('negative fixture did not fail: '+label)

def run_tests():
 # Two requested IDs explicitly merge into one surviving work; preserve both rows.
 payload={'meta':{'merged_ids':[{'id':'https://openalex.org/W1','merge_into_id':'https://openalex.org/W9'},{'id':'https://openalex.org/W2','merge_into_id':'https://openalex.org/W9'}]},'results':[{'id':'https://openalex.org/W9','doi':'https://doi.org/10.1/x','abstract_inverted_index':{'word':[0]}}]}
 rows=reconcile_call_members([member('W1','10.1/x'),member('W2','10.1/x')],id_call(),payload,200)
 assert len(rows)==2 and all(r['estado']=='ALIAS_TO_SURVIVOR' for r in rows)
 assert {r['id_openalex_respuesta'] for r in rows}=={'W9'}
 assert all(r['ids_solicitados_convergentes']=='W1|W2' for r in rows)
 # A different primary DOI is a version discrepancy, not a match.
 row=reconcile_member(member('','10.1/expected'),doi_call(),{'results':[{'id':'https://openalex.org/W7','doi':'https://doi.org/10.1/other'}]},200)
 assert row['estado']=='DOI_EDITION_DISCREPANCY' and row['resumen_asignable_a_edicion']=='no'
 # DOI present only in locations is logged, but its abstract cannot be attributed to the requested edition.
 row=reconcile_member(member('','10.1/secondary'),doi_call(),{'results':[{'id':'https://openalex.org/W8','doi':'https://doi.org/10.1/primary','locations':[{'doi':'https://doi.org/10.1/secondary'}],'abstract_inverted_index':{'word':[0]}}]},200)
 assert row['estado']=='DOI_LOCATION_ONLY_NOT_EQUIVALENT' and row['doi_match_kind']=='LOCATION_ONLY'
 assert row['resumen_presente']=='si' and row['resumen_asignable_a_edicion']=='no'
 assert row['doi_respuesta']=='10.1/primary' and row['dois_locations_respuesta']=='10.1/secondary'
 # Two requested DOI filters converging on one work are listed, not deduplicated.
 doi_members=[member('','10.2/primary'),member('','10.2/secondary')]
 converged={'results':[{'id':'https://openalex.org/W10','doi':'https://doi.org/10.2/primary','locations':[{'doi':'https://doi.org/10.2/secondary'}],'abstract_inverted_index':{'word':[0]}}]}
 rows=reconcile_call_members(doi_members,doi_call(),converged,200)
 assert len(rows)==2 and rows[0]['id_openalex_respuesta']==rows[1]['id_openalex_respuesta']=='W10'
 assert all(r['dois_solicitados_convergentes']=='10.2/primary|10.2/secondary' for r in rows)
 assert rows[0]['estado']=='MATCHED' and rows[0]['resumen_asignable_a_edicion']=='si'
 assert rows[1]['estado']=='DOI_LOCATION_ONLY_NOT_EQUIVALENT' and rows[1]['resumen_asignable_a_edicion']=='no'
 # A result matching DOI A must not be mislabeled as an edition mismatch for DOI B.
 rows=reconcile_call_members([member('','10.3/a'),member('','10.3/b')],doi_call(),{'results':[{'id':'https://openalex.org/W11','doi':'https://doi.org/10.3/a','abstract_inverted_index':{'x':[0]}}]},200)
 assert rows[0]['estado']=='MATCHED' and rows[1]['estado']=='MISSING'
 # DOI absent, missing result, and matched work with no abstract remain distinct.
 row=reconcile_member(member('','10.1/expected'),doi_call(),{'results':[{'id':'https://openalex.org/W7'}]},200)
 assert row['estado']=='DOI_ABSENT_IN_RESPONSE'
 row=reconcile_member(member('','10.1/expected'),doi_call(),{'results':[]},200)
 assert row['estado']=='MISSING'
 row=reconcile_member(member('W3'),id_call(),{'results':[{'id':'https://openalex.org/W3','abstract_inverted_index':None}]},200)
 assert row['estado']=='MATCHED_NO_ABSTRACT' and row['resumen_presente']=='no'
 # A 403 is a recorded denial; no retry behavior exists.
 assert reconcile_member(member('W1'),id_call(),None,403)['estado']=='HTTP_403'
 # Limits, delimited values, and URL encoding are checked before any network call.
 expect('101 IDs',lambda:validate_id_batch([f'W{i}' for i in range(101)]))
 assert validate_id_batch([f'W{i}' for i in range(100)])
 doi_filter='doi:10.1/a?x=1&y=2|10.1/b#frag'
 url=get_url({'transport':'DOI_LIST','endpoint':'https://api.openalex.org/works','filter_value':doi_filter,'select':'id,doi,locations'})
 assert '%7C' in url and '%3F' in url and '%26' in url and '%23' in url and 'select=id%2Cdoi%2Clocations' in url
 assert 'locations' in get_url({'transport':'OPENALEX_ID_LIST','endpoint':'https://api.openalex.org/works','filter_value':'ids.openalex:W1|W2','select':'id,doi,locations'})
 expect('delimiter inside DOI',lambda:validate_doi_batch(['10.1/x|broken']))
 expect('duplicate DOI',lambda:validate_doi_batch(['10.1/x','10.1/X']))
 expect('101 DOIs',lambda:get_url({'transport':'DOI_LIST','endpoint':'https://api.openalex.org/works','filter_value':'doi:'+'|'.join(f'10.1/{i}' for i in range(101)),'select':'id,doi'}))
 # No authorization file is present and execution stops before opening a connection.
 assert not authorization_ok(MANIFEST.parent/'NO_AUTHORIZATION_FILE_EXPECTED.json',json.loads(MANIFEST.read_text()))
 proc=subprocess.run([sys.executable,str(pathlib.Path(__file__).with_name('openalex_transport_runner.py')),'--execute'],capture_output=True,text=True)
 assert proc.returncode!=0 and 'No network' in proc.stderr
 return {'ok':True,'fixtures':['merged_ids_two_to_one','doi_primary_discrepancy','location_only_not_equivalent','doi_convergence_primary_plus_location','unreturned_doi_in_or_batch','doi_absent','missing_result','no_abstract','http_403','100_id_limit','url_sensitive_encoding','location_select','authorization_gate'],'network_calls':0}

if __name__=='__main__':print(json.dumps(run_tests(),indent=2))
