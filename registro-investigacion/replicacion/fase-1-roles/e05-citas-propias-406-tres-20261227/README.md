# E-05 · Referencias y citantes de SRC-0402 a SRC-0404

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). César Benjamín. Corte documental [#406](https://github.com/xiidigital/PartyRole-Spec/commit/50102689219d01c02e29168be8fb0da87d2b7d28). Acceso el 26 de diciembre de 2026 a las 20:32–20:33 de México (27 en UTC).

| Fuente | W | Lista saliente | Citantes terminales | Par saliente ya documentado |
|---|---|---:|---:|---|
| SRC-0402 | W2972375652 | 92 | 7 | W2092140509 |
| SRC-0403 | W4320492242 | 53 | 2 | W1495712467 |
| SRC-0404 | W7239510002 | 7 | 0 | W4390048845 |

## Alcance y antecedentes

Las tres W aparecían como citantes en pares-entrantes-43.csv. El censo de 279 I de #404 y los recibos pendientes de #406 las dejan fuera de las semillas ya cubiertas. La revisión de rutas de consulta, registros de transporte y objetos JSON versionados no encontró consulta propia de esos campos. Las consultas anteriores OPENALEX-ID-08, 09 y 14 de metadatos omitían referenced_works. No se detectó reserva de alias ni de edición. Los DOI de Computers y Buildings coinciden con #406. En CEUR el índice mantiene 2025 y carece de DOI registrado, mientras que el evento y los derechos impresos son de 2024.

La cola externa original de 9.481 claves y su plan de lotes contienen las mismas W. Ninguna de las tres semillas pertenece al conjunto, por tanto tampoco a una reducción de 9.459 por supresión. No se dispuso de la lista reducida para comprobarla por separado. Las coincidencias de 22 destinos con la cola original no autorizan consultas nuevas.

## Captura y custodia

Una comprobación de cuota en GET /rate-limit, seguida de seis GET a api.openalex.org con pausa de 0,85 s tras cada respuesta y sin reintentos. Cargo imputado a cuota gratuita de 0,0003 USD, sin gasto adicional. En /works/{W} se solicitaron id, doi, title, publication_year y referenced_works. Son listas del índice sin filtro temporal. El campo llegó como lista no vacía en los tres casos. Un campo omitido quedaría indeterminado.

Para /works se usó filter=cites:{W},to_publication_date:2026-12-12 con per_page=100, cursor inicial * y los mismos cuatro campos de identidad. Cada primera página agotó el total declarado, con next_cursor nulo. El cero de CEUR corresponde al filtro aplicado. Los recibos no representan cobertura universal.

peticiones.jsonl conserva las horas UTC, huellas de transporte y de custodia, filtros, costes y cursores por huella. Los seis cuerpos saneados se custodian aparte, sin credenciales ni cursores reutilizables. La huella de transporte se registró al recibir cada respuesta y no se reconstruye desde el cuerpo saneado. proyeccion.json conserva W y DOI de citantes, sin títulos. Las referencias salientes solo aportan W.

## Cruces exactos

pares.csv orienta cada par del citante a la obra citada. De 161 pares distintos, tres ya constaban por la vía inversa de recuperación. Los otros 158 no figuran en los conjuntos cotejados. destino_previo_231 marca la presencia de la contraparte como destino de las listas de #404 (26 de 152). El cruce por W identifica tres I, una E1 y tres pendientes entre los destinos. W2048180810 conserva lectura insuficiente, W2972522875 un cierre documental y W4379794476 una gestión de acceso cerrada. Se mantienen las reservas. Los nueve citantes no enlazan por W con la cohorte ni por DOI con el inventario o catálogo comprobados. Una coincidencia de DOI solo sería pista.

Proyección de cobertura de 262 a 265 recibos terminales y de 263 a 266 listas entre 282 I. Se preservan el censo histórico 178/198, las 794 decisiones de 2.346 y las 1.552 pendientes. Queda por evaluar la pertinencia de los destinos y citantes sin enlazar. No se acredita saturación.

## Reproducción sin red

Desde esta carpeta, con Python 3.9 o posterior y la raíz del árbol exacto de #406 en RAIZ, ejecutar

    sha256sum -c SHA256SUMS
    python3 -B verificar.py "$RAIZ"
    python3 -B pruebas.py "$RAIZ"

El segundo argumento opcional de verificar.py apunta al directorio privado y permite contrastar las seis respuestas saneadas. Las pruebas alteran copias temporales.
