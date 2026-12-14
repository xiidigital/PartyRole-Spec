# Textos preparados para seguimiento de #100

Estos textos no se publicaron; se entregan como contenido local para que el responsable decida si incorporarlos en GitHub.

## Resumen propuesto para #99

El control final de SKOS se reprodujo de nuevo desde `control.py`; el paquete preserva tres corridas históricas fallidas y la corrida final previa, y agrega salida separada para esta réplica. Es un cierre lógico acotado a las reglas de la ficha, no un razonador SKOS completo.

## Comentario de avance propuesto para #100

Se organizó un paquete local de reproducción para los controles guardados de #90, #95, #96, #97 y #99, además de una réplica reconstruida y explícitamente sintética de los tres casos de #85. El paquete conserva entradas/código, comandos, entorno, stdout/stderr/código de salida, y traza por caso; #99 incluye aparte sus corridas históricas fallidas. #75 y #84 permanecen como procedimientos manuales, #87/#92/#93/#94/#98 como síntesis/revisión/método, y el cotejo DOLCE/DnS de #8/#73 como inspección estática reportada sin OWL local para reejecución. `inventario-enlaces-pr29.csv` recoge los destinos enlazados desde STATUS. No se atribuye autoría previa cuando los archivos locales no la declaran y no se afirma conformidad con sistemas reales.

## Resumen propuesto para #8 / #73

El cotejo semántico OWL se conserva como inspección estática reportada, sin OWL copiados en #100. En la rama se encuentra un control separado de SHA fijado al commit del PR: `verificar.py` y `replica.json` registran coincidencia de ambos hashes y salida 0. Esa reproducción verifica integridad binaria, no axiomas ni interpretación OWL; #100 la inventaría y no duplica la corrida.

## Resumen propuesto para #85

La réplica reconstruida desde los tres fixtures descritos obtiene: A sustentado dentro del fixture; B ambiguo; C enlace falso rechazado. No había script original ni se usaron registros reales. El paquete identifica los campos sintéticos, la regla y la traza, y mantiene la limitación de que el puente CII–EPCIS–asignación fue añadido al fixture, no establecido por las fuentes.

## Resumen propuesto para #90

La réplica del bloque de código conservado reporta los cuatro escenarios operacionales como indeterminados al faltar lecturas antes/después; dos aserciones de control verifican cómo clasificar observaciones sintéticas confirmadas. No demuestra comportamiento de TM Forum, IBM, Oracle o SAP.

## Resumen propuesto para #95

La réplica del universo finito obtiene 16 historias y 32 pares de una dimensión (8 por campo), con conteos por clasificación, operación y auditoría iguales a los esperados del borrador. Los resultados son relativos a fixtures independientes y no son estimación empírica ni comportamiento de productos.

## Resumen propuesto para #96

La réplica del código local clasifica 13 fixtures: 5 sustentados por origen, 3 enriquecidos solo con procedencia explícita y 5 no sustentados. El control no valida autenticidad ni verdad de evidencia externa; muestra la conducta del clasificador declarativo.

## Resumen propuesto para #97

La réplica obtiene 3 activas, 3 inactivas y 1 desconocida para las siete entradas sintéticas OneRoster; mantiene dos cortes transversales indeterminados. No ejecuta validador de FHIR ni atribuye zona horaria al artefacto OneRoster.

## Resumen propuesto para #99

El control final de SKOS se reprodujo de nuevo desde `control.py`; el paquete preserva tres corridas anteriores fallidas y la corrida final original, y agrega salida separada para esta réplica. Es un cierre lógico acotado a las reglas de la ficha, no un razonador SKOS completo.
