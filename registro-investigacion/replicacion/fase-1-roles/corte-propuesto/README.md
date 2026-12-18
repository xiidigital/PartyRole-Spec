# Propuesta de corte finito para evaluar E-08

**Estado:** propuesta reproducible, no decisión final de corpus. **Issue:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). **Base:** `main` en `ec0f4defc5d4ab12bf832d63f8583000c099e40a` (18 de diciembre de 2026). Este paquete transforma en una tabla verificable la pauta ya acordada en el comentario [#131, 7826196564](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7826196564); no vuelve a buscar, leer o adjudicar fuentes.

## Qué permite evaluar este corte

Un conjunto mínimo de **7 obras identificadas en 8 filas de proveedor** basta para probar si la regla propuesta distingue soporte técnico, exclusión sustentada en contenido y comparación contextual:

- **4 obras / 5 filas** con lectura técnica completa ya registrada en el piloto: Loebe (DOI `10.3233/APO-2007-031`), Boella y van der Torre (`10.1007/s10506-007-9030-8`), Calafiore et al. (`10.4230/LIPIcs.COSIT.2017.6`) y Asuquo y Usip (`10.25046/aj030235`). Las ediciones, localizadores, mecanismos y preguntas RQ reproducen las fichas del piloto; Boella se leyó en manuscrito de autor de 2005, no se equipara sin cotejo con la edición de 2007.
- **2 obras / 2 filas** de S-0268 tienen exclusión de contenido registrada: el estudio de concepciones de rol de la UE (SRC-0178) y el texto sobre diseño y estereotipos de género. La decisión se apoya en el contenido anotado, no en una palabra del título.
- **1 obra / 1 fila** de S-0269 es contraste contextual (Miyata, DOI `10.5281/zenodo.21926791`); no acredita una asignación Party–Role formal.

El conjunto sirve para evaluar esta regla de clasificación; **no basta para decidir E-08 ni cierra fase 1**. RQ-04 solo queda representada por un trabajo en el grupo mínimo, y el corte no aporta un vínculo causal observado entre asignación identificada y acto real.

## Inventario de las 300 filas recuperadas

`clasificacion-300-filas.csv` conserva cada fila de proveedor con ID/DOI, decisión histórica E-05, decisión histórica S-0268, estado E-08 sin cambio, método de cruce, nivel de lectura, localizador y trazabilidad. La categoría es una propuesta de evaluación, no reemplaza el estado histórico.

| Categoría propuesta | Filas | Obras identificadas / límite |
|---|---:|---|
| Soporte técnico previo, no adjudicado | 5 | 4 DOI exactos; lectura ya registrada, sin nueva adjudicación |
| Antecedente no directo | 4 | 3 unidades: Natanson, Trubina y la fila Masolo que duplica SRC-0002 |
| Ambiguo: antecedente piloto sin contenido cotejado | 3 | 2 DOI: Fales aparece dos veces con el mismo DOI; Witt solo tiene título/localizador del piloto, sin páginas cotejadas |
| Seguimiento preexistente | 3 | Filas de #139 y #137; no se reabren ni duplican sus hilos |
| Comparador formal pendiente | 2 | OCS y KIMAS en S-0268; permanecen fuera del corpus activo |
| Contexto no directo | 1 | Miyata / S-0269 |
| Exclusión con fundamento de contenido registrado | 2 | Dos registros S-0268; se conserva el historial y la justificación |
| Ambiguo en espera | 280 | Saldo E-08: 248 registros DOI (247 DOI distintos) y 32 sin DOI |
| **Total** | **300** | 267 residuales + 33 S-0268 |

La tabla completa separa filas de proveedor y obras: 300 filas incluyen 267 registros con DOI, 263 valores DOI distintos, cuatro filas adicionales por DOI repetido y 33 filas sin DOI; la falta de DOI no crea una obra única. El inventario resumido `fuentes-corte.csv` tiene 17 filas para 15 unidades DOI/registro no ambiguas. Por separado, las 283 filas en espera propuestas suman 251 registros DOI (249 DOI distintos) y 32 sin DOI: las 280 filas ambiguas del cruce E-08 (248 registros DOI, 247 DOI distintos y 32 sin DOI) más tres filas de Fales/Witt sin contenido cotejado. Fales y Witt mantienen exactamente sus disposiciones históricas E-08; aquí se proponen en espera por insuficiencia de contenido, no se excluyen por título.

El control del cruce conserva 12 enlaces exactos en la capa residual y 1 en S-0268. Witt 2023, W4381888725, retiene el cruce exacto y lectura dirigida en pp. 12–16, 40–44 y 119–122 mientras continúa `ambiguo_en_espera`. Witt 2020, W3012288473, es otra obra sin lectura completa; W4402326894 es una coincidencia de título sin ID/DOI exacto. Ninguna de esas dos filas hereda la lectura de Witt 2023.

La capa S-0268 permanece en los estados registrados: 26 `ambiguo_en_espera`, 2 `ambiguo_sin_doi`, 2 `comparador_formal_candidato`, 1 `solo_contexto` y 2 `excluido_directo`. Los estados residuales de #139/#137, las exportaciones y las decisiones E-05 tampoco se modifican.

## Denominadores y límites de parada

Las 300 filas corresponden a 100 OpenAlex p. 1, 100 OpenAlex p. 2 y 100 Crossref p. 1. El cruce histórico retiene 29 pertinentes, 110 dudosas y 161 ajenas. Las exportaciones E-05 conservan sus hashes en `registro-investigacion/replicacion/fase-1-roles/SHA256SUMS`:

- OpenAlex p. 1: `59e0c5445ee57260271019c630082b9b5b44ef2597368c8bdf6a5e62d132c5bd`.
- OpenAlex p. 2: `2096e60e88aaa4e437a95f7acb40b25f95b7ed95545721d434e505920f5df45a`.
- Crossref p. 1: `d0b79f99789c3153f520a488f74613c78e6cf21765b561a65ad27b5fb2f5a06e`.

Se conserva la parada E-05: OpenAlex 200/270 registros declarados, 70 no recorridos; Crossref se detuvo tras 7/100. No se reanudan consultas. Esta propuesta no ratifica E-06 ni decide E-08; el conteo de proveedores o el total declarado no equivale a un corpus exhaustivo.

Este bloque describe solo la cadena literal registrada para este lote en dos índices. No generaliza la parada a las once cadenas de tres líneas del protocolo ni afirma que todo el plan de consultas esté agotado; esa distinción ya quedó consignada en el control independiente de #76.

## Reproducción offline

Requiere Python 3 estándar. Desde la raíz del repositorio, el verificador comprueba los SHA de las tres entradas E-08, los denominadores, la clasificación de 300 filas y las dos salidas versionadas sin regenerarlas ni modificarlas:

```sh
p=registro-investigacion/replicacion/fase-1-roles/corte-propuesto
python3 "$p/verificar_corte.py" > /tmp/corte-propuesto.json
cmp /tmp/corte-propuesto.json "$p/resultado.json"
python3 "$p/verificar_corte.py" > /tmp/corte-propuesto-2.json
cmp /tmp/corte-propuesto-2.json "$p/repeticion.json"
cmp /tmp/corte-propuesto.json /tmp/corte-propuesto-2.json
sha256sum -c "$p/SHA256SUMS"
```

La generación explícita va a rutas temporales nuevas, no a los archivos versionados:

```sh
python3 "$p/verificar_corte.py" \
  --export-csv /tmp/fuentes-corte.csv \
  --export-clasificacion /tmp/clasificacion-300-filas.csv
cmp /tmp/fuentes-corte.csv "$p/fuentes-corte.csv"
cmp /tmp/clasificacion-300-filas.csv "$p/clasificacion-300-filas.csv"
```

El manifiesto cubre los archivos de salida y las entradas E-08 y exportaciones E-05 indicadas. `verificar_corte.py` solo lee esas fuentes versionadas y escribe únicamente los destinos que se pasan con `--export-*`.

## Qué falta para decidir salida de fase 1

1. Acordar o rechazar E-08 en el espacio de protocolo correspondiente; este corte no adjudica ninguna entrada ambigua.
2. Resolver los criterios de cierre existentes en #3/F-0001, #8 y #29. No basta volver a contar metadatos: hace falta la reconciliación de ocurrencias/citas de #3 y el límite de evidencia registrado en cada issue.
3. Revisar de forma dirigida los dos comparadores OCS/KIMAS y los seguimientos existentes sin reanudar E-05 ni duplicar sus hilos.
4. Evaluar si cuatro obras de soporte —con solo una para RQ-04 en el conjunto mínimo— alcanzan el criterio científico acordado; el tamaño de muestra por sí solo no prueba suficiencia.

```mermaid
flowchart TD
  A[300 filas históricas: 267 + 33 S-0268] --> B{Propuesta de clasificación por ID, DOI, estado y contenido ya registrado}
  B --> C[4 obras de soporte técnico: no adjudicadas]
  B --> D[2 exclusiones con fundamento de contenido]
  B --> E[1 comparación contextual: no directa]
  B --> F[Antecedentes parciales/dirigidos y seguimientos existentes]
  B --> G[283 filas en espera; incluye 2 obras piloto sin contenido cotejado]
  C --> H[Conjunto mínimo de 7 obras / 8 filas para evaluar la regla]
  D --> H
  E --> H
  H --> I[No ratifica E-08 ni cierra fase 1]
```
