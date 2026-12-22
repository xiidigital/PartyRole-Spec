# Salientes de las 30 I · conciliación offline

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#207](https://github.com/xiidigital/PartyRole-Spec/pull/207). **Corte fijado:** `a7fdf6257aa3410bf8c3217aab93740993736a50` (integración de avance PR-12). Revisé y concilié únicamente las trazas versionadas de ese corte; no hubo llamadas externas ni cambios a #207, E-05 o selección.

## Resultado verificable

`registro-investigacion/piloto.csv` en ese commit contiene 30 filas `etapa2=I` únicas. Las trazas salientes de ese corte se reconcilian así:

| Estado por origen | N | Evidencia y alcance |
|---|---:|---|
| Tres semillas históricas con cotejo delimitado | 3 | [#207 / `02-bibliografia/rastreo-semillas.md`](https://github.com/xiidigital/PartyRole-Spec/blob/a7fdf6257aa3410bf8c3217aab93740993736a50/02-bibliografia/rastreo-semillas.md#L7-L30): 15 menciones en pasajes definidos y 14 obras citadas. No repetí el cotejo ni lo convierto en afirmación de agotamiento de las bibliografías completas. |
| Otros diez orígenes con arista documental ya cotejada | 10 | Tres I históricas (`W2121939662`, `W2099405401`, `W2760571717`), dos altas R3 (`W4404868183`, `W7134900205`) y cinco altas R4. Hay 13 pares adicionales en `referencias-dirigidas.csv`; uno de los siete pares R3/R4 del mapa procede de `W3135634956`, ya contado entre las tres semillas. |
| Origen con comprobación negativa parcial | 1 | `W2804814898`: se compararon 27 referencias solo contra las tres semillas históricas y no hubo coincidencia. No es un cero de salientes general. |
| Sin traza saliente en los artefactos locales del corte | 16 | `cohorte-30i.csv` identifica cada I. Para ninguna se halló en las trazas revisadas una lista de referencias cotejada que permita cerrar su salida. Los recibos R5 entrantes quedan expresamente fuera. |

Los 13 pares adicionales se dividen en siete del [mapa de dependencias, sección 3](https://github.com/xiidigital/PartyRole-Spec/blob/a7fdf6257aa3410bf8c3217aab93740993736a50/registro-investigacion/replicacion/fase-1-roles/mapa-de-dependencias-cierre-20261219.md#L140-L179) y seis del [cotejo de cinco altas R4](https://github.com/xiidigital/PartyRole-Spec/blob/a7fdf6257aa3410bf8c3217aab93740993736a50/registro-investigacion/replicacion/fase-1-roles/adjudicacion-cohorte-15-20261220/cotejo-saliente-cinco-altas-r4.md#L3-L14). En el segundo, el locator `semilla:página:ordinal` solo ayuda a localizar la obra en la captura; la prueba de dirección `citante → citado` es la referencia bibliográfica/cita identificada en el texto, no el recibo entrante.

`W3135634956` → `W7250647378` está confirmado en la bibliografía editorial, pero su función en el cuerpo no se localizó. `W4404868183` → `W7250647378` tiene una cita agrupada con otras fuentes; el propio registro limita la atribución. `W7134900205` menciona dos veces `Ste00` en el cuerpo, lo que se conserva como una relación de obra. Las discrepancias de año/paginación de `W2099405401`, `W3199651620` y `W2160536524` permanecen visibles en la matriz. El DOI `10.1007/s10506-007-9030-8` identifica a la obra origen `W2099405401` (Boella y van der Torre), según `02-bibliografia/pases-piloto.md`; no identifica al destino Masolo. El localizador bibliográfico de la fila `W2099405401 → W7250647378` se corrige para señalar la cita a Masolo et al. 2004 en §3, p. 5 del manuscrito. La traza disponible no conserva el número de esa entrada.

El inventario saliente previo de seis fuentes (`salientes-inventario-20261221.csv`) conserva 36 coincidencias exactas y una por familia/antecedente, pero sus seis **orígenes** no son miembros de estas 30 I. No sumé sus destinos a este corte ni repetí sus bibliografías. Tampoco usé coincidencias entrantes de las 30 I para inferir flechas salientes.

## Límite y dato mínimo pendiente

Las 13 relaciones adicionales acreditan referencias concretas, no que se haya revisado cada referencia de las diez obras de origen. #207 cubre el alcance delimitado de tres semillas. Por tanto, la salida saliente de las 30 I no queda cerrada como una ronda completa. Para las 16 sin traza, el mínimo útil es la sección de referencias de la **edición exacta que quedó como I**, con título/versión, paginación impresa y claves bibliográficas legibles; si no existe extracción, basta esa porción del texto en un archivo accesible localmente. Para las diez I con aristas parciales, hace falta la lista completa de referencias de la misma edición antes de poder declarar exhaustividad. No se requiere repetir las seis bibliografías ya cotejadas ni nuevas consultas a índices.

El protocolo distingue este rastreo de las citas entrantes y exige citas salientes/entrantes de las obras elegibles antes de completar la ronda. El balance no afirma cierre E-05 ni cierre de fase 1.

## Reproducción

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles/salientes-30i-20261221
python3 "$p/verificar.py" . > /tmp/salientes-30i-1.json
python3 "$p/verificar.py" . > /tmp/salientes-30i-2.json
cmp /tmp/salientes-30i-1.json /tmp/salientes-30i-2.json
(cd "$p" && sha256sum -c SHA256SUMS)
```

El verificador solo lee el commit Git fijado y los dos CSV de esta nota. Comprueba identidad del commit/base, las 30 I, la igualdad del conjunto canónico de 13 pares CSV frente a mapa+R4, las 15 menciones/14 obras del inventario #207, el cotejo previo de 36 exactas + 1 familia fuera de la cohorte, los estados por origen y negativos de omisión, duplicación y sustitución. El negativo sustituye `W4404868183 → W7250647378` por `W4404868183 → W2038429440` manteniendo 13 filas y pares crudos únicos; ahora se rechaza por divergencia semántica. No escribe en el checkout. La salida repetida idéntica está en [`resultado.json`](resultado.json); `SHA256SUMS` fija los cuatro insumos y esa salida. La prueba es offline y no se presenta como CI.
