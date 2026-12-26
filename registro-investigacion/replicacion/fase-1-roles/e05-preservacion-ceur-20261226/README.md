# E-05 · preservación de dos textos CEUR y retención conservadora en P

Este bloque parte de main 3216065e3304241f4d1c43ae3d82985fe0a4ccc7, integrado por #341. Las dos ediciones exactas ya formaban parte de las identidades capturadas en la campaña de metadata; no se añadieron semillas, consultas ni filas al piloto.

## Ediciones preservadas

| Fuente local | Identidad capturada | Edición preservada | Licencia y destino |
|---|---|---|---|
| SRC-0309 | W7135890419; sin DOI asignado en el registro capturado | Oliveira, Nicoletti, Fumagalli, Engelberg y Guizzardi (2025), Toward an ontology-based modeling for risk management, CEUR Workshop Proceedings 4129, 7 páginas; https://ceur-ws.org/Vol-4129/short3.pdf | La primera página declara CC BY 4.0. Copia íntegra y sin modificar en ref/pub/SRC-0309_oliveira-risk-ontology-2025.pdf, con atribución y URL en el catálogo. |
| SRC-0310 | W7157077791; el registro OpenAlex relaciona el trabajo con el DOI arXiv 10.48550/arxiv.2604.23090 | Talukder, Mridul y Seneviratne (2026), Towards Automated Ontology Generation from Unstructured Text: A Multi-Agent LLM Approach, CEUR Workshop Proceedings 4246, 20 páginas; https://ceur-ws.org/Vol-4246/llms4kgoe-9.pdf | La primera página declara CC BY 4.0. El DOI arXiv no se asigna a esta edición CEUR ni se afirma identidad textual entre manifestaciones. La copia exacta y sin modificar está en ref/pub/SRC-0310_talukder-ontology-generation-2026.pdf. |

Los originales públicos se copiaron byte por byte desde las copias de investigación ya disponibles. El manifiesto y el verificador publican huellas solo de estas ediciones con CC BY 4.0 explícita; no incluyen rutas ni huellas de la custodia privada de origen.

## Resultado de lectura y alcance

La segunda lectura integral archivada en [#131, comentario 8083474726](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8083474726) conserva ambas identidades en P. Para W7135890419, la propuesta describe una red de ontologías para gestión del riesgo, pero el cotejo no establece un mecanismo de parte/rol transferible; el campo temático, por sí solo, no justifica E1 o E2. Para W7157077791, la edición CEUR distingue a una persona de una función de beneficiaria en un ejemplo, pero el pasaje cotejado no demuestra la realización de una instancia de rol. Tampoco se equipara la edición CEUR con la manifestación arXiv indicada en los metadatos. No se cambia piloto.csv, no se promueve ninguna decisión y no se reduce el saldo de selección.

## Reproducción

Desde la raíz del repositorio:

    python3 registro-investigacion/replicacion/fase-1-roles/e05-preservacion-ceur-20261226/verificar.py
    python3 -m unittest registro-investigacion/replicacion/fase-1-roles/e05-preservacion-ceur-20261226/test_verificar.py
    sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-preservacion-ceur-20261226/SHA256SUMS
    git diff --check

El verificador confirma los bytes base de piloto.csv y del prefijo previo de fuentes.csv, las dos filas bibliográficas agregadas, las entradas BibTeX, los títulos, el número de páginas, la licencia literal de primera página y las huellas de los dos PDFs públicos. Las pruebas negativas alteran una copia temporal de un PDF y verifican que el control de huella la rechace; no modifican las fuentes preservadas.

## Saldo

La base de #341 conserva 725 filas de piloto, 291 fuentes, 193 I y 17 E2. La cohorte histórica fija permanece en 673/2.346 decisiones definitivas y 1.673 pendientes; los recibos propios están en 176/195, con 19 sin recibo terminal. Si este bloque bibliográfico se integra, el catálogo pasa a 293 registros, mientras el piloto, la selección y la cobertura de recibos no cambian. La fase 1 permanece abierta.
