# Índice y seguimiento de issues

Este índice conecta el trabajo documental con las discusiones particulares en GitHub. `STATUS.md` es la vista dinámica de progreso; aquí se conserva el registro maestro y el vínculo entre identificador local e issue remoto.

## Reglas de trazabilidad

- Usar un issue por tema sustantivo; separar preguntas independientes.
- Registrar avances, decisiones, evidencia, desacuerdos y bloqueos como comentarios cronológicos en el issue.
- En el cuerpo del issue mantener problema, objetivo, alcance y criterios de cierre; actualizarlo si cambia el alcance.
- Cada issue debe apuntar a documentos, fuentes `SRC-*`, preguntas `RQ*` y hallazgos `F-*` pertinentes.
- Los documentos deben enlazar al issue. `STATUS.md` refleja estado y siguiente paso; `CHANGELOG.md` resume solo hitos consolidados.
- El número y URL remotos se incorporan únicamente después de confirmar el issue creado y su atribución a la cuenta del usuario. Hasta entonces se usa el ID local `PR-*` y se marca «pendiente de apertura».
- No realizar commits ni publicar contenido bajo una identidad distinta de la del usuario.

## Registro maestro

| ID local | Tema | Estado | Issue GitHub | Responsable | Actualizado | Próxima acción / bloqueo |
|---|---|---|---|---|---|---|
| PR-01 | Consolidación de antecedentes | Síntesis documental consolidada; recuperación primaria incompleta; issue remoto pendiente | — | Investigador | 2026-12-12 | Cotejar transcripciones y especificación de julio si se recuperan. El autor/committer Git efectivo requiere aclaración antes de commit; véanse `STATUS.md` y la bitácora. Referencias: `00-proyecto/antecedentes.md`, `00-proyecto/discusiones-previas.md`, `registro-investigacion/bitacora-sesiones.md`, SRC-0001–SRC-0003. |
| PR-02 | Protocolo metodológico | Borrador local; issue remoto pendiente | — | Investigador | 2026-12-12 | Refinar y fechar versión 1.0 antes del cribado. |
| PR-03 | Fundamentos y teoría de roles | Borrador local; issue remoto pendiente | — | Investigador | 2026-12-12 | Leer fuentes semilla; solicitar textos restringidos cuando se necesiten. |
| PR-04 | Ontologías fundacionales | Aún no iniciado | — | Por asignar | — | Abrir issue antes de iniciar la investigación. |
| PR-05 | Modelos empresariales y estándares | Aún no iniciado | — | Por asignar | — | Abrir issue antes de iniciar la investigación. |
| PR-06 | Ontologías semánticas y modelos sectoriales | Aún no iniciado | — | Por asignar | — | Abrir issue antes de iniciar la investigación. |
| PR-07 | Identidad, temporalidad y relaciones | Aún no iniciado | — | Por asignar | — | Abrir issue antes de iniciar la investigación. |
| PR-08 | Implementaciones existentes | Aún no iniciado | — | Por asignar | — | Abrir issue antes de iniciar el análisis. |
| PR-09 | Convención de nombres de archivos canónicos | Corrección local completada; issue remoto pendiente | — | Investigador | 2026-12-12 | Abrir el issue cuando se pueda confirmar la atribución a la cuenta del usuario. |

## Borradores locales pendientes de publicar

- [PR-01 — Consolidar antecedentes](borradores/PR-01-antecedentes.md)
- [PR-02 — Refinar protocolo](borradores/PR-02-protocolo.md)
- [PR-03 — Analizar teoría de roles](borradores/PR-03-teoria-de-roles.md)

Estos borradores no son issues de GitHub ni generan números remotos. La publicación queda pendiente hasta comprobar que la cuenta conectada es la del usuario.
