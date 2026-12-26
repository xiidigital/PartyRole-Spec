# Cruce completo de `referenced_works` contra claves archivadas

Adenda offline al censo de 198 I. Corrige el alcance del primer cruce de 20 aristas del ZIP base: aquel cruce solo usó W/alias mapeados directamente a I/P y omitió destinos P enlazados por el inventario/semántica histórica. Este cruce usa la matriz de W completa contra las anclas archivadas, no cambia el corte de 198 I. Sin consultas nuevas. Parte de las 28 listas fuente deduplicadas por identidad del paquete; cuenta las 1.300 referencias y los 1.241 W únicos. No añade entradas al denominador de 2.346.

## Resultado por estado vigente

| Cruce exacto | W destino únicos | Apariciones en listas |
|---|---:|---:|
| P actual | 23 | 27 |
| I actual | 7 | 20 |
| E1 / E2 / D / A actuales | 0 | 0 |
| Sin alias exacto suficiente en anclas archivadas | 1.211 | 1.253 |
| Alias exactos en conflicto | 0 | 0 |
| **Total** | **1.241** | **1.300** |

Los 30 W mapeados producen 47 apariciones dirigidas (23 destinos P con 27 apariciones y 7 destinos I con 20 apariciones); sus estados vigentes son P o I. En el corte histórico, **26 claves / 30 apariciones** están en la disposición de 1.791 pendientes y **4 claves / 17 apariciones** aparecen como definitivas I en el snapshot histórico de piloto de 326 filas. De las 26 pendientes históricas, hoy 23 están P (27 apariciones) y tres están I (tres apariciones). Las tres transiciones se ven en las listas como `W3024064975 → W2338556835` (alias canónico actual SRC-S-1032), `W7135599665 → W4379801496`, y `W7239473325 → W7239627625`. Las referencias son aristas de metadata; no causaron ni reemplazan las decisiones de selección.

El enlace `W2338556835 → SRC-S-1032` está respaldado por ID OpenAlex exacto en inventario/semántica y por DOI exacto `10.4000/estetica.629`, que enlaza el alias de catálogo SRC-0232 con SRC-S-1032. `W4379801496` y SRC-0254 se concilian por DOI exacto `10.1007/978-3-031-34560-9_16`. El script preserva la evidencia de alias y no decide equivalencias por parecido de título.

## Límite de cobertura histórica

El manifiesto de `disposicion-saldo-historico-1791-20261224` fija un universo de 2.346, con 1.969 entradas de inventario y un piloto congelado de 568 filas. El hash del inventario conservado coincide con su ancla Git. El blob exacto esperado para las 568 filas del piloto (`a7a5369a95c78b47ab14dc11ddc3f26adcfc6010`) no está disponible en este snapshot; el piloto actual es posterior y no coincide con esa huella. El snapshot histórico de 326 filas sí está archivado y sirve para las cuatro claves definitivas encontradas.

Por ello, `UNMATCHED_NO_EXACT_ALIAS` significa que no hallé una coincidencia W/DOI exacta en los anclajes locales usados; **no** prueba que esas 1.211 obras estén fuera del universo 2.346 ni que no se hayan citado. Su estado histórico/actual queda sin asignar en esta adenda. No hay falsos ceros ni clasificación por título. La tabla conserva cada W con su número de apariciones, I fuentes que lo citan, clave conciliada si existe, estado y base del cruce.

## Reproducción

Desde cualquier ruta al checkout/snapshot:

```sh
python3 -B build_full_intersection.py --snapshot-dir /ruta/al/snapshot
python3 -B verify.py --snapshot-dir /ruta/al/snapshot
sha256sum -c SHA256SUMS
```

El argumento debe apuntar a la raíz con `registro-investigacion/` y `02-bibliografia/`. `full-intersection-w1241.csv` y `full-intersection-summary.json` son la adenda completa. `inputs-sha256.json` ancla cada archivo de entrada, incluido el inventario, disposición, snapshot piloto disponible, metadata y manifiestos; el ZIP de transferencia no incluye los JSON crudos ni texto fuente. El verificador coteja suma de apariciones, W únicos, categorías, filas pendientes y definitivas, los alias DOI indicados, ausencia de alias ambiguos y que los no conciliados no reciban estado por inferencia.
