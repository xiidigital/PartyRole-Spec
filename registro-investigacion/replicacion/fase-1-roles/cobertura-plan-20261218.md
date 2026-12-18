# Cobertura documentada del plan de recuperación de fase 1

**Corte de verificación:** main en SHA 7146c4d9839edca79763a583687b59d77da623d0 (18-12-2026). **Alcance:** conciliación documental, sin consultas nuevas ni cambios de E-05, E-06 o E-08. Esta matriz distingue la existencia de un registro de ejecución de la ausencia de resultados: «sin ejecución documentada» significa únicamente que no se localizó un registro en los artefactos enumerados.

El protocolo enumera 11 cadenas en tres líneas y pide ejecutarlas por separado en OpenAlex y Crossref. Son 22 combinaciones cadena–proveedor planificadas; Crossref es contraste por título, no una réplica de OpenAlex ([protocolo, § Recuperación y Cierre y comparación](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/01-protocolo-investigacion/protocolo-investigacion.md#L75-L108)).

## Matriz cadena–proveedor

| Línea | Cadena planificada | OpenAlex bajo E-05 | Crossref bajo E-05 |
|---|---|---|---|
| Roles | "social roles" ontology | **Ejecución documentada.** S-0260: HTTP 200, 100/270 en p. 1; 22 pertinentes, 33 dudosos, 45 ajenos. Continuación: consultas.json registra HTTP 200, 100/270 en p. 2; 0 pertinentes, 10 dudosos, 90 ajenos. La página completa activa la parada (<10 %); no se agotaron los 270: 200 registros recuperados y 70 declarados no recorridos. La bitácora registra S-0262 como el intento HTTP 401 previo, pero no contiene una fila separada para la continuación autenticada HTTP 200. | **Ejecución documentada.** S-0261: HTTP 200, 100/1 690 366 en p. 1; 7 pertinentes, 67 dudosos, 26 ajenos. La página completa activa la parada E-05 (<10 %); no es agotamiento del total declarado. |
| Roles | "role" "conceptual modelling" | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Roles | "role" "conceptual modeling" | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Roles | "rol social" ontología | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Identidad | "identity" "individuation" ontology | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Identidad | "agent" "organizational ontology" | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Identidad | "identidad" "modelado conceptual" | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Relaciones | "party relationship" model | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Relaciones | "party role" model | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Relaciones | "participation" "foundational ontology" | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |
| Relaciones | "participación" ontología | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. | Sin registro de ejecución localizado en consultas.json ni en las filas OpenAlex/Crossref de la bitácora revisadas. |

**Resultado de cobertura:** 1/11 cadenas tiene ejecución E-05 documentada; 2/22 combinaciones de cadena–proveedor tienen páginas exitosas documentadas. OpenAlex aporta dos páginas de esa misma combinación; Crossref, una. Las otras 10 cadenas y sus 20 combinaciones no tienen ejecución documentada en los dos registros examinados. Esto no demuestra que jamás se hayan consultado fuera de ellos.

## Separación de etapas y denominadores

- **Recuperación:** para la única cadena documentada hay 200 registros OpenAlex (dos páginas de 100) y 100 registros Crossref (una página de 100): 300 filas de proveedor, no 300 obras distintas ni lecturas.
- **Errores y continuidad:** los intentos iniciales fallidos y las páginas con éxito se mantienen como eventos distintos. consultas.json preserva el 401 de OpenAlex p. 2 y la continuación autenticada 200; la bitácora no contiene una fila de éxito que la empareje. No se inventa un nuevo ID de búsqueda para suplir esa falta de sincronización.
- **Deduplicación:** conciliacion.json registra cuatro DOI exactos compartidos entre OpenAlex p. 1 y Crossref p. 1. El README declara que OpenAlex p. 2 no repite IDs/DOI de las páginas previas. Estas cifras describen coincidencias identificadas; esta conciliación no publica un nuevo total de obras únicas basado en deduplicación por título/autor/año.
- **Selección por título:** los valores 22/100, 0/100 y 7/100 son pertinencia histórica del título para aplicar la parada E-05. Los 33/100, 10/100 y 67/100 dudosos no se convierten en exclusiones. La auditoría #177 aplica un corte evaluativo E-08 propuesto sobre las 300 filas; no cambia E-05 ni ratifica E-06/E-08.
- **Corpus:** en la propuesta E-08, las 267 filas residuales tienen corpus_directo_activo=no y las 33 entradas S-0268 tienen active_corpus=false ([CSV residual](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/disposiciones-resto-E08.csv), [JSON S-0268](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/disposiciones-E08.json)). Como E-08 sigue pendiente de revisión, esos campos no son una decisión aprobada de corpus; no se confirma un corpus final activo. No se presenta una ausencia de registro como prueba de que no haya candidatos.

~~~mermaid
flowchart TD
  P[Protocolo: 11 cadenas] --> X[22 combinaciones planificadas, 11 × 2 proveedores]
  X --> O[Una cadena documentada; OpenAlex, 2 páginas]
  X --> C[Una cadena documentada; Crossref, 1 página]
  X --> N[Diez cadenas sin ejecución documentada aquí]
  O --> S[Parada E-05 por rendimiento; no agotamiento]
  C --> S
  S --> D[300 filas de proveedor; selección por título]
  D --> E[Deduplicación exacta parcial: 4 DOI comunes]
  E --> I[E-08 pendiente; sin corpus final confirmado]
  R[Referencias salientes de semillas] --> T[15 menciones / 14 obras citadas]
  CITE[Citas entrantes: método separado] --> B1[Primera tanda documentada en PR 181]
  B1 --> B2[4 semillas; 167 pares dirigidos / 163 obras]
  B2 --> B3[Ronda completa y saturación pendientes]
~~~

## Rastreo de referencias y citas

El inventario de #3 registra 15 menciones a 14 obras citadas en las tres semillas; cuenta obras y menciones por separado y acompaña cada fila con semilla/localizador. Es rastreo de **referencias salientes** desde SRC-0001–SRC-0003; no equivale a la recuperación por las 11 cadenas ni a 14 obras admitidas al corpus ([inventario de rastreo, alcance y referencias](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/02-bibliografia/rastreo-semillas.md#L7-L30); [criterio actual de #3](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-7827038485)).

El protocolo también pide **citas entrantes** en OpenAlex (filtro `cites`), registrar pares semilla→obra citante y continuar hasta una ronda completa sin nuevas obras elegibles. La primera tanda ya quedó documentada en [PR #181](https://github.com/xiidigital/PartyRole-Spec/pull/181) y en su [paquete de reproducción fijado en este `main`](https://github.com/xiidigital/PartyRole-Spec/blob/12155fd4f7fa385188fa05d01e09eb8a8ab04c5c/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/README.md): cuatro semillas, 167 pares dirigidos y 163 IDs de obra únicos; el cribado de etapa 1 deja 4 D, 12 E1 y 147 P pendientes. No hay resúmenes ni textos completos de esas 147 obras, inclusión final ni una ronda completa. Por ello, la primera tanda no prueba saturación y no reemplaza el rastreo de referencias salientes descrito arriba.

## Reproducción documental

1. Leer las 11 cadenas y los parámetros por proveedor en [protocolo § Recuperación](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/01-protocolo-investigacion/protocolo-investigacion.md#L75-L85).
2. Buscar cada cadena y proveedor en [consultas.json](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/consultas.json#L1-L57) y [bitácora CSV, filas S-0260–S-0268](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/bitacora-busquedas.csv#L254-L257). Separar el piloto S-0016/S-0017, que utilizó otras opciones de consulta, del corte E-05.
3. Conciliar páginas, clasificaciones y parada con [README del lote](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/README.md#L11-L31), coincidencias DOI con [conciliacion.json](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/conciliacion.json), y clasificación retrospectiva sin adjudicar inclusión con [auditoría E-08](https://github.com/xiidigital/PartyRole-Spec/blob/7146c4d9839edca79763a583687b59d77da623d0/registro-investigacion/replicacion/fase-1-roles/auditoria-lotes-E08.md#L5-L16).
4. Tratar aparte el inventario de referencias salientes de #3. La primera tanda de citas entrantes de #181 conserva pares de origen–destino, pero no completa el rastreo ni demuestra saturación.

## Estado verificable del plan de 11 × 2

El plan prevé 11 cadenas por dos índices. En los artefactos de GitHub revisados, esta matriz documenta una cadena ejecutada y dos combinaciones cadena–índice con resultados: OpenAlex p. 1–2 y Crossref p. 1. PR #181 añade el primer lote de citas entrantes de cuatro semillas; ese lote es un método separado, no una ejecución adicional de las 22 combinaciones de búsqueda. El inventario de 20 combinaciones restantes preparado en nube no se incorpora aquí porque sus registros de soporte no están versionados en este repositorio y no pueden verificarse desde este PR. Sus conteos locales quedan pendientes de integración y no se usan para modificar la cobertura canónica. Ninguna cifra de filas de proveedor se interpreta como corpus ni como saturación.

## Qué sigue pendiente

Esta matriz concilia cobertura **parcial** y no cierra fase 1 ni #131. Sigue pendiente resolver documentalmente el alcance de las otras diez cadenas, reparar la discrepancia de bitácora/continuación de OpenAlex p. 2 a partir del registro existente, definir el conjunto elegible/activo tras una decisión expresa de alcance, completar la deduplicación y conciliación de selección con denominadores obra/registro, y completar el rastreo de citas entrantes a partir de la primera tanda de #181, incluida la lectura/decisión sobre las 147 P pendientes y una ronda completa sin nuevas obras elegibles; la tanda inicial no prueba saturación. No se iniciaron consultas para este bloque; cualquier ejecución futura requiere conservar la separación de E-05 y no tratar el total declarado del índice como agotamiento.
