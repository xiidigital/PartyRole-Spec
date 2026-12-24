# R4 · Segunda tanda: contexto relacional y niveles del modelo

Fecha: 2026-12-20, Ciudad de México. Cinco registros de la [cola R4](cola-r4-cotejada-20261220.csv) que no se trataron en la [tanda 1](cotejo-texto-r4-tanda-01-20261220.md). Se usaron las rutas de las obras ya identificadas; no se consultaron nuevamente los índices ni se modificó el cribado histórico.

| Registro | Evidencia y localizador | Resultado provisional |
| --- | --- | --- |
| W3199651620 | Guizzardi, Sales, Almeida y Poels, DOI [10.1007/s10270-021-00919-5](https://link.springer.com/article/10.1007/s10270-021-00919-5), online 2021, volumen de 2022. [Manuscrito íntegro depositado en UGent](https://biblio.ugent.be/publication/8721308/file/8765211.pdf), §§4.6–4.7, ejemplo de alquiler, pp. 14–16 de la copia. La nota 6 editorial confirma que el formalismo permite contextos anidados. | **P para contraste.** La vista parte del tipo de vínculo y sigue las mediaciones hasta los roles y sus proveedores de identidad. En el ejemplo, cliente personal y cliente corporativo remiten a tipos distintos; el auto arrendado también ocupa un rol relacional sin convertirse en una party. Es una regla de extracción de modelos, no una prueba de asignación individual, facultad o ejercicio. |
| W3102588535 | [Ficha editorial PoEM 2020, pp. 211–227](https://link.springer.com/chapter/10.1007/978-3-030-63479-7_15). [UGent](https://biblio.ugent.be/publication/8698010/file/8698011.pdf) y [HAL](https://inria.hal.science/hal-03434657) no entregaron texto en este cotejo. | **Pendiente de texto.** Mismos autores y planteamiento de contexto relacional que W3199651620 en ambos resúmenes. Mantengo los dos DOI sin tratarlos como corroboraciones independientes ni afirmar una relación formal entre versiones a partir de los resúmenes. |
| W7214353445 | Balaban, Maraee y Sturm, [arXiv:2609.28810v1](https://arxiv.org/html/2609.28810v1), §§1–2, ejemplo 1, fig. 1. Prepublicación; el encabezado editorial contiene rótulos de plantilla. | **Contextual, no candidato al núcleo por este cotejo.** Distingue subtipado y clasificación entre niveles; por ejemplo, un atributo de catálogo no se atribuye automáticamente a cada ejemplar. Es útil para separar tipo de rol y metatipo del catálogo. No proporciona un mecanismo comparable de asignación contextual, facultad o ejercicio. No registrar como exclusión definitiva sin aplicar la decisión de selección E-05. |
| W1515209525 | Baldoni et al., [ficha institucional ORBilu y resumen](https://orbilu.uni.lu/handle/10993/24939), DOI 10.1007/978-3-642-14843-9_7. El adjunto indicado allí no se pudo leer. | **Pendiente de texto.** El resumen diferencia requisitos, toma del rol e invocación de poderes en JADE; confirmar en el texto y no equiparar esos poderes de software con representación legal. |
| W4390098418 | [Artefacto de una página en Twente](https://research.utwente.nl/files/358924190/An_Ontological_View_on_Types.pdf), identificado en el recibo, DOI 10.1109/models-c59198.2023.00103. | **Pendiente de alcance documental.** Se constató la extensión del artefacto, no pasajes suficientes para decidir si contribuye algo propio al contraste. No inferir exclusión de la longitud ni confundirlo con el artículo gUFO. |

### Comprobación para el modelo

Caso sintético para comparar la §4.6 con los ejes de PartyRole: una persona y una organización pueden satisfacer el tipo Cliente en relaciones de alquiler distintas. Cambiar el rol o la relación no cambia su identidad. El auto figura en el mismo contexto por mediación, pero no por ello adquiere la condición de parte contractual. El diagrama resume la lectura; no es un ensayo ejecutado.

```mermaid
flowchart LR
    A["Relación de alquiler"] --> C["Rol de cliente"]
    A --> V["Rol de auto arrendado"]
    C --> P["Identidad de persona"]
    C --> O["Identidad de organización"]
    V --> B["Identidad del vehículo"]
```

Resultado de la segunda tanda: un P técnico, un texto contextual y tres expedientes pendientes de evidencia. Balance sobre los 19: cinco P técnicos cotejados, un contextual, cuatro pendientes de evidencia y nueve sin revisar. Ninguna inclusión formal ni cierre de ronda.
