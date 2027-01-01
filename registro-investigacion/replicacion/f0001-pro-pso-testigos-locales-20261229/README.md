# F-0001 · Testigos finitos locales de PRO y PSO

Adenda documental de [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), preparada para revisión sobre `main` `58914a5579c52c296058e235e3d99fda1e71f4d9`. El commit candidato es local y no altera `main`, la copia de trabajo ni otros PR.

## Evidencia y resultado

Las entradas son las copias fijadas de **SRC-0416, PRO 1.6.3** y **SRC-0417, PSO 1.8.3**, identificadas con su SHA-256 y blob Git en [manifest.json](manifest.json). No se duplican los originales. El expediente `[f0001-spar-20261227](../../../08-vacios-investigacion/f0001-spar-20261227/README.md)` había cotejado las restricciones estáticamente y dejado pendiente la prueba con razonador.

El control finito acepta dos interpretaciones para los nombres `rit_a` y `rit_b`: co-denotan una situación, o denotan dos situaciones distintas que comparten el mismo portador, rol, contexto e intervalo. Acepta además un `StatusInTime` de PSO con evento de adquisición y de pérdida, sin relación de orden ni sucesor de estado; acepta también un testigo sin pérdida explícita. Los cuatro controles negativos se rechazan: dos roles distintos en una relación PRO funcional, dos agentes distintos frente a la cardinalidad cualificada, un testigo finito PRO sin intervalo y un testigo finito PSO sin adquisición.

Una segunda lectura independiente detectó y ayudó a corregir la comprobación del rango `foaf:Agent` de `pro:isHeldBy`; la revisión final confirmó la corrección. La prueba de mundo abierto incluye una completación con evento anónimo: que falte una arista explícita no demuestra que falte el valor que satisface la propiedad.

## Alcance

Esto es un control reproducible de **testigos finitos para restricciones locales seleccionadas**, no una prueba de consistencia OWL global. No se usa razonador y no se resuelven importaciones. PRO exige formalmente un intervalo aunque una nota de clase lo llame opcional; el control sigue la restricción formal y deja opcionales las fechas del intervalo. PSO tiene cardinalidad uno no cualificada para `isStatusHeldBy`, no un rango local `foaf:Document`.

El resultado no establece ausencia universal de mecanismos, identidad o continuidad jurídica, autoridad, mandato, ejercicio, jurisdicción, rectificación legal ni conformidad de una especificación posterior. F-0001 permanece provisional; no cambia E-05.

## Reproducción

Desde la raíz del repositorio, con los originales ya presentes y de las huellas fijadas:

```sh
python3 -B registro-investigacion/replicacion/f0001-pro-pso-testigos-locales-20261229/checker.py --repo .
```

El programa usa solo Python estándar, no consulta la red y termina con el prerrequisito exacto si falta un original o no coincide su SHA-256. El resultado preservado está en [result.json](result.json); [SHA256SUMS](SHA256SUMS) verifica los cinco archivos del expediente.
