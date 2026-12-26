# Cotejo bibliográfico de SRC-0298 y SRC-0300

**Fuentes inspeccionadas:** SRC-0298, *Malfunctioning Artifacts: A Step Towards a Realizable-Centered Unifying Account* (W7239690225), y SRC-0300, *Using LLMs to Develop Legal Rule Ontologies for Compliance Checking* (W7213994258). Los originales se leyeron desde sus rutas `ref/pub/` en el corte `3216065e3304241f4d1c43ae3d82985fe0a4ccc7`. Sus SHA-256 son `6bd8dadda297052dae70d84149a81578f4bfd87b6cef3142aef4aab9be358a03` y `3bc3124a5b39562038dccf0dd6aa5adc444366d8b9251897e41998884148a23a`.

## Denominadores y extracción

- **SRC-0298:** 34 entradas numeradas, PDF pp. 13–14; no imprime DOI en esas entradas. La ref. 7 incluye una URL de tesis. La ref. 11 termina en “forthcoming”: la identidad bibliográfica se conserva, pero la edición o publicación no queda fijada.
- **SRC-0300:** 34 entradas numeradas, PDF pp. 14–16; 30 incluyen DOI y cuatro no. Los DOI impresos se normalizaron a minúsculas y se comprobaron como subcadena de la referencia literal tras retirar espacios y saltos tipográficos. No se completó ningún DOI desde una fuente externa.
- **SRC-0300:2:** al pie de la p. 14 aparecen el marcador `5` y la nota “Available respectively at …”. La inspección visual del PDF confirma que es una nota del texto principal situada después de la entrada [2], no parte de `References`. Se excluyó con página y marcador documentados en `manifest.json`; la entrada [2] conserva su DOI completo `10.1111/j.1749-6632.1984.tb16513.x`.
- **Total:** 68 apariciones bibliográficas dirigidas. Este nivel de evidencia acredita una entrada y su localizador, no que la obra citada se mencione en el cuerpo.

SRC-0298:8 y SRC-0300:19 parecen citar *UFO: Unified Foundational Ontology* (Guizzardi et al., 2022); solo la segunda imprime DOI `10.3233/ao-210256`. Se preservan las dos procedencias y no se fusionan versiones por título.

## Cruce reproducible con artefactos fijados

`extraer.py` y `verificar.py` leen estos objetos exactos; sus hashes, conteos y rutas se registran en `manifest.json` y `cruce-preexistente.csv`:

1. `02-bibliografia/fuentes.csv`, catálogo de 291 filas en `3216065e3304241f4d1c43ae3d82985fe0a4ccc7`.
2. `salientes-43-nuevas-20261222/pares-salientes-unicos.csv`, con 58 pares en el mismo corte.
3. Los cuatro insumos versionados de #241 en el head `6093728e483ad3fd536e83bd4a4c5f724cd58051`: `referencias-dirigidas.csv` (13 pares) y `adenda-12-pares-documentales.md`, `adenda-seis-origenes.md`, `adenda-dos-origenes-finales.md` (12, 9 y 4 pares). La reconstrucción de 38 pares exige locators únicos.

El cálculo encuentra cero DOI de las referencias en el catálogo y cero en `destination_doi` de los 58 pares de salientes-43. Los IDs de origen W7239690225 y W7213994258 no coinciden exactamente con origen ni destino en los 58 pares o en los 38 pares reconstruidos de #241. El artefacto de #241 no almacena DOI por destino; no se declara un resultado DOI contra esos 38 pares. No se compara por similitud de título. Estos ceros describen solamente los campos y artefactos citados.

Los negativos del verificador rechazan DOI no respaldado por la cita literal, cambio en un conteo del cruce, DOI con identidad de catálogo ambigua, omisión, duplicidad y colapso de las dos procedencias de UFO.

## Alcance

No se asigna W a ninguna referencia citada, no se modifica el catálogo ni el piloto, no se determina elegibilidad y no se propone inclusión. Las relaciones bibliográficas no equivalen a citas en cuerpo ni a una ronda de parada de E-05.
