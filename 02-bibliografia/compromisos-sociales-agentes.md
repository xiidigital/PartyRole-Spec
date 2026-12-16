# Compromisos sociales y roles de comunicación

[PR-14 · #135](https://github.com/xiidigital/PartyRole-Spec/issues/135) · [Coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [Lote de recuperación #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Contrastes de roles #133](roles-contexto-fase-1.md) · [SRC-0175](SRC-0175.md) · [Índice](../incidencias/indice.md#pr-14)

## Pregunta y alcance

¿Cómo vincula Boella et al. los compromisos entre agentes con los roles que esos agentes desempeñan en una sesión de comunicación? Se contrasta el modelo formalizado en *A Common Ontology of Agent Communication Languages* (2007 según los metadatos Crossref; véase el límite de versión en [SRC-0175](SRC-0175.md)). Es una lectura dirigida de una obra, no una ampliación del protocolo E-05 ni una conclusión sobre el corpus completo.

## Distinciones documentadas

| Elemento | Tratamiento en la fuente | Consecuencia para el contraste |
|---|---|---|
| Agente | Participante computacional que puede tomar parte en varias sesiones. | El agente funciona como portador de varias instancias contextuales; la fuente no las identifica entre sí. |
| Instancia de rol | Se asocia a un agente, un tipo de rol y una sesión; sirve como extremo de comunicación y soporte de actitudes públicas (§2.1, pp. 6–8 de la copia). | No equivale a una asignación organizativa duradera. Una misma persona/agente puede tener varias instancias en diálogos distintos. |
| Compromiso social | Relación dirigida `C(estado, debtor, creditor, contenido | condición)` (§4.1, pp. 20–21). | Las partes de la relación conservan dirección y contenido; intercambiar debtor y creditor produce otra relación. |
| Compromiso de acción | Se representa mediante intenciones públicas atribuidas a los roles (§4.2, pp. 21–25). | La intención de ejecutar no aparece al recibir una solicitud; la aceptación altera el estado de compromiso. |
| Compromiso proposicional | Se representa mediante creencias públicas asociadas a roles (§5.1, pp. 27–29). | Afirmar o defender una proposición se separa de prometer una acción. |
| Sesión y tipo de diálogo | Las reglas constitutivas dependen del tipo de diálogo y de la sesión. | El significado de un mismo acto puede variar según el diálogo; el contexto forma parte de la explicación. |

En la semántica elegida, los estados recorren `unset`, `pending`, `active`, `fulfilled`, `violated` y `canceled`. Su cambio puede depender de actos de habla y eventos. La formulación de `pending` incluye la condición representada por `unset`; si se exige una partición estricta, los autores proponen una variante de la regla. La relación entre partes no queda reducida a un nombre de rol.

## Caso dirigido reproducible: platos y basura

La fuente (§4.4, pp. 23–25) usa una petición para lavar platos, una respuesta condicional sobre sacar la basura y una aceptación. La tabla conserva la dirección de cada compromiso y el estado que reporta su traducción.

| Turno | Acto | Debtor | Creditor | Contenido / condición | Estado o efecto |
|---|---|---|---|---|---|
| x-1 | A solicita a B lavar platos | B | A | Lavar platos | `unset`; la solicitud no atribuye aún intención de ejecución a B |
| y-1 | B rechaza | B | A | Lavar platos | `canceled` |
| y-1′ | B propone sacar la basura si B lava platos | A | B | Sacar basura, condicionado a lavar platos | `unset` |
| y-1′ | La propuesta incorpora una promesa condicional recíproca | B | A | Lavar platos, condicionados por la propuesta | `pending` |
| x-2 | A acepta | A | B | Sacar basura, condicionado a lavar platos | `pending`; el ejemplo resuelve la condición de la otra obligación |

La relación del primer turno no es simétrica: la petición de A hace que B sea el debtor y A el creditor. La propuesta posterior introduce compromisos en ambas direcciones, con contenidos y condiciones distintos. Esta lectura del caso es específica de la traducción a partir de Fornara y Colombetti. El artículo también advierte que la interpretación de una promesa como iniciativa condicional puede ser demasiado débil si no exige aceptación explícita; los propios autores señalan que la propuesta combinada que usan puede ser conceptualmente problemática.

La [reproducción estructural](../registro-investigacion/replicacion/pr-14-compromisos/casos.json) comprueba de manera determinista la dirección de la solicitud, la cancelación del mismo compromiso al rechazar y los dos compromisos dirigidos de la propuesta. No ejecuta Role-SL ni reproduce la lógica epistémica del artículo.

## Inferencia acotada para PartyRole

**Inferencia:** este modelo resulta útil como contraejemplo a una fusión simple de parte, rol y relación. La deuda social se establece entre participantes con dirección; el rol de comunicación provee el contexto en que se emiten actos y se atribuyen actitudes públicas. Por tanto, la instancia de rol no es el compromiso y el compromiso no prueba que el agente tenga facultad para obligar a una organización.

**Límites:** el dominio es la comunicación entre agentes computacionales; el modelo no aborda representación jurídica, delegación de autoridad ni continuidad de nombramientos entre sesiones. Los autores no resuelven la consistencia de los estados privados del mismo agente y sus “copias” de rol entre diálogos. La traducción toma una semántica de compromiso concreta, omite timeout y simplifica algunos cambios de estado. La copia consultada tiene discrepancia editorial con la ficha DOI y HTTP 403 en la ruta del editor; véase [SRC-0175](SRC-0175.md).

```mermaid
flowchart LR
  A[Agente A] -->|desempeña en sesión s| I[Instancia de rol i]
  B[Agente B] -->|desempeña en sesión s| J[Instancia de rol j]
  I -->|creditor| C[Compromiso dirigido]
  C -->|debtor| J
  S[Tipo de sesión y reglas] --> I
  S --> J
  C -. no demuestra .-> O[Facultad organizativa o mandato jurídico]
```

La lectura no modifica E-05 ni cierra #131. Tampoco cambia los alcances de [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) o [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29).
