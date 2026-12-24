# Resúmenes conservados en respuestas JSON · E-05 · 2026-12-22

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245). Esta adenda coteja solo material ya versionado. No consulta servicios, no incorpora textos privados y no cambia el protocolo, `piloto.csv`, #244 ni `main`.

## Pasada exacta

El generador examina los 213 JSON/JSONL/JSON-LD versionados, con IDs OpenAlex o DOI que coinciden exactamente con `cola-identidades-exactas.csv`. No agrupa por título. Reconstruye `abstract_inverted_index` por posición y conserva campos Crossref `abstract`, además de cualquier `summary` o `description` sustantivo. Las 156 ubicaciones de campo corresponden a **80 identidades**, no 156 obras; las repeticiones entre consultas quedan enlazadas por localizador y huella. Hay 79 campos de resumen sustantivos; el campo de W2536062772 es una descripción breve de una sesión, no un resumen de la obra. La longitud del campo no acredita que coincida íntegramente con la versión editorial.

La capa de decisión aplica E-05 a cada identidad con evidencia textual de resumen:

| Estado de origen de la cola | Identidades | Apariciones | E1 por objeto descrito en el resumen | P que se conserva para cotejo textual |
|---|---:|---:|---:|---:|
| P de cotejo del mecanismo | 58 | 112 | 31 / 60 | 27 / 52 |
| D por insuficiencia | 22 | 44 | 21 / 42 | 1 / 2 |
| **Total** | **80** | **156** | **52 / 102** | **28 / 54** |

W3185748721 permanece P porque el resumen incluye a stakeholders y su participación en un proceso de medición, aunque todavía no demuestra una estructura transferible de parties y roles. W2536062772 mantiene el P histórico: el campo disponible describe una sesión y no permite resolver el objeto. Las 27 P del origen conservan posibilidades de comparación explícitas en los resúmenes; las otras dos se preservan por insuficiencia del resumen para excluir mecanismos técnicos transferibles. Cada motivo individual y cada cita JSON exacta están en [`resumenes-json-exactos.csv`](resumenes-json-exactos.csv). P significa que la obra pasa a cotejo posterior; no equivale a inclusión.

La revisión del head `4a019ae1` señaló que el motivo generado asignaba por defecto E1 a todo lo que no estaba en una lista P, aunque dos resúmenes técnicos no bastaban para excluir transferencia. W/SRC-S-0640 (*Conceptual Modelling and Ontology*) describe el uso de teorías ontológicas para fundamentar prácticas y predicciones del modelado; W/SRC-S-0643 (*Pattern-Based Conceptual Data Modelling*) describe soluciones de estructuras de bases de datos que reaparecen en aplicaciones. Ambos quedan P para cotejo textual, sin inclusión formal. El generador ahora fija las 52 identidades E1 por conjunto explícito, conserva 28 P por identidad y falla ante cualquier identidad sin disposición explícita; los motivos E1 incluyen título y frase exacta del resumen y declaran el límite de completitud.

El saldo aditivo para las 965 identidades es ahora **842 P (903 apariciones)**, **65 D (72 apariciones)**, **52 E1 nuevas (102 apariciones)**, dos E1 derivadas de texto ya registradas, dos I preexistentes y dos P/A. No se promueve ninguna obra a I. Las 842 P y 65 D restantes requieren el nivel de evidencia que indica E-05; para la mayoría no apareció resumen exacto local.

## Textos y bibliografías locales

La búsqueda exacta por ID/DOI y título normalizado inspeccionó los 20 PDF versionados. Solo confirmó los pasajes ya conocidos de SRC-0012 (W2121939662, W2768146385 y la semilla W1577370705) y el texto completo de SRC-0178 (W4405883415, ya adjudicado como E1). La frase «ontology-driven conceptual modeling» aparece como prosa sobre el enfoque en SRC-0012, no como una referencia bibliográfica; no se cuenta como destino. No se encontró otro texto completo exacto que permita reducir la cola.

Las cinco listas con enumeración completa que #241 documentó suman 84 entradas visibles, pero esas listas no están preservadas como inventario local íntegro en este checkout. El inventario versionado de 37 filas y las referencias exactas ya cotejadas sí están conservados; la nueva pasada no descubre destinos adicionales en ellas. No hay, por tanto, una tarea bibliográfica independiente de la ronda saliente ya registrada que pueda completarse con más evidencia local. No se vuelve a consultar ni a recircular los DOI ausentes del corte previo.

## Reproducción y límites

Desde la raíz:

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/resumenes-json-exactos-e05-20261222/adjudicar_resumenes_json.py
(cd registro-investigacion/replicacion/fase-1-roles/resumenes-json-exactos-e05-20261222 && sha256sum -c SHA256SUMS)
```

El generador exige ID o DOI exactos, conserva localizador, campo y SHA-256, rechaza cruces ambiguos y verifica cero coincidencias con el paquete separado de 18 resúmenes R5. No utiliza coincidencia solo por título. Los resúmenes sirven para resolver títulos manifiestamente ajenos o conservar casos con mecanismo/actor/rol explícito; no prueban por sí solos elegibilidad formal ni saturación. La fase 1 y la ronda E-05 siguen abiertas.
