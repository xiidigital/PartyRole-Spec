# Apéndice rodante de bibliografías salientes posterior al corte de 198 I

Corte verificable de piloto: `05826e63a6933f36a71e823f97a530b94a19a95a` (#360), 201 I globales; catálogo 296. No modificar el censo firmado de 198 inclusiones, ni sus 178 recibos propios terminales. Esta adenda no adjudica E-05 ni suma obras nuevas por una mención.

Se enumeran 104 entradas bibliográficas completas por procedencia (no 104 trabajos únicos): Toyoshima 2019 SRC-0012/W3003391406, #358, 44 referencias pp. físicas 9–10; Telang, Kalia y Singh 2015 SRC-0179, #359, 43 referencias JATS secuencia ref001–ref043. También Merrell SRC-0190 #360, 17 referencias pp. físicas 6–7, separadas de la respuesta a revisores. Las tres manifestaciones son CC BY 4.0 y están versionadas. El generador exige que SRC-0190 conste I en el piloto cuando se usa `--include-merrell`; el patrón de numeración distingue el año 2019 de una etiqueta de referencia. No mezclar con las 225 entradas preparadas para la segunda adenda del censo 198.

En el JATS se reconocen 11 DOI literales; ningún DOI exacto apareció en catálogo, inventario 1969, cruce 364 ni adjudicación semántica 1708. Eso no acredita novedad ni exclusión. Tres localizadores para cotejo dirigido futuro: ref 5, 10.1109/TSC.2011.4; ref 13, 10.1023/A:1008319631231; ref 33, 10.1007/s10458-013-9233-1. No se efectuaron consultas nuevas. Los seis enlaces de Toyoshima por autor, título, año, sede y páginas se registran como cotejo bibliográfico; SRC-0001 y SRC-0172/W1577370705 ya I, no nuevos registros. SRC-0011 y SRC-0013 son expedientes en cola, SRC-0014 es de 2018, SRC-0145 no se localizó en custodia exacta previamente; no reintentar rutas fallidas. No declarar equivalencia entre versiones o cita en cuerpo por aparecer en la bibliografía.

## Insumos versionados (usar copia local del corte verificado)

- `ref/pub/pdf/SRC-0012_toyoshima-2019.pdf`, blob 9e3de0a0cd3fd4430798d6b19f4b09c9f9060ced, SHA-256 7f70fce25cca9f1bbc51ac15893b53f73d150dcf231a9f59ba1c029745492768.
- `ref/pub/SRC-0179-PMC-4634947.1.xml`, blob 982e26bd706549a46590b8be03f813cef4394083, SHA-256 6d4610d2ab455029b92a12a1d13ca90afaa5a15a1cd326019826f361f5eb3928.
- `ref/pub/SRC-0190_merrell-etal-2019.pdf`, blob bad9c7ac9c63664fa13b5d02bd036b746654ec45, SHA-256 6d768913f059871fdd16a721528ebe46e8388f604832fa4506c42e19db1cc14b, original cotejado e integrado con #360.
- `02-bibliografia/fuentes.csv`, blob 52f30cc87319d946ad06ce63b41c419af9c153d0; `registro-investigacion/piloto.csv`, blob 65ffd43fa359258c4c778ae2c43adc91db741e0f al corte #360.
- Inventario 1969 blob f281d75879a8c94e7334468c3f952f7e4f6a0953; cruce 364 bea40bd227a787525771af0dda9c517fa8bf1cad; adjudicación semántica 1708 7999906fc1e023f3b74896f4283880a66cc30673.

Ejecutar `python enumerar.py --toy RUTA_PDF_TOY --jats RUTA_XML --merrell RUTA_PDF_MERRELL --inventory RUTA_CSV_INVENTARIO --catalog RUTA_CSV_FUENTES --pilot RUTA_CSV_PILOTO --cruce RUTA_CSV_CRUCE --sem RUTA_CSV_SEM --include-merrell --out RUTA_SALIDA`. Python 3 y pdftotext en PATH. Dos regeneraciones de las tres salidas fueron idénticas byte por byte. Controles: identidad binaria de seis entradas, secuencia consecutiva de referencias, pertenencia I del origen, y 104 entradas exactas. No se incluyen originales duplicados ni datos de custodia privada.

Seguimiento: [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
