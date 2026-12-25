# Marco común de conservación histórica · once PR

**Estado:** preflight documental e inventario exactos; no candidato listo para publicar ni cierre científico. Base auditada `f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b`. Piloto `7f0f78a838926bec3b2faf55d3f7967f57e8eadf` y fuentes `3bbcd85ed3b2a97e29a144be2f26ec41a5418466` permanecen byte a byte en ese corte. En main efectivo futuro reconciliar de nuevo y verificar prefijos; no se admite reponer archivos/estados antiguos.

## Inventario y tratamiento

| Grupo | Rutas | Alcance |
|---|---:|---|
| Exactas candidatas | 40 | Texto propio/histórico y metadatos/recibos/código; revisión final de derechos y privacidad de bytes antes de publicar. |
| Notas saneadas/derivadas | 10 | Separar transformaciones, no reproducir identificadores o huellas privadas; no sustituye fuente original. |
| Verificadores que requieren adaptación | 3 | No presentar control histórico como si validara derivados ni ejecutar consultas a proveedores. |
| Referencia | 4 | Ancla inmutable de head/ruta/blob, motivo concreto; una tarjeta de referencia no es una copia. |
| Rescate separado | 4 | Dos pares PDF/ficha ya identificados; no incorporar ni contar otra vez en el payload común. |

Totales: 61 rutas de 11 PR, 57 blobs distintos. Las cuatro repeticiones byte-idénticas mantienen sus dos rutas de procedencia. Las 61 rutas originales no se habían integrado en el main auditado (404), lo que **no significa que no existan en las ramas ni que la fuente subyacente esté custodiada**.

Las anotaciones del mapa son provisionales hasta que el integrador coteje payloads reales, bytes, derechos, atribución y privacidad. El grupo #175/#152/#148 tiene 12 rutas con payload de notas localmente probado (6 byte exacto, 3 notas derivadas, 3 tarjetas de referencia). Las 45 restantes no reservadas para rescate esperan validación individual del integrador. Los 4 rescates se gestionan por separado; no se trasladan sus PDF ni fichas a este marco. Una tarjeta de referencia puede existir como nota explicativa sin que la categoría REFERENCIA tenga archivo de destino que pretenda copiar el original.

## Seis maestros fuera del inventario de 61

El corte de QA documenta 27 ocurrencias de modificación en seis rutas comunes, 159 líneas añadidas (74 no vacías, 61 distintas por texto), y dos líneas sustituidas por sufijo en #175. Cero coincidencias literales de esas 74 líneas no demuestra 74 hechos ausentes. El marco deja los seis maestros **INTACTOS** y preserve el límite histórico por PR dentro de `comunes-traza.json`. No reintroducir filas viejas, estados ya superados, localizadores privados, códigos SRC de rama o cifras históricas como actuales. Una adenda posterior, si procede y se autoriza, será identificada y append-only sobre main real, no sustitución.

## Unión de identidades

293 apariciones se deduplican por clave exacta W en 290 identidades, 205 DOI distintos no vacíos y 85 sin DOI. Tres solapes #218/#200 (ordinales 269, 324 y 394) conservan ambos orígenes. Frente al piloto fijado, las 290 se verificaron por identificador W exacto y decisión literal: 22 I, 4 E1, 1 D (27 definitivas existentes), 3 A existentes, 260 sin fila. Ninguna nueva decisión. Las 252 de cuatro rangos R2 no se agregan al saldo histórico 1,791: el denominador histórico 2,346 permanece y el cotejo de conservación no expande automáticamente el universo. #175 y #152 son expedientes sin W, no se cuentan como identidades; #148 ya tiene E1 aditiva documentada #245, no alta formal nueva.

## Instrumentos y verificación

- `inventario-origen.tsv`, `mapa-clasificacion-base.tsv` y `union-identidades-auditoria.tsv`: insumos preservados byte a byte, independientes de este marco.
- `heads.json`, `objetos.json`, `mapa-provisional.json`: heads, P1 de custodia no resueltos, agrupación 57 objetos y mapa por ruta con categorías provisionales/estado de payload.
- `comunes.json`, `comunes-traza.json`: seis blobs comunes fijados y el contexto necesario para que un futuro integrador no reponga obsoletos.
- `union-identidades.json`: aristas origen/PR/ordinal y estados exactos existentes; no modifica piloto ni fuentes.
- `verificar_marco.py --self-test`: preflight offline exclusivamente de anclas y consistencia del marco. No valida los 45 payloads todavía pendientes, no verifica derechos bibliográficos nuevos, no valida original perdido y no usa Git/red. El verificador integral anterior requiere `mapa-rutas.json` **final**, lectura de base/candidato y bytes de destino, con dos ejecuciones y negativos tras integración. No sustituir ese control por este preflight.

La conservación no satisface por sí sola los 11 P1. Mantenerlos visibles; cualquier cierre futuro exige mapa por ruta/objeto y decisión expresa de alcance sin pérdida. No confundir una gestión inaccesible cerrada administrativamente con conservación o decisión científica. No descargar o reconstruir originales faltantes ni publicar material restringido.
