# E-05 · Citas propias de la tesis OREA (SRC-0415)

El 27 de diciembre de 2026 UTC se recuperaron 78 referencias de W3006834538. La consulta de citantes en OpenAlex hasta el 12 de diciembre de 2026 devolvió cero resultados, con total declarado cero y cursor final nulo. Ese cero describe el índice y el filtro al consultar. No descarta otras citas.

## Identidad y antecedentes

La tesis doctoral de Mahamadou Belem de 2009 carece de DOI en el registro consultado. El objeto 93 de OPENALEX-ID-08 identifica por W, título, autor, año, tipo y ubicación la versión institucional incluida en #419. La referencia al 1 de enero solo fija el año. El capítulo W1666452064 permanece separado. El cotejo del registro propio confirma W, título literal, año y DOI nulo. La captura previa de metadatos omitió el campo de referencias.

La revisión de 923 commits y 29.786 objetos de archivo encontró 61 objetos con señal. La tesis ya aparecía como citante de W2039048406 en la página 8, posición 33. El par se confirma ahora en dirección saliente. La contraparte corresponde a la inclusión con clave de piloto 10.1017/s0269888905000317. Las gestiones de originales, la lectura y la presencia como citante no aportaban lista propia ni recibo entrante. No se repitieron accesos documentales.

## Cobertura y reproducción

La base [#419](https://github.com/xiidigital/PartyRole-Spec/commit/ab1cab4c319399e546dabf5b7e5d8e89a6699bb2) contiene 292 I, 272 recibos terminales y 273 listas. Esta adenda aislada proyecta 273 y 274. SRC-0413 y SRC-0414 se marcan fuera del expediente para no atribuirles resultados de otra captura. Con el expediente hermano de #418, la cobertura proyectada alcanza 275 y 276, con 17 recibos y 16 listas pendientes. La selección fija conserva 797 decisiones de 2.346 y 1.549 P/A. No hay dictámenes derivados de citas.

El censo y los pares indican coincidencias exactas de W. La columna piloto_W coteja el ID literal y la columna I_censo_W recupera además los puentes de las I ya acreditados en el censo de 289. El cruce con 43 semillas identifica el par previo. Las 13 coincidencias entre los 9.855 destinos y las 12 entre las 9.055 fichas no presuponen elegibilidad. Las columnas de cruce no son disjuntas.

Desde este directorio, BASE419 designa la raíz de un checkout del commit indicado. El argumento opcional de custodia contiene solo las dos respuestas saneadas y su archivo de huellas. El último control usa la carpeta de la captura de SRC-0413 y SRC-0414.

    python3 -B verificar.py "$BASE419"
    python3 -B verificar.py "$BASE419" "$CUSTODIA419"
    python3 -B pruebas.py
    python3 -B historia.py "$BASE419" | cmp - historia.csv
    python3 -B conciliar.py "$EXPEDIENTE418"

## Método de captura

La comprobación autenticada de cuota precedió a las solicitudes del 27 de diciembre de 2026 UTC. Se consumieron 0,0001 USD de la cuota gratuita, sin cargo adicional, con pausas superiores a un segundo y sin reintentos. El campo referenced_works procede de la obra exacta sin filtro temporal. Para cada serie entrante se empleó cites con to_publication_date, cien registros por página y cursor inicial de asterisco. La única página de cada serie agotó el total declarado. La proyección con sufijo -0 representa la lista saliente y el sufijo -1 corresponde a la primera página entrante.

Los recibos conservan la huella de la petición sin autorización, la del cuerpo recibido y la del JSON saneado. Las cabeceras privadas se omiten. En las respuestas entrantes la custodia retiene los resultados bibliográficos y los controles de filtros, total y cursor, sin URL de transporte. La huella de transporte queda como constancia histórica. La huella de custodia se comprueba con el JSON conservado.
