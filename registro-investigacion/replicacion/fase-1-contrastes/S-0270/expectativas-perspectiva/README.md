# Prueba acotada: expectativas discrepantes por perspectiva

[#142 · S-0270](https://github.com/xiidigital/PartyRole-Spec/issues/142) · [SRC-0178](../../../../../02-bibliografia/SRC-0178.md) · [PR-10/#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PR #149](https://github.com/xiidigital/PartyRole-Spec/pull/149)

> **Estado E-08 propuesto:** SRC-0178 queda como registro histórico, excluido del corpus directo y de la síntesis activa. Los fixtures de #149/#150 siguen siendo sintéticos; las citas a la fuente preservan procedencia de diseño, no evidencia empírica.

## Alcance y no duplicación

La matriz de #29 separa expectativa, ocupación, participación y ejercicio; el ensayo SKOS de [perfiles.md](../../../../../02-bibliografia/perfiles.md) conserva perfiles y correspondencias terminológicas. SRC-0178, leído en #142/#143, trata la concepción del rol desde la perspectiva del actor y las expectativas de otros; deja abierta su relación con el enactment. La búsqueda en #29, #142, índice, registros históricos y PR abiertos no encontró un ensayo previo que modele juntos emisor, persona focal, expectativa enviada e interpretación recibida. Este bloque se limita a esa distinción documental. Los ejemplos del JSON son inventados y no describen hechos de la UE.

## Fuente primaria y versión consultada

Arlene Bruck, *Organizational Role Behaviour*, 2.ª edición, informe del Industrial Relations Centre, McGill University (1970). La ficha oficial de Publications du gouvernement du Canada identifica autora, segunda edición, catálogo RE22-285/1970E-PDF, monografía de 97 páginas y digitalización de la edición impresa por ISED: [registro oficial](https://publications.gc.ca/site/eng/9.923525/publication.html). La misma colección ofrece el texto íntegro en PDF: [copia digital oficial](https://publications.gc.ca/collections/collection_2023/isde-ised/re22/RE22-285-1970-eng.pdf). Consulté selectivamente la transcripción web de la versión oficial; no descargué ni incorporé el PDF al repositorio. No afirmo lectura íntegra ni una licencia general de redistribución.

Pasajes revisados en la transcripción, con páginas impresas:

- pp. 8–9: el role set ayuda a definir el rol y comunicar percepciones/expectativas a la persona focal; presenta el episodio con Role Senders (expectativas y rol enviado) y Focal Person (rol recibido y conducta de rol).
- pp. 43–44: el rol enviado comprende presiones comunicadas por miembros del role set; el rol recibido es la percepción/cognición de la persona focal. Las expectativas varían según relación de trabajo, proximidad organizativa y posición relativa.
- p. 9 atribuye explícitamente el esquema de cuatro conceptos a Kahn y Katz (1966, pp. 182–183). Por tanto, Bruck es evidencia primaria de cómo su informe adopta y aplica ese modelo; no se atribuye su autoría original a Bruck.

## Correspondencia útil para #149

| Elemento observado en la fuente | Campo de prueba | Límite |
| --- | --- | --- |
| Miembro del role set que comunica presión/expectativa | `claimant_id`, `claimant_perspective` | El texto acredita miembros emisores; no una equivalencia automática con cualquier contraparte. |
| Focal person que recibe el rol enviado | `subject_id` y afirmación recibida separada | La interpretación de la persona focal no es idéntica necesariamente a lo enviado. |
| Relación, proximidad y posición en la organización | `context_id` y procedencia contextual | Debe conservarse el contexto que efectivamente se documenta; no se reduce a un atributo universal. |
| Rol enviado frente a rol recibido | `assertion_kind` y `received_from_claim_ids` | No prueba asignación, terminación ni conducta observada. |
| Conducta de rol | Relación observacional separada | Es un componente distinto del episodio; no se deduce de la expectativa o interpretación. |

La fuente informa diferencias entre miembros de un role set; por ejemplo, dos remitentes pueden formular expectativas distintas según su relación y posición. También cabe que la persona focal interprete de modo diferente lo enviado. El ejemplo sintético SYN-02/SYN-04 prueba solo que el registro mantiene separadas ambas afirmaciones. Un contraejemplo a la agregación es que varias voces organizativas discrepen: no se deben colapsar en una única expectativa de «la organización». Bruck describe respuestas agregadas de miembros en partes del informe, lo que no acredita por sí mismo una entidad jurídica como emisor unitario. «Contraparte» y el escenario UE/Rusia son analogías de prueba, no términos ni caso empírico de la fuente.

## Ejemplo reproducible y límite de integración

El JSON incluye tres expectativas enviadas (ocupante/ego, contraparte/alter y voz organizativa sintética) y una interpretación recibida por la persona focal, enlazada a una expectativa y discrepante en el término. Las listas de relaciones derivadas permanecen vacías: asignaciones, terminaciones, ejercicio, conducta observada y `skos:exactMatch`.

Desde este directorio, con Python 3:

    python3 test_expectations.py

Resultado esperado:

    PASS: 3 expectativas enviadas, 3 perspectivas, 1 interpretación recibida discrepante; 0 asignaciones, terminaciones, conductas observadas o equivalencias SKOS inferidas.

Durante el cotejo no se reservó SRC ni se editaron los registros bibliográficos compartidos. #143 ya se integró; la conciliación bibliográfica con #139 y #140 sigue pendiente. La identidad y edición están verificadas en la ficha oficial, pero la asignación de identificador canónico queda para la reconciliación de esos cambios. No se publicó PDF ni se afirmó conservación durable.

## Próximo paso de investigación

Verificar, por acceso legítimo y edición identificada, el texto original de Kahn y Katz (1966, pp. 182–183) antes de elevar el modelo como evidencia directa de esa obra. Después de reconciliar los PR que tocan bibliografía compartida, registrar Bruck y Kahn–Katz por separado con sus propios alcances y fuentes.
