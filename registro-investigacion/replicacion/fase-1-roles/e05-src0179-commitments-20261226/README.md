# SRC-0179 · compromiso y rol en modelado de procesos

## Issue de seguimiento

El cotejo se vincula con el issue existente [#153](https://github.com/xiidigital/PartyRole-Spec/issues/153), que registra la pregunta de contraste y la fuente. Esta entrada documenta la adjudicación E-05 y sus límites.

## Identidad y versión

Telang, P. R., Kalia, A. K. y Singh, M. P. (2015), “Modeling Healthcare Processes Using Commitments: An Empirical Evaluation”, *PLOS ONE* 10(11), e0141202, DOI 10.1371/journal.pone.0141202. El recurso leído es el artículo JATS del registro oficial PMC4634947.1, no una equivalencia inferida con otra representación. La fuente ya estaba registrada como SRC-0179.

El original exacto ya versionado es [SRC-0179-PMC-4634947.1.xml](../../../../ref/pub/SRC-0179-PMC-4634947.1.xml), Git blob `982e26bd706549a46590b8be03f813cef4394083`, 101.128 bytes y SHA-256 `6d4610d2ab455029b92a12a1d13ca90afaa5a15a1cd326019826f361f5eb3928`. La licencia indicada dentro del artículo es CC BY 4.0. No se añadió, descargó ni alteró el original.

## Pasajes y comparación

- Sección “Commitments”: define el compromiso como relación entre deudor y acreedor, condicionada por antecedente y consecuente.
- Figura 1: representa el ciclo del compromiso y distingue estados condicionales, satisfacción, incumplimiento y expiración.
- En los pasos de Comma, los roles se identifican por subescenario y las tareas se relacionan con esos roles.
- Figuras 3–4: el modelo de proceso organiza roles y compromisos. El texto también diferencia el compromiso, el acto que lo crea, las partes y los roles.

Esto permite comparar participantes, rol nombrado, relación normativa y condiciones de realización. El compromiso no es en sí mismo una asignación de rol. Los ejemplos del artículo son modelos; no documentan un nombramiento real ni un hecho organizacional.

## Adjudicación E-05

Se conserva P en etapa 1 como resultado del cribado preliminar. Se registra I parcial en etapa 2 para RQ-03, RQ-04 y RQ-05: el texto da una estructura explícita para relacionar partes/roles mediante un compromiso condicional y distinguir esa relación de su creación y de tareas del proceso.

La inclusión es comparativa y limitada. No establece un identificador persistente de party o de asignación, una regla universal de identidad, un registro de nombramiento, autoridad jurídica ni ejercicio real. Tampoco se generaliza el ejemplo sanitario.

## Cohorte y cifras

El DOI y el título exactos no aparecen en el inventario congelado de 1.969 registros ni en el piloto congelado de 572 filas. La decisión se registra fuera del universo fijo de 2.346. SRC-0179 ya existía en el catálogo, por lo que no se añade una fuente nueva y no se inventa un identificador W.

El piloto vigente pasa de 728 a 729 filas y de 199 a 200 I globales de etapa 2. La cifra fija queda en 676/2.346, con 1.670 pendientes. El corte de recibos propios de esa cohorte permanece 178/198; este comparador no se incorpora a ese denominador. La fase 1 continúa abierta.

## Reproducción

`verificar.py` comprueba el apéndice único de la fila, la conservación byte por byte del prefijo, unicidad de SRC-0179, integridad del JATS que ya está en Git, ausencia del DOI y título en los dos blobs congelados y conservación del denominador fijo.