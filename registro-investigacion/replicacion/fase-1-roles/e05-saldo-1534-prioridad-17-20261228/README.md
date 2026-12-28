# E-05 · Saldo individual exacto de 1.534 y prioridades

Corte integrado [#445](https://github.com/xiidigital/PartyRole-Spec/pull/445), commit `b72763b859732bf101dd08814ceac7f7ab4ad418`: **812/2.346 definitivas (34,61 % de la cohorte fija), 1.534 pendientes**. La proporción no es el avance global de toda la Fase 1.

Reconstrucción individual de las 1.549 claves de la proyección [#420](https://github.com/xiidigital/PartyRole-Spec/pull/420), condicionada a #419 ya integrado. Se excluyen del saldo únicamente las once P con dictamen posterior de #435/#436, dos de #440/#441 y dos de #445. Las 15 están documentadas, aparecen una vez y se encontraban en P. No se crean decisiones ni se modifica la cohorte, el piloto, catálogo o maestros históricos. [#131, conciliación anterior](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8130689852).

| Motivo científico conservado | Claves |
|---|---:|
| Evidencia textual insuficiente | 660 |
| Sin causal científica adicional documentada | 393 |
| Sin resumen asignable | 297 |
| Reserva de alcance | 44 |
| D histórica insuficiente, no formal | 41 |
| Reserva de edición | 29 |
| Lectura no certificada | 29 |
| Custodia previa sin nuevo dictamen | 29 |
| A preexistente | 11 |
| Reserva de manifestación relacionada | 1 |
| **Total** | **1.534** |

1.523 P y 11 A. Administrativamente, 360 cierres de ruta específica (354 históricos + 6 HTTP terminales), 25 cierres históricos por otro límite, 11 A preexistentes que no se reabren y 1.138 sin cierre de acceso acreditado; no equivale a inaccesibilidad universal ni a exclusión científica. No se reabren rutas cerradas o bloques de custodia agotados.

## Cola de 17 prioridades de lectura o ruta

[Prioridad](prioridad-17.csv): exactamente 17 claves pendientes de evidencia textual o resumen, con W, DOI, título y año de metadatos previos A4. Todas tienen `NO_CIERRE_ACCESO`, `SIN_NUEVO_MANEJO_ACREDITADO`, `SIN_PDF_OA_EN_UBICACIONES` e indicación A4 pendiente de cribado. La priorización usa señales titulares de modelado formal, roles y organizaciones, no es adjudicación científica: no presupone que haya PDF accesible ni que una vía específica nunca se intentó. Cualquier recuperación futura requiere acreditar una ruta nueva legítima; si falla, conservar P o A según corresponda. No se consultaron proveedores en este cruce.

[Saldo individual](saldo-1534.csv): una fila por identidad con estado e indicaciones científicas y administrativas heredadas. Se mantiene el nombre de columna `estado_414` del insumo histórico; no se usa como medición global sin restar las 15 claves posteriores. No se replican metadatos titulares masivos ni archivos históricos existentes.

## Verificación de los insumos y dictámenes integrados

`reconciliar.py` ancla los blobs originales de la proyección 1.549 y `fuente-cruce-a4.csv` al commit #445. Además ancla el blob exacto del piloto al mismo commit y verifica que cada una de las 15 claves retiradas tenga su dictamen integrado (13 I, 2 E1) una sola vez. Comprueba unicidad, presencia previa de las 15 claves P, cardinalidades por estado/causal/cierre, trazabilidad exacta de las 17 prioridades. En un checkout, ejecutar desde la raíz:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/reconciliar.py --repo .
```

Por defecto verifica los dos CSV de salida sin modificar archivos. `--generar` solo admite directorio nuevo separado y reproduce las tablas; no consulta red. Fase 1 abierta y saturación no acreditada.
