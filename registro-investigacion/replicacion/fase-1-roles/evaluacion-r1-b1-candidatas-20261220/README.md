# Cotejo de cinco candidatas de R1/B1 para etapa 2

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240). **Fecha:** 2026-12-20 (CDMX). **Entrada fijada:** pasajes y límites documentados en [#235](https://github.com/xiidigital/PartyRole-Spec/pull/235), en particular la matriz de calidad y las cinco propuestas de etapa 2. Esta nota contrasta esas propuestas con sus localizadores ya fijados; no repite consultas ni cambia los datos R1/R2.

## Decisión de etapa 2

Cuatro obras ya tenían P de etapa 1 en R1; W3161906559 estaba solo como prioridad B1 `pendiente_resumen`, sin decisión de etapa 1. Para ese caso, el resumen de la ficha editorial y del repositorio institucional menciona explícitamente roles y role mixins; registro aquí una decisión nueva P de etapa 1, sin alterar la fila B1 histórica. En las cinco obras, el pasaje localizado sostiene que el texto define, formaliza o implementa un aspecto técnico de roles, identidad, contexto, participación o realización. Por eso pasan a comparación como **P de etapa 2**. Una P significa elegibilidad para continuar la comparación; no es inclusión formal en el corpus ni prueba de que el mecanismo se haya ejercido en una organización real.

| Obra | Procedencia R1/R2 preservada | Pasaje ya fijado | Decisión y razón | Límite que sigue vigente |
|---|---|---|---|---|
| W4206325157 · 10.3233/FAIA210371, Toyoshima et al., *Towards a Unified Dispositional Framework for Realizable Entities* | R1: una relación desde W2121939662; R2: una desde W3135634956. Una obra; dos pares. | FOIS 2021, pp. 64–65 y 74–76: realizables/roles, procesos, circunstancias y complejidad contextual. | **P etapa 2.** El pasaje distingue el realizable del proceso y fija condiciones contextuales, útil para comparar rol, disposición y realización. | Ejemplo conceptual; no demuestra asignación empresarial, autoridad ni acto observado. Versión editorial y licencia no alteran la decisión de pertinencia. |
| W3161906559 · 10.1016/j.datak.2021.101891, Guizzardi et al., *Types and taxonomic structures in conceptual modeling* | R2: una relación desde W2038429440; además, una prioridad B1 de metadatos. | Ficha editorial, resumen: tipos y meta-tipos `kind`, `role`, `phase` y `mixin`; §§3, 4.1–4.2, figs. 6–8: teoría ontológica de tipos/taxonomías y distinciones `role`/`roleMixin` y sus restricciones. | **P etapa 1 por resumen y P etapa 2 por texto.** El resumen confirma el tema técnico; los pasajes dan un mecanismo formal de tipo y restricciones de identidad que permite comparar categorías de rol sin confundirlas con asignaciones. | No identifica por sí mismo una party concreta, un nombramiento ni un acto. B1 se conserva separado del bloque ordinal B2–B8. [Ficha editorial](https://www.sciencedirect.com/science/article/pii/S0169023X21000185) · [Repositorio institucional](https://research.utwente.nl/en/publications/types-and-taxonomic-structures-in-conceptual-modeling-a-novel-ont/). |
| W2998269553 · 10.48550/arXiv.1912.11599, Gu et al., *A Logical Model for Supporting Social Commonsense Knowledge Acquisition* | R1: dos pares, desde W2121939662 y W2099405401; R2: un par desde W2038429440. Una obra; tres pares. | arXiv v1, §§2–3, Example 1 y axiomas 21 y 23: `play` en contexto e intervalo se vincula formalmente con eventos y subintervalos. | **P etapa 2.** El formalismo de contexto, intervalo y evento ofrece un contraste preciso para participación/realización temporal. | Axiomas y ejemplo modelados no prueban que una party haya participado en un evento real ni identidad persistente entre sistemas. |
| W2133727307 · 10.5381/jot.2007.6.2.a1, Baldoni et al., *Interaction between Objects in powerJava* | R1: un par desde W2099405401; R2: uno desde W2038429440. Una obra; dos pares. | JOT 6(2), §§2–4: jugador, institución, requisitos, rol, poderes/métodos y llamadas. | **P etapa 2.** El mecanismo de software permite contrastar poder/capacidad, rol y llamada como distinciones técnicas. | Poder de programa no equivale a mandato jurídico; llamada no demuestra acto organizacional observado. |
| W3204449497 · sin DOI, Toyoshima, *Roles and Their Siblings in Basic Formal Ontology* | R1: un par desde W2121939662; R2: uno desde W2038429440. Una obra; dos pares. | CEUR-WS 2931, ICBO 2019, D.1–D.9, §II, §III.C–D, pp. 2–4, y §IV/C, p. 6: especificación, posición, potencial, realización, disposición y función. | **P etapa 2.** El pasaje separa potencial y realización y aporta categorías fundacionales comparables para el análisis de roles. | No demuestra identidad persistente de una party, asignación vigente ni ejercicio. No se infiere DOI ni se fusiona con la obra FOIS 2021. |

## Reconciliación y límites

Las cinco obras son distintas por ID OpenAlex. Conservan diez relaciones semilla→obra según las procedencias de R1/R2 indicadas arriba; no se suman como diez obras. W4206325157 y W3204449497 son obras distintas del mismo autor. W3161906559 era prioridad B1 y no se mezcla con el bloque ordinal B2–B8. El cotejo de etapa 2 no toca las etiquetas históricas de R1/R2 ni el instrumento maestro `piloto.csv`.

Este bloque resuelve solo la elegibilidad de las cinco propuestas para comparación; no resuelve calidad de versión, todos los candidatos de fase 1 ni la decisión final de corpus. Al quedar P de etapa 2, sus citas entrantes se consultan como la siguiente ronda separada, según el protocolo. Las decisiones futuras de inclusión deben integrar el conjunto y registrar motivo, responsable y fecha.

~~~mermaid
flowchart LR
  R1R2[5 obras · 10 pares con procedencia] --> P[5 P de etapa 2 para comparación]
  P --> C[Próxima ronda cites por ID de obra]
  P -. no significa .-> I[Inclusión formal]
  T[Texto/pasaje conceptual] -. no acredita .-> X[Asignación o acto real]
~~~

## Reproducción

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles/evaluacion-r1-b1-candidatas-20261220
(cd "$p" && sha256sum -c SHA256SUMS)
python3 -B "$p/verificar.py"
```

## Adjudicación posterior

La [adjudicación acotada de la cola de #131](../adjudicacion-cohorte-15-20261220/README.md) registra después cuatro de estas cinco obras como `I` para contraste formal en `piloto.csv`: W4206325157, W3161906559, W2133727307 y W3204449497. W2998269553 permanece comparador contextual y fuera de inclusión directa. Esta nota posterior no altera las procedencias R1/R2, la P de etapa 2 ni la prioridad B1 histórica; la separación de cortes queda preservada.
