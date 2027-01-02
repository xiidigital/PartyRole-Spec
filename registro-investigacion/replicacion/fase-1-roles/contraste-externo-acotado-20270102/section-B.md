# B. AgentCoRe: cambio de rol, tarea y autoridad

## Identidad y acceso

Mattijs Ghijsen, Wouter Jansweijer y Bob Wielinga, “Towards a Framework for Agent Coordination and Reorganization, AgentCoRe,” capítulo de *Coordination, Organizations, Institutions, and Norms in Agent Systems III*, 2008, pp. 1–14; DOI [10.1007/978-3-540-79003-7_1](https://doi.org/10.1007/978-3-540-79003-7_1). Se consultó la ficha y la vista textual del manuscrito sometido alojado por UvA-DARE: [registro y manuscrito institucional](https://pure.uva.nl/ws/files/49814782/61970_297733.pdf). La ficha identifica explícitamente la versión como “Submitted manuscript”. Su aviso de derechos no declara licencia abierta y restringe descarga o redistribución; esta nota registra una consulta individual y no conserva ni redistribuye el PDF.

## Observaciones localizadas

Los números de página siguientes son páginas del PDF, contando la portada institucional como página 1.

| Localizador | Observación para el contraste |
|---|---|
| Fig. 2, PDF p. 5, §3.1 | El esquema declara conceptos de tarea, agente y asignación. La tarea y el agente tienen identificadores; la asignación se modela como una relación reificada tarea–agente e incluye cuándo se creó y parámetros para reportes. Los roles y capacidades aparecen como datos del agente: el modelo mostrado no presenta una entidad separada de asignación de rol con ID y ciclo de vida propios. Esto describe la figura, no demuestra que ninguna extensión del marco pudiera modelarla. |
| Fig. 7, PDF p. 9, §4 | En la estructura inicial, `a02` y `a03` aparecen con rol actual `AmbulanceRole`; ambos tienen capacidad para `AmbulanceRole` y `LocalManagerRole`, y reportan a `a01`. El texto indica que inicialmente los agentes de ambulancia desempeñan `AmbulanceRole`. |
| Fig. 9, PDF p. 11, §4.2 | Tras la reorganización, el identificador `a03` persiste y su rol actual pasa a `LocalManagerRole`. `a02` conserva `AmbulanceRole` y aparece como subordinado de `a03`; `a03` queda bajo `a01`. El pasaje describe la reorganización como una regla que cambia el rol del agente ya ocupado y establece una relación de subordinación para otro agente. |

Lectura acotada: las figuras distinguen el estado/rol actual del agente, sus capacidades, las relaciones de autoridad y las asignaciones de tareas. La continuidad de `a03` se ve en el mismo identificador antes y después; no se representa como reemplazo por otro agente. La asignación de tarea sí está reificada en Fig. 2. En cambio, en las figuras citadas la adscripción de un agente a un rol se representa dentro de la descripción del agente y no como una instancia independiente equivalente a `Assignment`.

## Tres fixtures originales de contraste

Estos son casos analíticos nuevos, no ejemplos atribuidos a Ghijsen et al. y no una implementación de AgentCoRe.

1. **Transición conservando identidad.** Estado inicial: agente `a03`, rol actual `AmbulanceRole`, capacidades `{AmbulanceRole, LocalManagerRole}`. Estado posterior: mismo `a03`, rol actual `LocalManagerRole`. Control negativo: sustituirlo por `a03b` y comprobar que eso expresa reemplazo de agente, no solo cambio de rol. Resultado esperado: el caso de transición coincide con la continuidad de identidad visible entre Figs. 7 y 9; el control no.
2. **Adscripción frente a asignación reificada.** Registrar `role(a03)=LocalManagerRole` como estado del agente; aparte, registrar `Assignment(task=T7, agent=a03, created=t1)` para una tarea. Control negativo: crear `RoleAssignment(id=R4, agent=a03, role=LocalManagerRole)` como objeto autónomo. Resultado esperado: la primera distinción refleja los conceptos que Fig. 2 sí dibuja; el objeto `R4` es una extensión de ensayo y no debe atribuirse al esquema representado.
3. **Autoridad frente a ejecución de tarea.** Registrar `boss(a02)=a03` y, por separado, `Assignment(task=T8, agent=a02, created=t2)`. Control negativo: inferir la asignación de `T8` únicamente de la relación de subordinación, sin un hecho de asignación. Resultado esperado: autoridad y asignación son relaciones distintas en el esquema; la figura posterior ilustra subordinación de `a02` a `a03`, pero no justifica colapsar ambos hechos.

## Límites y desambiguación

Esta nota solo documenta observaciones de la manifestación sometida de 2008 y fixtures conceptuales. No reproduce el simulador RoboCupRescue, no verifica resultados de ejecución y no generaliza sobre la expresividad del marco completo. No es una decisión E-05 ni cambia ningún conteo.

No se equipara este capítulo de 2008 con la tesis de 2014 propuesta en el expediente #468. Tampoco se equipara con el capítulo de 2010 identificado como W2171403887, que permanece P; no se verificó aquí la identidad de esa manifestación ni se resuelve su estado. El DOI y la ficha UvA usados aquí sustentan únicamente la identidad y versión de AgentCoRe 2008.
