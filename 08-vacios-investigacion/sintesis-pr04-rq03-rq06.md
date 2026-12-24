# Síntesis de alcance PR-04: RQ-03–RQ-06

**Corte de evidencia PR-04:** `main` `ec0f4defc5d4ab12bf832d63f8583000c099e40a` (base donde ya estaban integrados #156/#157/#167). **Árbol de referencia anterior:** `main` `80abbc4a4416691a74aa2d94acda817f95d89b1d`; **base del PR de corrección:** `main` `ad047cfe6b339262fda51d61d33f6a73a0e00d54`.
**Propósito:** hacer explícito qué respaldan las lecturas ya integradas y qué no se puede inferir al contrastar ontologías fundacionales con los mapeos operativos de [PR-10 / #29](https://github.com/xiidigital/PartyRole-Spec/issues/29). No añade fuentes ni vuelve a ejecutar ensayos.

## Decisión acotada

[#156](https://github.com/xiidigital/PartyRole-Spec/pull/156) agrega una distinción que los mapeos de #29 no resuelven: identificar en un registro una parte, una etiqueta/tipo y una asignación contextual no determina por sí solo la identidad de un particular ontológico dependiente. El fixture de #156 demuestra una pérdida de información bajo su proyección sintética y deja indeterminado si el mismo portador en dos contextos corresponde a uno o dos particulares BFO. No demuestra que exista una identidad ontológica adicional, ni una equivalencia o incompatibilidad entre BFO, gUFO, DnS y los estándares operativos.

La [nota #157](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7792386336) enlaza F-0001 con una fila de la matriz y es una corrección editorial, no evidencia nueva. La fila rotulada RQ-05 en esa matriz es el eje «contexto y límites»; no sustituye la formulación oficial de RQ-05 sobre capacidades, fortalezas y limitaciones. El [fixture #167](https://github.com/xiidigital/PartyRole-Spec/pull/167) separa ausencia acotada en un registro, vacancia declarada por una fuente y falta de constancia de ejercicio. Es una prueba sintética con reglas explícitas de cobertura e intervalo, no razonamiento OWL ni observación empírica.

## Evidencia organizada según las preguntas oficiales

Las preguntas oficiales se citan desde [RQ-03–RQ-06](../00-proyecto/preguntas-investigacion.md#L7-L10). Identidad, dependencia, realización/participación y contexto/temporalidad son ejes analíticos usados para leer las fuentes; no son nombres alternativos de las RQ. La [matriz de las tres semillas](../02-bibliografia/semillas.md#matriz-rq03rq06) organiza observaciones por esos ejes y ahora declara expresamente ese alcance.

| Pregunta oficial | Evidencia primaria y localizador | Aporte de los ejes analíticos | Pruebas sintéticas y límites |
|---|---|---|---|
| **RQ-03 · ¿Cómo definen y distinguen actores, agentes, partes, identidades, roles, funciones, cargos, capacidades, relaciones y participaciones?** | BFO, SRC-0006, E6.1–E6.4; gUFO, SRC-0007, E7.1–E7.3; DOLCE-Lite/ExtendedDnS, [E8.1–E8.3](../02-bibliografia/dolce.md#contraste-con-bfo-y-gufo). | Los pasajes distinguen el rol particular dependiente de un portador en BFO, los tipos Role/RoleMixin en gUFO y el concepto de rol definido por descripción en DnS. La matriz y los ejes de identidad/contexto permiten exponer qué unidad está descrita en cada artefacto. | #156 distingue en un ejemplo construido tipo, portador y asignación contextual, y muestra pérdida bajo una proyección elegida. No decide si P2 en dos contextos es uno o dos particulares BFO. |
| **RQ-04 · ¿Qué compromisos ontológicos, semánticos y restricciones establece cada propuesta?** | BFO, SRC-0006, E6.2 distingue axiomas de la explicación textual E6.1; E6.3–E6.4 localizan realización y participación. gUFO, SRC-0007, E7.1–E7.3; DnS, [E8.1–E8.3](../02-bibliografia/dolce.md#contraste-con-bfo-y-gufo). | Dependencia, realización/participación y contexto ayudan a describir compromisos diferentes de cada artefacto, sin equipararlos. | #167 aplica reglas explícitas a evidencia sintética, cobertura e intervalos; no prueba un axioma de BFO, gUFO o DnS. No se ejecutó razonamiento OWL global ni se evaluó consistencia completa. |
| **RQ-05 · ¿Qué capacidades, fortalezas y limitaciones presentan?** | Los localizadores anteriores muestran relaciones y distinciones disponibles en los artefactos fijados; en DnS, played-by/plays sitúa clasificación en una descripción y la propiedad no aporta por sí sola una historia temporal completa. | Los ejes de identidad, dependencia, realización/participación y contexto/temporalidad permiten comparar alcance y límites de representación. | #156 y #167 prueban resultados de fixtures propios: pérdida bajo una proyección, ausencia acotada, declaración explícita y límites de evidencia. No son mediciones de conformidad ni evidencia de comportamiento empírico de las ontologías o sistemas. |
| **RQ-06 · ¿Qué correspondencias, incompatibilidades y contradicciones existen entre ellas?** | La comparación acotada de BFO E6, gUFO E7 y DnS E8 está registrada en [SRC-0006](../02-bibliografia/SRC-0006.md), [SRC-0007](../02-bibliografia/SRC-0007.md) y [dolce.md](../02-bibliografia/dolce.md#contraste-con-bfo-y-gufo). | Los pasajes permiten contrastar niveles y relaciones, pero no fijan una correspondencia uno a uno entre particular, tipo y concepto descrito. | #156 muestra pérdida de distinción en una proyección sintética; #167 trata cobertura y alcance temporal. Ninguno demuestra equivalencia, incompatibilidad global ni contradicción formal entre ontologías. |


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

F-0001 permanece provisional bajo [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). #3 conserva el pendiente de reproducibilidad del rastreo y sus conteos; no se vuelve a contar literatura aquí. Las lecturas directas de Turner y Mizoguchi ya constan en [#82](https://github.com/xiidigital/PartyRole-Spec/issues/82#issuecomment-7716477249) y [#83](https://github.com/xiidigital/PartyRole-Spec/issues/83#issuecomment-7716475942); esa evidencia no reemplaza la trazabilidad pendiente del inventario. Esta síntesis no propone cerrar #3. El alcance PR-04 de #8 se completó; véase [el comentario de cierre](https://github.com/xiidigital/PartyRole-Spec/issues/8#issuecomment-7829202907).

## Reproducción y alcance

Esta nota sintetiza registros ya versionados en el corte indicado. No añade código, datos, fuentes, pruebas ni una nueva validación de ontologías. Para reproducir los ensayos citados, siga los comandos y manifiestos de los README de #156 y #167. No se reejecutaron aquí; no se afirma una nueva corrida.

**Seguimiento restante:** F-0001 y la reproducibilidad del inventario permanecen bajo [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). El cierre de #8 no cierra la fase 1 ni ratifica E-08.
