# Antecedentes de discusión

Este registro reúne las decisiones de enfoque y las preguntas que motivaron la investigación. Separa las orientaciones expresadas durante la formulación del proyecto de los resultados que deberá establecer la revisión de fuentes.

## 2026-03 a 2026-05 — Búsqueda de un modelo general

En las primeras conversaciones se exploró la construcción de un modelo Party aplicable a CRM, ERP y sistemas de gestión pública. El interés era representar una misma entidad como cliente, proveedor, contratista, funcionario, ciudadano u otros tipos de participante, sin atar el concepto a identificadores nacionales como RFC o CURP. Se planteó separar Party de User, Identity y Account, y admitir varios roles simultáneos.

También se discutieron OASIS Open-edi, UN/CEFACT CCTS y UBL, ISO 20022, OMG ARTS Operational Data Model y TM Forum SID. Las recomendaciones cambiaron entre conversaciones y generaron confusión; por ello, ninguna selección temprana debe tratarse como decisión consolidada. Odoo y ERPNext se consideraron como referentes de sistemas existentes, pero no como base obligatoria del diseño.

## 2026-07 — Especificación preliminar de implementación

En julio se redactó, a petición del investigador, una especificación para una posible implementación en Django. La propuesta de entonces separaba Party de roles, usuarios y tenants, e incluía asignaciones de rol, relaciones, identificaciones, contactos, direcciones y procedencia. Se describió como trabajo de implementación por fases. En el marco actual, aquella especificación se conserva como antecedente histórico y no como modelo conceptual validado.

## 2026-11 — Replanteamiento conceptual

Las conversaciones de noviembre volvieron a colocar la definición del modelo antes que su implementación. Se rechazó construir una plataforma o elegir una tecnología antes de reconstruir el problema conceptual. Surgieron como candidatos de comparación Party, RoleType, RoleAssignment, Relationship y OrganizationalPost, junto con preguntas sobre contexto, temporalidad, roles acreditados y declarados, y la diferencia entre una asignación de rol y una relación entre dos partes.

En una discusión sobre Arches se observó que sus capacidades para personas, organizaciones y relaciones no resuelven por sí solas todas las cuestiones de roles contextualizados, temporalidad histórica, delegación y validación. La propuesta de usar Arches como proyección semántica y mantener un núcleo independiente es una sugerencia previa que debe evaluarse en su dimensión conceptual, sin convertir a Arches en requisito tecnológico.

## 2026-12-12 — Del diseño preliminar a la investigación del estado del arte

La conversación de partida de esta etapa planteó desarrollar un modelo general para representar actores, identidades, roles, relaciones y participación, con una eventual biblioteca reutilizable para Django. El investigador precisó que el proyecto no debía comenzar por diseñar ese modelo y buscar después referencias justificativas. La prioridad pasó a ser examinar el estado del arte, descomponer las propuestas existentes, reconstruir sus fundamentos y valorar si una contribución nueva es necesaria.

Se identificó la posibilidad de un trabajo académico como resultado de la investigación, sin anticipar que exista originalidad. El investigador indicó que las propuestas mencionadas en intercambios anteriores —incluidos TM Forum SID y patrones Party–Role— son candidatas a estudio, no modelos privilegiados ni requisitos. Se estableció como principio rector que la investigación debe determinar si se necesita una propuesta nueva.

## Preguntas abiertas conservadas

- ¿Qué compromisos ontológicos y semánticos distinguen las propuestas?
- ¿Qué sentidos adopta el concepto de rol y cómo se relacionan con su portador, el contexto y las relaciones?
- ¿Cómo se articulan identidad, identificación, representación, registro y credencial?
- ¿Qué formas de temporalidad, procedencia, incertidumbre y participación admiten los modelos?
- ¿Qué vacíos están respaldados por evidencia y cuáles reflejan únicamente necesidades iniciales del proyecto?

## Propuestas previas que no constituyen decisiones

En respuestas anteriores se sugirieron modelos y componentes como Party, Person, Organization, PartyRole, RoleAssignment, RoleType, PartyRelationship, ContactMechanism, identificaciones, direcciones y contextos. También se recomendaron o compararon TM Forum SID, OMG/ARTS, Open-edi, UN/CEFACT, REA, UBL, Arches y otras soluciones. El inventario orienta búsquedas, pero no atribuye esas selecciones al investigador ni les concede prioridad. Su validez, equivalencia y pertinencia deben establecerse mediante análisis de fuentes primarias.

## Alcance de este registro

El registro refleja el material de antecedentes disponible para la apertura del repositorio. La recuperación de conversaciones, referencias y decisiones anteriores continúa bajo PR-01; los elementos no corroborados se mantendrán como preguntas o hipótesis y no como conclusiones.
