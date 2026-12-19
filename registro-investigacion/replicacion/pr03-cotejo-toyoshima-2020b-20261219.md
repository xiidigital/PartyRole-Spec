# Cotejo del original O12 · Toyoshima (2020b)

[Seguimiento #3/F-0001](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Ficha y pendiente de llamadas #227](https://github.com/xiidigital/PartyRole-Spec/issues/227) · [Corte histórico de salientes #207](https://github.com/xiidigital/PartyRole-Spec/pull/207) · [Reclamo de este bloque #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7862275610) · [Inventario fijo de la semilla](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/02-bibliografia/rastreo-semillas.md#referencias).

Cotejo dirigido del original: 19 de diciembre de 2026. Esta ficha añade una lectura de una obra ya inventariada; no añade una referencia ni una ocurrencia. No modifica etiquetas históricas, archivos maestros, el corte de #207 o la selección formal.

## Identidad y acceso

La ficha editorial de [SAGE por DOI](https://journals.sagepub.com/doi/10.3233/AO-190219) identifica a **Fumiaki Toyoshima**, “Natural necessity: An introductory guide for ontologists”, *Applied Ontology* 15(1), pp. 61–89, DOI 10.3233/AO-190219. SAGE registra primera publicación en línea el 27 de septiembre de 2019; el volumen corresponde a 2020. La identidad y el autor corregido en #227 quedan así corroborados. Esta obra es distinta de “Roles and their three facets” (2021), DOI 10.3233/AO-210244.

El texto consultado es la carga pública de autor en [ResearchGate](https://www.researchgate.net/publication/336112884_Natural_necessity_An_introductory_guide_for_ontologists), que indica carga por Fumiaki Toyoshima el 27 de enero de 2026. Su encabezado reproduce el título, autor, DOI, *Applied Ontology* 15 (2020), pp. 61–89 y el pie editorial de IOS Press. Estos datos vinculan la lectura con la obra y la paginación impresas de la ficha; **no prueban igualdad de bytes con el archivo servido por el editor**. No se usó la versión previa alojada en PhilPapers, cuya paginación es distinta.

El texto muestra aviso © IOS Press y los autores, todos los derechos reservados. Se leyó mediante la página pública; no se descarga, archiva ni reproduce el PDF. Este cotejo no afirma permiso para redistribución.

## Pasajes cotejados

- **Introducción, p. 61:** distingue la necesidad natural de la necesidad deóntica. Para la comparación con parties y roles, esto advierte que una capacidad natural no debe interpretarse automáticamente como obligación o autoridad normativa.
- **§2.2, p. 65 y continuación en p. 66:** presenta la disposición como una propiedad ligada a una conducta posible de su portador. Para realizarse en un evento necesita otro que la desencadene, pero puede existir sin desencadenarse ni realizarse; el ejemplo del vaso cruza el folio.
- **§2.2, p. 66:** distingue disposiciones de un individuo y de un tipo; la primera se funda en la segunda dentro de la exposición del autor.
- **§3.3, pp. 71–72:** contrasta compromisos sobre disposiciones a nivel de tipo y analiza su vínculo con la manifestación/realización en explicaciones disposicionales de la causalidad. Se trata de un argumento de ontología formal y filosofía de la necesidad natural, no de un caso organizacional observado.

## Aporte y límite para parties y roles

La lectura respalda una distinción conceptual útil: una propiedad potencial de un portador no equivale al occurrent en que se realiza. Como analogía de control, impide inferir ejercicio de una capacidad solo porque esa capacidad está atribuida. La analogía debe mantenerse limitada: Toyoshima no formula aquí una teoría de asignación party–role, no documenta quién fue nombrado para un puesto, ni establece facultades, mandatos, revocaciones o actos organizacionales.

| Cuestión | Qué aporta este texto | Qué no acredita |
|---|---|---|
| Portador | La disposición particular tiene un portador; el texto ofrece distinciones entre niveles de tipo y de instancia. | Identidad de una party o de una persona en una organización. |
| Potencial y realización | El potencial puede persistir sin desencadenamiento o realización; la realización es un occurrent bajo condiciones. | Asignación contextual o vigente de un rol. |
| Acto | Una realización se distingue de una disposición no realizada. | Que una persona ejecutó un acto ni que lo hizo en virtud de un cargo. |
| Facultad o autoridad | La distinción con lo deóntico ayuda a evitar confundir modalidad natural y normativa. | Mandato, autorización o validez jurídica. |

```mermaid
flowchart LR
  B["Portador"] --> D["Disposición<br/>conducta posible"]
  T["Desencadenante occurrent"] --> R["Realización en un occurrent"]
  D -. "puede existir sin" .-> R
  D -. "no implica" .-> A["Asignación de un rol"]
  R -. "no acredita por sí sola" .-> X["Acto organizacional observado"]
  A -. "no implica" .-> M["Mandato o autoridad"]
```

## Pendiente separado en SRC-0003

El cotejo del original no verifica las dos llamadas a Toyoshima (2020b) en SRC-0003 §3.3 p. 167. Sus posiciones individuales siguen sin micro-localizador comprobado; la página citante no se volvió a abrir ni se infirieron posiciones por orden o proximidad. #227 permanece abierto para ese pendiente.

En #207, O12 sigue siendo una obra entre 15 menciones y 14 obras; sus 8 cotejos y 6 pendientes describen el corte histórico de ese PR. Esta lectura posterior no reescribe esas cifras, no añade obra ni llamada y no convierte O12 en inclusión formal de fase 1.
