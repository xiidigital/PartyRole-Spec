# Referencias salientes de SRC-0298 y SRC-0300

Este expediente registra las referencias numeradas de dos PDF CC BY ya versionados en el corte `3216065e3304241f4d1c43ae3d82985fe0a4ccc7`. Conserva 34 entradas de SRC-0298 y 34 de SRC-0300 con ordinal de bibliografía y página física del PDF. No incluye copias de los PDF.

El cotejo de DOIs se valida contra la cadena bibliográfica conservada en `referencias.csv`, y se calcula contra los objetos Git exactos fijados en `manifest.json`: el catálogo `02-bibliografia/fuentes.csv`, los 58 pares de `salientes-43-nuevas-20261222` y la reconstrucción de 38 pares de #241. Las cuatro entradas versionadas de #241 producen 13 + 12 + 9 + 4 = 38 pares. Ese artefacto de 38 pares no tiene DOI por destino; por ello se comparan sus IDs W exactos y no se afirma un resultado DOI para él.

Las bibliografías registran relaciones dirigidas obra citante → obra citada. No prueban menciones en el cuerpo, elegibilidad E-05 ni inclusión. SRC-0298:11 queda con estado editorial “forthcoming”; las dos entradas que parecen apuntar a UFO se conservan como aristas independientes, sin fusionar ediciones.

## Reproducción desde la raíz del repositorio

```bash
python registro-investigacion/replicacion/fase-1-roles/salientes-src0298-src0300-20261226/extraer.py
python registro-investigacion/replicacion/fase-1-roles/salientes-src0298-src0300-20261226/verificar.py
(cd registro-investigacion/replicacion/fase-1-roles/salientes-src0298-src0300-20261226 && sha256sum -c SHA256SUMS)
```

`extraer.py` reconstruye `referencias.csv` desde los PDF ya versionados y calcula `cruce-preexistente.csv` desde los insumos Git fijados. `verificar.py` es de solo lectura: reconstruye ambos resultados en memoria, valida huellas y procedencias, y prueba controles negativos. Requiere que el checkout contenga los objetos Git indicados en `manifest.json`; no usa red ni consulta proveedores.

## Resultados del cruce

La extracción produjo 68 apariciones y validó que los 30 DOI normalizados aparecen en la cita literal tras quitar espacios de maquetación y normalizar a minúsculas. El cruce calculado encontró cero coincidencias DOI con las 291 filas del catálogo y cero con `destination_doi` de los 58 pares de salientes-43. Los IDs de origen W7239690225 y W7213994258 no aparecen como origen ni destino en los 58 pares de salientes-43 ni en los 38 de #241. El resultado es local a estos tres insumos fijados y no equivale a cero citas globales.

La referencia SRC-0300:2 termina en su DOI impreso. El marcador 5 y la nota sobre Waymo/nuScenes que aparecen al pie de esa página pertenecen al texto principal, no a `References`; se conservan como exclusión trazada en el manifiesto, no dentro de la cita.

## Integridad

Los SHA-256 de los originales y los objetos Git, hashes y conteos de los insumos de cruce constan en `manifest.json`. `SHA256SUMS` fija los siete archivos del expediente salvo el propio manifiesto de sumas.
