# Oracle Fusion y la identidad de una relación con dos sentidos

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#partes-y-relaciones-empresariales) · [Matriz](matriz-contrastes.md#corrección-del-inicio) · [Fuentes](fuentes.csv) · [S-0234–0236](../registro-investigacion/bitacora-busquedas.csv)

## Edición y restricciones

El [índice de Oracle](https://docs.oracle.com/en/cloud/saas/sales/oedms/toc.htm) enlaza tanto la [portada F77850-20 de Oracle Fusion Cloud Customer Experience](https://docs.oracle.com/en/cloud/saas/sales/oedms/index.html) (SRC-0134) como la [tabla HZ_RELATIONSHIPS](https://docs.oracle.com/en/cloud/saas/sales/oedms/hzrelationships-4679.html) (SRC-0020). Corte del 13 de diciembre de 2026. Se fija la revisión documental visible, sin deducir un trimestre de producto ni una versión instalada de estas URL móviles. La lectura web permitió cotejar la tabla. La descarga directa devolvió 403. El [caso de TCA 12.1](renovaciones.md#evidencia-y-límites) corresponde a otra documentación.

| Pasaje de HZ_RELATIONSHIPS | Declaración | Consecuencia para el ensayo |
| --- | --- | --- |
| Details, Primary Key, Columns | En el esquema FUSION, propietario HZ, la clave primaria declarada es RELATIONSHIP_REC_ID. RELATIONSHIP_ID se comparte entre los sentidos F y B de una relación. | Dos filas inversas pueden representar una relación. El recuento de filas no mide renovaciones. |
| Columns | SUBJECT_ID y OBJECT_ID sitúan los extremos. RELATIONSHIP_TYPE identifica el tipo. START_DATE es obligatorio y END_DATE admite ausencia. OBJECT_VERSION_NUMBER se usa para bloqueo optimista. | No se presupone inclusividad del fin. El contador de versión no acredita conservación del historial. |
| Indexes, prefijo HZ_RELATIONSHIPS_ | PK y PK1 son únicos por RELATIONSHIP_REC_ID junto con ORA_SEED_SET1 o SET2 respectivamente. U1 y U11 son únicos por RELATIONSHIP_ID, DIRECTIONAL_FLAG y el correspondiente ORA_SEED_SET1 u ORA_SEED_SET2. | Se distingue la clave de la sección Primary Key del índice homónimo. Los campos de contexto de edición son internos. Se mantienen fijos en la proyección. |
| Indexes, N1–N7 y X01–X20 | Son índices no únicos. N1 y N2 incluyen los extremos. Ninguno de los cuatro índices únicos citados incluye las fechas. | No se obtiene de esos índices una exclusión de solapamientos por par y tipo. |

## Cinco controles

La misma pareja ficticia 1 y 2 mantiene el tipo T. Cada relación simulada tiene una fila F y otra B con extremos invertidos. Enero usa relación 101 y filas 11 y 12. Se reinicia el escenario para cada variante. Los símbolos de tipo y contexto son valores de prueba. Se comprueban exclusivamente tuplas de unicidad con datos presentes.

| Segunda relación o cambio | Colisiones observadas |
| --- | --- |
| Marzo, relación 102 y filas 21 y 22 | Ninguna |
| Inicio el 15 de enero en vez del 1 de marzo, con fin el 31 de marzo | Ninguna, aunque coincide parte de enero |
| Sustituir el inicio de marzo por el día 2 en ambas filas, manteniendo los ID | Ninguna |
| Marzo con filas nuevas y relación 101, repitiendo F y B | U1 y U11 pese a la separación temporal |
| Marzo con relación 102 y números de fila 11 y 12 | Clave primaria, PK y PK1 |

**Interpretación.** Para estas restricciones, separar fechas no evita la colisión de identidad y solapar fechas no la produce por sí solo. La corrección mantiene los ID por construcción. La prueba solo demuestra que las tuplas de clave permanecen iguales. Quedan sin verificar las validaciones de negocio, las operaciones permitidas, la persistencia de los ID, el historial y la respuesta ante concurrencia. La ausencia de colisión no implica aceptación de una escritura en Fusion.

## Reproducción local

Python 3 sin conexión. rec y relacion corresponden a los identificadores de fila y relación. sentido representa DIRECTIONAL_FLAG y s1 y s2 los dos contextos internos. Cada salida enumera las restricciones que encuentran valores repetidos. No se ejecuta SQL ni se utiliza un servicio.

```python
from collections import namedtuple
Fila = namedtuple('Fila', 'rec relacion sentido sujeto objeto tipo inicio fin s1 s2')
def par(rec, relacion, inicio, fin):
    return [Fila(rec, relacion,'F',1,2,'T',inicio,fin,'Y','N'),
            Fila(rec+1, relacion,'B',2,1,'T',inicio,fin,'Y','N')]
def colisiones(filas):
    claves = {
        'primaria': lambda f: f.rec,
        'PK': lambda f: (f.rec,f.s1),
        'PK1': lambda f: (f.rec,f.s2),
        'U1': lambda f: (f.relacion,f.sentido,f.s1),
        'U11': lambda f: (f.relacion,f.sentido,f.s2)}
    return [k for k,valor in claves.items() if len(set(map(valor,filas))) != len(filas)]

enero = par(11,101,'2025-01-01','2025-01-31')
marzo = par(21,102,'2025-03-01','2025-03-31')
for nombre, segundo in [
    ('separados', marzo),
    ('solapados', par(21,102,'2025-01-15','2025-03-31')),
    ('corrección', [f._replace(inicio='2025-03-02') for f in marzo]),
    ('misma relación', par(21,101,'2025-03-01','2025-03-31')),
    ('mismas filas', par(11,102,'2025-03-01','2025-03-31'))]:
    print(nombre, colisiones(enero+segundo))
```
