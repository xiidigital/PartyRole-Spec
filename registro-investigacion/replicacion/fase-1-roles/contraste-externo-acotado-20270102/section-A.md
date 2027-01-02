# Frente A — RBAC 1995 y Comma 2012

## Alcance y base documental

Esta sección compara dos contrastes acotados ya cotejados; no adjudica ni amplía E-05. En RBAC, la lectura se limita a §2.1, §§2.3–2.4 y ecuaciones 1–4, 9–15 del registro W2626643089 (Ferraiolo, Cugini y Kuhn, 1995). En Comma, se limita a §§2–3, figura 1, tabla 1, observación 4 y §§5.2–5.3 del registro W218664595 (Singh y col., 2012).

La lectura de RBAC separa la asignación de usuario a rol de la activación del rol en una sesión y de la ejecución de una operación. Una asignación de permiso a rol permite formular autorizaciones condicionadas por el rol activo; no demuestra por sí sola que una sesión activó el rol ni que una operación ocurrió. Sus restricciones estáticas de cardinalidad y exclusión no son evidencia de una transición concreta.

La lectura de Comma modela una organización como agente y roles funcionales en una metodología de modelado de negocio. Sus compromisos distinguen acreedor y deudor, y la delegación trata la distribución de una tarea. Un compromiso o una delegación no equivale al cumplimiento observado de la tarea ni acredita autoridad jurídica. Los ejemplos siguientes no se atribuyen a los autores.

## Fixtures sintéticos

Los nombres, eventos y registros de esta tabla son datos inventados para probar distinciones. No reproducen un ejemplo de los artículos ni pretenden demostrar la generalidad de ninguno de los modelos.

| ID | Fixture propio | Predicción RBAC | Predicción Comma | Prueba observable y negativo |
|---|---|---|---|---|
| A1 — adscripción sin activación | La persona `u1` está asignada al rol `revisor` en el ámbito `expediente-X`. El rol tiene permiso `leer`. No hay sesión activa ni evento de lectura. No se registra compromiso de leer. | La relación usuario–rol y el permiso existen; sin activación del rol en sesión, el fixture no acredita que `u1` ejecutó la lectura. | La adscripción funcional/contextual al rol no crea por sí sola un compromiso dirigido entre deudor y acreedor. | Afirmar “leyó el expediente” debe fallar. Negativo: quitar la asignación de `u1` sin cambiar el permiso asociado al rol; ya no puede atribuirse a `u1` autorización derivada de ese rol. |
| A2 — permiso activo sin acto | `u2` está asignado a `aprobador`; la sesión `s2` activa ese rol y tiene permiso `aprobar`. No existe evento de aprobación. | La autorización de la operación está disponible bajo el rol activo; el log vacío impide afirmar que la operación se ejecutó. | La capacidad funcional no basta para inferir tarea completada; tampoco se ha especificado un compromiso de aprobación. | El verificador debe producir `permission_available=true`, `execution_observed=false`. Negativo: agregar una obligación/delegación sin agregar el evento de aprobación; la ejecución sigue sin acreditarse. |
| A3 — obligación sin permiso | `u3` no tiene rol de aprobación ni permiso `aprobar`. Sin embargo, `u3` comunica un compromiso sintético con deudor `u3`, acreedor `coordinación` y tarea `enviar-aviso` para el viernes. | El compromiso no inserta una asignación RBAC ni concede permiso de aprobación. | El compromiso identifica quién debe la tarea y a quién; su contenido no convierte automáticamente al deudor en titular de otra facultad. | Una mutación que marque el compromiso como existente no debe hacer pasar el control `can_approve(u3)`. Negativo: retirar el compromiso deja intactos los permisos RBAC. |
| A4 — delegación frente a cumplimiento | La organización `orgA` asigna a `u4` una tarea de preparar un informe y registra el compromiso/delegación. `u4` está en el rol funcional `analista`; no hay artefacto de entrega ni evento de término. | Si el rol `analista` tiene un permiso pertinente, esa asignación no prueba que el informe se produjo. El resultado operacional requiere su propio evento/evidencia. | La delegación y la relación de compromiso identifican tarea y partes; no son por sí mismas evidencia de cumplimiento. | El estado debe seguir `delegated=true`, `completed=false`. Negativo: activar una sesión de `analista` tampoco cambia `completed` sin evento de entrega. |
| A5 — cardinalidad/exclusión estática | En un contexto, se asigna `u5` a `capturista`. Una regla estática de separación de funciones impide simultáneamente asignarle `validador` en el mismo ámbito. No hay sesión ni validación. | La restricción estática rechaza la combinación de asignaciones indicada; no dice que alguien validó ni que hubo una secuencia de cambios. | El fixture no declara compromiso de validación ni su cumplimiento. La regla de exclusión no se transforma en obligación por sí sola. | Control negativo: cambiar solo el identificador de contexto a `expediente-Y` debe evaluar la exclusión de nuevo en ese contexto, sin inventar un acto en `expediente-X`. |

## Controles de consistencia

1. **Asignación ≠ activación ≠ ejecución.** Comprobar por separado la relación de membresía/rol, las sesiones y los eventos. Eliminar cualquiera de las dos últimas fuentes no debe borrar ni crear automáticamente las otras.
2. **Permiso ≠ obligación.** Un compromiso de Comma no cambia la matriz de permisos de RBAC; una asignación de permiso no crea un compromiso entre acreedor y deudor.
3. **Delegación ≠ cumplimiento.** Marcar una tarea delegada no satisface la condición de entrega/terminación; solo un evento sintético adicional puede cambiar el resultado del fixture.
4. **Identidad de partes ≠ identidad de adscripción.** Cada fixture guarda como clave la pareja `(persona, contexto, rol)` y un identificador de evento separado. Reutilizar `u1` en dos contextos no debe fusionar las adscripciones ni producir un acto común.
5. **Restricción estática ≠ transición observada.** La cardinalidad o exclusión limita configuraciones permitidas; una prueba que no incluye cambios temporales no debe derivar secuencias de entrada, salida o ejercicio.

## Límites

Los casos son comprobaciones de separación conceptual construidas para el expediente. No son implementaciones de RBAC o Comma, no prueban equivalencia entre ambos, no miden su expresividad total y no aportan hechos de autoridad o cumplimiento jurídicos. No se ejecutaron los programas originales ni se conservaron copias de las fuentes.
