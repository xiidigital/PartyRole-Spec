# E-05 · Doce prioridades de lectura en reserva

Una única consulta dirigida de OpenAlex sobre las 12 claves derivadas de las 105 referencias se detuvo por el control preventivo de alcance aplicado al lote completo. El 27 de diciembre de 2026 a las 04:24 UTC el transporte devolvió HTTP 200 y consumió 0,0001 USD de cuota gratuita. No se conservó el cuerpo ni se dividió o repitió el lote.

El [registro de 12 reservas](ledger-12.csv) mantiene la identidad de la solicitud separada de la respuesta. El HTTP es común al lote. No consta cuántas fichas devolvió el índice, qué W activó la precaución, ni si hubo resúmenes presentes o nulos. La regla preventiva puede producir falsos positivos. La ausencia de cuerpo impide reproducir el disparo o comprobar de nuevo la huella del contenido. La huella de transporte se conserva como constancia del recibo.

## Procedencia y límites

La [cola](cola.csv) conserva el estado de prioridad previo a la gestión. Los 12 DOI, W, títulos por huella y fechas se cotejaron con la captura mínima anterior. Las 24 menciones de W del historial hasta #422 se limitaban a pares y proyecciones de referencias ajenas. No se localizó un resumen propio ni un indicio de título o DOI en los controles de la captura de 105. También se comprobaron los 15 objetos adicionales de la cabeza de #423 registrada en [el control previo](previo.json). La consulta seleccionó exclusivamente identificador, DOI, título, año y fecha de publicación e índice invertido del resumen.

El alcance científico sigue sin resolverse. Se mantienen abiertos los posibles vínculos de linaje entre las propuestas BRAIN, la asignación dinámica de Odell y el modelado de roles. No se acreditan independencia, duplicación, prioridad de original ni dictamen de inclusión o exclusión. Se conservan las 797 decisiones de 2.346, las 1.549 P/A y la cobertura de citas de #421. La ronda no permite acreditar saturación.

## Verificación sin red

Desde el directorio del expediente, ejecutar `python3 -B verificar.py` y `python3 -B pruebas.py`. El verificador recalcula la huella de la petición sin credenciales, contrasta cuota y tiempos, comprueba los identificadores ordenados y reconstruye el ledger. La custodia separada contiene únicamente controles y un comprobador adicional de los insumos históricos. No se deben reintentar estas claves ni reconstruir la respuesta.
