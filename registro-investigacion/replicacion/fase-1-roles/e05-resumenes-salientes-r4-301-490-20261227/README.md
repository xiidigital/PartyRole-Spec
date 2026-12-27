# E-05 · R4 · Posiciones 301–490 de la cola externa

César Benjamín · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Corte [#408](https://github.com/xiidigital/PartyRole-Spec/commit/213b5c8cf1b9898c1d9b85dbdf78455d4f577ac7). 26 de diciembre de 2026, 20:48 de México (27 en UTC).

La única petición de obras fue la del lote 4, con 99 W. El control preventivo de privacidad se activó al recibir HTTP 200. Se interrumpió la ronda sin conservar ni reconstruir el cuerpo, sin determinar qué patrón se activó y sin reintentos. La huella de transporte y longitud acreditan la recepción, sin permitir comprobar ahora el contenido, total, identidad o presencia de índices. El lote 5 de 90 W permanece sin consultar. No hay nuevos resúmenes evaluables ni orden de originales derivado de esta recepción. Sin cambios en las 794 decisiones de 2.346 ni en las 1.552 pendientes.

## Selección y reserva

La cola de 190 corresponde a las últimas posiciones de las 490 originales. Se excluyeron las 200 ya atendidas y las 100 retenidas en el lote 3, cuyo cuerpo sigue fuera de custodia. Los identificadores son disjuntos de la cola de 223 y de las 2.476 W solicitadas en los lotes 71–95 de metadatos. Esto descarta solapamiento con cualquier selección de 155 extraída de esos lotes. La cola de 155 no pudo cotejarse individualmente por un error de acceso a su archivo.

Se contrastaron los recibos previos, las reservas históricas de la primera ronda y los objetos Git incorporados de #407 a #408. No apareció un intento nuevo de consultar el resumen de las 190 W. La única mención detectada en el incremento por W o DOI fue una coincidencia de título en el cotejo del lote 75. La posición 328, W1986429088 (10.1145/1082960.1082970), comparte título con W3160304260 (10.1145/1082983.1082970). Se retiró de la petición por prudencia hasta determinar las manifestaciones, sin fusionarlas ni trasladar evidencia. El resto conservó el orden y la numeración originales.

## Procedencia y comprobación

Tras GET /rate-limit se esperó un segundo antes de GET /works en api.openalex.org. Filtro ids.openalex con las W unidas por barra vertical, per_page=100, page=1, corpus=core y select=id,doi,title,publication_date,publication_date_precision,abstract_inverted_index. Se aplicaron los mismos filtros preventivos de la ronda precedente. Consumo de cuota gratuita de 0,0001 USD. El registro de petición conserva la huella del GET sin credenciales. La custodia contiene solo las colas, el registro previo de peticiones, la ruta solicitada y el manifiesto de integridad.

Desde esta carpeta con Python 3.9 o posterior y el árbol de #408 en RAIZ, ejecutar

    sha256sum -c SHA256SUMS
    python3 -B verificar.py "$RAIZ"
    python3 -B pruebas.py "$RAIZ"

El segundo argumento opcional de verificar.py señala la carpeta privada para cotejar las dos colas originales y los recibos de los lotes 1–3. El verificador reproduce la delimitación por W y las reservas. No ejecuta consultas ni valida el cuerpo descartado.
