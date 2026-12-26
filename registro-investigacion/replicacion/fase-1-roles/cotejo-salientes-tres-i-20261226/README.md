# Cotejo bibliográfico de tres fuentes I integradas

Este expediente conserva el cotejo local de las bibliografías de SRC-0237/W7225471760, SRC-0239/W7239505276 y SRC-0241/W7239705695. Los blobs de las tres fuentes y los artefactos de cruce quedan fijados al corte `9f586410061c27a727b1a25dc70cf8eea3509f52`; la rama del PR se prepara sobre el `main` vigente `29803970b222455414fd8f361e0ce8c2a58eac4d`. El paquete solo añade metadatos de referencias y código; no añade copias PDF ni altera catálogo, piloto, índices, protocolo o decisiones.

Los tres PDF ya estaban versionados y tienen licencia CC BY 4.0 declarada en sus documentos. El código verifica cada hash SHA-256 y extrae las páginas directamente de los blobs del commit fijado. La licencia de las fuentes no amplía ni cambia la licencia del expediente.

## Corte extraído

`referencias-100.csv` contiene todas las entradas de la sección bibliográfica, con origen (ID SRC y W), ordinal, página física PDF, DOI literal y normalizado cuando aparece, y el texto bibliográfico íntegro. Para citas sin DOI el texto íntegro conserva autoría, título, año, edición, venue y URL tal como fueron impresos; no se infieren campos ausentes.

| Fuente | Páginas PDF | Entradas |
|---|---:|---:|
| SRC-0237 · The Ontology of Fields as a Foundation for Conceptual Modeling | 4 | 19 |
| SRC-0239 · FORT: a minimal Foundational Ontological Relations Theory for Conceptual Modeling Tasks | 13–15 | 47 |
| SRC-0241 · (Meta)data for official government information: The TOOI ontology and knowledge graph | 10–12 | 34 |
| **Total extraído** | | **100** |

El extractor de SRC-0241 termina antes del encabezado exacto `A. Appendix: the TOOI ontology and OntoUML`, que aparece después de la referencia 34 en la página PDF 12. La referencia 34 queda solo como la cita Albuquerque–Guizzardi (2013), pp. 1–12; ninguna prosa ni pie del apéndice se incorpora a `raw_reference`. También se cotejó la última cita de cada PDF contra su cadena bibliográfica completa: SRC-0237:19 (p. 4), SRC-0239:47 (p. 15) y SRC-0241:34 (p. 12). El límite no cambia el total de 100 entradas ni las 11 coincidencias.

El extractor encontró 13 DOI impresos y 87 referencias sin DOI impreso. La referencia 47 de SRC-0239 tiene un espacio impreso después de la barra del DOI; se retiene literalmente en `doi_literal` y el normalizador quita el espacio para la clave.

## Identidades y pares

`coincidencias-identidad.csv` se vuelve a calcular comparando títulos completos y metadatos discriminantes contra el catálogo `fuentes.csv`, el inventario histórico de 1.969 registros y las referencias DOI ya fijadas en #342. El resultado son **11 pares fuente→identidad de destino**, siete identidades de destino. Tres de esos pares ya estaban cubiertos por el recibo R3 de citas entrantes a W4200230695; las otras ocho coincidencias no tenían el mismo par dirigido en los expedientes previos cotejados. Las otras **89 filas** no alcanzan una conciliación exacta con estas identidades locales; siguen como referencias no conciliadas, no como obras únicas, exclusiones temáticas o candidatos E-05.

La tesis de Guizzardi de 2005 aparece en tres bibliografías: SRC-0237 ref. 6, PDF p. 4; SRC-0239 ref. 24, p. 15; y SRC-0241 ref. 18, p. 11. Las tres citas corresponden a `SRC-029` / `W2108234081`. La última cita incluye la URL institucional de Twente y describe una tesis PhD de CTIT (2005). Este dato confirma identidad bibliográfica; no sustituye el examen de la obra ni cambia el estado P.

La obra *UFO: Unified foundational ontology* (DOI `10.3233/ao-210256`) aparece en SRC-0237 ref. 7, SRC-0239 ref. 16 y SRC-0241 ref. 25. En la primera cita no se imprime DOI, pero coinciden título, autoría y año con las otras. La referencia de SRC-0241 dice “Applied Ontology 1 (2021)”; las otras citas locales registran volumen 17 (2022), pp. 167–210. Se conserva el conflicto de metadatos, sin equiparar las ediciones por decreto. El DOI también figura en referencias de SRC-0298/SRC-0300 en #342; es un destino compartido, no un par repetido, porque los orígenes son distintos. Los tres pares UFO de las fuentes actuales hacia W4200230695 también aparecen como aristas dirigidas en `pares-entrantes-43.csv`: el citante es el origen y la semilla citada es el destino (p. 3, ordinales 57, 64 y 79; filas CSV 1428, 1435 y 1450). Estos pares se marcan `YA_CUBIERTO`; que la arista venga de un archivo de recibos entrantes no invierte su dirección.

Otras coincidencias completas son: SRC-0241 refs. 10, 11, 15 y 16 con SRC-0061 (SHACL), SRC-0074 (SKOS), SRC-0029 (PROV-O) y SRC-0023 (*The Organization Ontology*); y SRC-0241 ref. 33 con `W4392988614` (*Processes as variable embodiments*). W4392988614 se mantiene P. Las bibliografías no aportan lectura de su mecanismo.

No se aceptaron similitudes parciales: SRC-0237 ref. 16 y SRC-0241 refs. 24 y 29 contienen la frase “Ontology-Driven Conceptual Modeling”, pero la cita completa nombra otras obras. El verificador incluye un control negativo para impedir que ese segmento se convierta en identidad de `SRC-S-0635`. También comprueba que las tres aristas de UFO ya están en el recibo R3 y que sus tres orígenes se preservan por separado. También comprueba la distinción entre `SRC-029` (tesis) y `SRC-0029` (PROV-O).

## Reconciliación con los expedientes salientes previos

`auditoria-pares-previos.csv` se regenera a partir de las filas fijadas, sin sumar referencias de bibliografía como obras ni tratar recibos entrantes como pares salientes.

- #241: los 13 pares iniciales están incluidos en las 38 aristas (`13/13` intersección).
- Salientes-43: el conjunto de 58 pares únicos es disjunto de esos 38; unión `38 + 58 = 96`.
- #342: 68 apariciones de referencia con orígenes SRC-0298/SRC-0300; sus coincidencias de destino UFO no duplican pares de estas tres fuentes.
- Se cotejan además las 22 referencias exactas de Salientes-43, las 37 filas del inventario saliente previo, cuatro comparadores y las 91 anclas del expediente de cobertura de 122 I. Los 35 incidentes se listan por separado como referencias de dirección distinta, no como bibliografía saliente.
- En los conjuntos de 13, 38 y 58 pares salientes no hay esos tres orígenes. El recibo entrante de 43 sí contiene tres aristas donde esos W son citantes de W4200230695; por ello tres pares se clasifican como ya cubiertos y ocho como pares sin cobertura previa. Los destinos repetidos de #342 no duplican pares con orígenes distintos.

Los recibos `cites:W7225471760`, `cites:W7239505276` y `cites:W7239705695` son consultas entrantes a las tres fuentes: cada uno tiene HTTP 200 y total declarado cero. Esto solo indica cero citantes hacia cada fuente en esos recibos. No equivale a cero salientes: el recibo de W420 conserva las tres aristas en la dirección opuesta, con las fuentes actuales como citantes. El manifiesto registra las huellas Git y SHA-256 de los tres PDF, esas capturas, las fichas, catálogo, piloto, inventario de 1.969 registros y todos los artefactos previos usados en el cruce. No se duplican los archivos fuente dentro de esta carpeta.

## Alcance editorial

Una entrada en bibliografía no acredita mención en el cuerpo, elegibilidad E-05 ni inclusión. Este expediente no incorpora candidatos, no adjudica textos y no modifica el inventario o selección oficial. Los pares son evidencia documental de referencias dirigidas con el localizador de origen, no una ronda de búsqueda ni de citas entrantes.

## Reproducción desde la raíz del repositorio

Se requiere Python 3 y las utilidades locales `pdftotext` y `pdfinfo`. No hay llamadas de red ni dependencias Python adicionales.

```bash
python3 registro-investigacion/replicacion/fase-1-roles/cotejo-salientes-tres-i-20261226/reproducir.py
python3 registro-investigacion/replicacion/fase-1-roles/cotejo-salientes-tres-i-20261226/verificar.py
```

`reproducir.py` lee los blobs Git del commit base fijado y genera las tablas y el manifiesto; el conteo de filas no está codificado como resultado. `verificar.py` coteja DOI literal/normalizado, ordinal/página/origen, destinos locales, los 13/38 y 58/38, las tres aristas R3 ya cubiertas, las otras ocho sin cobertura previa, las 89 referencias sin conciliación y las huellas. Para detectar contaminación final de forma independiente del parser, compara las tres últimas referencias con sus cadenas completas fijadas y verifica la posición del encabezado del apéndice en el texto PDF extraído; el control negativo añade deliberadamente el encabezado y un pie falso a la referencia 34 y debe fallar. Para #241, verifica por separado 13/38 para el conjunto inicial y 38/38 para auto-intersección del conjunto completo; el control negativo sustituye 38 por 13 y debe fallar. Los demás negativos detectan omisión o duplicidad, DOI falso, pérdida de procedencia, localizador cambiado, omisión de par y alias ambiguo. Se probaron dos ejecuciones completas con salidas byte a byte idénticas.
