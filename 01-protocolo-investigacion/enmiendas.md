# Enmiendas al protocolo

| ID | Fecha | Cambio | Justificación e impacto |
|---|---|---|---|
| V-1 | 2026-12-12 | [PR-02](../incidencias/borradores/PR-02-protocolo.md), de 0.1 a 1.0 local | Se fijan consultas, piloto, decisiones y cierre antes del cribado. S-0001 a S-0004 siguen siendo exploratorias. |
| E-01 | 2026-12-12 | [PR-04](https://github.com/xiidigital/PartyRole-Spec/issues/8) incorpora inspección dirigida de repositorios oficiales por nombre de ontología. | Permite estudiar artefactos versionados con independencia del piloto bibliográfico. La selección intencional se contabiliza aparte y no permite estimar frecuencia ni cobertura. |
| E-02 | 2026-12-12 | [PR-05](https://github.com/xiidigital/PartyRole-Spec/issues/9) extiende la selección dirigida a esquemas oficiales de contratación con referencias explícitas a partes. | Contrastar texto y validación mediante variaciones de un único caso. Registrar edición y validador. Mantener fuera del piloto académico. |
| E-03 | 2026-12-12 | [PR-08](https://github.com/xiidigital/PartyRole-Spec/issues/13) incorpora modelos declarativos de implementaciones con claves explícitas. | Distinguir restricciones de identidad de reglas de ejecución. La búsqueda dirigida se contabiliza aparte del piloto académico. |
| E-04 | 2026-12-12 | [PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2) registra retrospectivamente la inclusión de la especificación cívica Popolo en [PR-06](https://github.com/xiidigital/PartyRole-Spec/issues/12). | E-01 cubría ontologías. S-0010 eligió una especificación sectorial por distinguir cargo y pertenencia. Se corrige su clasificación, se conservan los resultados y se declara el sesgo de selección por capacidad conocida. |

| E-05 | 2026-12-12 | [PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2) enmienda la recuperación para la fase 1 tras ejecutar el piloto literal (S-0016 y S-0017): búsqueda restringida a título/resumen, regla de parada por precisión, campos de exportación y hora de México como convención de registro. | Evidencia: primera página de OpenAlex con precisión por título de 36 % (70 %, 55 % y 14 % por tramo) sobre 31 552 declarados; Crossref con `query.bibliographic` sin ningún título pertinente en 100 y sin solape de DOI con OpenAlex. Impacto: la recuperación de la fase 1 deja de seguir cursores hasta agotar decenas de miles de registros y Crossref deja de formularse como contraste bibliográfico libre; el piloto ya ejecutado no se reclasifica. |

| E-06 | 2026-12-12 | [PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2) coteja el protocolo con las guías SMS SRC-0004 (texto completo) y SRC-0005 (resumen y metadatos) y propone ajustar subpreguntas del mapa, esquema de clasificación, segunda revisión, validación de búsqueda y parada, *snowballing*, calidad y reporte antes de ampliar el cribado. | El piloto no se reclasifica. Sin estos ajustes, el mapa carecería de facetas, de estimación de acuerdo y de límites de cobertura defendibles. La ratificación espera que Niji entregue el texto completo de SRC-0005. |
| E-07 | 2026-12-15 | [PR-11 · #119](https://github.com/xiidigital/PartyRole-Spec/issues/119) incorpora una evaluación exploratoria, separada y condicionada, de la necesidad de una especificación abierta y, solo si la evidencia lo justifica, de posibles vías institucionales. | No modifica RQ-01–RQ-09, E-05/E-06, el piloto académico, sus recuentos, ni PR-10 · #29. La hipótesis es falsable y admite como resultado válido que la combinación de estándares existentes baste para los escenarios examinados. Las fuentes técnicas e institucionales se registrarán por separado; no se presume vacío, vigencia de requisitos, idoneidad de CNCF, candidatura ni contacto. [Alcance y puertas](../00-proyecto/evaluacion-especificacion-abierta.md). |
| E-08 | 2026-12-17 | [PR-12 · #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) propone un criterio temático posterior al corte E-05 para convertir etiquetas léxicas en selección dirigida por mecanismo. | Las etiquetas históricas de título, DOI y cruce se conservan intactas. La propuesta separa inclusión formal transferible, exclusión sustentada por lectura/constructo, contexto y ambigüedad; no modifica consultas ni conteos de E-05, no sustituye registros originales y no ratifica E-06. Está pendiente de revisión antes de aplicarse a nuevas lecturas. [Auditoría y reproducción](../registro-investigacion/replicacion/fase-1-roles/auditoria-alcance-E08.md). |

<a id="e07-evaluacion-especificacion-abierta"></a>
<a id="e-07-evaluacion-especificacion-abierta"></a>

<a id="e07--evaluación-separada-de-una-posible-especificación-abierta"></a>

## E-07 · Evaluación separada de una posible especificación abierta

2026-12-15 · [PR-11 · #119](https://github.com/xiidigital/PartyRole-Spec/issues/119). Se registra una línea de trabajo independiente para probar, sin presuponerlo, si queda una brecha transversal en la representación de participantes, roles, relaciones, responsabilidades y contexto en sistemas distribuidos o federados; y solo después valorar si una especificación abierta sería preferible a combinar soluciones existentes. Si esa necesidad permanece, podrá compararse la gobernanza de organizaciones de estandarización con documentos oficiales fechados, incluida CNCF como alternativa condicional.

La hipótesis se rechaza para los escenarios estudiados si composiciones trazables de estándares existentes conservan las distinciones sin introducir afirmaciones no sustentadas. La falta de acceso, el fallo de una sola implementación o una limitación de esquema no bastan para afirmar un vacío. El resultado podrá ser negativo o quedar indeterminado por cobertura insuficiente. La comparación y sus fuentes se mantendrán aparte de la selección bibliográfica de E-05/E-06 y de PR-10 · #29. No se altera la lista RQ-01–RQ-09, ni se inicia diseño, implementación, candidatura o contacto institucional.

```mermaid
flowchart LR
  C[Contraste técnico] --> D{¿Brecha transversal demostrada?}
  D -->|No| N[Rechazar necesidad en el alcance estudiado]
  D -->|Indeterminada| L[Conservar límite de evidencia]
  D -->|Sí| I[Comparar vías institucionales oficiales]
```

<a id="e08--alcance-tematico-de-la-recuperacion-de-roles"></a>

## E-08 · Alcance temático de la recuperación de roles

2026-12-17 · [Propuesta vinculada a PR-12 / #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7814150387). **Estado: propuesta pendiente de revisión; no operativa para reabrir la recuperación.** Esta enmienda afina la interpretación temática posterior de los resultados ya recuperados; no modifica consulta, orden, cuotas, etiquetas de título, cursores, recuentos ni reglas de parada de E-05. E-06 sigue propuesta pendiente de ratificación.

1. **Pertinencia por mecanismo.** Una coincidencia con “social roles”, “role”, “expectations” o términos afines no establece pertinencia. Para conservar como comparador directo se requiere que el texto o artefacto verificado explicite un mecanismo formal/estructurado transferible a una pregunta vigente: identidad de parte/agente, tipo de rol, asignación contextual/temporal, participación, facultad, delegación o ejercicio. Registrar pregunta y mecanismo.
2. **Exclusión sustentada.** Se excluye del corpus directo una obra cuyo aporte verificado se limite a roles de género, patriarcado, feminismo u otras expectativas socioculturales si no presenta además un mecanismo formal transferible. La decisión se apoya en el constructo y lectura disponible, nunca en una palabra del título sola. Las etiquetas históricas “ajeno” y “dudoso” no sustituyen esta justificación.
3. **Ambigüedad.** Si solo hay ficha/resumen, acceso incompleto o falta evidencia para decidir la transferencia, mantener ambiguo/en espera; no promover a bibliografía activa ni excluir por inferencia.
4. **Fuentes y derivados.** Los fixtures sintéticos no son evidencia empírica ni fuente directa. Una fuente contextual puede quedar enlazada sin integrar corpus directo. Revisar PR compuestos por artefacto: una pieza formal no vuelve pertinente a cada componente y una pieza contextual no invalida el resto.
5. **Preservación.** Mantener exportaciones crudas, versiones, hashes, cursores, fuentes y decisiones históricas. La auditoría añade una capa por registro y conserva literalmente campos E-05/S-0268. No iniciar otra página/consulta ni reabrir Scopus hasta revisar la enmienda. E-08 no implica agotamiento, cobertura nueva ni modificación de E-05.

La aplicación retrospectiva se documenta en [la auditoría por fuente y derivado](../registro-investigacion/replicacion/fase-1-roles/auditoria-alcance-E08.md), con verificador offline. Hasta revisión, las disposiciones son propuestas aditivas y las decisiones históricas siguen como se ejecutaron.

## Instrumento de selección

2026-12-12 · [PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2). Se adoptan las dos columnas del [ensayo](../registro-investigacion/ensayo-sintetico/README.md#relectura-y-límites). T02 y T04 muestran por qué cada duplicado necesita un destino verificable; T08 pasa por resumen y se excluye en texto por un motivo distinto. Se amplía el registro sin cambiar la elegibilidad ni reclasificar las semillas. La [regla de uso y compatibilidad](protocolo-investigacion.md#registro-de-decisiones) conserva las siete columnas originales.

<a id="e05--recuperación-para-la-fase-1"></a>

## E-05 · Recuperación para la fase 1

2026-12-12 · [PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2). El piloto literal se ejecutó antes de enmendar, en ese orden, para que la enmienda descanse en precisión observada y no en conjetura. El texto operativo está en la sección de recuperación del [protocolo](protocolo-investigacion.md#recuperación). La convención de registro cambia a hora de México (America/Mexico_City): la columna `date_time_utc` de `registro-investigacion/bitacora-busquedas.csv` se renombra `fecha_hora`; las filas históricas se conservan tal cual, con su marca `Z` cuando la traían, y las filas nuevas indican la zona explícitamente.

<a id="e06--cotejo-con-las-guías-sms-y-ajustes-previos-a-la-ampliación-del-cribado"></a>

## E-06 · Cotejo con las guías SMS y ajustes previos a la ampliación del cribado

2026-12-12 · [PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2). **Estado: propuesta pendiente de ratificación.** El [registro de fuentes](../02-bibliografia/registro-fuentes.md) documenta lectura completa de SRC-0004 y acceso limitado al resumen y los metadatos de SRC-0005. El [balance](../registro-investigacion/balance-piloto.md#cotejo-de-guías-src-0004-y-src-0005-2026-12-12) identifica los límites de atribución. Los puntos siguientes son propuestas del proyecto. Antes de adoptarlos queda pendiente cotejar el texto completo de SRC-0005, documentar el fundamento de cada ajuste y decidir si la página adicional de auditoría contaría dentro del máximo de 500. Hasta entonces se aplica E-05 y se conserva la clasificación histórica del piloto.

1. **Subpreguntas del mapa.** RQ-01 se responde en el SMS mediante distribución por línea (roles, identidad, relaciones), año, sede y tipo de sede, tipo de contribución y tipo de investigación —con categorías para propuesta conceptual u ontológica, estándar o artefacto normativo, modelo empresarial, estudio histórico y empírico— e idioma. RQ-02–RQ-09 no se responden con frecuencias del mapa.
2. **Esquema de clasificación.** Antes de ampliar el cribado se fija un libro de códigos versionado, construido por *keywording* de resúmenes del piloto y de las semillas, con facetas independientes del tema (año, sede, tipo) y dependientes (línea, conceptos tratados). Se permite multietiqueta; cada asignación registra justificación breve; añadir, fusionar o dividir categorías exige nueva versión del libro y reclasificación de lo afectado.
3. **Segunda revisión y acuerdo.** Una segunda persona revisa de forma independiente, como mínimo, todos los dudosos y una muestra aleatoria estratificada por consulta de al menos el 10 % de las decisiones de primera etapa y de las asignaciones de clasificación. Se reportan porcentaje de acuerdo y kappa de Cohen con su tabla de contingencia; las discrepancias se resuelven con pasaje justificativo. Si no hay segunda persona disponible, se declara revisor único como amenaza teórica, la relectura se limita a consistencia intra-revisor y no se afirma acuerdo entre revisores.
4. **Validación de la búsqueda y regla de parada.** Antes de ejecutar la fase 1 se comprueba que las consultas recuperan las semillas SRC-0001–SRC-0003 o se registra por qué no. La parada de E-05 se calcula sobre pertinentes más dudosos; al alcanzarla se clasifica una página adicional de auditoría y se reporta su rendimiento. Toda frecuencia se reporta con su denominador de recuperación y la advertencia de ordenación por relevancia; ningún hueco del mapa se presenta como ausencia en el campo sin corroboración por *snowballing* y búsqueda dirigida.
5. **Snowballing.** Retrospectivo desde las listas de referencias de los textos completos incluidos y prospectivo en OpenAlex —y en un segundo índice si hay acceso efectivo, registrándolo—, hasta una ronda completa sin nuevos elegibles, conservando pares y dirección.
6. **Calidad.** En el SMS la evaluación por dimensiones se registra pero no excluye ni pondera; sirve para análisis de sensibilidad. La ponderación o exclusión por calidad solo puede aplicarse en la revisión crítica focalizada. E2 es criterio de elegibilidad, no de calidad.
7. **Reporte y amenazas.** El cierre del mapa incluye flujo de recuentos por consulta e índice, matriz tema por tipo y distribución por año y sede, lista de incluidos con DOI o URL, y tabla de amenazas (descriptiva, teórica, interpretativa y de repetibilidad) con mitigación y límite residual, incluidos revisor único si aplica, sesgo de relevancia, idioma, polisemia de «role» y selección dirigida.
8. **Desviaciones justificadas que se mantienen:** índices abiertos multidisciplinares en vez del conjunto de ingeniería de software; sin PICOC; MLR y selección dirigida E-01–E-04 contabilizadas aparte; extracción conceptual a texto completo con pasajes; sin exclusión por antigüedad, idioma o falta de empiria. Semantic Scholar no se usa como índice de recuperación en la fase 1; podrá usarse como contraste de citas si se registra su acceso.
