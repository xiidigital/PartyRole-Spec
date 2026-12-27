# E-05 · Citas propias de SRC-0405 a SRC-0410

Corte de Git [#411](https://github.com/xiidigital/PartyRole-Spec/commit/6b6a2e6f7b7183a3edce35e2a68bd455bee1c2fe). Seguimiento de #131 y #76. El 27 de diciembre de 2026 UTC se comprobaron seis listas propias y seis recibos terminales. La cobertura documental calculada sobre las 288 inclusiones pasa de 265 a 271 recibos entrantes y de 266 a 272 listas salientes. Permanecen sin cobertura acreditada 17 y 16 respectivamente. La cohorte fija conserva 794 decisiones sobre 2.346 y 1.552 P/A. No se adjudicaron obras ni se amplió el catálogo.

| Fuente | W | Referencias | Citantes | Páginas entrantes |
|---|---|---:|---:|---:|
| SRC-0405 | W4386508424 | 50 | 20 | 1 |
| SRC-0406 | W2171156193 | 3 | 66 | 1 |
| SRC-0407 | W2106390965 | 12 | 17 | 1 |
| SRC-0408 | W2032470582 | 6 | 83 | 1 |
| SRC-0409 | W2148223342 | 20 | 5.370 | 54 |
| SRC-0410 | W3040098638 | 17 | 94 | 1 |

Las 108 referencias apuntan a 104 W distintas y los 5.650 registros entrantes corresponden a 5.646 W distintas. Al orientar cada par desde quien cita hacia la obra citada, W4386508424 → W3040098638 consta en ambas direcciones de recuperación. Resultan 5.757 pares distintos. Hay 16 coincidencias con los conjuntos anteriores identificados en el manifiesto y 5.741 sin coincidencia en esos conjuntos. No se infiere novedad científica ni saturación.

## Antecedentes y límites

La cabeza 958ebe5c3bbbb37ee32f63106ba72eb55b77db82 pasó la revisión automática sin hallazgos y coincide en árbol con la integración. El verificador de la ronda externa confirmó los dos maestros completos. Se rastrearon las W y los prefijos DOI en 29.549 objetos de archivo y 905 commits de las referencias locales, incluidos ZIP y gzip, sin reconocimiento óptico. historia.csv recoge coincidencias literales, incluidas menciones indirectas y metadatos. La W de SRC-0405 figuraba como citante R1 y en el censo previo de metadatos. Las otras cinco eran destinos. Las consultas de títulos o índices no solicitaban estas listas. No se identificaron recibos propios anteriores, intentos del mismo campo o alias impeditivos. Una referencia al artículo desde otra obra no acredita la lista propia. La atribución exige W y DOI exactos, título normalizado y año.

## Método

Se verificó la cuota gratuita de OpenAlex. Seis GET individuales solicitaron id, doi, title, publication_year y referenced_works. Las 59 páginas entrantes solicitaron los cuatro campos de identidad con cites, to_publication_date hasta el 12 de diciembre de 2026, tamaño 100 y cursor inicial asterisco. Las listas salientes no llevan filtro de fecha. La comprobación exigió los dos filtros devueltos, paginación encadenada por huella, ausencia de W repetidas entre páginas, total declarado y último cursor nulo. Se usó una pausa de 1,15 segundos tras cada respuesta. Consumo gratuito de 0,0059 USD sin reintentos ni disparos preventivos de privacidad. No se solicitaron resúmenes ni textos completos.

La proyección publica solo identificadores de las obras por página, con el orden del índice. El sufijo -0 identifica la lista saliente. Los demás sufijos indican la página entrante. Los recibos distinguen la huella de transporte de la del JSON saneado, que conserva los campos seleccionados y reduce los metadatos de paginación. Las huellas de transporte no se reconstruyen a partir de la custodia. No se conservan cursores reutilizables.

## Comprobación sin red

Ejecutar desde la carpeta de la proyección con la raíz de #411 y, opcionalmente, la carpeta privada como segundo argumento.

    python3 -B verificar.py /ruta/repo
    python3 -B verificar.py /ruta/repo /ruta/private
    python3 -B pruebas.py

El cotejo privado verifica cada vector contra las identidades y los índices saneados. El rastreo histórico opcional usa historia.py con argumento repo desde un directorio que contenga el árbol limpio repo en #411 y las mismas referencias Git. La captura queda archivada aparte para documentación y no debe repetirse.
