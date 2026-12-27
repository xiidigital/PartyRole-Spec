"""Alteraciones en memoria, sin escritura en el repositorio."""
from reproducir import data,build,check
from copy import deepcopy

_,original = data()
build(original)
cases = []


def mutate(table,key,value,field,replacement,reason):
    rows = deepcopy(original[table])
    row = next(r for r in rows if r[key]==value)
    row[field] = replacement
    cases.append((table,rows,reason))


cases.append(('saldo',original['saldo'][:-1],'unicidad clave'))
cases.append(('cohorte',original['cohorte'][:-1]+original['cohorte'][:1],'unicidad identidad'))
cases.append(('c291',original['c291'][:-1]+original['c291'][:1],'unicidad piloto'))
cases.append(('rec1',original['rec1'][:1],'unicidad archivo'))
mutate('piloto','id','W3006834538','etapa2','','piloto / cohorte')
mutate('saldo','clave','SRC-002','clave','W2042468128','saldo exacto')
mutate('saldo','clave','SRC-002','estado_414','A','razón')
mutate('saldo','clave','SRC-002','motivo_cientifico_actual','P_RESERVA_EDICION','razones')
mutate('saldo','clave','SRC-002','cierre_acceso_actual','NO_NUEVO_CIERRE_A','gestiones')
mutate('enlaces','identidad_historica','SRC-S-0095','identidad_piloto','W2042468128','enlace de identidad')
mutate('orea','piloto','W2042468128','entrante','TERMINAL','marcadores ajenos')
mutate('c291','piloto','SRC-029','entrante','TERMINAL','antecedentes 289')
mutate('c291','piloto','W2128189640','saliente','LISTA_VACIA','nuevas I')
mutate('rec1','archivo','W3006834538-1.json','estado','PARCIAL','recibo W3006834538')
mutate('delta','W','W3135312249','capa','EXTERNA','delta 14')
for table,rows,expected in cases:
    try:
        build({**original,table:rows})
    except ValueError as exc:
        check(str(exc)==expected, (expected,str(exc)))
    else:
        raise RuntimeError('alteración aceptada '+expected)
print(len(cases),'alteraciones rechazadas por la causa esperada')
