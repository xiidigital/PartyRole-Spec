# E-05 · Rutas de acceso del saldo histórico y cuatro gestiones editoriales

Corte bibliográfico de PartyRole-Spec en #409, de775649c4c9a0bd2011b89620109a3f6c96888a. Las solicitudes se registraron el 26 de diciembre de 2026 entre las 21:12:51 y las 21:12:55 en Ciudad de México, ya 27 de diciembre en UTC. La fecha de publicación límite del estudio sigue siendo el 12 de diciembre de 2026.

## Resultado y alcance

Persisten 794 decisiones de 2346 y 1552 pendientes (1541 P y 11 A). El saldo parte de los 1556 registros administrativos de #403 y aparta W3135312249, W2972375652, W4320492242 y W7239510002 por inclusión posterior al corte del registro. Se conservaron el piloto y el catálogo. No se reabrió ninguna A.

La auditoría encontró 570 combinaciones de clave, URL, versión y licencia en 466 identidades. Hay 136 combinaciones de versión publicada con licencia CC en 122 identidades, 308 versiones de autor y 126 restantes. El hallazgo de una ubicación en un índice no demuestra acceso. Los filtros de edición, custodia, intentos históricos y alcance redujeron la selección a cuatro rutas sin gestión localizada en el corte. Las cuatro ya tienen un intento documentado. El estado anterior solo describe la auditoría previa.

Cada ruta recibió un GET único, sin seguimiento de redirecciones, reintento, pago, resolución de desafíos ni recurso automático a otra vía. Las cuatro respuestas fueron HTML. El recibo identifica el resultado observado sin atribuir su causa al editor. No se obtuvo ningún original. Las columnas de versión y licencia del índice proceden de las ubicaciones archivadas y no acreditan los derechos del original. ND significa que el dato no se pudo determinar. No hay pasaje ni página de texto completo para doble lectura. Se propone mantener las cuatro P con el impedimento documentado, sin emitir una decisión de inclusión o exclusión.

| Clave | Unidad según el índice | HTTP | Límite de la evidencia anterior |
|---|---|---:|---|
| W2741223763 | Artículo | 403 | El resumen clínico no resuelve la asignación contextual de un rol. |
| W2800827505 | Artículo | 503 | La asignación de tareas no basta para determinar la existencia de un papel contextual. |
| W4415012996 | Libro | 503 | El registro y el resumen corresponden al volumen de actas de TRA 2024. Queda abierta su pertinencia como unidad. |
| W7156169592 | Contribución en actas | 503 | El DOI con sufijo _14 identifica una contribución individual. La gestión previa del volumen W7156084143 se conserva aparte. |

Las seis alternativas con antecedentes quedaron sin consulta. Las diferencias entre enlaces de ficha, DOI y PDF no bastan para acreditar un acceso inédito. El expediente no autoriza reintentar ninguna de esas gestiones ni los cuatro intentos actuales. No se declara agotamiento.

## Archivos y reproducción

- `saldo-1552.csv` conserva la situación administrativa, el motivo previo de auditoría y el resultado de esta operación. En el estado anterior, una reserva puede prevalecer sobre otras señales concurrentes.
- `ubicaciones-oa-570.csv` identifica cada ubicación por las huellas SHA-256 del archivo de origen y de la URL exacta en UTF-8, con puntero de base cero. Las ubicaciones de autor quedan fuera de la selección.
- `rutas-4.csv` y `alternativas-6.csv` separan las dos poblaciones. Las referencias de CSV cuentan la cabecera como registro 1. Los localizadores abreviados se resuelven por sufijo en el árbol de origen.
- `gestiones-4.csv` constituye el registro para segunda lectura. `recibos/` conserva fecha UTC, estado HTTP, tipo, longitud y huella del cuerpo de cada respuesta. Se descartó el HTML. Las huellas de estos cuerpos son observaciones del momento de acceso, sin posibilidad de recalcularlas a partir de este paquete.
- `insumos.csv` identifica 28 archivos de Git, incluidas 21 respuestas archivadas. El verificador reconstruye las 570 combinaciones desde esos archivos mediante W propia o DOI, sin usar títulos como identificador. Conserva como reservadas las dos ubicaciones de una A que el archivo histórico identifica mediante el campo openalex_id. Comprueba la selección estricta de las diez filas mediante W, DOI, título, fecha, tipo, versión, licencia, ubicación y huella. Comprueba además las cuatro gestiones y diez alteraciones negativas.
- `SHA256SUMS` permite cotejar la integridad. La proyección excluye direcciones de acceso, cuerpos de respuestas, identificadores de custodia, resúmenes y textos originales.

Con Python 3.11 o posterior, Git y la base histórica disponible localmente, ejecutar desde esta carpeta sin conexión a proveedores.

    python3 -B verificar.py /ruta/PartyRole-Spec

Para contrastar también las cinco tablas con el expediente íntegro de la auditoría previa y los recibos actuales, el custodio puede pasar el ZIP original como segundo argumento.

    python3 -B verificar.py /ruta/PartyRole-Spec /ruta/auditoria.zip

La auditoría previa cubrió 901 commits, 29491 blobs, 409 incidencias y solicitudes de cambio, 2830 comentarios y 447 comentarios de revisión. El verificador público comprueba los datos archivados y su proyección. El cotejo de gestiones previas depende de la evidencia histórica del corte, incluidos comentarios que no se redistribuyen. La ausencia de una gestión localizada no descarta intentos sin registro.
