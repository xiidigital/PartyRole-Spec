# Cobertura documentada del plan de recuperación de fase 1

**Corte inicial:** main `7146c4d` (18-12-2026). **Conciliación actual:** main [`948c99f`](https://github.com/xiidigital/PartyRole-Spec/commit/948c99f0322d90a15722f126b5804c2deb669faf) (19-12-2026, Ciudad de México). **Alcance:** conciliación documental, sin consultas nuevas ni cambios de E-05, E-06 o E-08. Esta matriz distingue la existencia de un registro de ejecución de la ausencia de resultados: «sin ejecución documentada» significa únicamente que no se localizó un registro en los artefactos enumerados.

El protocolo enumera 11 cadenas en tres líneas y pide ejecutarlas por separado en OpenAlex y Crossref. Son 22 combinaciones cadena–proveedor planificadas; Crossref es contraste por título, no una réplica de OpenAlex ([protocolo, § Recuperación y Cierre y comparación](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/01-protocolo-investigacion/protocolo-investigacion.md#L75-L108)).

## Matriz cadena–proveedor

| Línea | Cadena planificada | OpenAlex bajo E-05 | Crossref bajo E-05 |
|---|---|---|---|
| Roles | "social roles" ontology | **Ejecución documentada.** S-0260: HTTP 200, 100/270 en p. 1; 22 pertinentes, 33 dudosos, 45 ajenos. Continuación: consultas.json registra HTTP 200, 100/270 en p. 2; 0 pertinentes, 10 dudosos, 90 ajenos. La página completa activa la parada (<10 %); no se agotaron los 270: 200 registros recuperados y 70 declarados no recorridos. La bitácora registra S-0262 como el intento HTTP 401 previo, pero no contiene una fila separada para la continuación autenticada HTTP 200. | **Ejecución documentada.** S-0261: HTTP 200, 100/1 690 366 en p. 1; 7 pertinentes, 67 dudosos, 26 ajenos. La página completa activa la parada E-05 (<10 %); no es agotamiento del total declarado. |
| Roles | "role" "conceptual modelling" | **Ejecución documentada**, [paquete #183](consultas-modelado-conceptual-20261218/README.md). HTTP 200, p. 1–2 (100 filas cada una); 12/100 pertinentes en p. 1 y 4/100 en p. 2: parada E-05. Las variantes devuelven las mismas filas en OpenAlex. | **Ejecución documentada**, [paquete #183](consultas-modelado-conceptual-20261218/README.md). HTTP 200, p. 1 (100 filas); 1/100 pertinentes: parada E-05. |
| Roles | "role" "conceptual modeling" | **Ejecución documentada**, [paquete #183](consultas-modelado-conceptual-20261218/README.md). HTTP 200, p. 1–2 (100 filas cada una); 12/100 pertinentes en p. 1 y 4/100 en p. 2: parada E-05. Las variantes devuelven las mismas filas en OpenAlex. | **Ejecución documentada**, [paquete #183](consultas-modelado-conceptual-20261218/README.md). HTTP 200, p. 1 (100 filas); 4/100 pertinentes: parada E-05. |
| Roles | "rol social" ontología | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Identidad | "identity" "individuation" ontology | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Identidad | "agent" "organizational ontology" | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Identidad | "identidad" "modelado conceptual" | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Relaciones | "party relationship" model | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Relaciones | "party role" model | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Relaciones | "participation" "foundational ontology" | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Relaciones | "participación" ontología | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |

**Resultado de cobertura:** 3/11 cadenas y 6/22 combinaciones cadena–proveedor con ejecución documentada. Ocho cadenas (16 combinaciones) no tienen respaldo de ejecución localizado en los artefactos revisados. No se demuestra que nunca se hayan consultado.

## Separación de etapas y denominadores

- **Recuperación:** la cadena inicial aportó 300 filas de proveedor (200 OpenAlex y 100 Crossref). El [paquete #183](consultas-modelado-conceptual-20261218/README.md) aporta 600 filas (400 OpenAlex y 200 Crossref); las variantes de OpenAlex devuelven las mismas filas. 900 filas son apariciones de proveedor, no 900 obras distintas, lecturas ni inclusiones.
- **Errores y continuidad:** los intentos iniciales fallidos y las páginas con éxito se mantienen como eventos distintos. consultas.json preserva el 401 de OpenAlex p. 2 y la continuación autenticada 200; la bitácora no contiene una fila de éxito que la empareje. No se inventa un nuevo ID de búsqueda para suplir esa falta de sincronización.
- **Deduplicación:** conciliacion.json registra cuatro DOI exactos compartidos entre OpenAlex p. 1 y Crossref p. 1. El README declara que OpenAlex p. 2 no repite IDs/DOI de las páginas previas. Estas cifras describen coincidencias identificadas; esta conciliación no publica un nuevo total de obras únicas basado en deduplicación por título/autor/año.
- **Selección por título:** los valores 22/100, 0/100 y 7/100 son pertinencia histórica del título para aplicar la parada E-05. Los 33/100, 10/100 y 67/100 dudosos no se convierten en exclusiones. La auditoría #177 aplica un corte evaluativo E-08 propuesto sobre las 300 filas; no cambia E-05 ni ratifica E-06/E-08.
- **Corpus:** en la propuesta E-08, las 267 filas residuales tienen corpus_directo_activo=no y las 33 entradas S-0268 tienen active_corpus=false ([CSV residual](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/disposiciones-resto-E08.csv), [JSON S-0268](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/disposiciones-E08.json)). Como E-08 sigue pendiente de revisión, esos campos no son una decisión aprobada de corpus; no se confirma un corpus final activo. No se presenta una ausencia de registro como prueba de que no haya candidatos.

~~~mermaid
flowchart TD
  P["Protocolo: 11 cadenas × 2 proveedores"] --> A["6 combinaciones documentadas · 3 cadenas"]
  P --> N["16 combinaciones sin respaldo localizado"]
  A --> S["Parada por rendimiento, no agotamiento"]
  S --> D["900 filas de proveedor; cribado por título"]
  D --> I["Sin corpus final confirmado"]
  R["Referencias salientes de semillas"] --> T["15 menciones / 14 obras citadas"]
  CITE["Citas entrantes: método separado"] --> B["R1 #181 y R2 #184 integrados; #215 los concilia"]
  B --> B2["634 pares / 587 IDs / 425 DOI distintos"]
  B2 --> B3["Ronda completa sin nuevas obras elegibles pendiente"]
~~~

## Rastreo de referencias y citas

El inventario de #3 registra 15 menciones a 14 obras citadas en las tres semillas; cuenta obras y menciones por separado y acompaña cada fila con semilla/localizador. Es rastreo de **referencias salientes** desde SRC-0001–SRC-0003; no equivale a la recuperación por las 11 cadenas ni a 14 obras admitidas al corpus ([inventario de rastreo, alcance y referencias](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/02-bibliografia/rastreo-semillas.md#L7-L30); [criterio actual de #3](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7827038485)).

El protocolo también pide **citas entrantes** en OpenAlex (filtro `cites`), registrar pares semilla→obra citante y continuar hasta una ronda completa sin nuevas obras elegibles. La primera tanda ya quedó documentada en [PR #181](https://github.com/xiidigital/PartyRole-Spec/pull/181) y en su [paquete de reproducción fijado en este `main`](https://github.com/xiidigital/PartyRole-Spec/blob/12155fd4f7fa385188fa05d01e09eb8a8ab04c5c/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/README.md): cuatro semillas, 167 pares dirigidos y 163 IDs de obra únicos; el cribado de etapa 1 deja 4 D, 12 E1 y 147 P pendientes. El paquete R1 no incluye resúmenes ni textos completos para esas 147 filas ni documenta inclusión final o una ronda completa. Por ello, la primera tanda no prueba saturación y no reemplaza el rastreo de referencias salientes descrito arriba.

La segunda tanda [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184) y la [conciliación #215](conciliacion-r1-r2-20261219/README.md) ya están integradas. Dos corridas usando las entradas de `main` reprodujeron **634 pares, 587 IDs OpenAlex distintos y 425 DOI normalizados distintos no vacíos**. Ninguna tanda ni su unión acredita una ronda completa sin nuevas obras elegibles. Las citas entrantes no cuentan entre las 22 combinaciones de cadenas y proveedores.

## Reproducción documental

1. Leer las 11 cadenas y los parámetros por proveedor en [protocolo § Recuperación](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/01-protocolo-investigacion/protocolo-investigacion.md#L75-L85).
2. Buscar cada cadena y proveedor en [consultas.json](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/consultas.json#L1-L57) y [bitácora CSV, filas S-0260–S-0268](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/bitacora-busquedas.csv#L254-L257). Separar el piloto S-0016/S-0017, que utilizó otras opciones de consulta, del corte E-05.
3. Conciliar páginas, clasificaciones y parada con [README del lote](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/README.md#L11-L31), coincidencias DOI con [conciliacion.json](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/conciliacion.json), y clasificación retrospectiva sin adjudicar inclusión con [auditoría E-08](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/auditoria-lotes-E08.md#L5-L16).
4. Cotejar cadenas, páginas y parada de las dos variantes conceptuales con el [resumen de páginas versionado](consultas-modelado-conceptual-20261218/resumen_paginas.csv). Tratar por separado el rastreo saliente de #3 y la [conciliación entrante R1/R2](conciliacion-r1-r2-20261219/README.md).

## Estado verificable del plan de 11 × 2

El corte histórico de #180 documentaba **2/22** combinaciones. #183 añadió **4** combinaciones comprobables con archivos, páginas y parada; el corte vigente es **6/22**. La [reauditoría de las 16 restantes](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7862647501) identifica, por celda, lo que falta: consulta exacta y filtros, página o exportación con recuento, y evidencia de parada. Un informe de ejecución o un recuento sin origen no reemplazan esas piezas. No se consultaron índices para esta conciliación.

## Qué sigue pendiente

La cobertura es **parcial**: falta conciliar, con artefactos existentes si aparecen, las 16 combinaciones sin respaldo y la fila histórica de continuación OpenAlex p. 2. También faltan las decisiones finales por obra y la verificación de una ronda completa de citas sin nuevas obras elegibles. Los cruces y las propuestas textuales no cierran #131, no deciden inclusión y no cambian E-05, E-06 ni E-08.

## Actualización de cobertura PR-12 · 2026-12-20

La conciliación posterior quedó documentada en el [paquete del PR borrador #240](e05-relaciones-pendientes-20261219/README.md), vinculado a [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Las **22 combinaciones** de las 11 cadenas planificadas tienen ahora recibo, filas (o cero real), cribado titular y condición de parada en sus respectivos cortes: seis combinaciones ya integradas por #182/#183 y 16 en #240. El corte operativo suma **26 páginas y 2.241 apariciones** (P=124, D=1.012, A=1.105); las 1.915 claves de cruce son grupos de deduplicación, no obras verificadas. Las sobrelecturas y los intentos HTTP 400 no se cuentan.

La cobertura documentada no cierra el cribado de fase 1. Crossref-03 página 2 mantiene **7/100 P** en el registro histórico; la relectura titular homogénea propone **11/100**, sin reemplazar el valor original. La [decisión de cobertura](https://github.com/xiidigital/PartyRole-Spec/commit/a751aed194b8df0ca2160b0c538bfe45f63cd27f) conserva las 300 filas excedentes fuera del corte operativo y no requiere nuevas páginas. Solo bajo la hipótesis de aceptar esa relectura, las páginas 3–5 archivadas alcanzarían el límite de 500 filas; no demostrarían agotamiento del proveedor. El paquete conserva por separado el escenario, las filas excedentes y los conteos válidos.

La selección por texto y la ronda de citas siguen abiertas. Las decisiones registradas para la primera tanda de cinco fuentes son cuatro P de etapa 2 para contraste y una A por versión, con **cero inclusiones formales**; son un corte de candidatos, no una cohorte exhaustiva. Las dos rondas entrantes archivadas suman 634 pares dirigidos, pero no acreditan una ronda completa sin nuevas obras elegibles; que una obra no figure como semilla consultada en esos recibos no prueba cero citas. Por tanto, #131 y la fase 1 permanecen abiertos, y no se cambian E-05, E-06 ni E-08.

~~~mermaid
flowchart LR
  C[22/22 combinaciones documentadas] --> P[2.241 apariciones · 26 páginas]
  P --> R[Paradas E-05 históricas preservadas]
  R --> X[Crossref-03 p2: 7 P históricas / 11 propuestas]
  X --> S[Selección formal pendiente]
  S --> I[Una ronda entrante sin nuevas elegibles pendiente]
  I --> F[Fase 1 aún abierta]
~~~
