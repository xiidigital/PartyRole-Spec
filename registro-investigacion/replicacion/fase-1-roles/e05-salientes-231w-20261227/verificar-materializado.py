#!/usr/bin/env python3
"""Reproduce el paquete con materialización exacta de los insumos Git, sin red.

No ejecuta capturar.py ni acceso.py como scripts. La custodia es opcional,
local y privada; no se reproduce en este expediente.
"""
import argparse, hashlib, json, pathlib, unittest
import base, cotejar, verificar, pruebas
HERE=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--base',type=pathlib.Path,required=True)
p.add_argument('--custodia',type=pathlib.Path)
a=p.parse_args()
expected=json.loads((HERE/'insumos.json').read_text())
assert expected['base']==base.BASE
root=a.base.resolve()
def materializado(path):
    f=(root/path).resolve()
    assert f.is_relative_to(root) and path in expected['sha256']
    b=f.read_bytes(); h=hashlib.sha256(b).hexdigest()
    assert h==expected['sha256'][path],path
    base.MANIFIESTO[path]=h
    return b.decode('utf-8-sig')
base.blob=cotejar.blob=materializado
base.buscar=lambda: sorted(k for k in expected["sha256"] if k.endswith((".json",".jsonl",".ndjson")) and "\"referenced_works\"" in materializado(k))
adenda=verificar.verificar_adenda(root)
outputs=verificar.reconstruir(a.custodia)
assert base.MANIFIESTO==expected['sha256']
for filename,b in outputs.items():assert (HERE/filename).read_bytes()==b,filename
for line in (HERE/'SHA256SUMS').read_text().splitlines():
    h,filename=line.split('  ',1)
    assert hashlib.sha256((HERE/filename).read_bytes()).hexdigest()==h,filename
suite=unittest.defaultTestLoader.loadTestsFromModule(pruebas)
result=unittest.TextTestRunner(verbosity=0).run(suite)
assert result.wasSuccessful() and result.testsRun==14
print(json.dumps({'resultado':'OK','adenda_403':adenda,'base':base.BASE,'insumos_verificados':len(base.MANIFIESTO),'controles_negativos':result.testsRun,'custodia_privada_verificada':a.custodia is not None,'resumen':json.loads(outputs['resumen.json'])},ensure_ascii=False,sort_keys=True,indent=2))
