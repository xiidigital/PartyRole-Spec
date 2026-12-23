#!/usr/bin/env python3
"""Prueba orden/idempotencia de la reproducción histórica #247 y del lote #252."""
from __future__ import annotations
import hashlib, pathlib, subprocess, sys

PKG=pathlib.Path(__file__).resolve().parent
ROOT=PKG.parents[3]
PILOT=ROOT/'registro-investigacion/piloto.csv'
HIST=ROOT/'registro-investigacion/replicacion/fase-1-roles/formalizacion-e05-247-20261222'
BUILD=PKG/'construir.py'
VERIFY=PKG/'verificar.py'
FORMALIZE=HIST/'formalizar.py'
HIST_VERIFY=HIST/'verificar_formalizacion.py'

def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()

def run(script: pathlib.Path, *args: str) -> None:
    subprocess.run([sys.executable,str(script),*args],cwd=ROOT,check=True)

def same(raw: bytes, where: str) -> None:
    current=PILOT.read_bytes()
    if current!=raw:
        raise SystemExit(f'FALLO: {where} alteró piloto.csv ({digest(raw)} → {digest(current)})')

def sequence(items: list[tuple[pathlib.Path,tuple[str,...],str]], expected: bytes) -> None:
    for script,args,label in items:
        run(script,*args)
        same(expected,label)
        if script==FORMALIZE:
            run(HIST_VERIFY,'--controles-negativos')
            same(expected,'verificación histórica #247')
        elif script==BUILD:
            run(VERIFY)
            same(expected,'verificación #252')

def main() -> None:
    expected=PILOT.read_bytes()
    if digest(expected)!=(PKG/'PILOTO_SHA256.txt').read_text(encoding='utf-8').split()[0]:
        raise SystemExit('FALLO: el instrumento inicial no coincide con la huella de 377 filas')
    if sum(1 for _ in expected.splitlines())<378:
        raise SystemExit('FALLO: piloto inicial truncado')
    historical=(FORMALIZE,(), 'reproducción histórica #247')
    current=(BUILD,(), 'reconstrucción aditiva #252')
    sequence([historical,current,historical,current],expected)
    sequence([current,historical,current,historical],expected)
    print(f'OK: 2 ciclos en orden #247→#252 y 2 inversos #252→#247; piloto.csv invariable ({digest(expected)})')

if __name__=='__main__': main()
