# E-05 · Recibos de citas entrantes de 71 W

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Base [#397](https://github.com/xiidigital/PartyRole-Spec/commit/12bcb17bc62a86b36b8c3f4afd27f86570d311ca). Nivel de lectura de esta ronda limitado a metadatos del índice.

## Alcance y cobertura

El [censo de 220 I](../e05-censo-recibos-220-20261226/README.md) acredita 182 W terminales. De las 38 reservas, 13 tienen W propio controlado, sin recibo acreditado y sin impedimento registrado. Las 58 I posteriores se identifican en el piloto de #397. El conjunto resultante coincide en orden y contenido con las 71 semillas autorizadas en `semillas.txt`. En `recibos.csv` se identifican los registros del piloto y, para las primeras trece, del censo, contando la cabecera como registro 1.

Las 71 series terminaron con recuento estable y sin cursor pendiente. La suma documental proyectada queda en **253 de 278 I globales con recibo terminal por W**. Las 25 reservas siguen fuera de la ronda, con estado individual en `reservas.csv`. Son 14 sin W propio inequívoco, una parcial, un intento de estado desconocido, una respuesta 429 y ocho consultas no ejecutadas tras ese límite. El capítulo SRC-S-1029/W4381888338 tiene recuento cero en este corte. El intento del libro W4381888725 permanece desconocido. Un recibo identifica una W del índice y deja abierta la correspondencia exacta entre versiones editoriales.

## Consulta y custodia

El 27 de diciembre de 2026 entre 01:15:08 y 01:15:58 UTC (26 de diciembre, 19:15 en Ciudad de México) se ejecutaron 80 peticiones HTTP 200, sin reintentos. El único recurso bibliográfico fue `GET https://api.openalex.org/works`, con filtro literal `cites:<W>,to_publication_date:2026-12-12`, selección `id,doi,title,publication_year,authorships`, `per_page=100` y cursor inicial `*`. La comprobación previa de capacidad se conserva por separado en `capacidad.json`. La suma de los cargos declarados contra la cuota diaria gratuita fue 0,0080 USD. Se empleó la configuración preexistente conforme a la [documentación de OpenAlex](https://help.openalex.org/api/authentication/).

| Semillas | Páginas por semilla | Citantes observados |
|---|---:|---:|
| W2596228668 | 5 | 447 |
| W2116046643 | 2 | 104 |
| W4234309508 | 5 | 482 |
| Otras 68 W | 1 | 812 |
| Total de las 71 W | 80 en total | 1.845 |

Hay 14 respuestas con total explícito de cero. Cada cero se limita al índice y la fecha de publicación filtrada. Los valores de cursor se utilizaron en memoria. `peticiones.jsonl` contiene fechas UTC, parámetros, estado, recuentos, cabeceras numéricas seleccionadas, huellas SHA-256 de los cursores y de cada cuerpo original, cuerpo saneado y proyección. Por cada continuación, la huella de salida coincide con la de entrada de la página siguiente. El cursor de salida final es nulo.

Los cuerpos completos saneados permanecen en custodia privada separada porque incluyen datos de afiliación y posibles contactos. En las nueve páginas con continuación se sustituyó el valor de `next_cursor` por nulo antes de guardar el cuerpo. La huella del original en esas páginas se obtuvo durante la captura y no puede recalcularse a partir del cuerpo saneado. El registro de continuidad está en el libro de peticiones. Los otros 71 cuerpos conservan los bytes originales. Los archivos de `paginas/` son proyecciones con W, DOI, título, año y nombres bibliográficos. El paquete prescinde de afiliaciones, contactos, credenciales y cursores opacos.

## Citantes y cotejo

`pares.csv` conserva las 1.845 aristas distintas en orden de captura, con semilla citada, W citante, página y ordinal desde 1. En `citantes.csv` hay 1.828 W distintas. De ellas, 1.812 aparecen una vez, 15 aparecen dos y una aparece tres. Hay 1.577 DOI normalizados distintos y 251 W sin DOI. Se conserva el identificador de cada W sin fusionar por título.

El cotejo recorre 5.289 pares históricos sobre 4.787 citantes de R1 a R8, las 57 series del delta del censo de 198 y las cinco capturas posteriores, incluida únicamente la página observada de W2108234081. Hay **161 citantes compartidos** y ningún par dirigido compartido. El cruce bibliográfico usa W, identificadores literales, DOI sin prefijo de resolución y sin distinción de mayúsculas, alias controlados y respuestas con DOI primario exacto. Las coincidencias indican rutas de revisión. Se conservan separadas por procedencia y no se propagan entre ediciones.

| Capa de cotejo | W citantes con enlace |
|---|---:|
| Cohorte fija de 2.346 | 100 |
| Claves pendientes de la cohorte fija en #397 | 70 |
| Piloto global de #397 | 34 |
| Catálogo por DOI | 14 |
| Sin enlace en cohorte, piloto, catálogo ni citantes anteriores cotejados | 1.664 |

Las capas se solapan. De las 34 coincidencias del piloto, 25 son I, siete E1 y dos A. `cotejo-pendientes-397.csv` aísla 70 claves pendientes al corte, incluidas ambas A. El saldo se calcula con las 1.653 claves históricas de control y las 97 ya resueltas según #397. La ausencia de enlace queda circunscrita a los insumos examinados. Toda adjudicación requiere revisión. El piloto mantiene **790/2.346** decisiones y **1.556** pendientes. La ronda deja abierta la evaluación de saturación y la Fase 1.

## Reproducción local sin consultas

Desde esta carpeta, en una copia Git que conserve el commit de #397, ejecutar con Python 3.10 o posterior y su biblioteca estándar.

    sha256sum -c SHA256SUMS
    python3 -B verificar.py
    python3 -B pruebas.py

El verificador lee los objetos de la base mediante Git, recalcula `insumos.json`, comprueba el alcance, las 80 proyecciones y la continuidad, y compara las tablas y el resumen byte a byte. La opción `--custodia RUTA` comprueba también los filtros reflejados por OpenAlex, recuentos y huellas de los cuerpos saneados y reconstruye cada proyección. La opción `--destino CARPETA_NUEVA` permite regenerar las tablas e informes en otro directorio. Los diez controles negativos prueban omisión, repetición, 429, cambio de corte, sustitución de capítulo por libro, ruptura de cursor, final prematuro, total incoherente, alteración de huella y respuesta incompleta.

`acceso.py` y `capturar.py` documentan la captura única ya ejecutada. La verificación funciona sin credenciales y sin nueva ejecución de la captura.
