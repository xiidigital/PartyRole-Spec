# Adenda metodológica posterior · revisión de resultados reportados

Esta nota complementa la lectura del manuscrito arXiv `2605.09184v1`. Mantiene intactos el PDF v1 y los valores históricos allí impresos. La evidencia posterior se fija al commit `4be779dadc18a57eb6853c9c7558e9ccd8be5335` del repositorio del proyecto y se atribuye por separado.

## Fuentes posteriores fijadas

- [`docs/determinism.md`](https://github.com/fabio-rovai/open-ontologies/blob/4be779dadc18a57eb6853c9c7558e9ccd8be5335/docs/determinism.md)
- [`docs/benchmarks.md`](https://github.com/fabio-rovai/open-ontologies/blob/4be779dadc18a57eb6853c9c7558e9ccd8be5335/docs/benchmarks.md)
- [`benchmark/oaei/README.md`](https://github.com/fabio-rovai/open-ontologies/blob/4be779dadc18a57eb6853c9c7558e9ccd8be5335/benchmark/oaei/README.md)

La coordinación registró el cotejo de esos tres archivos en [#478, comentario 8285663328](https://github.com/xiidigital/PartyRole-Spec/issues/478#issuecomment-8285663328). Esta adenda consigna ese cotejo y no afirma una nueva ejecución de los benchmarks.

## Resultados que deben mantenerse diferenciados

| Medición | Manuscrito v1 | Evidencia posterior fijada | Lectura conservadora |
| --- | ---: | ---: | --- |
| OAEI Anatomy | F1 0.832 | La corrección del orden de desempate informa F1 0.829, precisión 0.960, recall 0.730 y la cifra 1,152. La configuración predeterminada informa F1 0.833 por separado. | El 0.832 pertenece al manuscrito v1; la nota posterior distingue el tie-order fix y el valor default. |
| OAEI Conference | F1 0.438 | Sigue citado con 15 de 21 pares sin una nueva corrida en esta revisión. | No se presenta como resultado reejecutado aquí. |
| OntoAxiom · macro F1 | v1: nombres 0.431, OWL crudo 0.323, MCP 0.717 | Claude: nombres 0.451, OWL crudo 0.768, MCP 0.713. | En esta evaluación, OWL crudo supera nombres; el resultado no respalda que MCP sea generalmente más exacto. |
| OntoAxiom · micro F1 | No informado en la tabla v1 citada arriba | Claude: nombres 0.397, OWL crudo 0.686, MCP 0.717. | MCP conserva una ventaja micro en esa tabla; se informa aparte de la macro y no se generaliza. |

La documentación posterior describe el acceso MCP como apoyo a consultas auditables y trazables. No convierte este trabajo en evidencia de una asignación Party–Role, membresía, autoridad, mandato o acto. No se reprodujo ningún resultado ni se añadió una decisión al universo fijo o una fila al piloto.

## Límite de cotejo de esta copia local

Los números y la identidad del commit se incorporan desde el cotejo de coordinación enlazado arriba. En esta sesión aislada, el conector de GitHub devolvió `404 No commit found` al pedir ese SHA; por eso no se registran hashes de blob calculados aquí para los tres documentos. Los enlaces fijan el ref inmutable y permiten una revisión posterior. Este límite no altera ni sustituye el hash del PDF arXiv v1 conservado arriba.
