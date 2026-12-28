# E-05 · Saldo individual de 1.534 y conciliación de gestiones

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

1.523 P y 11 A. Los valores de manejo administrativo de la proyección #419 son **heredados, no vigentes por sí solos**: 360 cierres de ruta específica, 25 de otro límite, 11 A y 1.138 inicialmente sin cierre acreditado. El cotejo posterior ancla 22 registros de gestiones existentes al commit #446 y añade 940 referencias exactas sobre 785 claves. [Mapa de antecedentes](antecedentes-gestiones.csv) identifica fuente, blob y número de registro CSV (sin cabecera), sin extender un HTTP o una custodia a otra manifestación. La falta de coincidencia en esos 22 insumos no demuestra ausencia de gestión. No se afirma un nuevo conteo global de cierre administrativo; los estados P/A se conservan. No se reabren rutas cerradas o bloques de custodia agotados.

## Las 17 prioridades iniciales quedan conciliadas como corte retrospectivo, no cola operativa

[Priorización inicial](prioridad-17.csv): 17 claves con W, DOI, título y año de A4 que tenían las etiquetas heredadas `NO_CIERRE_ACCESO`, `SIN_NUEVO_MANEJO_ACREDITADO` y `SIN_PDF_OA_EN_UBICACIONES`. **14 de las 17 tienen gestiones previas en los 22 insumos cotejados; las 17 quedan sin autorización de reconsulta en esta tabla.** La selección titular original no estaba conciliada, por eso no se presenta como cola de rutas nuevas. En particular: W2145548735 tiene HTTP403 y no reintento documentado; W1512603003 y W4389000967 tienen custodias privadas previas documentadas. No se repite acceso ni se hereda una versión editorial. Para cualquier gestión futura, primero verificar los antecedentes por clave y ruta, demostrar que la vía es distinta y legítima. La lista registra señales titulares, no adjudica elegibilidad ni presume disponibilidad.

[Saldo individual](saldo-1534.csv): una fila por identidad, motivos científicos y etiquetas administrativas heredadas de #419 explicitadas como tales, número de gestiones cotejadas, disposiciones exactas cuando el registro lo acredita y restricción operativa. Se mantiene `estado_414` del insumo histórico, sin usarlo como medición aislada. [Mapa de antecedentes](antecedentes-gestiones.csv) permite recuperar cada registro por blob y ordinal. No se copian títulos masivos ni contenido de los expedientes.

## Verificación de los insumos y dictámenes integrados

`reconciliar.py` ancla los blobs originales de la proyección 1.549 y `fuente-cruce-a4.csv` al commit #445. Además ancla el blob exacto del piloto al mismo commit y verifica que cada una de las 15 claves retiradas tenga su dictamen integrado (13 I, 2 E1) una sola vez. Comprueba unicidad, presencia previa de las 15 claves P, cardinalidades heredadas, y trazabilidad de las 17 prioridades iniciales. [Insumos de gestiones](insumos-gestiones.json) ancla 22 CSV al commit #446; el verificador exige las referencias y disposiciones específicas señaladas, y conserva P/A. En un checkout, ejecutar desde la raíz:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/reconciliar.py --repo .
```

Por defecto verifica los tres CSV de salida sin modificar archivos. `--generar` solo admite directorio nuevo separado y reproduce las tablas; no consulta red. Fase 1 abierta y saturación no acreditada.
