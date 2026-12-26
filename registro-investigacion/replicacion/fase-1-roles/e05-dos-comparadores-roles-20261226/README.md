# Dos comparadores externos: concepto de rol, entidad qua y tipos de rol

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). Corte base: `2b156a3fafd2396487a20b4119a97a8b38dad819` (#365).

## Identidad y custodia

| W / fuente | Publicación | Manifestación verificada |
|---|---|---|
| W50216991 / SRC-0145 | Vieu, Borgo y Masolo (2008), *Artefacts and Roles: Modelling Strategies in a Multiplicative Ontology*, FOIS, pp. 121–134, [DOI](https://doi.org/10.3233/978-1-58603-923-3-121). | [Copia de autores en LOA](https://www.loa.istc.cnr.it/old/Papers/VieuBorgoMasoloFOIS08.pdf), 14 páginas. |
| W1866502857 / SRC-0173 | Henriksson, Pradel, Zschaler y Pan (2008), *Ontology Design and Reuse with Conceptual Roles*, [DOI](https://doi.org/10.1007/978-3-540-88737-9_9). | [Copia académica de autor](https://steffen-zschaler.de/assets/pdf/roles_in_ontologies_2008.pdf), 15 páginas. Huella idéntica a la registrada en el cotejo de 16 y 24 de diciembre. |

Las dos copias se consultaron íntegramente mediante sus URL exactas, HTTP 200 en la comprobación del 26 de diciembre, y se conservan para investigación privada: se cotejaron bytes, número de páginas, identidad, localizadores y SHA-256 y se verificó la recuperabilidad de ambas copias sin exponer originales ni datos de contacto. No se constató licencia de redistribución explícita en ellas; la accesibilidad pública no equivale a permiso de publicación. No se afirma equivalencia byte a byte con las manifestaciones editoriales de los respectivos DOI. La [primera lectura de SRC-0145](../../../../02-bibliografia/salientes-prioritarias.md) y el [cotejo contextual de SRC-0173](../../../../02-bibliografia/roles-contexto-fase-1.md) se mantienen intactos; esta nota ratifica los pasajes con las manifestaciones conservadas.

La correspondencia W/DOI se documenta en [cruce-364](../cruce-historicos-364-20261222/cruce-364.csv), filas físicas 23 y 176, y [prior-keys.jsonl](../resumenes-r2-b6-181-210-20261218/prior-keys.jsonl), líneas 22 y 175. No hay decisión textual trasladada de esas claves históricas. La búsqueda exacta por W, DOI, SRC y título no encuentra las dos identidades en el inventario 1.969 ni en el piloto congelado de 572 filas; no hay alias en el piloto de base. Se registran fuera de la cohorte fija, sin redefinir el denominador 2.346.

## Mecanismos comparables y límites

| Fuente y localizador | Aporte conceptual | Límite |
|---|---|---|
| SRC-0145, §§3.1–3.2, pp. físicas 8–11, figs. 1–3; §4, pp. 11–13 | El concepto de rol es definido por descripción; la clasificación se sitúa en el tiempo. La entidad qua individual depende de quien desempeña el papel y de la contraparte, y puede portar propiedades diferenciadas. Permite representar varios papeles simultáneos de una parte sin confundir o multiplicar a la parte misma. | Inherencia específica no equivale a una relación de constitución susceptible de sustituir al portador. Es una propuesta de modelado, no prueba nombramiento, acto o autoridad de una persona concreta. |
| SRC-0173, §2.1, pp. físicas 3–4; §§4.2–4.3, pp. 9–13, listados 1.4–1.5 | Separación de tipos base y tipos de rol; el puente terminológico impone compatibilidad y no sustituye una aserción sobre individuos. Los tipos disjuntos permiten contrastar dos interpretaciones: conjunción que produce una clase insatisfacible en el caso examinado y disyunción con consecuencias no monotónicas. | El modelo es estático; la compatibilidad de tipos no acredita nombramiento ni ejercicio, y la clase lógicamente insatisfacible no es vacancia de una posición. |

Ambas propuestas son I parciales de etapa 2, conservando P en etapa 1. Aportan contrastes para RQ-03, RQ-04, RQ-05 y RQ-06. El primer modelo reifica conceptos y entidades particulares; el segundo usa tipos de rol sin requerir un individuo adicional por papel. No son representaciones equivalentes y no se infiere continuidad jurídica ni autorización en ningún ejemplo.

## Reproducción

`fuentes-externas.json` fija la identidad, localizadores, tamaño y SHA-256 de las copias. `pilot-addendum.csv` contiene las dos filas propuestas; el piloto y catálogo de base se verifican por blob. El verificador comprueba los dos alias, la ausencia de las claves en los dos anclajes congelados, la preservación del prefijo del piloto y la permanencia del catálogo. Opcionalmente, con la custodia privada autorizada, coteja las dos huellas; no descarga documentos. Ejecutar:

    python verificar.py --snapshot-dir RUTA_BASE --piloto-candidato RUTA_CANDIDATO/piloto.csv
    sha256sum -c SHA256SUMS

Candidatura: 736 filas de piloto y 207 I globales, catálogo 297, 677/2.346 decisiones históricas definitivas y 1.669 pendientes. Ambas fuera de cohorte; no se contabilizan como dos decisiones nuevas históricas. La cobertura entrante previa de 182 terminales entre 205 I no acredita recibo para ninguna de las dos nuevas. No se declara saturación ni cierre.
