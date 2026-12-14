# Paquete de reproducibilidad de investigación · #100

## Reproducción inmediata de #99

Comando desde la raíz del repositorio: `python3 registro-investigacion/replicacion/100/99/control.py`. Código exacto: `registro-investigacion/replicacion/100/99/control.py`. Captura nueva: `registro-investigacion/replicacion/100/tests/99/run-01-stdout.txt`, `run-01-stderr.txt`, `run-01-exit-code.txt`, `trace.json`. El paquete previo y sus tres fallos históricos más la corrida final siguen en `registro-investigacion/replicacion/100/99/run-01-*` a `run-04-*`; esta reproducción se guarda separada.

[Issue #100](https://github.com/xiidigital/PartyRole-Spec/issues/100) · [PR-10/#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · origen local de las capturas: checkout `work` en `bd806c2d613c9d2fbe4c9cf3537d58d534f62fb4`. Publicación autorizada en rama separada que parte de `main` `accc0b13b9e67fc83ff65479b8682e25c87fa429` y ya contiene el índice `672368b93be6805a68fdd5245dbf803f426836d8`; el lote agrega solo esta carpeta. Fecha de preparación: `2026-12-14`. Este lote se preparó para una rama de replicación; no publica comentarios ni modifica incidencias, `work` o `main`.

## Qué incluye y qué significa “replicado”

- **#90, #95, #96 y #97:** bloques Python copiados del borrador local sin modificar y ejecutados nuevamente. `source-snippet.py` conserva el cuerpo de la primera versión; `run-01-*` contiene salida, errores y código de salida.
- **#99:** paquete previo preservado bajo `99/`: scripts y capturas históricos byte por byte; el README se ajustó solo para que sus rutas relativas correspondan al anidamiento nuevo. `tests/99/run-01-*` es una reejecución de `99/control.py`; no sobrescribe la historia original.
- **#85:** el borrador describe tres fixtures y decisiones, pero no conservaba script. `tests/85/replica.py` es una **reconstrucción explícita** de esos criterios, con sus entradas sintéticas en `fixtures.json`; no se atribuye como código original.
- **#75 y #84:** síntesis/criterios con pasos manuales; no hay ejecutable original ni traza de ejecución, por lo que no se reportan como pruebas ejecutadas.
- **#87, #92, #93, #94, #98:** síntesis, revisión o método; no se cuentan como pruebas nuevas salvo una observación explícitamente identificada como sintética en sus notas.
- **DOLCE/DnS (#8/#73):** el cotejo semántico permanece como inspección estática reportada en bitácora; no se copian OWL. En la rama ya existe un control separado de hashes (`replicacion/08-huellas-owl/verificar.py` y `replica.json`, commit `6dc231a…`); acredita bytes coincidentes, no axiomas. #100 lo inventaría sin duplicar su corrida.
- `inventario-issues.csv` separa autor de issue y autoría de artefacto. `inventario-enlaces-pr29.csv` enumera los 72 destinos locales enlazados por la fila PR-10 de `STATUS.md` en el worktree observado (HEAD `bd806c2d613c9d2fbe4c9cf3537d58d534f62fb4`). La fila y varios documentos tenían modificaciones locales; por ello el inventario no se presenta como estado de `main`. El indicador de bloque de código es a nivel del archivo, no prueba que cada ancla contenga una ejecución. La columna de disponibilidad señala si el archivo existía en el HEAD local; los borradores no incluidos no se enlazan como si fueran públicos.

```mermaid
flowchart TD
  P[Proveniencia del control] --> O[Código original conservado] --> R[Réplica ejecutada]
  P --> F[Fixture sin código original] --> X[Reconstrucción etiquetada]
  P --> M[Lectura manual / estática] --> N[No se cuenta como ejecución]
  R --> T[stdout + stderr + exit + traza]
  X --> T
```

## Convención de procedencia y autoría

Los borradores #75–#99 son archivos locales no incluidos en el HEAD base; el paquete los referencia por ruta y issue, pero no copia los borradores íntegros. Los scripts #90/#95/#96/#97 se copian solo desde sus bloques de código. Las notas locales no consignan de forma fiable la identidad de la persona autora de cada borrador/código previo; por eso no se atribuyen retrospectivamente a una cuenta. Los scripts #85, README, trazas e inventario nuevos son material de reproducción elaborado para este paquete por instrucción de César. El inventario marca la falta de autoría cuando el archivo de origen no la registra.

## Controles reproducidos

| Bloque | Tipo de entrada | Casos / salida principal | Limitación |
|---|---|---|---|
| [#85](tests/85/README.md) | Fixtures sintéticos reconstruidos | 3: 1 sustentado en fixture, 1 ambiguo, 1 rechazado | No es script original ni evidencia real. |
| [#90](tests/90/README.md) | Literales del bloque original | 4 indeterminados; 2 aserciones internas de control | Sin lecturas de un servicio real. |
| [#95](tests/95/README.md) | Universo sintético exhaustivo | 16 historias, 32 pares simples; conteos por 3 consultas | Conteos relativos a las reglas de la muestra. |
| [#96](tests/96/README.md) | 13 fixtures declarativos | 5 sustentadas, 3 enriquecidas, 5 no sustentadas | No verifica verdad o autenticidad de evidencia. |
| [#97](tests/97/README.md) | 7 cortes OneRoster + 2 indeterminados | 3 activas, 3 inactivas, 1 desconocida | No es validador FHIR/servicio ni regla horaria del estándar. |
| [#99](tests/99/README.md) | Paquete SKOS ya preservado | 5 casos finales aprobados; 3 corridas históricas fallidas conservadas | Implementa subset resumido en ficha; no razonador completo. |
| [OWL #8/#73](tests/owl-dns/README.md) | OWL en blobs exactos de PR | Inspección estática histórica | No incluye bytes, imports ni ejecución reproducible. |

## Cómo reproducir en checkout

Desde la raíz del repositorio: `python3 registro-investigacion/replicacion/100/tests/90/source-snippet.py` y lo mismo para 95, 96 y 97; para #85 `python3 registro-investigacion/replicacion/100/tests/85/replica.py`; para #99 `python3 registro-investigacion/replicacion/100/99/control.py`. Las capturas archivadas se hicieron con Python 3.12.14. Comandos exactos con redirección, versiones, criterios y salidas están en README por prueba. Ningún caso consulta la red ni requiere dependencias externas.

Para verificación aislada, copiar únicamente esta carpeta a una carpeta temporal vacía y ejecutar `python3 verify_bundle.py`; el script comprueba huellas y reproduce los ejecutables incluidos comparando stdout, stderr y código de salida con las capturas `run-01-*`. Los entregables permanecen como archivos del repositorio.

## Dependencias y límites globales

1. Los cuatro scripts extraídos reproducen exactamente su bloque guardado a nivel de bytes, pero su origen fue un borrador local no versionado en el HEAD base.
2. Los fixtures de #85 permiten una réplica de la lógica descrita, no la recuperación de una corrida original inexistente.
3. Los pasos manuales de #75/#84 requieren que otra persona aplique sus criterios a las tablas enlazadas; no hay salida ejecutable histórica.
4. El cotejo OWL requiere los dos artefactos de commit `3753a0f098484992dc6bd8131936692466ca979b`; este paquete no almacena ni descarga esos bytes.
5. El inventario completo de enlaces de #29 identifica artefactos y anclas observados; varias fichas solo reportan lectura manual, validación de una ejecución previa, o dependencia de herramientas/paquetes no incluidos. La revisión de #89 se dejó fuera y no se ejecutó ni evaluó. No se recrearon resultados a partir de resúmenes cuando faltan entradas y comandos.

## Documentación breve preparada para issues

- **#75:** El paquete distingue síntesis manual de pruebas ejecutables: #75 aporta cuatro contrastes y pasos de lectura, pero no un runner original; los controles ejecutados son #90/#95/#96/#97 y sus límites están anotados por separado.
- **#84:** Los criterios de ida/vuelta se conservan como propuesta y procedimiento manual; no se presentan como resultados de una transformación implementada.
- **#85:** Tres fixtures sintéticos se vuelven a evaluar mediante una réplica reconstruida, explícitamente no original: A aceptado dentro del fixture, B indeterminado, C rechazado por contradicción de sujeto.
- **#87/#92/#93/#94/#98:** Se clasifican como síntesis, guía, revisión o método, no como pruebas independientes.
- **#90:** Se reproduce el bloque guardado; con `lectura_confirmada=False`, los cuatro escenarios quedan indeterminados. Los dos controles del clasificador pasan solo con datos sintéticos.
- **#95:** Reproducción completa: 16 historias, 32 pares al ocultar cada dimensión, 8 por dimensión; los resultados diferencian consulta de clasificación, operación y auditoría.
- **#96:** Reproducción completa de 13 fixtures: 5 sustentados, 3 enriquecidos con evidencia identificada y 5 no sustentados. No autentica esas evidencias.
- **#97:** Reproducción completa con 7 entradas OneRoster sintéticas: 3 activas, 3 inactivas y 1 desconocida; los dos cortes de OWL-Time/FHIR permanecen indeterminados.
- **#99:** Se preservan las tres corridas fallidas y la final previas, y se agrega una nueva ejecución bajo #100 sin sobrescribirlas.
- **#8/#73:** El informe estático indica los hashes y localizadores comprobados; reproducirlo requiere los bytes OWL exactos y herramientas descritas, que no se incluyen. No se confirma una nueva inspección.

