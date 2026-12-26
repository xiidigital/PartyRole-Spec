# Límite de reconstrucción del saldo de recibos propios

El corte vigente conserva el agregado publicado de **178 recibos terminales de 197 identidades**. Esta revisión no cambia ese denominador ni afirma una lista exacta de 19 pendientes.

Los artefactos locales permiten verificar por archivo tres respuestas terminales ya contabilizadas: W7167065144 (1/1), W4283322020 (7/7) y W4414847913 (4/4). Sus blobs actuales pasan los controles de SHA-256, `meta.count`, número de resultados y `next_cursor=null`. No se encontró un recibo propio terminal adicional que deba sumarse.

El cruce local deja 20 registros que no se pueden equiparar con las 19 pendientes oficiales:

- 18 sin destino de recibo propio exacto mapeado: SRC-003, SRC-S-0285, SRC-S-0316, SRC-S-0332, `10.11591/telkomnika.v12i4.4887`, `10.3156/jsoft.16.160`, SRC-S-0681, W2035527853, W1120277747, SRC-S-0262, SRC-059, W3111298435, SRC-S-0198, SRC-S-0881, SRC-S-0196, SRC-S-0282, SRC-S-0314 y SRC-S-0879.
- W4381888725 tiene un antecedente de intento cuyo resultado no quedó localizado; no se trata como cero ni como terminal.
- W2514588022 conserva una respuesta parcial: 100 resultados recibidos de 1.440 declarados; no es terminal.

La diferencia entre 20 registros del cruce local y 19 pendientes del agregado publicado impide determinar cuáles son exactamente las 19 oficiales. Para cerrar esa conciliación se necesita el crosswalk por fila de los 18 casos previos, más su identidad de semilla y criterio de terminalidad. Las aristas de citación y los resultados R3 de cuatro semillas no sustituyen recibos propios ni se suman al numerador.

No hubo consultas nuevas ni reintentos. Esta limitación no modifica la selección científica ni invalida las tres respuestas terminales ya cotejadas.
