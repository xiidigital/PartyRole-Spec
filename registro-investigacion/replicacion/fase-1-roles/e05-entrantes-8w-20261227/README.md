# E-05 · Ocho semillas sin petición propia en #372

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Base [#401](https://github.com/xiidigital/PartyRole-Spec/commit/9be31d97b38415ddd7e8750c42797b797fee62d0). Nivel de lectura limitado a metadatos del índice. Fecha de publicación de los citantes hasta el 12 de diciembre de 2026 inclusive.

## Justificación del alcance

En [#372](https://github.com/xiidigital/PartyRole-Spec/commit/1f8dd8cb799284fbf82ea62cf2678cfdec83537d) solo W50216991 devolvió HTTP 429. Las posiciones 1 a 8 del [registro de la tanda](../e05-roles-tesa-cotejo-dirigido-20261226/recibos-9-estado.json) figuran expresamente sin ejecutar. Su SHA-256 es idéntica en #372 y #401. Se contrastaron los dos censos, las reservas y las 80 peticiones del [bloque anterior](../e05-entrantes-71w-20261227/README.md). Ninguna de las ocho figura como semilla de una serie anterior terminal o parcial. El cotejo complementario de filtros literales y campos de semilla en ambos cortes tampoco identificó peticiones propias. W7213344942 ya figuraba como citante de otra obra.

Las ocho primeras consultas se hicieron bajo autorización específica posterior, tras comprobar de nuevo el acceso autenticado y la cuota diaria gratuita disponible. Las 17 reservas restantes siguen al margen. W50216991 conserva el 429, W2108234081 la captura parcial de 100/1.361, W4381888725 el intento desconocido y otras 14 identidades carecen de W propia inequívoca.

## Captura del 27 de diciembre de 2026

Entre 01:43:49 y 01:43:53 UTC, 26 de diciembre a las 19:43 en Ciudad de México, se ejecutaron ocho peticiones a `GET https://api.openalex.org/works`. Cada una usó `filter=cites:<W>,to_publication_date:2026-12-12`, `per_page=100`, `cursor=*` y `select=id,doi,title,publication_year,authorships`. Ocho respuestas HTTP 200 con cursor siguiente nulo y recuentos completos. No hubo reintentos ni segundas páginas. El cargo declarado contra la cuota gratuita fue de 0,0008 USD, con saldo de 0,9913 a 0,9905 USD.

| W citada | Total declarado | Citantes observados |
|---|---:|---:|
| W1866502857 | 9 | 9 |
| W2159513987 | 24 | 24 |
| W7213344942 | 6 | 6 |
| W2461318465 | 2 | 2 |
| W3078252257 | 2 | 2 |
| W7204132066 | 22 | 22 |
| W7212292950 | 2 | 2 |
| W3089998448 | 1 | 1 |
| Total | 68 | 68 |

La [proyección individual](proyeccion-278.csv) conserva los estados del censo anterior, el corte #401 y los ocho cambios documentales. Se alcanzan **261/278 recibos terminales por W**. Una cita indexada no acredita la equivalencia entre ediciones. Las 790 decisiones sobre 2.346 y las 1.556 pendientes permanecen intactas. Sigue abierta la evaluación de saturación.

## Cotejo

[Los pares](pares.csv) conservan la semilla citada, el citante, la página y el ordinal desde 1. Hay 66 [W citantes](citantes.csv), 56 DOI normalizados y diez W sin DOI. W2405101416 y W7221162237 aparecen bajo dos semillas cada una. Las otras 64 W aparecen una vez.

El cruce con 7.134 pares históricos de 6.454 W citantes arroja 21 W compartidas y ningún par repetido. Las 45 restantes carecen de enlace en las capas examinadas. Se cotejaron W, DOI normalizado, inventario, respuestas con DOI primario exacto, catálogo, identidades controladas, cohorte fija y piloto. W2213201536 ya figura como I. W4383872698 permanece pendiente dentro de la cohorte fija. W2195035250 coincide por DOI con SRC-0144. Son punteros de revisión sin adjudicación automática ni declaración de novedad.

## Custodia y reproducción sin consultas

`capacidad.json` conserva la comprobación de cuota sin identificador de cuenta. `peticiones.jsonl` reúne los parámetros, fechas, estados, recuentos y SHA-256 de cuerpos y proyecciones. Las ocho proyecciones de `paginas/` conservan W, DOI, título, año y nombres bibliográficos. Los ocho cuerpos y los ocho registros de inicio se mantienen en custodia privada separada. Los cuerpos no contenían secretos ni cursores de continuación, por lo que las ocho huellas originales se pueden recalcular. La custodia puede incluir afiliaciones y contactos.

El manifiesto `insumos.json` fija los 75 insumos del bloque anterior con las mismas huellas y seis anclas adicionales. En una copia Git que conserve #401, desde esta carpeta, ejecutar con Python 3.10 o posterior y biblioteca estándar.

    sha256sum -c SHA256SUMS
    python3 -B verificar.py
    python3 -B pruebas.py

Para una copia local de los 81 insumos que conserve sus rutas relativas, ejecutar desde esta misma carpeta.

    python3 -B verificar-materializado.py --base RUTA_RAIZ

Ambos verificadores admiten `--custodia RUTA` para cotejar cuerpos e inicios, filtros reflejados y proyecciones. `verificar.py --destino CARPETA_NUEVA` regenera las tablas y los informes. Los diez controles negativos simulan omisión, repetición, 429, cambio de corte, sustitución por la semilla bloqueada, cursor inicial erróneo, terminal prematuro, total incoherente, huella alterada y respuesta incompleta. La reproducción utiliza exclusivamente evidencia local. Los módulos de captura documentan la ejecución ya cerrada.
