# Adjudicación E-05 por cohorte: 907 identidades

Seguimiento de [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [PR #247](https://github.com/xiidigital/PartyRole-Spec/pull/247). Las diez tablas de dictámenes originales siguen preservadas como capa propuesta. La nueva adjudicación está en `adjudicacion-final.csv`; no modifica `piloto.csv` ni las tablas fuente.

## Capa propuesta recibida

Corte original: 907 claves únicas y 975 apariciones; 238 E1, 8 E2, 20 I, 604 P y 37 D. La tabla tiene exactamente diez columnas y cada fila concilia con `cohortes.csv`.

| Cohorte | Capa | Identidades | Apariciones | E1 | E1 etapa 2 | E2 | I | P | D |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `P001-071.csv` | P | 71 | 132 | 13 | 0 | 0 | 0 | 58 | 0 |
| `P072-142.csv` | P | 71 | 71 | 16 | 0 | 0 | 1 | 54 | 0 |
| `P143-242.csv` | P | 100 | 100 | 8 | 0 | 0 | 0 | 92 | 0 |
| `P243-342.csv` | P | 100 | 100 | 26 | 0 | 1 | 5 | 68 | 0 |
| `P343-442.csv` | P | 100 | 100 | 27 | 0 | 6 | 2 | 65 | 0 |
| `P443-542.csv` | P | 100 | 100 | 30 | 0 | 0 | 2 | 68 | 0 |
| `P543-642.csv` | P | 100 | 100 | 33 | 0 | 0 | 4 | 63 | 0 |
| `P643-742.csv` | P | 100 | 100 | 39 | 2 | 0 | 4 | 57 | 0 |
| `P743-842.csv` | P | 100 | 100 | 27 | 0 | 1 | 2 | 70 | 0 |
| `D065.csv` | D | 65 | 72 | 19 | 0 | 0 | 0 | 9 | 37 |
| **Total** | **P/D** | **907** | **975** | **238** | **2** | **8** | **20** | **604** | **37** |

Las dos E1 de etapa 2 son SRC-S-0922 y SRC-S-0987 en P643–742. `estado_base` conserva el estado de #245; la capa P/D indica la cohorte de revisión.

## Adjudicación por identidad

La segunda lectura ofrece 194 confirmaciones de exclusión: 188 E1 y 6 E2. Se aceptan solo cuando la fila exacta aporta motivo y localizador que acreditan objeto/tipo ajeno o falta de estructura inspeccionable. Las otras 52 se retienen: vuelven a P según su estado base en 48 casos y a D en 4. No se cambia la categoría por falta de acceso.

De las 20 propuestas I, seis se confirman con la huella ya consignada (SRC-S-0624, 0901, 0931, 0990, 0995 y 0996). SRC-S-0217 se añade como séptima I: el PDF LIPIcs exacto confirma DOI, autores, edición COSIT 2017 y licencia CC-BY; la copia se conserva con atribución. Las otras nueve I elegibles por texto permanecen P porque no se puede conservar una copia con derechos verificables. Las cuatro P para rectificación siguen P. Para SRC-S-0909 se verificó la copia autoral exacta, fecha y hash, pero el propio PDF indica “Not for redistribution”; se registra la huella consultada y no se archiva.

El saldo de la capa adjudicada es 188 E1, 6 E2, 7 I, 665 P y 41 D (907 en total). Es una decisión de cribado por fila; no constituye selección formal del corpus ni cambia `piloto.csv`.

## Fuentes exactas y duplicados

`verificaciones-fuentes.csv` documenta los diez PDF obtenidos desde enlaces exactos ya registrados: respuesta, tipo, tamaño, SHA-256, identidad/edición visible y derechos. Solo la fuente CC-BY de SRC-S-0217 se preserva bajo `fuentes/`; las copias con copyright restrictivo o sin licencia de redistribución no se añaden al repositorio. `i-propuestas-localizadas.csv` distingue SHA de archivo y SHA de resumen.

Se compararon los IDs y las cadenas DOI de las 907 identidades con los IDs y campos de `piloto.csv`, que contiene los registros activos del piloto: no hay coincidencias exactas para las siete I finales. El verificador recalcula y exige cero duplicados exactos.

## Reproducción

Desde la raíz:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/adjudicar.py
python3 registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/verificar.py --controles-negativos
(cd registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222 && sha256sum -c SHA256SUMS)
```

El verificador compara las 907 claves con #245 por grupo exacto, ID, DOI, apariciones y estado base; valida saldos por cohorte, revisiones y la adjudicación final. Rechaza sustitución de ID/DOI, duplicación, omisión, cambio de categoría y apariciones incorrectas tanto en la capa propuesta como en la adjudicada. Las revisiones y archivos quedan fijados en `SHA256SUMS`.

No hubo nuevas búsquedas temáticas, citas ni consultas Scopus. #247 queda abierto a revisión del head actualizado; no se fusiona sin autorización específica posterior.
