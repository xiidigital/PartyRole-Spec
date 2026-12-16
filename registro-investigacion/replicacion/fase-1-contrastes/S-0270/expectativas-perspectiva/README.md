# Prueba acotada: expectativas discrepantes por perspectiva

[#142 · S-0270](https://github.com/xiidigital/PartyRole-Spec/issues/142) · [SRC-0178](../../../../../02-bibliografia/SRC-0178.md) · [PR-10/#29](https://github.com/xiidigital/PartyRole-Spec/issues/29)

## Alcance y anclajes

SRC-0178 define la concepción del rol desde cómo el actor percibe su propia posición y las expectativas de otros significativos (pp. 6–7); incluye estrategias, metas y otros significativos en su esquema analítico (pp. 8–9) y deja abierta la traducción de concepción a enactment (p. 20). Las etiquetas cooperator/partner, mediator y supporter aparecen en la fuente. Los enunciados y emisores de esta prueba son **sintéticos**: no se atribuyen al artículo ni describen hechos de la UE.

La matriz de #29 ya separa expectativa, ocupación, participación y ejercicio. El tesauro de [perfiles.md](../../../../../02-bibliografia/perfiles.md) prueba etiquetas y correspondencias SKOS exactMatch/closeMatch entre conceptos. Ninguno de esos ensayos registra quién formula una expectativa sobre una parte. El hueco acotado es la procedencia y perspectiva de la afirmación, sin inferir una asignación.

## Representación mínima y ejemplo

Cada afirmación registra por separado claimant_id (emisor), subject_id (parte de quien se habla), claimant_perspective, role_term, context_id, tiempo de formulación y horizonte esperado, más la procedencia. Los tres casos del JSON comparten sujeto/contexto y discrepan en el término esperado: P, ocupante/ego, formula cooperator/partner; Q, contraparte/alter, formula mediator; una voz de organización formula supporter. Son datos inventados para probar que no se fusionan al normalizar etiquetas.

```mermaid
flowchart LR
  P[Ocupante / ego] --> C1[Expectativa sintética: cooperator/partner]
  Q[Contraparte / alter] --> C2[Expectativa sintética: mediator]
  O[Organización] --> C3[Expectativa sintética: supporter]
  C1 --> R[Conservar emisor, sujeto, contexto, tiempo y fuente]
  C2 --> R
  C3 --> R
  R -. no implica .-> A[Asignación]
  R -. no implica .-> T[Término del rol]
  R -. no implica .-> E[Ejercicio]
```

## Prueba mínima reproducible

Desde este directorio, con Python 3:

    python3 test_expectations.py

Resultado esperado:

    PASS: 3 expectativas, 3 perspectivas, 3 términos; 0 equivalencias SKOS y 0 inferencias de asignación, término o ejercicio.

El ensayo comprueba que se preservan tres afirmaciones independientes y que no se añaden equivalencias o eventos. No valida una ontología, propone cardinalidades ni generaliza sobre expectativas empíricas. La equivalencia terminológica requiere evidencia documental independiente.
