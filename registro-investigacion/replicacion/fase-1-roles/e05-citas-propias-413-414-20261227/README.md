# E-05 · Citas propias de SRC-0413 y SRC-0414

| Obra | W | Referencias | Citantes hasta 2026-12-12 |
|---|---|---:|---:|
| Ward y Henderson-Sellers (2009) | W2042468128 | 33 | 8 |
| Zhang (2008) | W2128189640 | 27 | 17 |

Los 85 pares orientados son distintos. Dos ya constaban en el cruce de 5.757 pares. Ambas obras citan a SRC-0406 (W2171156193), en cuya página entrante ocupaban las posiciones 28 y 16 respectivamente. Ello acreditaba esos dos pares, sin aportar las listas ni los recibos de ambas obras. Los antecedentes de resumen y lectura se conservan separados de estas consultas.

La revisión de 921 commits y 29.759 objetos de archivo de [#418](https://github.com/xiidigital/PartyRole-Spec/commit/2358c70737a664cb6e1ba7c2302f43a46e5b1af6) encontró 22 objetos con coincidencias. Los dos W coinciden con los registros incluidos en DOI, título normalizado y año. No se hallaron intentos propios anteriores ni coincidencias con las 63 reservas. La revisión de nombres y contenido incluye ZIP y gzip. Los objetos y rutas de Git se enumeran en historia.csv.

Las 84 contrapartes distintas incluyen una W del piloto y ninguna coincidencia directa de W con la cohorte fija. Trece figuran entre las contrapartes del cruce de 5.757 pares y 19 entre los 9.855 destinos con correspondencia en las 9.055 fichas. Las categorías se solapan. En pares.csv, piloto_W identifica la clave literal e I_censo_W contrasta además los puentes ya documentados en el censo de 289 I. Un cero indica ausencia de coincidencia en el conjunto indicado.

En el corte de #418, las dos altas externas elevan la cobertura proyectada de 272 a 274 recibos terminales y de 273 a 275 listas entre 291 I. La selección fija conserva 796 decisiones sobre 2.346 y 1.550 P/A. Las coincidencias bibliográficas son pistas para cotejo sin decisión de elegibilidad.

## Reproducción sin red

BASE418 designa la raíz del checkout citado. La custodia opcional requiere los cuatro cuerpos saneados y su archivo de huellas. La verificación pública reproduce los pares y los recuentos. El cotejo de campos de las respuestas requiere la custodia.

    python3 -B verificar.py "$BASE418"
    python3 -B verificar.py "$BASE418" "$CUSTODIA418"
    python3 -B pruebas.py
    python3 -B historia.py "$BASE418" | cmp - historia.csv

## Método de captura

La comprobación autenticada de cuota precedió a las solicitudes del 27 de diciembre de 2026 UTC. Se consumieron 0,0002 USD de la cuota gratuita, sin cargo adicional, con pausas superiores a un segundo y sin reintentos. El campo referenced_works procede de la obra exacta sin filtro temporal. Para cada serie entrante se empleó cites con to_publication_date, cien registros por página y cursor inicial de asterisco. La única página de cada serie agotó el total declarado. La proyección con sufijo -0 representa la lista saliente y el sufijo -1 corresponde a la primera página entrante.

Los recibos conservan la huella de la petición sin autorización, la del cuerpo recibido y la del JSON saneado. Las cabeceras privadas se omiten. En las respuestas entrantes la custodia retiene los resultados bibliográficos y los controles de filtros, total y cursor, sin URL de transporte. La huella de transporte queda como constancia histórica. La huella de custodia se comprueba con el JSON conservado.
