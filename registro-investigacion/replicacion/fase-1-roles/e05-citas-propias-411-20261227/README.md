# E-05 · Citas propias de SRC-0411

El 27 de diciembre de 2026 UTC se verificaron 19 referencias y 33 citantes de W326827024. De los 52 pares orientados, W2296564582 → W326827024 ya constaba en la lista del citante, posición 5. Los demás 51 carecen de coincidencia en los conjuntos cotejados. La cobertura global del corte [#412](https://github.com/xiidigital/PartyRole-Spec/commit/ba4ab822fb7ab71119496634a7ad15169383a3fd) alcanza 272 recibos entrantes terminales y 273 listas salientes entre 289 inclusiones. Faltan 17 y 16 respectivamente. No se deduce saturación ni novedad.

## Identificación y límites

Meneguzzi, Telang y Singh (2013), [A First-Order Formalization of Commitments and Goals for Planning](https://doi.org/10.1609/aaai.v27i1.8632). Se cotejaron W, DOI, año y título normalizado. El rastreo de W y prefijos DOI en 29.568 objetos de archivo y 907 commits, incluidos ZIP y gzip, dio 31 objetos con señal. La revisión distinguió los metadatos del lote 76 y la criba del bloque 155 de una consulta de citas propias. La lista de W2296564582 contiene la obra como destino. No se encontró otro intento de estos campos, alias impeditivo ni reserva de edición en el material disponible. El rastreo literal no incluye reconocimiento óptico.

La consulta de cuota acreditó saldo gratuito. Se realizaron dos GET exactos a OpenAlex, separados por más de un segundo. La lista saliente carece de filtro temporal. Los citantes se filtraron por W y fecha hasta el 12 de diciembre de 2026. La única página agotó el total declarado con cursor final nulo. Consumo de 0,0001 USD de cuota gratuita, sin reintentos ni alertas de privacidad. Se preservan por separado huellas de transporte y de JSON saneado. El sufijo -0 de la proyección señala referencias y -1 identifica la página de citantes. La proyección conserva las W en orden, sin títulos de las contrapartes.

## Reproducción sin red

Los expedientes son hermanos dentro de fase-1-roles. Cada verificador necesita los maestros de su corte. Preparar dos árboles limpios de Git con los siguientes commits y ejecutar desde fase-1-roles de la rama documental.

    python3 -B e05-citas-propias-405-410-20261227/verificar.py /ruta/base411
    python3 -B e05-citas-propias-405-410-20261227/pruebas.py
    python3 -B e05-citas-propias-411-20261227/verificar.py /ruta/base412
    python3 -B e05-citas-propias-411-20261227/pruebas.py

La base de las seis primeras fuentes es 6b6a2e6f7b7183a3edce35e2a68bd455bee1c2fe y la de la adenda es ba4ab822fb7ab71119496634a7ad15169383a3fd. El segundo argumento opcional de cada verificador es el directorio de custodia correspondiente. El verificador de la adenda incorpora las seis listas y recibos anteriores al censo y coteja también sus pares. Los dos cortes mantienen 794 decisiones de 2.346 y 1.552 P/A. La diferencia de denominador global se debe al alta de SRC-0411 en #412.
