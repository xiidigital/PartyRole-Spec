# Cotejo del original Merrell et al. (2019)

[Seguimiento #3/F-0001](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [PR-03: corte fijo de salientes #207](https://github.com/xiidigital/PartyRole-Spec/pull/207) · [Reclamo de este cotejo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7862057114) · [Inventario de salientes fijado en main](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/02-bibliografia/rastreo-semillas.md#referencias).

Cotejo del original: 19 de diciembre de 2026. Esta adenda registra la lectura de una obra que ya estaba en el inventario; no añade obra o mención, no altera etiquetas ni selección y no reabre el cotejo del texto citante.

## Identidad y acceso

La entrada de SRC-0003 §3.3, p. 167, identifica *Mental Capabilities* (2019), de Eric Merrell, David Limbaugh, Alex Anderson y Barry Smith. La obra está publicada en *CEUR Workshop Proceedings*, Vol. 2931, artículo 25. No asigno DOI: no quedó establecido en el registro editorial consultado. Se leyó la versión servida por CEUR, sitio oficial de las actas: [artículo 25, Vol. 2931](https://ceur-ws.org/Vol-2931/ICBO_2019_paper_25.pdf). La primera página identifica título y autoría, y declara copyright de 2019 y permiso CC BY 4.0. La copia pública permitida está conservada como [SRC-0189](../../02-bibliografia/SRC-0189.md), con archivo, tamaño y SHA-256; no se modificó el PDF.

La referencia aparece junto con Miranda et al. en el inventario fijo como apoyo a «capacidad como disposición». Este cotejo comprueba el original de Merrell; no vuelve a inspeccionar visualmente la llamada en SRC-0003 ni demuestra qué frase se apoya exclusivamente en una de las dos obras.

## Pasajes y aporte delimitado

- **Resumen e introducción, pp. 1–2 del PDF:** propone *capability* como disposición cuyo tipo de realización puede evaluarse. Distingue *function* por la razón de existencia del portador. El trabajo enfoca capacidades humanas y su relación con estructuras cerebrales. El pasaje permite precisar el uso técnico de capacidad/disposición que ayuda a contextualizar la cita de SRC-0003.
- **“Do these Structures bear Roles?”, p. 4 del PDF:** presenta el rol BFO como realizable de fundamento externo y contrasta la capacidad adquirida, cuyo fundamento es interno. El ejemplo administrativo de estudiante enlaza la toma del rol con formularios y validación de autoridades; la participación en procesos se explica por el reconocimiento institucional del estado de estudiante.
- **“Results”, p. 4 del PDF:** define *capability* como disposición con realización beneficiosa en un contexto normal para el grupo pertinente, y *ability* como una capacidad cuya realización pretende el portador.

La paginación citada es la del PDF consultado; no traslado números de página a otra manifestación. El artículo usa una distinción formal/conceptual para capacidades, roles y realizaciones; el ejemplo de estudiante es ilustrativo. No constituye observación de un nombramiento real.

## Lectura para el modelo y sus límites

| Unidad | Qué aporta el texto | Qué no permite concluir |
|---|---|---|
| Portador | Distingue estructuras que portan capacidades de una entidad a la que se atribuye un rol. | No especifica una identidad persistente de *party* ni un identificador de asignación. |
| Tipo de rol | Distingue rol externamente fundamentado de capacidad/disposición internamente fundamentada; el caso estudiante ejemplifica reconocimiento institucional. | No ofrece un catálogo general de tipos organizacionales ni una equivalencia con modelos de parties y roles. |
| Asignación y contexto | El ejemplo conecta formularios/validación y circunstancias institucionales con tomar el rol. | No modela un registro de asignación, su intervalo de vigencia, revocación o transferencia. |
| Realización/acto | Separa realización de capacidad y procesos en los que se realiza un rol. | No acredita un acto observado de una persona en virtud de un nombramiento ni autoridad jurídica. |

El aporte es un contraste conceptual acotado para separar una capacidad inherente de un rol cuya existencia depende de circunstancias externas, y para no colapsar potencial con realización. No demuestra asignación operativa, mandato, ejercicio de autoridad ni un hecho organizacional real. La decisión formal de selección permanece sujeta al protocolo y a la evaluación correspondiente; este cotejo no modifica el estado histórico de #207.

## Relación entre la cita y el original

El inventario de #207 conserva 15 menciones y 14 obras distintas, con dos ocurrencias de Toyoshima (2020b) contadas como una sola obra. Esta ficha agrega un cotejo dirigido del original O09 Merrell. No añade una llamada, no altera aquel corte histórico y no atribuye a Toyoshima localizadores finos por analogía con esta lectura.

```mermaid
flowchart LR
    B[Capacidad / disposición] -->|realización evaluable| R[Proceso de realización]
    I[Rol BFO: fundamento externo] -->|reconocimiento institucional ilustrativo| S[Estado de estudiante]
    S --> P[Participación en procesos]
    B -. no equivale a .-> I
    P -. el ejemplo no es .-> A[Acto organizacional observado]
```

## Referencias de comprobación

- [Artículo primario, CEUR Vol. 2931, paper 25](https://ceur-ws.org/Vol-2931/ICBO_2019_paper_25.pdf)
- [Registro del inventario en main fijado](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/02-bibliografia/rastreo-semillas.md#referencias)
- [Criterio del corte de #3](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7827038485)
- [Corte histórico #207](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7853763220)

## Adenda de conservación · 2026-12-24

Se archivó la copia pública CC BY 4.0 en `ref/pub/SRC-0189_merrell-etal-2019.pdf` (7 páginas, 403,387 bytes, SHA-256 `6d768913f059871fdd16a721528ebe46e8388f604832fa4506c42e19db1cc14b`). La sección “Do these Structures bear Roles?” aparece en la página 4 del PDF. La lectura actual confirma el localizador de rol en p. 4; no se transfiere paginación a otra manifestación ni se vuelve a contar la cita conjunta.
