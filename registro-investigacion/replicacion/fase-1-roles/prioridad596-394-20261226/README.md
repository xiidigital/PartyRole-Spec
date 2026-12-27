# Triage residual E-05: 596 claves fuera de tres conjuntos de seguimiento

Corte candidato #394, posteriormente integrado y comprobado byte a byte en main `b53d5588f8b1ff6db6f89f65f99cc2ea47156aa6`: 787/2.346 definitivas, 1.559 pendientes (1.548 P y 11 A). La unión de pendientes con ledger previo #390 (666), cribado420 (402) y cribado73 (72) es 963, descontando 138 y 39 intersecciones respectivamente (420 y 73 disjuntos). Por tanto, 596 quedan fuera de estos conjuntos concretos; **no** es un indicador de falta de investigación o primera lectura.

## Orden de gestión documental, no científico

| Acción priorizada | Claves |
|---|---:|
| Contraste conceptual archivado, sólo si no se revisó antes | 105 |
| Recuperación de acta/custodia previa, sin reconsulta | 91 |
| Resumen archivado, sólo si no se revisó antes | 81 |
| P sin resumen asignable: comprobar traza sin excluir | 225 |
| A preexistente, no reabrir | 11 |
| AB1 ya leído, no repetir | 23 |
| D histórica no formal, conservar sin consulta | 39 |
| Impedimento heredado, no reintentar | 7 |
| Resumen previo sin relectura operativa | 9 |
| Identidad/edición no conciliada, no fusionar | 5 |

Se prioriza acción heredada y evidencia exacta, no palabras de título ni una estimación de relevancia científica. Las 222 fichas asignables del residual coinciden con SHA de archivo tras lectura CSV preservando CR/LF (no normalizar saltos). Otras 232 tienen fila semántica sin resumen asignable y 142 no tienen fila semántica directa. Esas cifras atraviesan las categorías de triage y no se suman de nuevo.

Se registra AB1 de 25 identidades ya considerado (23 P restantes fuera de los tres conjuntos), sin introducirlo artificialmente en la unión pedida. Antes de asignar cualquiera de las 186 claves con contraste/relectura condicional, cotejar AB2 y otras gestiones archivadas no incluidas aquí, verificar alcance inocuo, excluir análisis operativo o sensible, no repetir lecturas ni rutas agotadas, no buscar nuevas obras fuera de la cohorte. No se inspeccionó contenido de resúmenes para producir el orden; sólo recálculo de huellas y códigos documentales. No se autoriza consulta externa por pertenecer a una fila. No se imprimen títulos, textos, rutas privadas ni identificadores Library.

## Reproducción offline

Ejecutar priorizar.py con --frozen <conciliacion-1653.csv #390> --saldo <saldo-1653.csv #378> --pilot <piloto candidato #394> --ledger420 <seguimiento-420.csv> --ledger73 <seguimiento-73.csv> --sem <adjudicacion-semantica-1708.csv> --inv <inventario-pd-1969.csv> --output <directorio>. Fija los siete SHA-256, reconstruye conjuntos y prioridades. --verify comprueba bytes exactos de CSV y JSON, sin escribir. Sin esta opción no sobrescribe. La generación y comprobación se ejecutaron contra insumos locales exactos. Este expediente no modifica el piloto y no emite decisiones ni afirma saturación.
