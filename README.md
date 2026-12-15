# PartyRole — investigación y fundamentos conceptuales

Este repositorio documenta una investigación sobre modelos para representar actores, identidades, roles, relaciones y participación. Su objetivo inmediato es evaluar el conocimiento existente y determinar, con evidencia, si hace falta una propuesta conceptual nueva.

La investigación es independiente de dominio y tecnología. La librería Django considerada como posible resultado a largo plazo queda fuera del alcance actual.

## Estado

La investigación se encuentra en la fase de consolidación de antecedentes y definición metodológica. El protocolo 1.0 está en piloto. El [calendario](CALENDARIO.md) organiza las revisiones. El [estado de la investigación](STATUS.md) y la [hoja de ruta](ROADMAP.md) registran sus líneas y productos.

## Planteamiento

El estudio parte de una cuestión abierta: si los modelos existentes ofrecen fundamentos suficientes para representar actores, identidades, roles, relaciones y participación entre dominios. Las propuestas previas constituyen antecedentes de investigación, no requisitos del resultado. La investigación mantiene separados la evidencia documental, el análisis y la eventual formulación conceptual; la implementación permanece fuera de esta etapa.

## Navegación

- [Antecedentes y planteamiento](00-proyecto/antecedentes.md)
- [Antecedentes de discusión](00-proyecto/discusiones-previas.md)
- [Protocolo de investigación](01-protocolo-investigacion/protocolo-investigacion.md)
- [Preguntas de investigación](00-proyecto/preguntas-investigacion.md)
- [Evaluación separada de una posible especificación abierta · PR-11/#119](00-proyecto/evaluacion-especificacion-abierta.md)
- [Registro de fuentes](02-bibliografia/registro-fuentes.md)
- [Hallazgos preliminares](08-vacios-investigacion/registro-hallazgos.md)
- [Bitácora de investigación](registro-investigacion/bitacora-sesiones.md)
- [Registro general de cambios](CHANGELOG.md)
- [Plantilla para issues](plantillas/plantilla-incidencia.md)

## Corpus documental

Las copias de fuentes públicas se guardan en `ref/pub/`. Los textos completos de acceso restringido que facilite el usuario se guardan en `ref/priv/`, directorio excluido de Git. Si una fuente restringida es necesaria para continuar, se solicitará por su ID y referencia bibliográfica para que Niji la entregue.

## Track

Cualquier persona puede consultar Track. Solo las personas autorizadas pueden editarlo. El [calendario](CALENDARIO.md#seguimiento-ops-01) y el [índice](incidencias/indice.md) permiten consultar la planificación y las incidencias desde el repositorio.

- Planificar · [Iteración actual](https://github.com/orgs/xiidigital/projects/1/views/1) · [Siguiente iteración](https://github.com/orgs/xiidigital/projects/1/views/2) · [Pendientes por prioridad y tamaño](https://github.com/orgs/xiidigital/projects/1/views/3)
- Coordinar · [Hoja de ruta](https://github.com/orgs/xiidigital/projects/1/views/4) · [PR abiertos y revisores registrados](https://github.com/orgs/xiidigital/projects/1/views/5) · [Asignaciones abiertas](https://github.com/orgs/xiidigital/projects/1/views/6)
- Contrastar fechas · [Cronología real](https://github.com/orgs/xiidigital/projects/1/views/7) · [OPS-01](https://github.com/xiidigital/PartyRole-Spec/issues/5)

## Trazabilidad del trabajo

Cada tema de trabajo sustantivo se sigue en un issue de GitHub; los comentarios conservan la discusión y el avance cronológico. El [índice de incidencias](incidencias/indice.md) conecta cada tema con su referencia remota o borrador, y `STATUS.md` muestra la situación actual y siguiente acción por línea. El registro general de cambios resume hitos consolidados y no reemplaza las discusiones particulares.

La evaluación exploratoria de una posible especificación abierta se sigue por separado en [PR-11 · #119](00-proyecto/evaluacion-especificacion-abierta.md). No altera las preguntas vigentes, los conteos del piloto ni los criterios de PR-10 · #29.

## Idioma y convenciones de escritura

El proyecto y la investigación se redactan en español, incluidos los nombres de carpetas y archivos, títulos, encabezados, tablas y explicaciones. Se conservan las denominaciones oficiales de estándares, tecnologías, publicaciones e identificadores bibliográficos cuando traducirlos afectaría su reconocimiento o trazabilidad. `AGENTS.md` conserva su nombre por ser el archivo convencional de directrices del repositorio. Las fechas siguen ISO 8601. Las citas completas se mantienen en `02-bibliografia/referencias.bib` y las fuentes consultadas en `02-bibliografia/fuentes.csv`.

## Diagramas de investigación

Cada entregable de investigación incluye Mermaid, también en Markdown, incidencias, PR, revisiones y comentarios sustantivos. En entradas breves basta una relación que explique el resultado o la pregunta. Enlazar la evidencia y distinguir en el gráfico las observaciones de las hipótesis. Usar datos públicos o ficticios.

Conservar el fuente textual versionado. En superficies sin renderizado, enlazar el bloque Mermaid versionado desde el registro o su documentación asociada. UML con PlantUML, Graphviz DOT y otros formatos textuales renderizables pueden complementar Mermaid cuando aclaren otra dimensión. Versionar también esos fuentes.

Ejemplo del [calendario](CALENDARIO.md#cronología-real) y del [hito I01](https://github.com/xiidigital/PartyRole-Spec/milestone/1).

```mermaid
flowchart LR
  I01[Plan I01] --> R[Revisión prevista el 18 de diciembre de 2026]
  C[Cierre observado en GitHub] --> F[Fecha efectiva independiente]
```
