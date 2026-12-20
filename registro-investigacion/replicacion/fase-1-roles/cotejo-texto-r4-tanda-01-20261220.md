# R4 · Cotejo de texto completo, tanda 1

Fecha: 2026-12-20, Ciudad de México. Alcance: cinco registros de los 19 P sin coincidencia previa de la [cola conciliada](cola-r4-cotejada-20261220.csv). Los DOI y destinos proceden del recibo [acceso-texto-completo-p.json](https://github.com/xiidigital/PartyRole-Spec/blob/72213fb0c0caa43dce04eb1720283ce02670b0f1/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/acceso-texto-completo-p.json). No se lanzaron consultas a índices ni se modificaron las decisiones históricas o la inclusión formal.

| Identificador | Manifestación comprobada | Dictamen de lectura |
| --- | --- | --- |
| W7140189198 | Almeida, Guizzardi, Sales y Fonseca, 2026. [Versión editorial, TGDK 4(3), art. 5](https://drops.dagstuhl.de/entities/document/10.4230/TGDK.4.3.5). [PDF](https://drops.dagstuhl.de/storage/08tgdk/tgdk-vol004/tgdk-vol004-issue003/TGDK.4.3.5/TGDK.4.3.5.pdf), §§4.2.3–4.2.4, pp. 5:10–5:12, listados 11–13; §4.3, listado 16, p. 5:13. | **P para contraste técnico.** El relator identifica el vínculo entre individuos y permite anotar inicio y fin de la relación. El ejemplo contractual representa derechos y deberes recíprocos como aspectos de ese vínculo. La participación en un evento se afirma aparte; no se deduce de un contrato ni acredita facultad de representación. El artículo no prescribe una regla de validación jurídica. |
| W4417539639 | Fabian Neuhaus, 2025. [Texto completo arXiv:2506.17085v2, 19 de agosto](https://arxiv.org/html/2506.17085v2), §§2.1–2.3 y 4, elucidaciones 1–2 y definiciones 7–8. | **P para contraste de límite.** Distingue disposición y rol por lo que tendría que cambiar en el portador para que dejen de existir. Separa el portador de su concretización y del proceso en que se realiza la propiedad. Los ejemplos no convierten un documento o un software en persona u organización. Es una propuesta de cambio de BFO, no comportamiento vigente de BFO 2020 ni evidencia de mandato. |
| W3206217478 | Blums y Weigand. [Capítulo Springer, 2021, pp. 315–329](https://link.springer.com/chapter/10.1007/978-3-030-89022-3_25). | **Pendiente de texto.** Resumen editorial accesible; el capítulo requiere acceso y la ruta institucional del recibo no abrió. Mantener separado del artículo de 2023 hasta cotejar versiones, no contarlos como dos aportes confirmados. |
| W4319881075 | DOI 10.1016/j.datak.2023.102148; [ruta Tilburg del recibo](https://research.tilburguniversity.edu/en/publications/5e556ffc-bb9c-4bc7-9d42-595d19e174f7). | **Pendiente de texto.** No abrieron el DOI ni la ruta institucional en esta pasada. No usar el resumen del capítulo 2021 como evidencia del artículo. |
| W4317615175 | DOI 10.3233/ao-230276; [ruta Twente del recibo](https://research.utwente.nl/en/publications/e82340c2-ac2d-42a5-a389-07426998f0bb). | **Pendiente de texto.** La ruta institucional no abrió; sin afirmación sobre contenido o ausencia de acceso por otras vías. |

### Consecuencia para parties y roles

La identidad del portador, el vínculo contextual, la facultad y el acto deben poder comprobarse por separado. gUFO da un patrón relacional y un patrón de participación distintos; Neuhaus aporta un caso frontera para evitar tratar todo portador de un rol como una party.

```mermaid
flowchart LR
    P["Party identificada"] --> V["Vínculo contextual con vigencia"]
    V --> F["Facultad o deber documentado"]
    P --> A["Acto o participación constatada"]
    F -. "No prueba que ocurrió" .-> A
```

Comprobación replicable: localizar las cinco claves en la cola, recuperar las rutas del recibo fijado, verificar versión y leer los pasajes arriba. En los registros pendientes, el fallo de acceso no es exclusión temática. Resultado de la tanda: dos contrastes técnicos documentados, tres pendientes de texto, 14 registros aún no atendidos de los 19; ninguna inclusión formal y ninguna declaración de parada de citas.
