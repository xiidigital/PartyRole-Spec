#!/usr/bin/env python3
"""Controles sobre transcripción mínima EDGAR; no descarga fuentes."""
import json, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
DATA=HERE/'evidencia-minima.json'

def assess(d):
    docs={x['sequence']:x for x in d['documentos']}
    filing=docs[1]; instrument=docs[2]
    indexed_seq2=(instrument['sequence']==2 and instrument['type']=='EXHIBIT 24' and instrument['filename']=='tm2531523d5_ex24.htm')
    explicit_link=(filing['remarks_reference']=='Exhibit 24')
    target_matches=(filing['url'].rsplit('/',1)[0]==instrument['url'].rsplit('/',1)[0] and indexed_seq2)
    link=bool(explicit_link and target_matches)
    signer=filing['signature_name']
    grantees=instrument['named_grantees']
    signer_count=(signer.count('Jon Gordon')==1)
    schmitz_is_grantee='Mark Schmitz' in grantees
    schmitz_is_signer='Mark Schmitz' in signer
    stripped=dict(filing); stripped['remarks_reference']=''
    stripped_link=bool(stripped['remarks_reference']=='Exhibit 24' and target_matches)
    removal_preserves_signature=(stripped['signature_name']==signer)
    removal_loses_link=not stripped_link
    negative_seq_link=(filing['remarks_reference']=='Exhibit 24' and instrument['sequence']==1 and instrument['type']=='EXHIBIT 24')
    report_date_distinct=(filing['period_of_report']!='2025-12-11' and filing['period_of_report']!=filing['signature_date'])
    checks={
      'index_accession_and_seq2_resolve_exhibit':link,
      'form4_remarks_explicitly_names_exhibit24':explicit_link,
      'signer_recorded_by_form4':signer_count,
      'grantee_does_not_imply_signer':schmitz_is_grantee and not schmitz_is_signer,
      'removing_reference_preserves_signature':removal_preserves_signature,
      'removing_reference_loses_instrument_link':removal_loses_link,
      'wrong_sequence_does_not_resolve':not negative_seq_link,
      'report_period_is_not_instrument_or_signature_date':report_date_distinct,
    }
    if not all(checks.values()): raise ValueError(checks)
    return {
      'resultado':'PASS',
      'unidad':'documentos EDGAR identificados por accession y secuencia; asignación no recibe ID global',
      'evidencia':'transcripción factual mínima cotejada en índice, Form 4 seq1 y Exhibit 24 seq2',
      'checks':checks,
      'datos_transcritos':{
        'accession':d['accession'],
        'instrumento':{'seq':2,'type':instrument['type'],'fecha':instrument['dated'],'beneficiarios':grantees},
        'form4':{'seq':1,'periodo_reporte':filing['period_of_report'],'firmante':signer,'fecha_firma':filing['signature_date'],'referencia':filing['remarks_reference']}
      },
      'limites':['No identifica quién transmitió materialmente la presentación.','No establece revocación, legalidad ni alcance jurídico fuera de lo que los documentos declaran.','No trata la inclusión en Exhibit 24 como firma del acto observado.','No interpreta el 9 de diciembre como fecha de instrumento o firma.','El código valida una transcripción manual; no extrae ni valida los documentos fuente.'],
      'fuentes_hashes':d['hashes']
    }

def main():
    data=json.loads(DATA.read_text(encoding='utf-8'))
    result=json.dumps(assess(data),ensure_ascii=False,sort_keys=True,indent=2)+'\n'
    if '--check' in sys.argv:
        for name in ('resultado.json','repeticion.json'):
            if (HERE/name).read_bytes()!=result.encode('utf-8'):
                raise SystemExit(f'diffiere byte a byte: {name}')
    sys.stdout.buffer.write(result.encode('utf-8'))
if __name__=='__main__': main()
