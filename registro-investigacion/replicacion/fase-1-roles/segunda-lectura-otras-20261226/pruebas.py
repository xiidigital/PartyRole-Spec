#!/usr/bin/env python3
from pathlib import Path
import csv
import io
import importlib.util
import subprocess

here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("verificar",here/"verificar.py")
v=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
root=here.parents[3]

def rows(blob):
    return v.parse_csv(blob)

def serialize(base, records, fields):
    s=io.StringIO(newline="")
    w=csv.DictWriter(s,fieldnames=fields,lineterminator="\n",extrasaction="ignore")
    w.writerows(records)
    return base+s.getvalue().encode("utf-8")

bp=v.base_blob(v.PILOTO)
bs=v.base_blob(v.FUENTES)
bb=v.base_blob(v.BIB)
cp=(root/v.PILOTO).read_bytes()
cs=(root/v.FUENTES).read_bytes()
cb=(root/v.BIB).read_bytes()
d=v.parse_csv((here/"decisiones.csv").read_bytes())
n=v.parse_csv((here/"otras-nueve.csv").read_bytes())
prior=v.parse_csv((here/"pendientes-previas.csv").read_bytes())
good=v.validate(bp,cp,bs,cs,bb,cb,d,n,prior)
assert good["altas_I"]==3

def reject(label, **kw):
    try:
        v.validate(kw.get("bp",bp),kw.get("cp",cp),kw.get("bs",bs),kw.get("cs",cs),kw.get("bb",bb),kw.get("cb",cb),kw.get("d",d),kw.get("n",n),kw.get("prior",prior))
    except AssertionError:
        print("OK rechazo:",label)
        return
    raise AssertionError("no rechazó control negativo: "+label)

# Sustitución exacta del ID en una fila nueva.
bad=cp.replace(b"W137437123",b"W0000000000",1)
reject("sustitución de identidad",cp=bad)

# Omisión de una de las tres inclusiones.
pilot_records=rows(cp)
fields=list(pilot_records[0].keys())
bad=serialize(bp,pilot_records[-2:],fields)
reject("omisión de alta",cp=bad)

# Cambio de I a E2 manteniendo el prefijo intacto.
pilot_records=rows(cp)
pilot_records[-1]["etapa2"]="E2"
bad=serialize(bp,pilot_records[-3:],fields)
reject("cambio de categoría",cp=bad)

# Sustitución de un ID de fuente.
source_records=rows(cs)
sfields=list(source_records[0].keys())
source_records[-1]["id"]="SRC-0999"
bad=serialize(bs,source_records[-3:],sfields)
reject("sustitución de fuente",cs=bad)

# Regresión del estado del catálogo después de la integración.
source_records=rows(cs)
source_records[-1]["status"]="Propuesta de inclusión, etapa 2"
bad=serialize(bs,source_records[-3:],sfields)
reject("estado de fuente no formalizado",cs=bad)

# Mutación del prefijo histórico.
bad=bytes([bp[0]^1])+cp[1:]
reject("alteración del prefijo",cp=bad)

# Falta de una referencia BibTeX nueva.
bad=cb.replace(b"SRC0268",b"SRC9998")
reject("referencia bibliográfica ausente",cb=bad)

# Cambio de una decisión que debía permanecer P en el corte de nueve.
bad_n=[dict(x) for x in n]
bad_n[0]["decision_en_este_pr"]="I"
reject("promoción no autorizada de candidata OTRAS",n=bad_n)

bad_prior=[dict(x) for x in prior]
bad_prior[0]["decision_en_este_pr"]="I"
reject("promoción de propuesta previa P",prior=bad_prior)

print("OK positivos y 9 controles negativos")
