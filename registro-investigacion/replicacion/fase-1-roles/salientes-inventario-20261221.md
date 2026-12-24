# Referencias salientes frente al inventario · 2026-12-21

Seguimiento en [#222](https://github.com/xiidigital/PartyRole-Spec/pull/222), por el reclamo [#76, comentario 7906372341](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7906372341). La cuenta GitHub comprobada es `cesarbenjamindotnet`; la rama de #222 estaba en `39a26f6bc2a2dd5fa0a1cb846c045337e6c6b55d` antes de este bloque y el PR permanece abierto en borrador.

## Alcance, corte y comprobación previa

Revisé primero el cotejo saliente de cinco altas R4 y el paquete anterior de cuatro comparadores. El primero registra seis aristas de otros orígenes; no son estas seis ediciones. El segundo no contenía cruces salientes previos para Tinnemeier, Rumer, JADE, Scala, SRC-0012 o SRC-0178: cuatro estaban bloqueados por ausencia de bibliografía en el checkout, y los dos PDF archivados se habían reservado como posibles cotejos. Por tanto no hay arista previa de la misma edición que duplicar. Conservé el CSV/JSON anterior como corte histórico y esta adenda documenta la evidencia que entonces faltaba.

Las cuatro versiones públicas temporales se obtuvieron una sola vez por las URL directas ya registradas en notas/fichas; la bibliografía se extrajo en temporal y los PDF no se agregan al repositorio. Las dos fuentes restantes son los archivos ya versionados. Sus SHA-256, edición/ID y rango físico de bibliografía constan en el [manifiesto](./salientes-inventario-20261221.json). En el inventario fijado (fuentes, piloto, filas E-05 y lotes R1–R4 ya locales) quedaron **36 filas exactas** de destino y **1 coincidencia por familia/antecedente** que no se cuenta como arista exacta. Las procedencias alias se conservan en la matriz.

| Origen | Rango de bibliografía (PDF) | Entradas con coincidencia exacta en inventario | Lectura del resultado |
|---|---:|---:|---|
| Tinnemeier (2011), W1495712467 | 204–213 | 7 | Entra teoría/modelado de roles, organización y software MAS; no toda referencia acredita mecanismo transferible. |
| Balzer, *Rumer* (2011), W2790823473 | 234–238 | 3 | Roles OO, powerJava y colaboración Scala; los tres destinos son técnicos. |
| Baldoni et al., JADE (2008), W2399729479 | 16–17 | 5 | Roles/agentes/colaboración; edición JADE 2008 preservada separada de obras homónimas posteriores. |
| Pradel, *Roles and Collaborations in Scala* (2008), W2189000686 | 81–85 | 7 | Roles contextuales, metamodelado y composición de colaboraciones en software. |
| Toyoshima, SRC-0012 (2019) | 9–10 | 14 exactas + 1 familia | Incluye fuentes formales/fundacionales, pero las referencias sobre roles sociales/temáticos quedan distinguidas de parties/roles técnicos. |
| Friedrichs y Sommer, SRC-0178 (2025) | 22–27 | 0 | No hubo título/DOI exacto con el inventario fijado; su marco de rol en relaciones internacionales queda como familia temática no adjudicada, no como cero citas. |

La matriz CSV contiene **37 filas en total: 36 exactas y una por familia/antecedente**. Indica, para cada destino, origen, ID(s) de procedencia, DOI, edición/año, página de bibliografía, localizador de cuerpo cuando se pudo enlazar con certeza; tipo de coincidencia y límite interpretativo. Una entrada bibliográfica exacta no prueba por sí sola mención en cuerpo; los campos `localizador_cuerpo` separan menciones localizadas de las que no se localizaron en la extracción. No se interpretó «no localizado» como ausencia confirmada cuando la referencia numérica no pudo enlazarse inequívocamente. SRC-0012 ya distingue sus referencias [41]–[44] sobre roles sociales/temáticos; esos términos no bastan para pertinencia a party-role. La cita a «A Semantic Foundation…» (2008) es solo antecedente/familia respecto de la edición extendida de 2009 y no se fusiona con ella. Para «Agent Roles…» se conserva el año bibliográfico 2005 frente al año de publicación 2006 en el inventario; para roles temáticos se conserva 2018 impreso frente al 2017 del inventario. No se resuelven esas discrepancias mediante alias.

La lista de fuentes de SRC-0178 incluye bibliografía de teoría de roles en relaciones internacionales. No encontré títulos ni DOI exactos en el inventario cruzado; esas coincidencias de dominio se registran como **familia temática pendiente de valoración**, pues ni el uso de «role» ni la literatura sociocultural demuestra un mecanismo formal transferible a una party. Esto no es un conteo de cero referencias ni una exclusión temática de obras no leídas.

## Proveniencia, duplicados y relación con la pregunta técnica

Se preservan ambas procedencias del artículo de JADE, `W1529717444` y `W2399729479`, como una obra/edición según la conciliación previa. Del mismo modo Steimann 2000, powerJava y otras obras aparecen en referencias de varios orígenes: cada aparición queda registrada por origen y localizador, pero la obra destino no se suma por cada ocurrencia. La matriz conserva la arista dirigida **obra citante → obra citada**; el inventario de citas entrantes usa la orientación opuesta y no se sobrescribe.

Los aportes más directos para parties/roles son modelado de roles, tipos/jugadores, identidad organizacional, relaciones tipadas e invariantes, role binding/colaboración y distinciones entre rol social y abstracto. El software puede aclarar estructura y semántica de una asignación modelada; no acredita por sí solo autoridad institucional ni ejercicio real. La fuente de relaciones internacionales de SRC-0178 es contextual para cambio de concepciones estatales, no prueba que un rol sociocultural sea un PartyRole formal.

```mermaid
flowchart LR
  T[Tinnemeier] -->|bibliografía cotejada| I[Inventario local]
  R[Rumer] -->|bibliografía cotejada| I
  J[JADE 2008] -->|bibliografía cotejada| I
  S[Scala 2008] -->|bibliografía cotejada| I
  Y[SRC-0012 Toyoshima] -->|15 coincidencias exactas, no 15 inclusiones| I
  F[SRC-0178 Friedrichs/Sommer] -. "0 coincidencias exactas; familia IR no adjudicada" .-> I
  I --> N[Selección E-05 pendiente por obra]
  I -. "este cotejo no completa rondas de citas" .-> C[Citas entrantes/salientes]
```

## Verificación

`salientes-inventario-20261221.csv` conserva 37 destinos exactos y una fila de familia/antecedente; `salientes-inventario-20261221.json` fija identidades, versiones y SHA-256 sin adjuntar PDFs. El verificador offline comprueba columnas, filas, claves únicas por origen/DOI/título/edición, etiquetas exacta/familia, alias JADE y que SRC-0178 no se convierta en cero de citas. Incluye negativos temporales de omisión, duplicación y cambio de etiqueta; los archivos de evidencia se leen, no se reescriben. La salida no pretende regenerar listas bibliográficas desde PDFs no incluidos; reproduce la integridad del registro de cotejo y sus controles.

No consulté índices ni textos adicionales, no modifiqué #3/#207, E-05, capturas, etiquetas, corpus ni selección. Este cotejo bibliográfico no cuenta como ronda E-05 y no convierte destinos citados en inclusiones. Falta la evaluación selectiva del texto/pasaje exacto de los destinos pertinentes que aún no tengan dictamen E-05, además del saldo de citas entrantes y de las rondas completas requeridas para fase 1; no hace falta volver a cotejar estas mismas seis bibliografías.
