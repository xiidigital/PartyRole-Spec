# Cruce documental de referencias RIT (metadata-only)
Fecha: 2026-12-26, CDMX. Base exacta: 07758c3e0a2faa41903cbebbca98fdd24c1eb8db.

Fuente: manuscrito aceptado de Abbott, Levi-Faur y Snidal, *Theorizing Regulatory Intermediaries: The RIT Model* (W2596228668/SRC-0337, DOI editorial 10.1177/0002716216688272), localizador editorial distinto de los identificadores de sus referencias. Original privado 273136 bytes, 39 páginas, SHA-256 fb26d3504a01551b2e19da72a3d619d3e9ee6245be37bc5ddb9e9d1ef6654695 verificado de nuevo. No se redistribuye el AAM, ni se establece equivalencia binaria con VOR.

## Extracción y cruce
- Extracción local `pdftotext -f 31 -l 38 -layout` del mismo PDF preservado. Bibliografía no numerada: ordinal de levantamiento 1–67, consecutivo según orden impreso. Recuento por página: 31=9, 32=11, 33=9, 34=10, 35=8, 36=9, 37=10, 38=1; p39 son notas finales, excluidas.
- Solo metadatos bibliográficos impresos (autores, año, título, ordinal, página, identificador explícito). Se normalizó la presentación de nombres sin expandir iniciales; sufijos 2011a/2011b preservados. No DOI impresos en las 67 entradas; el ordinal 39 sí incluye el identificador de serie «Jerusalem Papers in Regulation and Governance No. 62». No se deducen DOI, W ni versiones.
- Lectura de los cuatro archivos versionados de la base, con hashes Git blob informados por el conector:
  - `registro-investigacion/piloto.csv`: 3b71ceaaf3f72377bdfae2947defab404a846f8d (776 filas de datos).
  - `02-bibliografia/fuentes.csv`: a8ed186dafad6dcd5cea146f4a5324876a0fa764 (327 filas).
  - `registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv`: f281d75879a8c94e7334468c3f952f7e4f6a0953 (1969 filas).
  - `registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/piloto-base-379-snapshot.csv`: 4b1f4e06e9bf4c76b010d68db78035dd2f310d50 (379 filas; histórico).
- Cruce de todos los títulos impresos con títulos de catálogo/inventario: normalización NFKD, retiro de marcas diacríticas, minúsculas, puntuación a espacios; coincidencia exacta y revisión preliminar por Jaccard de tokens >=0,48. No se localizaron candidatos siquiera con esa relajación; adicionalmente se buscó la cadena de título normalizada en campos textuales del piloto vigente, sin coincidencias. Ningún libro/chapter se equivale al otro por autor compartido. El inventario no aporta autores/año para todas las filas, por lo que, aun ante títulos coincidentes, habría sido indispensable confirmar identidad con autor y año antes de acreditar enlace.
- Resultados: 67 referencias levantadas, 0 enlaces de identidad acreditados, 67 sin identidad exacta acreditada en fuentes consultadas; 0 coincidencias ambiguas candidatas con el umbral declarado. El resultado **no prueba ausencia absoluta** fuera de esas fuentes ni constituye nueva decisión E-05 ni recibos propios de citas entrantes. No consultar, ampliar corpus o convertir esto en 67 nuevos dictámenes. El PDF y sus notas se excluyen del artefacto.

## Reproducción offline
El script `verificar.py` utiliza este CSV y un checkout de la base (o directorio con los cuatro archivos Git exactos); prueba recuentos físicos, unicidad ordinal, título exacto en catálogo e inventario, coincidencia de título en las filas del piloto, y confirma que las fuentes no cambiaron por hash Git. También reproduce búsqueda exploratoria Jaccard >=0,48. Solo usa metadatos; el PDF privado puede comprobarse opcionalmente por longitud y SHA-256.
