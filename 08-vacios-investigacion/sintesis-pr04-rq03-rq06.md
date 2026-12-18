# Síntesis de alcance PR-04: RQ-03–RQ-06

**Corte de evidencia PR-04:** `main` `ec0f4defc5d4ab12bf832d63f8583000c099e40a` (base donde ya estaban integrados #156/#157/#167). **Árbol reconciliado para revisión:** `main` `80abbc4a4416691a74aa2d94acda817f95d89b1d`.
**Propósito:** hacer explícito qué respaldan las lecturas ya integradas y qué no se puede inferir al contrastar ontologías fundacionales con los mapeos operativos de [PR-10 / #29](https://github.com/xiidigital/PartyRole-Spec/issues/29). No añade fuentes ni vuelve a ejecutar ensayos.

## Decisión acotada

[#156](https://github.com/xiidigital/PartyRole-Spec/pull/156) agrega una distinción que los mapeos de #29 no resuelven: identificar en un registro una parte, una etiqueta/tipo y una asignación contextual no determina por sí solo la identidad de un particular ontológico dependiente. El fixture de #156 demuestra una pérdida de información bajo su proyección sintética y deja indeterminado si el mismo portador en dos contextos corresponde a uno o dos particulares BFO. No demuestra que exista una identidad ontológica adicional, ni una equivalencia o incompatibilidad entre BFO, gUFO, DnS y los estándares operativos.

La fila RQ-05 enlaza las dimensiones de descripción, contexto y participación; [#157](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7792386336) es una corrección de referencia, no evidencia nueva. El [fixture #167](https://github.com/xiidigital/PartyRole-Spec/pull/167) separa ausencia acotada en un registro, vacancia declarada por una fuente y falta de constancia de ejercicio. Es una prueba sintética con reglas explícitas de cobertura e intervalo, no razonamiento OWL ni observación empírica.

## Evidencia por pregunta

| Pregunta | Evidencia versionada y localizador | Qué permite sostener | Qué queda indeterminado |
|---|---|---|---|
| RQ-03 · identidad | [Matriz de semillas, RQ-03–RQ-06](../02-bibliografia/semillas.md#matriz-rq-03rq-06); [BFO, SRC-0006, E6.1–E6.2](../02-bibliografia/SRC-0006.md); [gUFO, SRC-0007, E7.1–E7.2](../02-bibliografia/SRC-0007.md); [fixture #156](../registro-investigacion/replicacion/08-unidades-partyrole-contexto/README.md). | La matriz distingue tipo compartido, portador y posiciones/asociaciones. El contraste de #156 muestra que una proyección de filas operativas puede conservar tipo y portador y aun perder la diferenciación contextual del ejemplo. | El identificador técnico de una fila no es automáticamente el ID de una instancia ontológica. El ensayo no decide si P2 en C1 y C2 es un mismo o dos roles particulares BFO; #29 no proporciona esa identidad por mapeo. |
| RQ-04 · dependencia | [SRC-0006](../02-bibliografia/SRC-0006.md); [SRC-0007](../02-bibliografia/SRC-0007.md); [DOLCE-Lite/DnS y localizadores PR-04](../02-bibliografia/dolce.md#contraste-con-bfo-y-gufo). | Los artefactos distinguen la dependencia del rol respecto del portador, tipos de rol y conceptos descritos, y relaciones de participación/realización según sus propios marcos. | Un contexto de negocio o documento no acredita por sí solo dependencia o fundamento ontológico. El campo `context_id` de #156 es sintético y no se atribuye a un campo nativo de ARTS/TMF669. |
| RQ-05 · realización y participación | [Matriz de semillas, fila RQ-05](../02-bibliografia/semillas.md#matriz-rq-03-rq-06); [trazabilidad #157](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7792386336); [fixture #167](../registro-investigacion/replicacion/08-cobertura-vacancia-ejercicio/README.md). | La descripción de un rol, una participación registrada y un acto observado son evidencias distintas. #167 mantiene «sin constancia» como límite probatorio y no lo transforma en vacancia. | Una participación no identifica por sí sola una asignación ni prueba que el acto se realizó en virtud de ese rol. El fixture no observa conducta real ni define una regla universal de evidencia. |
| RQ-06 · contexto y temporalidad | [Matriz de semillas, fila RQ-06](../02-bibliografia/semillas.md#matriz-rq-03-rq-06); [fixture #156](../registro-investigacion/replicacion/08-unidades-partyrole-contexto/README.md); [fixture #167](../registro-investigacion/replicacion/08-cobertura-vacancia-ejercicio/README.md). | La matriz y los controles distinguen asociación/contexto de clasificación temporal; #167 verifica solapamiento de intervalos y el alcance de una declaración bajo cobertura definida. | No se deriva una regla común de vigencia, continuidad o identidad a través del tiempo. Una fila ausente solo informa sobre el registro, contexto e intervalo cubiertos; no acredita vacancia o inactividad general. |

## Relación entre los resultados

```mermaid
flowchart LR
  O["Registro operativo: parte + tipo + asignación/contexto"] --> P["Proyección del fixture #156"]
  P --> L["Puede perder distinciones del ejemplo"]
  L --> U["Identidad del particular ontológico: indeterminada"]
  D["Descripción / participación / acto"] --> E["Evidencias distintas"]
  C["Cobertura + contexto + intervalo (#167)"] --> A["Ausencia acotada en el registro"]
  A -. "no implica" .-> V["Vacancia declarada"]
  E -. "no prueba por sí sola" .-> X["Ejercicio atribuible"]
```

El diagrama resume límites de inferencia, no una traducción normativa ni un axioma compartido. Los resultados de #156 y #167 no sustituyen las comparaciones de implementación de #29 y no cierran RQ-03–RQ-06.

## Dependencia de F-0001

F-0001 permanece provisional bajo [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). #3 conserva el pendiente de reproducibilidad del rastreo y sus conteos; no se vuelve a contar literatura aquí. Las lecturas directas de Turner y Mizoguchi ya constan en [#82](https://github.com/xiidigital/PartyRole-Spec/issues/82#issuecomment-7716477249) y [#83](https://github.com/xiidigital/PartyRole-Spec/issues/83#issuecomment-7716475942); esa evidencia no reemplaza la trazabilidad pendiente del inventario. Esta síntesis no propone cerrar #3 ni #8.

## Reproducción y alcance

Esta nota sintetiza registros ya versionados en el corte indicado. No añade código, datos, fuentes, pruebas ni una nueva validación de ontologías. Para reproducir los ensayos citados, siga los comandos y manifiestos de los README de #156 y #167. No se reejecutaron aquí; no se afirma una nueva corrida.

**Siguiente paso:** revisión independiente de esta síntesis y decidir en #8 si el alcance PR-04 queda satisfecho con estos límites explícitos, manteniendo F-0001 y su trazabilidad pendiente en #3.
