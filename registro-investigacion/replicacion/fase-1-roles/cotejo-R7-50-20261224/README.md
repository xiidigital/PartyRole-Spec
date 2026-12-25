# R7 · 50 cotejos dirigidos y una propuesta I parcial E-05

Base exacta posterior a #281: `f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b`. Expediente conjunto de [32 prioridades previas](README-previas32.md) y [18 delta](README-delta18.md), disjuntas de 97 cotejos ya registrados. Se conservan 50 P históricas, 50 consultas singleton HTTP 200, 40 índices presentes y 10 nulos; 52 aristas exactas en 21 páginas. Las gestiones de ficha y de texto se mantienen separadas, y el cierre administrativo de dos intentos (W3203047360 y W3108232653, #131 comentario 8051678819) eleva el total a 119 sin adjudicar esas obras. No se repiten impedimentos.

[Adenda I](adenda-I.json): sólo W3154360074/SRC-0228, candidata incluida para contraste parcial RQ04/RQ06 tras lectura e independiente, §4.2.2 pp12–14. Adapta el enfoque de agencia compartida de Bratman para distinguir responsabilidad prospectiva colectiva y su reparto acordado entre participantes. No atribuye la teoría original al autor ni afirma identidad persistente, mandato jurídico, rol tipificado, autoridad o implementación. [Ficha](../../../../02-bibliografia/SRC-0228.md) y [edición académica derivada CC BY 4.0](../../../../ref/pub/SRC-0228_piazza-2021-edicion-conceptual-seccion-4-2-2.html), tres pasajes de página, referencias y transformación explícitas; cita de terceros omitida y marcada, sin publicación del PDF original, contacto u original privado.

W4309402490 conserva P documental pese a contraste parcial revisado (CC BY-NC-ND 4.0); W7167026317 conserva P contextual sin custodia durable. Otras 49 P del corte quedan pendientes; no se consideran exclusiones ni nuevas I. Se añade exclusivamente una fila a piloto y una fuente, conservando los prefijos completos. 570 filas/215 fuentes, 557 definitivas y 120 I proyectadas tras integrar (dos I nuevas R7 acumuladas fuera del universo original). Histórico 2346/555 definitivas/118 I/1791 pendientes sin cambio. No se acredita novedad bibliográfica absoluta cuando la identidad histórica carece de identificadores; el cruce exacto W/DOI/título contra inventario, piloto y fuentes no devuelve coincidencia.

## Reproducción offline

Desde un checkout con historia de la base y los archivos candidatos, sin red:

```sh
E=registro-investigacion/replicacion/fase-1-roles/cotejo-R7-50-20261224
python3 "$E/verificar.py" --repo . --expediente "$E" --self-test > /tmp/partyrole-r7-50-1.json
python3 "$E/verificar.py" --repo . --expediente "$E" --self-test > /tmp/partyrole-r7-50-2.json
cmp /tmp/partyrole-r7-50-1.json /tmp/partyrole-r7-50-2.json
cmp /tmp/partyrole-r7-50-1.json "$E/resultado-verificacion.json"
```

El verificador lee los CSV base por commit exacto y coteja sus huellas, 50 registros históricos y aristas contra páginas archivadas, sus cruces y 30 pruebas negativas (12+11+7); confirma los prefijos y una sola fila en cada CSV, además del derivado exacto y tres anclas. Dos ejecuciones reales del mismo núcleo combinado en memoria sobre réplicas de los archivos públicos exactos (inventario recuperado por conector, CSV base y raw anclados, adenda reproducida byte a byte) dieron salida idéntica exitosa. No se afirma ejecución literal del checkout Git final; el entorno de sólo lectura no permite montar un checkout candidato. No se conservan ni reproducen índices o abstracts privados. La reproducción de las procedencias públicas no reconstruye respuestas singleton ni acredita permisos futuros. Requiere revisión exacta antes de integrar.
