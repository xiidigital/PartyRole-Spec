# PR-12 · Recuperación E-05 de las 16 combinaciones pendientes

## Alcance y controles

Este paquete documenta únicamente las ocho cadenas pendientes de E-05, cada una en OpenAlex y Crossref. No ejecuta Scopus ni búsquedas de citas, no cambia el protocolo y no convierte resultados de proveedor en elegibilidad o inclusión formal. Las seis combinaciones con respaldo previo quedan fuera.

Antes de empezar se comprobó que `main` estaba en `8c9785b2907fdf7841b778afcf1a26d377f60db0`, que no existía una rama ni un PR abierto para este bloque, y que la sesión GitHub estaba autenticada como `cesarbenjamindotnet`. La rama se creó desde ese SHA. Se comprobó además un pequeño archivo de prueba de escritura en el espacio de trabajo; no se borraron ni modificaron archivos del checkout. El espacio libre observado continuó en cero, por lo que los artefactos se guardan de forma incremental por GitHub.

## Registro de los dos intentos iniciales (no son celdas completas)

Antes de que existiera un medio persistente, se habían solicitado estas primeras páginas:

| Corrida | Proveedor | Consulta literal | Parámetros registrados | Resultado comprobable | Estado |
|---|---|---|---|---|---|
| `pre-persist-oa-001` | OpenAlex | `"party relationship" model` | `/works`; `title_and_abstract.search`; `to_publication_date:2026-12-12`; `per_page=100`; cursor inicial `*`; comenzó 2026-12-19 17:39:36 America/Mexico_City | HTTP 200; total declarado 141; 100 elementos recibidos; había página siguiente. La presencia de la variable de autenticación se verificó como booleano; no se registra su valor. | Intento previo sin artefacto estructurado persistido; no cribado ni regla de parada verificables. |
| `pre-persist-cr-001` | Crossref | `"party relationship" model` | `/works`; `query.title`; `until-pub-date:2026-12-12`; `rows=100`; cursor inicial `*`; `sort=score`; `order=desc`; comenzó 2026-12-19 17:39:37 America/Mexico_City | HTTP 200; total declarado 3,752,629; 100 elementos recibidos; había página siguiente. | Intento previo sin artefacto estructurado persistido; no cribado ni regla de parada verificables. |

**Pérdida documentada:** la conversación conservó el conteo, el total y los títulos, pero no conservó los objetos completos ni sus IDs/DOI/autores/años. No se reconstruyen filas a partir de títulos ni se atribuyen a este recibo. Los cursores opacos, valores de encabezados, claves y credenciales no se incluyen.

El recibo y el PR borrador ya están confirmados en GitHub. La corrida de reemplazo sigue sin ejecutarse: el ejecutor de comandos Cloud falló antes de arrancar por falta de espacio al crear su marcador de sandbox. No se intentó una vía alternativa ni se llamó a los proveedores en este turno. Las respuestas iniciales permanecen como intentos históricos. Si se habilita un ejecutor autorizado, solo se repetirán estas dos páginas como corridas de reemplazo con identificadores distintos; no se repetirá ninguna de las otras seis combinaciones ya respaldadas.

## Tabla de avance

| Combinación | Páginas persistidas | Cribado por fila | Regla E-05 comprobada | Estado |
|---|---:|---|---|---|
| OpenAlex × `"party relationship" model` | 0 (el intento previo no dejó filas) | No | No | Pendiente de corrida de reemplazo |
| Crossref × `"party relationship" model` | 0 (el intento previo no dejó filas) | No | No | Pendiente de corrida de reemplazo |
| Las otras 14 celdas autorizadas | 0 | No | No | Pendientes |

**Avance de las 16 combinaciones:** 0 completas, 0 fallidas y 16 pendientes en este paquete. Los dos intentos previos recibieron HTTP 200, pero no cuentan como celdas completas por falta de filas estructuradas persistidas, cribado y prueba del punto de parada. Una respuesta HTTP exitosa tampoco demuestra agotamiento ni pertinencia.

## Siguiente paso

Tras confirmar que este borrador y su archivo están disponibles desde GitHub, repetir las dos primeras páginas como reemplazos separados, guardar de forma incremental CSV estructurados, recibo sanitizado y resumen de clasificación, y continuar con las otras 14 celdas dentro de los límites vigentes de E-05. Para cada página se conservarán la consulta literal, proveedor, fecha CDMX, total del proveedor, número bruto recibido, campos permitidos y conteos de títulos pertinentes/dudosos/ajenos. Se seguirá paginando hasta la primera página completa con menos de 10 % pertinente, el límite de 500 filas o el agotamiento real; se registrará cuál condición ocurrió. El cursor inicial se representa solo como `*`; no se guardan cursores opacos.

~~~mermaid
flowchart TD
  A[16 combinaciones pendientes autorizadas] --> B[Dos intentos históricos sin filas persistidas]
  B --> C[Recibo de limitación versionado]
  C --> D[PR borrador como prueba de persistencia]
  D --> E[Dos reemplazos separados]
  E --> F[14 celdas originales restantes]
  F --> G[Conteos por fila y regla de parada E-05]
~~~
