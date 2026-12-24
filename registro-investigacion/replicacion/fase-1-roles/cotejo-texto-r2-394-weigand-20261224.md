# Cotejo textual del ordinal R2-394: Weigand et al. (2026)

Fecha de cotejo: 2026-12-24.  
Vinculación: [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#218](https://github.com/xiidigital/PartyRole-Spec/pull/218), [#220](https://github.com/xiidigital/PartyRole-Spec/issues/220).  
Identidad fijada: R2 ordinal 394, `W7119512388`, DOI `10.1007/s10270-025-01356-4`; fila 35 de B8; par conservado `W3135634956 → W7119512388` (p. 1, posición 8). No se transfiere evidencia del ordinal 392.

## Edición y procedencia

Hans Weigand, Paul Johannesson y Giancarlo Guizzardi, “A core ontology of organizational policies”, *Software and Systems Modeling* 25(5), 2026, pp. 1649–1666. El DOI de Springer y la ficha del [repositorio institucional de Tilburg](https://research.tilburguniversity.edu/en/publications/a-core-ontology-of-organizational-policies/) concuerdan en identidad y datos editoriales. Tilburg identifica el archivo como versión final publicada y lo distribuye bajo indicación Taverne. El archivo cotejado fue obtenido desde el [bitstream institucional](https://repository.tilburguniversity.edu/bitstreams/8e7f4efb-609d-4915-9451-a47614ef9665/download).

La copia leída tenía 2,091,401 bytes y SHA-256 `47df4f2701a3c4d88e11b15306550ef9e40ebafdaf5add4d49aff17358d873a2`. Esa huella identifica los bytes consultados en esta sesión, no una copia archivada en el repositorio. No se incorpora ni redistribuye el PDF. La portada del depósito permite una copia para estudio/investigación individual y prohíbe distribución posterior; la ficha editorial indica licencia exclusiva de Springer. Por ello se conserva aquí la referencia y la huella, no los bytes fuente.

## Pasajes cotejados y aporte

Los localizadores siguientes son páginas del PDF institucional, contando la portada de derechos como página 1:

| Localizador | Contenido observado | Alcance para E-05 |
|---|---|---|
| PDF p. 7, §3.1 | El patrón de política organizacional diferencia posiciones, agentes y roles. La asignación constituye membresía; el nombramiento/tarea enlaza posiciones de Principal y Agent. El marco permite que posiciones y asignaciones dependan de actores y cambien con el tiempo. | Mecanismo formal útil para comparar participante, pertenencia, rol organizacional y asignación. No demuestra una asignación ocurrida fuera del modelo. |
| PDF p. 9, §3.1 | La posición de política no se identifica con la posición del agente. La asignación de tarea indica qué debería hacer un agente; la política agrega restricciones sobre cómo hacerlo o qué no hacer. | Separa portador, posición, tarea y restricción normativa. |
| PDF pp. 10–11, §3.3 | La autorización/delegación genera una posición nueva que inhiere en el agente y depende históricamente del nombramiento; el agente delegado recibe capacidad/poder dentro del modelo. El texto distingue realizar la acción delegada de tener la posición y explica cómo una ejecución puede cumplir parcialmente un deber. | Contraste técnico directo entre rol/posición, autorización, acto y cumplimiento. La atribución de autoridad es interna al patrón formal descrito, no una constatación jurídica de un caso real. |
| PDF pp. 11–12, §3.4 | El patrón de gobierno trata la autoridad y los poderes mediante relaciones institucionales; las reglas/políticas se conectan a sus ámbitos de autoridad. | Ayuda a contrastar autoridad como relación modelada frente al ejercicio de una acción. No permite inferir competencia legal concreta fuera de sus supuestos. |

El artículo organiza cuatro patrones: coordinación organizacional, documentos de política, delegación y gobierno comunitario. La evidencia es texto completo de una propuesta ontológica y sus ejemplos; no es validación empírica de actos ni adjudicación jurídica externa. Los localizadores se refieren a la copia institucional identificada arriba.

## Dictamen acotado

El resumen y el texto justifican conservar la obra como comparador técnico de etapa 2 para RQ-03–RQ-05: distingue agente, posición/rol, asignación, deber, autorización y ejecución en un modelo explícito. No cambio la P histórica de etapa 1 ni afirmo inclusión consolidada. El pasaje mejora la evidencia que faltaba en #220, pero no prueba que el marco sea una especificación universal de `PartyRole`, que un actor real tenga autoridad, ni que un acto observado haya sido autorizado o ejecutado.

## Reproducción y límites

La identidad se comprobó por DOI, autores, título y páginas editoriales contra Springer/Tilburg. Los localizadores son de la copia final publicada identificada por el repositorio; la huella anterior corresponde solo a la copia obtenida para este cotejo. No se guardó el PDF en el árbol Git ni se reutilizó el contenido del ordinal 392. Esta ficha no cambia el protocolo, la selección formal ni los denominadores.
