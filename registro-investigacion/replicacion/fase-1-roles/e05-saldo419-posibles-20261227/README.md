# Saldo de #419 y cinco referencias externas

La fusión de [#419](https://github.com/xiidigital/PartyRole-Spec/pull/419) en `ab1cab4c319399e546dabf5b7e5d8e89a6699bb2` confirma la inclusión parcial de W3006834538. La [proyección de 1.549 claves](saldo/proyeccion-1549-SOLO-SI-419.csv) coincide con las identidades pendientes del piloto de ese corte. Se conserva la formulación condicional del [expediente anterior a la fusión](saldo/README.md) para distinguirla de esta comprobación.

## Cohorte fija

De las 1.653 claves del saldo histórico, 104 ya cuentan con decisión definitiva en el piloto de #419. Quedan **1.538 P y 11 A**. La cohorte reúne 797 decisiones de 2.346. El piloto contiene 875 filas y 292 inclusiones globales. El catálogo reúne 398 fuentes.

| Situación administrativa | Claves |
|---|---:|
| Cierre documentado de ruta o gestión, 359 previos y 6 nuevos | 365 |
| Otros límites históricos | 25 |
| A sin reapertura | 11 |
| Sin cierre de acceso acreditado | 1.148 |

Los cierres se refieren a vías concretas. No demuestran que la obra sea inaccesible por cualquier vía ni resuelven su pertinencia científica. Las [15 gestiones](saldo/cambios-ruta-15.csv) conservan sus resultados originales. W3006834538 se cuenta una sola vez.

## Referencias externas

La [auditoría de 513 referencias](posible513/README.md) parte de las 6.079 clasificadas como POSIBLE en #409. Selecciona las que tienen dos o más orígenes y propone cinco para cotejo. La [captura posterior](posible5/README.md) documenta el resultado de esa misma cola. La revisión del DOI de W1986112535 identificó un cierre editorial 403 y se reservó sin nueva consulta. Las otras cuatro devolvieron un índice de resumen nulo. Las indicaciones de lectura proceden del título. No repetir estas gestiones ni incorporar las cinco al universo fijo.

## Reproducción

Desde este directorio, en una copia Git con el historial de #419, ejecutar `python -B cotejar419.py`. El control lee los maestros y antecedentes del commit fijado, coteja la pertenencia al saldo y enlaza las 513 claves con las proyecciones y recibos de metadatos. Comprueba las cinco identidades por W, DOI, fecha y huella de título.

Cada subdirectorio conserva su verificador y sus sumas originales. Para ejecutar los controles negativos usar `python -B pruebas.py` en `saldo` y `posible513`, y `python -B negativos.py` en `posible5`. Los originales privados se mantienen fuera del repositorio.
