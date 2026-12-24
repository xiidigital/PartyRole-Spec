# E-05 — variantes “role” + “conceptual modelling/modeling”

**Estado:** candidato local de cribado por título; no integrado en main, no es selección ni inclusión final. **Base comprobada:** `12155fd4f7fa385188fa05d01e09eb8a8ab04c5c`. **Corte:** publicaciones hasta `2026-12-12`. **Protocolo:** E-05 vigente; no cambia E-05 ni ratifica E-06/E-08.

## Alcance

Se comprobó que no había artefacto ni ejecución previa para estas dos cadenas exactas. Se hizo una consulta por variante y proveedor, conservando por separado respuestas y procedencia:

- OpenAlex: campo `title_and_abstract.search`, `per_page=100`, cursor por página; `OPENALEX_API_KEY` se comprobó solo por presencia/no vacío y se envió en encabezado Authorization. El valor no se imprimió ni guardó en el manifiesto.
- Crossref: `query.title`, `rows=100`, orden descendente por score, filtro `until-pub-date:2026-12-12`.

Las respuestas JSON guardadas conservan filas y metadatos públicos, pero los campos con cursores opacos se eliminaron tras usarlos para continuar OpenAlex; el manifiesto registra el hash del JSON guardado antes de esa redacción, sin conservar el valor. No se repitió cadena anterior, no se consultó Scopus y no hubo escrituras a GitHub.

## Paginación y parada E-05

| Proveedor | Cadena literal | Páginas | Filas | Pertinentes por título | Parada |
|---|---|---:|---:|---:|---|
| OpenAlex | `"role" "conceptual modelling"` | 1–2 | 200 | p1 12/100; p2 4/100 | p1 continuó (12%); p2 paró (<10% en página completa) |
| OpenAlex | `"role" "conceptual modeling"` | 1–2 | 200 | p1 12/100; p2 4/100 | p1 continuó (12%); p2 paró (<10% en página completa) |
| Crossref | `"role" "conceptual modelling"` | 1 | 100 | 1/100 | paró (<10% en página completa) |
| Crossref | `"role" "conceptual modeling"` | 1 | 100 | 4/100 | paró (<10% en página completa) |

Todas las páginas recibidas tuvieron HTTP 200 y 100 filas. El total declarado por un proveedor no es tamaño del corpus ni prueba de agotamiento. OpenAlex devolvió las mismas filas para las dos variantes en ambas páginas; es una coincidencia observada en esta corrida. Crossref declaró totales distintos. No se informa agotamiento.

## Clasificación y límites

`decisiones_titulo.csv` conserva cada fila y procedencia. `PERTINENTE_TITULO` significa que el título muestra un constructo técnico potencialmente transferible (p. ej., patrones de roles, relatividad semántica de rol, RM-ODP o roles/responsabilidades en sistemas). `DUDOSO_EN_ESPERA` retiene títulos que podrían relacionarse pero no revelan mecanismo, nivel o transferencia. `AJENO_TITULO` es solo una lectura del título, no exclusión final. No se leyó texto completo; no se infiere asignación concreta, identidad de parties, vigencia, facultad ni ejercicio. RQ consignadas son candidatas, no respuestas.

## Denominadores y duplicados

Hay 600 filas de proveedor: 400 OpenAlex y 200 Crossref; 532 con DOI, que corresponden a 349 DOI normalizados, y 68 sin DOI. Se obtuvieron 383 claves de deduplicación exactas, 204 grupos repetidos y 217 filas adicionales en esos grupos. La clave sin DOI usa título, primer autor y año; si faltan, se conserva una clave local por ocurrencia. Por ello, las claves no son recuento de obras confirmadas.

El cribado marca **37 apariciones en filas de proveedor** como `PERTINENTE_TITULO`: 16 para cada variante OpenAlex (12 en p. 1 y 4 en p. 2), 4 para Crossref `modeling` y 1 para Crossref `modelling`. Las filas OpenAlex de ambas variantes se repiten en esta corrida. Al aplicar las claves trazables de `deduplicacion_trazable.csv`, esas apariciones corresponden a 18 valores de clave; no se informa que sean 18 obras únicas, porque una clave es un mecanismo de agrupación, no una comprobación bibliográfica de identidad.

Entre grupos DOI, 170 se repiten entre variantes y 13 aparecen en ambos proveedores. `deduplicacion_trazable.csv` conserva cada ocurrencia, no solo el registro deduplicado.

## Candidata de la etapa previa

`10.3233/faia260779` / `W7204995477` pertenece al paquete local anterior de consultas de participación y no se cuenta en estas cuatro cadenas. El registro institucional de Maastricht informa publicación el 1 de septiembre de 2026 (dentro del corte), pp. 117–131 y ofrece resumen de patrones de roles de participantes definidos por participación en procesos y axiomas; también limita ese patrón frente a relaciones institucionales, sociales, cognitivas o dependientes de estado. El registro declara licencia CC BY-NC, pero el editor no fue legible con la herramienta disponible y no se verificó texto completo, versión editorial ni permiso de archivo. Se mantiene como candidata basada en ficha/resumen, no lectura ni inclusión. [Registro institucional](https://cris.maastrichtuniversity.nl/en/publications/role-based-minimal-relation-design-patterns-for-interoperable-ont/) · [DOI](https://doi.org/10.3233/FAIA260779).

## Reproducción

Desde esta carpeta con Python 3:

    python3 screen_pages.py
    python3 verify_package.py
    python3 reproduce_twice.py

El primer script regenera las tablas desde respuestas guardadas. El verificador comprueba estructura, conteos, parada, deduplicación y estados pendientes. El reproductor usa dos copias temporales limpias, coteja bytes y no sobrescribe las salidas de referencia. `SHA256SUMS` fija entradas, código y productos.

```mermaid
flowchart TD
 Q[4 cadenas proveedor × variante] --> R[Respuestas completas por página]
 R --> T[Cribado por título: pertinente / dudoso / ajeno]
 T --> E{Regla E-05 por página completa}
 E -->|OpenAlex p1: 12/100| N[Continuar a p2]
 N -->|p2: 4/100| S[Parar esa cadena]
 E -->|Crossref p1: 1/100 o 4/100| S
 T --> D[Deduplicación con procedencia]
 D --> I[Lectura y decisión final pendientes]
```
