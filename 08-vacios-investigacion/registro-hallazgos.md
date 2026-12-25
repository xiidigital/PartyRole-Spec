# Registro de hallazgos

Los hallazgos están numerados y versionados. Ninguno se considera resultado definitivo hasta completar lectura primaria y trazabilidad.

<a id="seguimiento-pr-03"></a>

## F-0001 — Pluralidad de interpretaciones de “rol”

[Incidencia PR-03 · #3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Fila del índice](../incidencias/indice.md#pr-03) · [Estado](../STATUS.md#pr-03)

- **Contraste dirigido del 2026-12-12** ([#8](https://github.com/xiidigital/PartyRole-Spec/issues/8)). [E6.1](../02-bibliografia/SRC-0006.md) describe un rol particular dependiente de un portador. [E7.1](../02-bibliografia/SRC-0007.md) clasifica tipos de aplicación contingente. Esta diferencia de nivel exige especificar la unidad de comparación.

- **Estado:** provisional; indicio de literatura, no síntesis cerrada.
- **Base observada:** Steimann (2000) aborda propiedades del concepto y mediación entre relación y participantes; Masolo et al. (2004) consideran roles sociales reificados y descripciones; Toyoshima (2021) distingue posición, especificación y potencial.
- **Interpretación preliminar:** la palabra “rol” cubre compromisos conceptuales no necesariamente equivalentes. Comparar modelos exige explicitar qué faceta o entidad designa cada uno.
- **Cotejo documental actualizado:** [Turner (2011), pp. 144 y 147](https://github.com/xiidigital/PartyRole-Spec/issues/82#issuecomment-7716477249) distingue conformidad empírica de fuerza normativa; [Mizoguchi et al. (2015, SRC-0144), manuscrito §§2–3, pp. 6 y 8–12](https://github.com/xiidigital/PartyRole-Spec/issues/83#issuecomment-7716475942) distingue roles originales, derivados y prospectivos. No se infiere ejercicio efectivo. Queda abierto el alcance del rastreo reproducible con conteos; las dos lecturas ya no son un bloqueo documental. El [cotejo de salientes prioritarias del 2026-12-13](../02-bibliografia/salientes-prioritarias.md) refuerza y precisa el hallazgo sin cerrarlo: Vieu et al. (2008) desdoblan el rol en concepto reificado y qua-entidad, Barton et al. (2018) individúan el potencial por base categórica y disparadores mínimos, y Mizoguchi et al. organizan originales y derivados temporales en familia; dependencias contextual-temporal, definicional-convencional y causal-categórica no equivalentes. El [cotejo del 2026-12-13](../02-bibliografia/semillas.md#matriz-rq-03-rq-06) distingue el tipo relacional de Lodwick, el concepto social fundado y las tres facetas. El [cotejo de originales prioritarios](../02-bibliografia/originales-rastreo.md) refuerza y matiza el hallazgo sin cerrarlo: posición, especificación y potencial imponen condiciones distintas de identidad, dependencia e incumplimiento.
- **Cotejo cruzado con DOLCE-Lite/DnS del 2026-12-14** ([#8](https://github.com/xiidigital/PartyRole-Spec/issues/8), [SRC-0142–SRC-0143](../02-bibliografia/dolce.md)). DnS añade una unidad distinta: un rol como concepto definido por una descripción. En la [lectura estática de ExtendedDnS v397](https://github.com/xiidigital/PartyRole-Spec/issues/8#issuecomment-7710090037), cabe describir la posición sin afirmar `played-by`. La omisión deja al titular sin documentar: no acredita una vacancia ni la inexistencia de una situación satisfaciente. No se resolvieron las importaciones ni se ejecutó un razonador. La relación `played-by` no expresa por sí misma vigencia, reinscripción ni continuidad diacrónica. La correspondencia con el rol particular dependiente de BFO y el tipo antirrígido de gUFO queda abierta; las tres opciones no son equivalentes ni intercambiables sin declarar la unidad comparada.
- **Alcance de RQ-05 · Contexto y límites.** En DnS, la descripción define el concepto de rol (E8.1) y la anotación de `plays`/`played-by` sitúa su clasificación dentro de un contexto (descripción; E8.3, [localizadores](../02-bibliografia/dolce.md#L13-L15)). El dato de participación —gUFO `participatedIn` o BFO `participates in` ([E7.3](../02-bibliografia/SRC-0007.md#L17), [E6.4](../02-bibliografia/SRC-0006.md#L14))— expresa una relación con un evento o proceso; no es esa descripción ni el contexto y, por sí solo, no prueba ejercicio del rol. El [cotejo de #8](https://github.com/xiidigital/PartyRole-Spec/issues/8#issuecomment-7792158656) y el [caso sintético integrado en #156](https://github.com/xiidigital/PartyRole-Spec/blob/ca334796dcc969311c8692a03f1cfa138c5b67c2/registro-investigacion/replicacion/08-unidades-partyrole-contexto/README.md) no equiparan esos elementos ni aportan participación observada. Véase también la [fila RQ-05 de la matriz RQ-03–RQ-06](../02-bibliografia/semillas.md#L40).

- **Delta OCS/Miyata del 2026-12-25:** [contraste de cinco discriminantes](f0001-delta-ocs-miyata-20261225.md) sobre alta/rectificación, vacancia, homonimia contextual y participación simultánea. Las declaraciones de membresía/participación, rol y autoridad se distinguen sin equipararlas; las celdas de identidad de unidad siguen indeterminadas. F-0001 provisional, #3 abierta.

- **Relacionado:** RQ-03, RQ-04, [RQ-05 · contexto y límites](../02-bibliografia/semillas.md#L40), RQ-06.

## F-0002 — Mapeo y revisión sistemática tienen objetivos distintos

- **Estado:** respaldado por [lectura dirigida de la edición de 2015](https://github.com/xiidigital/PartyRole-Spec/issues/77#issuecomment-7716470370), §§2.1 y 5.1.1–5.1.3 y tabla 8. El cotejo no ratifica la enmienda E06.
- **Base observada:** Petersen et al. (2015) describe SMS como estructura/clasificación de un área y SLR como síntesis de evidencia.
- **Consecuencia metodológica:** el proyecto requiere un mapeo inicial y análisis crítico focalizado; no llamar SLR a toda la investigación sin un procedimiento de síntesis adecuado.
- **Pendiente:** leer guías de 2008/2015 y establecer criterios operativos específicos para este campo interdisciplinario.
- **Relacionado:** protocolo, RQ-01.
