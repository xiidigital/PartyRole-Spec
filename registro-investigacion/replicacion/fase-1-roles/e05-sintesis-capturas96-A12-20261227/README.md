# E-05 · Conciliación de tres capturas dirigidas (96 claves), recuperación A12 y dos propuestas externas

Corte fijo posterior a #415: 796 decisiones definitivas de 2.346, 1.550 pendientes. La conciliación no suma poblaciones derivadas como si fueran nuevos registros. Los bloques de 25 y 8 conservan el corte documental de #412 y #413, con 794 decisiones y 1.552 pendientes. Sus capturas se efectuaron después de las dos decisiones de #414, el 27 de diciembre a las 03:30 y 03:31 UTC, respectivamente. El bloque de 63 toma como base #415. Delta fijo de los expedientes incluidos: **0**.

| Captura | Claves de entrada | Consulta y resultado |
|---|---:|---|
| [25 directas](../e05-directas-25-publico-20261227/README.md) | 25 | 25 identidades exactas, 5 índices nulos, 2 reservas de alcance, 18 notas (10 A/8 B). |
| [8 directas de SRC-0411](../e05-directas-8-publico-20261227/README.md) | 8 | 6 identidades exactas, 2 índices nulos, 1 reserva de alcance, 3 notas (2 A/1 B), 2 reservas previas no consultadas. |
| [63 prioridades posteriores](../e05-consulta63-proyeccion-20261227/README.md) | 63 | Una reserva previa por coincidencia de título sin afirmar identidad; 62 solicitudes agrupadas en tres lotes HTTP200, con detenciones preventivas y cuerpos no conservados. No se afirma número de registros devueltos exactos, nulos o utilizables. |

**Unión disjunta: 96 claves**. Las 31 exactas son las únicas comprobadas como identidades de respuesta; dentro de ellas hay 7 índices nulos, 3 reservas de alcance, 21 notas (12 A/9 B). Aparte: 3 reservas previas no consultadas (dos anteriores por alcance y una por coincidencia nominal de posible variante) y 62 claves solicitadas en lotes detenidos sin cuerpo conservado. Esto no equivale a 96 resúmenes leídos ni a 62 exclusiones. No reconstruir ni repetir los lotes detenidos.

Las [12 prioridades A](../e05-gestiones-A12-externas-20261227/README.md) son un subconjunto de las 21 notas, no doce nuevas claves: cuatro originales editoriales exactos recuperados, dos HTTP terminales sin original y seis sin original. Dos propuestas de I parcial ratificadas por doble lectura (W2042468128 y W2128189640); diez P. Las dos propuestas tienen [adendas científicas separadas](../e05-ronda-externa-2-20261227/README.md) y no se cuentan antes de integración. La recuperación no equivale a elegibilidad. No contiene originales ni material privado de las capturas.

## Precondición de integración posterior

El suplemento documental SESsION debe integrarse primero como SRC-0412, sin I ni fila piloto. Sólo entonces la adenda de dos I puede ocupar SRC-0413 y SRC-0414. El corte base #415 contiene 872 filas piloto, 289 I globales y catálogo394; bajo esa precondición la proyección conjunta es 874 piloto, 291 I globales y catálogo397. Ambos nuevos pares de citas propias (entrantes/salientes de cada I) permanecen pendientes. No se afirma fusión ni se incluyen maestros completos. Si varía el orden, conservar los instructivos originales de reasignación y regenerar sus hashes, no añadir IDs en paralelo. No declarar saturación ni cierre.

## Reproducción

Los cinco subexpedientes se mantienen byte por byte, incluida su verificación original. [manifest.json](manifest.json) congela todos los archivos. El verificador superior comprueba hashes, unión disjunta, cuentas, las 12 A derivadas y las dos propuestas ratificadas. Ejecuta el modo público de las capturas y A12, sin red. Con `--criba-p1`, reconstruye la tabla histórica de nueve columnas que ancla 63 desde la versión corregida P1 de 13 columnas: conserva registros, orden y nueve campos originales, elimina únicamente los cuatro campos nuevos de anotación y escribe CSV LF. Verifica SHA-256 de ambos cortes antes de pasar un temporal al verificador original de 63; no modifica el verificador original ni incluye copia duplicada de la criba. Con `--base415` y `--complemento` se comprueba también la propuesta científica respecto del árbol exacto histórico y el complemento hipotético. No reemplaza el cotejo privado de originales.

    python3 verificar.py --criba-p1 /ruta/criba-consolidada-P1.csv --base415 /ruta/base415 --complemento /ruta/catalogo-propuesta.csv

No hay nuevas consultas. El expediente superior es de trazabilidad documental, sin nuevos dictámenes.
