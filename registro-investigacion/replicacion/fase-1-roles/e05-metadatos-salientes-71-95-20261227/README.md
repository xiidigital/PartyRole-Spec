# E-05 · Destinos salientes del 71 al 95 · 27 de diciembre de 2026

Los 25 lotes agotaron la cola de 2.476 W que permanecía sin ejecutar en el [expediente anterior](https://github.com/xiidigital/PartyRole-Spec/blob/d57fe2e0e5b5430e83c5337542d9fe31787652ba/registro-investigacion/replicacion/fase-1-roles/e05-metadatos-salientes-69-terminales-20261227/README.md). Se obtuvieron 2.206 registros por W exacta. Las otras 270 W quedan pendientes de contraste. Se mantienen las 794 decisiones de 2.346, las 1.552 P/A y las 282 I de #406. Las señales de lectura no conceden elegibilidad ni demuestran saturación.

## Alcance y procedencia

La base científica corresponde al commit 50102689219d01c02e29168be8fb0da87d2b7d28 de #406. La cola y las reservas se anclan en d57fe2e0e5b5430e83c5337542d9fe31787652ba, cabeza de #407. El nombre no-ejecutadas-71-95.txt conserva el estado al inicio del bloque. Para el resultado consultar [lotes.csv](lotes.csv) y [cotejo.csv](cotejo.csv).

El historial hasta #404 se comprobó con el verificador de #407. El nuevo control recorre los 112 objetos adicionales de archivo o commit hasta la cabeza documental. Solo aparecen las W solicitadas en cinco artefactos de control. Se verificaron contra la proyección anterior, los recibos, la cola, las reservas y las 22 consultas o fichas previas. No se encontraron nuevos antecedentes propios con W literal. El rastreo no permite descartar fichas registradas bajo otra identidad o sin W. No se consultaron las 206 W ya documentadas por el censo, las 22 reservas adicionales ni las 6.983 W ya intentadas. Estas últimas incluyen las 36 sin devolución y las 98 del lote 70. No se reconstruyó el cuerpo del lote 70.

Se usó [OpenAlex](https://help.openalex.org/api/get-single-entities/) tras comprobar la [cuota gratuita](https://help.openalex.org/api/authentication/). Cada petición GET /works filtró ids.openalex con hasta cien W, separadas por barra vertical, con per_page=100, page=1 y corpus=core. Se seleccionaron id, doi, title, publication_date, publication_date_precision, type, language, is_pulled, is_retracted e is_xpac. Se conservó el filtro preventivo de privacidad del bloque anterior. Cada solicitud empezó al menos 0,75 segundos después del fin de la anterior. Las 25 listas consumieron 0,0025 USD de cuota gratuita. Se guardan tiempos UTC y SHA-256 de «GET » seguido de la URL literal sin salto de línea, y del cuerpo recibido. Las peticiones sin cabeceras y las respuestas originales quedan fuera del expediente público.

## Resultados y límites

Las 25 respuestas HTTP 200 tienen recuento igual a las filas, una página y ningún cursor siguiente. No se observaron alias en merged_ids ni filas ajenas. Las equivalencias por fusión, de aparecer, requerirían revisión separada. Las [270 W sin devolución](no-devueltas-core.txt) se reparten entre los lotes 88, 89, 90 y 91 con 26, 98, 99 y 47 respectivamente. La ausencia en core no determina el motivo ni prueba inexistencia. En conjunto ambos bloques suman 94 lotes terminales con 9.055 W exactas y 306 sin devolución. Las 98 W intentadas del lote 70 siguen sin validar.

El corte inclusivo del 12 de diciembre de 2026 se aplicó localmente. Hay 1.940 intervalos que terminan hasta esa fecha, 66 que la cruzan, 200 sin precisión y ninguno enteramente posterior. Se conserva la precisión anual, mensual o diaria. W7124180303 tiene la señal is_pulled y requiere examen independiente.

El cotejo toma el inventario de 1.969, el catálogo y las claves del piloto y la cohorte de #406. Compara además los DOI y títulos de la proyección de los 69 lotes. El DOI se normalizó por prefijo y caja. Los títulos se compararon tras normalización Unicode y separación de palabras. W2953698673 coincide por DOI con SRC-S-0726, aún pendiente. W4229716508 coincide por DOI con una clave E2 del piloto. Las coincidencias de identificador y las 23 coincidencias adicionales de título requieren comprobar la manifestación. No se trasladó decisión alguna.

La [priorización](priorizacion.csv) reserva primero las alertas, las fechas dudosas y las identidades pendientes. Quedan 23 títulos R1 con rol y participación o modelado, 110 R2 con rol aislado o con modelado y participación, y 1.783 R4 sin esas combinaciones. Todos los destinos de este bloque proceden de un único origen y por ello no se genera R3. Entre las pistas R1 interesa distinguir colaboración basada en roles (W4249152644), relación entre rol, proceso y evento (W4251607381) y contexto normativo de agentes (W4392409079). Las palabras del título sirven para ordenar la lectura y pueden reflejar otros usos de rol. No se han leído los originales en esta operación.

## Reproducción local

Usar Python 3.11 o posterior y un clon completo que contenga el commit de #407 y sus antecedentes. Ejecutar desde este directorio. La segunda forma compara las 25 respuestas y peticiones conservadas con las huellas y la proyección pública.

```sh
python3 -B verificar.py RUTA_REPOSITORIO
python3 -B verificar.py RUTA_REPOSITORIO --custodia RUTA_CUSTODIA
```

El verificador funciona sin red, comprueba el manifiesto y reproduce el alcance, los cruces y la priorización. Incluye 17 controles negativos y cinco límites de fecha. captura.py documenta la adquisición única. No ejecutar de nuevo. Los metadatos proceden de OpenAlex.
