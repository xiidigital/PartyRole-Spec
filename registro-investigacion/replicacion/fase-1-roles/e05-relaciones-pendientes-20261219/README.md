# PR-12 · Recuperación E-05 de las 16 combinaciones pendientes

## Alcance y resultado de este corte

Este paquete cubre exclusivamente las ocho cadenas autorizadas en OpenAlex y Crossref. Conserva la consulta literal, los parámetros saneados, la fecha de captura en CDMX, el total declarado, el bruto por página, los campos permitidos y el cribado por título. No ejecuta Scopus, búsquedas de citas ni otras cadenas, y no modifica el protocolo.

La rama `pr-12-e05-first-relations-page-20261219` continúa el [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240), vinculado a [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). El entorno quedó listo con 30 GB libres; la identidad del conector GitHub se verificó como `cesarbenjamindotnet`. La variable de OpenAlex se verificó solo como presente, sin leer ni registrar el valor.

**Resultado por proveedor:** Crossref tiene 8 celdas con filas, recibos, cribado corregido y regla E-05 aplicada; OpenAlex tiene 8 errores HTTP 400 del endpoint actual al rechazar `title_and_abstract.search`. Los errores no se registran como ceros ni se sustituyen por `search` de texto completo. No se adjudicó inclusión formal.

| N.º | Consulta literal | OpenAlex | Crossref: páginas válidas / filas / obras por DOI o clave / candidatas P únicas | Parada Crossref |
|---:|---|---|---:|---|
| 1 | `"rol social" ontología` | HTTP 400; sin resultados recuperables | 1 / 100 / 100 / 0 | página 1: 0/100 P |
| 2 | `"identity" "individuation" ontology` | HTTP 400; sin resultados recuperables | 1 / 100 / 100 / 1 | página 1: 1/100 P; páginas 2–3 separadas como sobrelectura |
| 3 | `"agent" "organizational ontology"` | HTTP 400; sin resultados recuperables | 2 / 200 / 200 / 27 | página 2: 7/100 P; páginas 3–5 separadas como sobrelectura |
| 4 | `"identidad" "modelado conceptual"` | HTTP 400; sin resultados recuperables | 1 / 100 / 100 / 0 | página 1: 0/100 P |
| 5 | `"party relationship" model` | HTTP 400; sin resultados recuperables | 1 / 100 / 100 / 3 | página 1: 3/100 P; páginas 2–5 preliminares separadas |
| 6 | `"party role" model` | HTTP 400; sin resultados recuperables | 1 / 100 / 100 / 0 | página 1: 0/100 P |
| 7 | `"participation" "foundational ontology"` | HTTP 400; sin resultados recuperables | 1 / 100 / 100 / 7 | página 1: 7/100 P; página 2 separada como sobrelectura |
| 8 | `"participación" ontología` | HTTP 400; sin resultados recuperables | 1 / 100 / 100 / 0 | página 1: 0/100 P |

Los 38 renglones P de las ocho celdas Crossref son **candidatos por título para evaluación posterior**, no obras incluidas. Las filas y las obras no son unidades equivalentes: cada archivo por celda conserva su ordinal y procedencia; el verificador informa agrupación por DOI o, cuando falta, título, autor inicial y año. Tampoco se suman filas repetidas entre consultas como obras distintas.

## Protocolo aplicado

Para OpenAlex se intentó `/works` con `title_and_abstract.search=<cadena literal>`, `filter=to_publication_date:2026-12-12`, `per_page=100` y cursor inicial `*`. El endpoint devolvió HTTP 400 e indicó que `title_and_abstract.search` no es un parámetro válido. Las ocho celdas conservan el intento y el diagnóstico saneado en su recibo; no hay total ni página de resultados, y no se cambió a búsqueda de texto completo.

Para Crossref se usó `/works` con `query.title=<cadena literal>`, `filter=until-pub-date:2026-12-12`, `rows=100`, cursor inicial `*`, `sort=score` y `order=desc`. El total se registra por celda/página. Cada CSV conserva solo proveedor, consulta literal, página, ordinal, ID del proveedor, DOI, título, año, autor inicial, clasificación y razón. No se publican cursores opacos.

El cribado de página distingue:

- `PERTINENTE_TITULO`: el título identifica un artefacto o modelo formal y un concepto del alcance con transferencia plausible a parties, roles o participación.
- `DUDOSO_TITULO`: menciona un concepto cercano, pero el título no permite confirmar un mecanismo formal transferible. No cuenta como pertinente para la parada.
- `AJENO_TITULO`: el título no muestra aporte técnico transferible al alcance.

La etiqueta se asigna al título y los metadatos disponibles; no prueba contenido, inclusión ni equivalencia entre obras. Las expectativas socioculturales o la aparición aislada de “party”, “role”, “relationship”, “model” u “ontology” no bastan por sí solas. Se conserva la incertidumbre como dudosa cuando el título apunta al tema sin exponer mecanismo.

### Revisión de `"party relationship" model`

La corrida de reemplazo Crossref conservaba inicialmente cinco páginas de 100. Su cribado automático inicial produjo falsos positivos y alcanzó el límite de 500 antes de revisión. Al revisar el título de la página 1 se confirmó P=3, D=20 y A=77. P corresponden a los ordinales 21 (“A multi-party contract model”), 38 (“A Systemic Approach to Multi-Party Relationship Modeling”) y 83 (“MET: Multi-party E-Commerce Transaction Model”): cada uno formula en el título un modelo de relaciones/partes o transacciones multipartitas. Se dejan dudosos los ordinales 1, 2, 6, 8, 9, 23, 27, 28, 30, 32, 35, 42, 49, 59, 61, 63, 70, 75, 88 y 93; no se cuentan como P. El ordinal 49, “Affirming the research party reference model”, queda ajeno: no identifica una relación o rol de party en el sentido de esta consulta. La página 1 cumple la parada E-05; las filas de páginas 2–5 se conservan en `datos/crossref-05-preliminar.csv`, con su recibo histórico, pero fuera del conjunto válido.

## Datos y reproducción

- `datos/openalex-NN.json`: intento de página 1, parámetros saneados, respuesta HTTP y estado de error.
- `datos/crossref-NN.csv` / `.json`: filas y recibo de las páginas que cuentan para E-05.
- `datos/crossref-NN-excedente.csv` / `.json`: páginas ya descargadas que, tras corregir el cribado, quedaron más allá de la primera parada. Se conservan sin borrado y no entran a los conteos válidos.
- `datos/crossref-05-preliminar.csv` / `.json`: captura original de 500 filas antes de la revisión. No cuenta para la corrida reemplazo válida.
- `recuperar.py`: bloqueo intencional de la paginación. No consulta proveedores; exige revisión humana de la página precedente antes de cualquier continuación.
- Los recibos de excedente de las celdas 2, 3 y 7 conservan total declarado, estado HTTP y bruto por página. Su hora exacta por página no quedó preservada durante la segmentación correctiva y se señala como no conservada; no se inventa. El recibo de la sobrelectura Crossref-05 preserva sus cinco horas de captura.
- `verificar.py`: verificador offline de estructura, errores, conteos por página, separación de excedentes y parada E-05.

Para repetir solo la comprobación local, desde este directorio:

```sh
python verificar.py
```

```mermaid
flowchart TD
  A[8 cadenas exactas × 2 proveedores] --> B{Proveedor}
  B -->|OpenAlex| C[HTTP 400: parámetro de título/resumen rechazado]
  B -->|Crossref| D[Recuperar página y conservar recibo]
  D --> E[Revisar títulos: P / D / A]
  E --> F{Página completa con P < 10 %?}
  F -->|Sí| G[Detener la celda]
  F -->|No| H[Continuar solo tras revisar esa página]
  E --> I[Separar obras, filas y candidatos]
```

## Excepción y siguiente paso

Las ocho celdas OpenAlex siguen bloqueadas por incompatibilidad entre el parámetro obligatorio del protocolo y el endpoint observado. Para cumplir el protocolo hará falta una opción compatible que preserve búsqueda en título/resumen; no se sustituye por texto completo ni se consulta otro proveedor. Crossref está documentado con ocho paradas E-05 corregidas. Ninguna lectura de resumen/texto completo ni inclusión formal se realizó en este corte.
