# Marco de investigación de PartyRole

## Propósito y alcance

Este repositorio es un espacio de investigación y fundamentación conceptual. Investiga modelos de actores, identidades, roles, relaciones y participación antes de proponer un modelo propio. La posible librería Django es un destino futuro; no diseñar ni implementar software durante las fases de investigación.

## Idioma

Redactar en español el proyecto, la investigación y toda la documentación, incluidos títulos, encabezados, etiquetas de tablas y explicaciones. Mantener en inglés, por convención, los nombres de los archivos canónicos `README.md`, `STATUS.md`, `ROADMAP.md` y `CHANGELOG.md`, así como `AGENTS.md`. Conservar también en inglés nombres propios, títulos originales de publicaciones, términos técnicos cuando traducirlos afecte la precisión, identificadores estables, nombres oficiales de estándares y tecnologías, y nomenclatura de la futura implementación internacional. Si se incorpora una expresión técnica inglesa, explicar su sentido en español en su primera aparición cuando sea útil.

## Criterio editorial

La documentación del proyecto mantendrá una voz académica, directa y coherente con una investigación conducida por sus responsables. Expondrá el problema, el argumento, la evidencia y sus límites con precisión; evitará fórmulas burocráticas, listas de cumplimiento, comentarios sobre la elaboración de los documentos y afirmaciones genéricas sin sustento. Las hipótesis se formularán como hipótesis y las conclusiones como conclusiones respaldadas. Los documentos de seguimiento conservarán solo la información necesaria para comprender el estado científico y documental del trabajo.

<a id="seguimiento-ops-02"></a>

## Reglas de trabajo

[Incidencia OPS-02 · #7](https://github.com/xiidigital/PartyRole-Spec/issues/7) · [Fila del índice](./incidencias/indice.md#ops-02) · [Estado](./STATUS.md#ops-02)

1. Recuperar y revisar `README.md`, `STATUS.md`, `ROADMAP.md` y los registros pertinentes antes de continuar.
2. No asumir que Party, Role, PartyRole o PartyRelationship son conceptos fundamentales.
3. No priorizar TM Forum SID ni otras propuestas por popularidad o familiaridad.
4. Verificar fuentes originales, registrar DOI/URL, versión, fecha de acceso y nivel de lectura.
5. Guardar copias locales de fuentes públicas en `ref/pub/`, con nombre de archivo que incluya el ID de fuente (por ejemplo, `SRC-0001_steimann-2000.pdf`). Las fuentes de acceso restringido que facilite el usuario se colocan en `ref/priv/`; Si hace falta el texto completo de una fuente restringida, informar a Niji con el ID y la cita/DOI para que entregue el documento.
6. La bibliografía, las citas, los resultados y las conclusiones deberán corresponder a fuentes verificables.
7. Marcar cada afirmación como evidencia de fuente, interpretación, inferencia, hipótesis o cuestión abierta cuando aplique.
8. Registrar cadenas y criterios de búsqueda, decisiones de selección y cambios del protocolo.
9. Separar mapa del campo, síntesis crítica y formulación teórica; no declarar terminada una revisión sistemática antes de ejecutar y documentar el protocolo.
10. Mantener identificadores persistentes y trazabilidad entre fuentes, hallazgos, preguntas y conclusiones.
11. Actualizar `STATUS.md` y la bitácora al cerrar cada sesión.
12. No realizar commits, publicaciones ni cambios remotos sin autorización expresa.
13. Abrir un issue de GitHub por cada tema de trabajo con objetivo, pregunta o decisión propia; usar comentarios para avances, evidencia, dudas, acuerdos y cambios de criterio. No abrir issues de trámite por cada archivo ni mezclar discusiones independientes.
14. Toda acción remota (issues, comentarios, commits, PRs, publicaciones) debe quedar atribuida a la cuenta del usuario. Antes de actuar, comprobar que la conexión opera bajo esa identidad; si no puede confirmarse, preparar el contenido localmente y no enviarlo.
15. Antes de iniciar trabajo sustantivo, registrar el tema en `incidencias/indice.md` y vincularlo con un issue remoto existente o un borrador local identificado como pendiente. No asignar números ni enlaces sin confirmación.
16. El índice `incidencias/indice.md` y `STATUS.md` deben reflejar estado, responsable, fechas, referencias, próxima acción y bloqueos. Cada comentario relevante se registra en el issue correspondiente; las decisiones que cambien el protocolo o una conclusión también se incorporan al documento fuente y se enlazan al issue.
17. Referenciar el issue correspondiente en registros documentales y PRs cuando aplique. Al cerrar un issue, resumir resultado, documentos afectados y pendientes; reflejar hitos cerrados en `CHANGELOG.md`.
18. `CHANGELOG.md` (registro general de cambios) es un resumen cronológico de cambios relevantes ya completados; no sustituye la conversación, el registro de evidencia ni el historial detallado del issue.
19. Si no hay acceso al remoto de GitHub o no se puede confirmar que la acción se hará con la identidad del usuario, preparar el título y cuerpo localmente, marcar el vínculo remoto como pendiente y no afirmar que se creó.

## Etapas

Fase 0: consolidación y protocolo. Fase 1: estado del arte. Fase 2: análisis crítico. Fase 3: síntesis. Fase 4: formulación teórica condicionada a evidencia. Fase 5: validación conceptual. Fase 6: especificación independiente de tecnología. Fase 7: implementación futura y con autorización explícita.

## Identificadores y etiquetas de seguimiento

Usar la [convención del README](README.md#identificadores-y-etiquetas): prefijo, guion y número para códigos del proyecto, y etiquetas de familia, bloque y tipo según corresponda. Preservar los identificadores externos, los casos de prueba y los destinos de enlaces históricos.
