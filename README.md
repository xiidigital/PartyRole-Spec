# PartyRole — investigación y fundamentos conceptuales

Este repositorio documenta una investigación sobre modelos para representar actores, identidades, roles, relaciones y participación. Su objetivo inmediato es evaluar el conocimiento existente y determinar, con evidencia, si hace falta una propuesta conceptual nueva.

La investigación es independiente de dominio y tecnología. La librería Django considerada como posible resultado a largo plazo queda fuera del alcance actual.

## Estado

La investigación está en **Fase 0: consolidación y protocolo**. El repositorio acaba de recibir su estructura documental inicial; aún no existe una revisión sistemática completada ni una propuesta propia validada. Consulta [STATUS.md](STATUS.md) y [ROADMAP.md](ROADMAP.md).

## Principios

- La evidencia precede a las decisiones de diseño.
- Los antecedentes de conversaciones previas son hipótesis y preguntas, no requisitos.
- Se distingue evidencia de fuente, interpretación, inferencia e hipótesis.
- Cada conclusión debe poder rastrearse a fuentes verificables.
- No se inicia implementación en esta etapa.

## Navegación

- [Protocolo de investigación](01-research-protocol/research-protocol.md)
- [Preguntas de investigación](00-project/research-questions.md)
- [Registro de fuentes](02-bibliography/source-register.md)
- [Hallazgos preliminares](08-research-gaps/findings-register.md)
- [Bitácora de investigación](research-log/session-log.md)
- [Changelog general](CHANGELOG.md)
- [Plantilla para issues](templates/issue-template.md)

## Textos de referencia

Las copias de fuentes públicas se guardan en `ref/pub/`. Los textos completos de acceso restringido que facilite el usuario se guardan en `ref/priv/`, directorio excluido de Git. Si una fuente restringida es necesaria para continuar, se solicitará por su ID y referencia bibliográfica para que el usuario la obtenga mediante Biblioteca UNAM.

## Seguimiento del trabajo

Cada tema de trabajo sustantivo se sigue en un issue de GitHub; los comentarios conservan la discusión y el avance cronológico. El changelog resume hitos consolidados y no reemplaza los issues.

## Convenciones

Documentación en español; identificadores, nombres de archivo y rutas en inglés. Fechas ISO 8601. Las citas bibliográficas completas se mantienen en `02-bibliography/references.bib` y las fuentes consultadas en `02-bibliography/sources.csv`.
