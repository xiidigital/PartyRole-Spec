# Enmiendas al protocolo

| ID | Fecha | Cambio | Justificación e impacto |
|---|---|---|---|
| V1 | 2026-12-12 | [PR-02](../incidencias/borradores/PR-02-protocolo.md), de 0.1 a 1.0 local | Se fijan consultas, piloto, decisiones y cierre antes del cribado. S-0001 a S-0004 siguen siendo exploratorias. |
| E01 | 2026-12-12 | [PR-04](https://github.com/xiidigital/PartyRole-Spec/issues/8) incorpora inspección dirigida de repositorios oficiales por nombre de ontología. | Permite estudiar artefactos versionados con independencia del piloto bibliográfico. La selección intencional se contabiliza aparte y no permite estimar frecuencia ni cobertura. |
| E02 | 2026-12-12 | [PR-05](https://github.com/xiidigital/PartyRole-Spec/issues/9) extiende la selección dirigida a esquemas oficiales de contratación con referencias explícitas a partes. | Contrastar texto y validación mediante variaciones de un único caso. Registrar edición y validador. Mantener fuera del piloto académico. |
| E03 | 2026-12-12 | [PR-08](https://github.com/xiidigital/PartyRole-Spec/issues/13) incorpora modelos declarativos de implementaciones con claves explícitas. | Distinguir restricciones de identidad de reglas de ejecución. La búsqueda dirigida se contabiliza aparte del piloto académico. |
| E04 | 2026-12-12 | [PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2) registra retrospectivamente la inclusión de la especificación cívica Popolo en [PR-06](https://github.com/xiidigital/PartyRole-Spec/issues/12). | E01 cubría ontologías. S-0010 eligió una especificación sectorial por distinguir cargo y pertenencia. Se corrige su clasificación, se conservan los resultados y se declara el sesgo de selección por capacidad conocida. |

| E05 | 2026-12-12 | [PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2) enmienda la recuperación para la fase 1 tras ejecutar el piloto literal (S-0016 y S-0017): búsqueda restringida a título/resumen, regla de parada por precisión, campos de exportación y hora de México como convención de registro. | Evidencia: primera página de OpenAlex con precisión por título de 36 % (70 %, 55 % y 14 % por tramo) sobre 31 552 declarados; Crossref con `query.bibliographic` sin ningún título pertinente en 100 y sin solape de DOI con OpenAlex. Impacto: la recuperación de la fase 1 deja de seguir cursores hasta agotar decenas de miles de registros y Crossref deja de formularse como contraste bibliográfico libre; el piloto ya ejecutado no se reclasifica. |

## Instrumento de selección

2026-12-12 · [PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2). Se adoptan las dos columnas del [ensayo](../registro-investigacion/ensayo-sintetico/README.md#relectura-y-límites). T02 y T04 muestran por qué cada duplicado necesita un destino verificable; T08 pasa por resumen y se excluye en texto por un motivo distinto. Se amplía el registro sin cambiar la elegibilidad ni reclasificar las semillas. La [regla de uso y compatibilidad](protocolo-investigacion.md#registro-de-decisiones) conserva las siete columnas originales.

## E05 · Recuperación para la fase 1

2026-12-12 · [PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2). El piloto literal se ejecutó antes de enmendar, en ese orden, para que la enmienda descanse en precisión observada y no en conjetura. El texto operativo está en la sección de recuperación del [protocolo](protocolo-investigacion.md#recuperación). La convención de registro cambia a hora de México (America/Mexico_City): la columna `date_time_utc` de `registro-investigacion/bitacora-busquedas.csv` se renombra `fecha_hora`; las filas históricas se conservan tal cual, con su marca `Z` cuando la traían, y las filas nuevas indican la zona explícitamente.
