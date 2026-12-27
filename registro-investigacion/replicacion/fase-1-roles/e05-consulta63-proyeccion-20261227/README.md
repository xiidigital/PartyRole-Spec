# E-05 · Registro de consultas dirigidas sobre 63 prioridades externas

Corte de la cohorte fija de #415. Se conservan 796 decisiones y 1550 pendientes de 2346. Ninguna de estas consultas amplía la cohorte ni modifica el piloto o el catálogo. Este expediente es independiente del cruce y la criba de #416.

## Alcance

Las 63 W proceden de los ordinales posteriores a 1000 en la criba de 5548. Se comprobó el ancla de cada W contra las capturas anteriores, incluidos dos casos con dos anclas. Coincidieron DOI, año anterior a 2026 y huella exacta del título de entrada. Las 25 prioridades del primer bloque quedan fuera. El filtro inicial de alertas de la criba no incluye todas las coincidencias internas. W4244203510 coincide en título normalizado con W1966377320. Se reservó sin petición y sin inferir equivalencia.

La comprobación Git hasta #415 incluyó 913 commits y 29641 blobs. Se localizaron 63 W en la propia proyección de metadatos de la captura previa y ninguna coincidencia literal de DOI. Las 39 coincidencias parciales en objetos por el título corto de W4213021016 continuaban con otras letras y no constituyeron coincidencias de título completo.

## Resultado de acceso

El 27 de diciembre de 2026 UTC, aún 26 de diciembre en Ciudad de México, se efectuaron tres peticiones disjuntas a OpenAlex en el corpus principal. Se solicitaron únicamente ID, DOI, título, año, fecha e índice invertido del resumen. La capacidad gratuita se verificó antes del primer lote. Los tres recibos indican 0,0001 USD cada uno contra la cuota gratuita. No se reintentó ninguna ruta. El registro usa horas locales con desplazamiento y los recibos conservan UTC.

| Lote | W solicitadas | HTTP | Resultado |
|---|---:|---:|---|
| 1 | 25 | 200 | Filtro preventivo de privacidad |
| 2 | 25 | 200 | Filtro preventivo de alcance |
| 3 | 12 | 200 | Filtro preventivo de alcance |

Los filtros se aplicaron a cada respuesta completa antes de conservar cuerpos o clasificar elementos. Una coincidencia bastó para descartar el conjunto. Los filtros de alcance incluyeron términos amplios que pueden dar falsos positivos. No se identifica la obra que produjo la coincidencia. El motivo de cada fila describe el lote y no atribuye sensibilidad a todas sus obras.

Se conservaron fechas, recuentos de W solicitadas, bytes y huellas de petición y respuesta. Los cuerpos descartados no se pueden verificar de nuevo desde estos archivos. El estado HTTP por sí solo no certifica una lista completa. Quedaron indeterminados el número de devoluciones exactas, variantes, ausencias e índices nulos o utilizables. No se conservaron resúmenes ni se propusieron lecturas o decisiones sobre su contenido. No reconstruir ni repetir lotes.

## Reproducción

Ejecutar sin red con Python 3.11 o posterior y la base de zonas horarias disponible.

    python3 -B verificar.py
    python3 -B verificar.py /ruta/criba-consolidada.csv

El segundo modo contrasta la criba fijada por SHA-256. Los dos modos calculan las tres huellas de petición, comprueban la disjunción y los intervalos, regeneran ledger-63.csv y ejecutan siete controles negativos. El expediente de custodia mantiene el plan de entrada, el control de cuota, las huellas del barrido y los recibos originales saneados.
