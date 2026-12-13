# OneRoster y el intervalo entre matrículas

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#dos-episodios) · [Fuentes](fuentes.csv) · [S-0220 y S-0221](../registro-investigacion/bitacora-busquedas.csv)

## Dos niveles de participación

[SRC-0128 · modelo Rostering 1.2](https://www.imsglobal.org/sites/default/files/spec/oneroster/v1p2/rostering-informationmodel/OneRosterv1p2RosteringService_InfoModelv1p0.html), final, documento 1.0 del 19 de septiembre de 2022. [SRC-0129 · CSV Binding 1.2.1](https://www.imsglobal.org/spec/oneroster/v1p2/bind/csv/), final, documento 5 del 22 de agosto de 2023. Los números del documento y del estándar tienen alcances distintos.

| Unidad | Localizador y evidencia | Aplicación al caso |
| --- | --- | --- |
| Usuario | CSV §3.22, users.csv. sourcedId identifica el usuario. | U permanece fijo. Representa a la misma persona por construcción del ejemplo. |
| Rol organizativo | Modelo §6.1.22, Role bajo User. CSV §3.18, roles.csv. Cada fila tiene sourcedId propio y referencias userSourcedId y orgSourcedId. roleType distingue principal y secundario. | El modelo §6.1.22.1 requiere exactamente un principal por organización para el usuario. Se conserva R0 y se varía el rol secundario student. |
| Matrícula | Modelo §6.1.14, Enrollment. CSV §3.9, enrollments.csv. sourcedId identifica la matrícula. userSourcedId, schoolSourcedId y classSourcedId identifican usuario, organización escolar y clase. | E1 y E2 comparten U, S y C. Su role es student. El campo primary se aplica a docentes de la clase. No referencia el rol principal organizativo. |

En ambos niveles beginDate incluye el día de inicio y endDate excluye el día final. Son opcionales (modelo §§6.1.14.6–7 y 6.1.22.5–6, CSV §§3.9 y 3.18). Las fechas de matrícula deben ajustarse a la sesión académica de la clase. El ensayo usa fechas completas y evita los extremos de la sesión. No interpreta fechas ausentes ni usa dateLastModified como fecha de vigencia.

## Dos episodios

La clase C de la escuela S pertenece a una sesión del 1 de enero al 30 de junio de 2025. U tiene un único rol principal aide en S en los datos del ensayo. Se mantienen dos matrículas student en C. La primera comienza el 10 de enero y excluye el 1 de febrero. La segunda comienza el 1 de marzo y excluye el 1 de abril.

| Filas activas observadas | 10 ene | 31 ene | 1 feb | 15 feb | 1 mar | 1 abr |
| --- | --- | --- | --- | --- | --- | --- |
| Matrículas E1 y E2 en ambas variantes | 1 | 1 | 0 | 0 | 1 | 0 |
| Variante A, student en S con R1 y R2 | 1 | 1 | 0 | 0 | 1 | 0 |
| Variante B, student en S con R1 continuo | 1 | 1 | 1 | 1 | 1 | 0 |

**Inferencia del proyecto.** El 15 de febrero las dos variantes dan la misma respuesta para C y respuestas distintas para S. La matrícula no tiene una referencia directa al sourcedId de roles.csv. Cruzar por usuario, escuela y etiqueta de rol no basta para decidir la continuidad del rol organizativo. Tampoco se acredita una baja real por ausencia de filas.

## Reproducción local

Python 3, biblioteca estándar. Proyecciones CSV ficticias con alias breves para los identificadores. Se cuentan solo las filas student. El control de referencia usa los únicos destinos del ejemplo. Las cuatro ejecuciones de control sobre matrículas dieron, en orden, OK, ID repetido, referencia sin destino y periodo fuera de sesión. Se exige localmente duración positiva. No se validó un paquete completo, el formato de los GUID, la admisión de reingresos por un proveedor ni la identidad legal. No es una prueba de certificación.

```python
from csv import DictReader
from datetime import date
from io import StringIO

def filas(texto):
    return list(DictReader(StringIO(texto)))

roles = filas("""sourcedId,userSourcedId,orgSourcedId,role,roleType,beginDate,endDate
R1,U,S,student,secondary,2025-01-10,2025-02-01
R2,U,S,student,secondary,2025-03-01,2025-04-01""")
matriculas = filas("""sourcedId,userSourcedId,schoolSourcedId,classSourcedId,role,beginDate,endDate
E1,U,S,C,student,2025-01-10,2025-02-01
E2,U,S,C,student,2025-03-01,2025-04-01""")
continuo = [dict(roles[0], endDate='2025-04-01')]
principal = dict(continuo[0], sourcedId="R0", role="aide", roleType="primary")
for variante in (roles, continuo):
    assert sum(f["roleType"]=="primary" for f in [principal]+variante)==1
fecha = date.fromisoformat
dias = ['01-10','01-31','02-01','02-15','03-01','04-01']

def activos(datos):
    return [sum(fecha(f['beginDate']) <= fecha('2025-'+d) < fecha(f['endDate'])
                for f in datos) for d in dias]

def control(datos):
    if len({f['sourcedId'] for f in datos}) != len(datos):
        return 'ID repetido'
    for f in datos:
        if f['userSourcedId'] != 'U' or f['schoolSourcedId'] != 'S' or f['classSourcedId'] != 'C':
            return 'referencia sin destino'
        if not fecha('2025-01-01') <= fecha(f['beginDate']) < fecha(f['endDate']) < fecha('2025-06-30'):
            return 'revisar periodo'
    return 'OK'

print(activos(roles), activos(continuo), activos(matriculas))
for cambio in ({}, {'sourcedId':'E1'}, {'classSourcedId':'X'}, {'endDate':'2025-07-01'}):
    print(control([matriculas[0], dict(matriculas[1], **cambio)]))
```
