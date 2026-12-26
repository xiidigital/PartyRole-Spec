# Límite de reconstrucción del saldo de recibos propios

El corte vigente conserva el agregado publicado de **178 recibos terminales de 197 identidades**. Esta revisión no cambia ese denominador ni afirma una lista exacta de 19 pendientes.

Los artefactos locales permiten verificar cuatro respuestas terminales ya contabilizadas: tres recientes, W7167065144 (1/1), W4283322020 (7/7) y W4414847913 (4/4), y la captura previa W2514588022 (1.440/1.440). Los tres JSON recientes pasan los controles de SHA-256, `meta.count`, número de resultados y `next_cursor=null`; la captura W251 pasa los controles del manifiesto y sus 15 JSON versionados, incluida la unicidad de sus 1.440 identificadores. No se encontró un recibo propio terminal adicional que deba sumarse.

El cruce local deja 19 registros que no se pueden equiparar todavía, identidad por identidad, con las 19 pendientes oficiales:

- 18 sin destino de recibo propio exacto mapeado: SRC-003, SRC-S-0285, SRC-S-0316, SRC-S-0332, `10.11591/telkomnika.v12i4.4887`, `10.3156/jsoft.16.160`, SRC-S-0681, W2035527853, W1120277747, SRC-S-0262, SRC-059, W3111298435, SRC-S-0198, SRC-S-0881, SRC-S-0196, SRC-S-0282, SRC-S-0314 y SRC-S-0879.
- W4381888725 tiene un antecedente de intento cuyo resultado no quedó localizado; no se trata como cero ni como terminal.

W2514588022 queda fuera de los pendientes potenciales. Su manifiesto previo en `adenda-recibos-r7-completa-20261224/manifiesto.json` registra 15 páginas, 1.440 resultados y la página 15 como terminal (`has_more=false`). Se cotejaron los SHA-256 de las 15 páginas contra sus blobs versionados, el número de resultados de cada página y `meta.count=1440`. La captura ya estaba incluida en el corte; no se vuelve a sumar.

Que el cruce local y el agregado publicado tengan 19 registros no demuestra que sean el mismo conjunto. Para identificar las 19 filas oficiales se necesita la tabla de correspondencias de los 18 destinos sin mapeo exacto y resolver si el intento desconocido de W4381888725 pertenece al denominador vigente. Las aristas de citación y los resultados R3 de cuatro semillas no sustituyen recibos propios ni se suman al numerador.

No hubo consultas nuevas ni reintentos. Esta limitación no modifica la selección científica ni invalida las cuatro respuestas terminales ya cotejadas: tres de los lotes recientes y la captura previa W2514588022.
