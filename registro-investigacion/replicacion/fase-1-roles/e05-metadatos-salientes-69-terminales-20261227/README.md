# E-05 · Metadatos de destinos salientes · Corte parcial del 27 de diciembre de 2026

Se recuperaron 6.849 registros con W exacta de OpenAlex. La consulta quedó interrumpida en el lote 70. El alcance es documental. El piloto conserva 791 decisiones de 2.346 y 1.555 P/A. Quedan pendientes el cotejo de manifestaciones y la lectura de fuentes. Ningún resultado de esta serie implica inclusión, exclusión, novedad científica ni saturación.

## Selección y antecedentes

El punto de partida es el [índice de destinos de #404](https://github.com/xiidigital/PartyRole-Spec/blob/a8f85f9adff04b87318273b4e5de240827a60533/registro-investigacion/replicacion/fase-1-roles/e05-salientes-231w-20261227/destinos.csv). De los 9.855 destinos, 9.687 carecían de enlace por W a la cohorte y al piloto. El censo original identificó 206 con título y fecha. Se omiten todos. Los 9.481 restantes se distribuyeron en 95 lotes ordenados. El plan original y su lista se conservan como antecedentes. El plan no representa las peticiones ejecutadas.

Se rastrearon los identificadores W literales en 29.320 objetos de archivo y 891 commits alcanzables desde #404, incluidos miembros de contenedores ZIP. El inventario de 608 objetos con coincidencia permite revisar los localizadores por blob. Las rutas de Git son representativas cuando varias versiones comparten contenido. La revisión distingue objetos propios de entradas en listas de referencias, trabajos relacionados, aristas y cruces sin identidad. No cubre referencias sin W literal, imágenes ni texto que requiera reconocimiento óptico. La revisión de los cambios posteriores de la rama documental de #119 no aportó nuevos destinos.

El detalle de las 22 reservas adicionales figura en [previos.csv](previos.csv). Se localizaron 17 citantes con título y año, dos fichas de índice con título y año y tres consultas previas con DOI y título. Estas tres observaciones no certifican año de publicación. Entre los 22 estaban las tres mutuas, una de las otras referencias múltiples y 18 de origen único. Quedaron 9.459 W, de las cuales 1.168 tienen varios orígenes y 8.291 tienen uno. No se desplazaron identificadores entre lotes.

## Consulta y detención

Se usó únicamente la [API oficial de OpenAlex](https://help.openalex.org/api/get-single-entities/) y se verificó la [capacidad gratuita](https://help.openalex.org/api/authentication/) antes de empezar. La forma efectiva fue GET /works con filtro ids.openalex de hasta cien W unidas por barra vertical, per_page=100, page=1 y corpus=core. La selección fue id,doi,title,publication_date,publication_date_precision,type,language,is_pulled,is_retracted,is_xpac. Se omitieron updated_date y parent_works del plan para minimizar los datos. Sin texto completo, autores ni resúmenes. Las 70 peticiones de lista consumieron 0,0070 USD de cuota gratuita. No hubo reintentos.

Cada recibo consigna los identificadores en orden, los tiempos UTC y las huellas SHA-256 de la petición sin cabeceras («GET » seguido de la URL literal sin salto de línea) y del cuerpo recibido. En los 69 lotes terminales la cuenta coincide con el número de filas, cabe en una página y no aparece next_cursor. El resultado se atribuye solo a la W exacta. No se observaron alias en merged_ids ni resultados ajenos en esos lotes. Un alias no acredita identidad de edición. La ausencia en core no demuestra inexistencia.

| Estado | W | Control |
|---|---:|---|
| Exacta | 6.849 | [Proyección](proyeccion.jsonl) de los 69 lotes terminales |
| Sin devolución en core | 36 | [Reservas de cobertura](no-devueltas-core.txt) |
| Lote 70, sin validar | 98 | [Reserva sin reintento](reserva-70.txt) |
| Lotes 71 a 95 | 2.476 | [Sin ejecutar](no-ejecutadas-71-95.txt) |

La petición 70 recibió HTTP 200. Un patrón preventivo de privacidad interrumpió el proceso antes de guardar el cuerpo o validar su contenido. La regla cubre tanto cadenas de autorización como posibles direcciones de correo y puede activarse sobre títulos inocuos. Se desconoce cuál fue el patrón. La huella y el tamaño de 43.161 bytes se conservan en [recibos.jsonl](recibos.jsonl). Las 98 W cuentan como intentadas. Se desconoce el recuento de resultados de esa página. Se mantiene separado el grupo nunca ejecutado. La custodia contiene 70 peticiones sin cabeceras y 69 cuerpos verificados, fuera del expediente público.

## Fecha, identidad y prioridad de lectura

La fecha de publicación se evalúa fuera de la API al 12 de diciembre de 2026 inclusive. Una precisión mensual o anual define un intervalo completo. Hay 6.187 registros cuyo intervalo termina dentro del corte, dos intervalos que lo cruzan, 660 sin precisión y cero con intervalo enteramente posterior. Dos W de 2026, W7155417050 y W7166799334, solo tienen precisión anual. El [cotejo](cotejo.csv) conserva la precisión individual y deja sin clasificar la fecha cuando falta la precisión.

Los DOI se normalizaron por prefijo y caja. El título se comparó con normalización Unicode, caja y separación de palabras en el inventario de 1.969 y el catálogo de #404. El cotejo por DOI añade las claves literales de la cohorte y del piloto. W187814336 coincide por DOI con SRC-0291 y SRC-S-0196, ya I. W2893296467 coincide con SRC-0146. Ocho títulos adicionales requieren comprobación de identidad. No se traslada un dictamen entre manifestaciones. Las reservas de fecha se ordenan antes que las de identidad.

La [cola de lectura](priorizacion.csv) comprende 6.178 candidatos sin cruce localizado en esos índices, con título y fecha dentro del corte. Las señales son léxicas y reproducibles en analisis.py. R1 reúne 94 títulos que combinan rol con modelado o participación. R2 reúne 484 con rol aislado o con modelado y participación. De los restantes, R3 prioriza 870 citados por varios orígenes y R4 conserva 4.730 de origen único. Dentro de cada grupo se ordena por número de orígenes y W. Por ejemplo, W2119129132 y W2153234934 tienen diez orígenes cada una. Interesa contrastar cómo distinguen ejercicio y asignación en sociedades de agentes. El título por sí solo no demuestra que distingan esos mecanismos. La multiplicidad tampoco garantiza independencia de fuentes. El vocabulario favorece ciertos idiomas y puede producir coincidencias incidentales. No se descarta ninguna obra por ausencia de señal.

## Reproducción sin red

Usar Python 3.11 o posterior y un clon completo con el commit de #404. Desde este directorio se puede ejecutar la primera instrucción con el expediente público. La segunda comprueba además los originales bajo custodia, el rastreo histórico completo y los CSV originales del censo descomprimido. Las tres opciones son independientes.

```sh
python3 -B verificar.py RUTA_REPOSITORIO
python3 -B verificar.py RUTA_REPOSITORIO --historial --custodia RUTA_CUSTODIA --censo RUTA_CENSO
```

El verificador reconstruye las tablas, comprueba el manifiesto, 17 controles negativos y cinco límites temporales. La proyección contiene los campos seleccionados por lote. Solo la verificación con custodia reproduce además los cuerpos y peticiones contra sus huellas. captura.py documenta la adquisición original y no debe ejecutarse. El archivo de censo de entrada tiene SHA-256 d4961f2d0ef84c78fc6db1bd753786c5801fa92cde6816c51f53e2c9509129a6. Los localizadores internos del censo se mantienen fuera de la proyección. La atribución de los metadatos corresponde a OpenAlex.
