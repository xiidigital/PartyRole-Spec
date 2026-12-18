#!/usr/bin/env python3
"""Rebuild outputs twice from isolated clean copies; compare output bytes."""
import hashlib, json, shutil, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUTPUTS=['decisiones_titulo.csv','resumen_paginas.csv','deduplicacion_trazable.csv','summary.json']
results=[]
with tempfile.TemporaryDirectory(prefix='role-modeling-repro-') as tmp:
    base=Path(tmp)
    for run in (1,2):
        d=base/f'run{run}'; d.mkdir()
        for p in ROOT.iterdir():
            if p.is_file() and p.name not in OUTPUTS and p.name not in ('reproduction_trace.json','SHA256SUMS'):
                shutil.copy2(p,d/p.name)
        subprocess.run(['python3','screen_pages.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
        subprocess.run(['python3','verify_package.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
        results.append({name:hashlib.sha256((d/name).read_bytes()).hexdigest() for name in OUTPUTS})
identical=results[0]==results[1]
trace={'method':'two isolated temporary copies; regenerate and verify without overwriting package reference outputs','outputs':results,'byte_identical':identical}
(ROOT/'reproduction_trace.json').write_text(json.dumps(trace,indent=2)+'\n',encoding='utf-8')
if not identical: raise SystemExit('reproduce_twice: FAIL')
print('reproduce_twice: PASS; generated outputs byte-identical in two clean temporary copies')
