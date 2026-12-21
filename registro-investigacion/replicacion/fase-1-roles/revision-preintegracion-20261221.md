# Revisión preintegración de PR-12 · 2026-12-21

**Seguimiento:** [PR-12/#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76, comentario 7906799301](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7906799301) · rama `pr12-mapa-dependencias-fase1-20261219`.

## Corte y diff real

Revisé `main` en `b5f3f048e0d9d897051d672a03a24b7db1b2d933` y el head `fd4e3d5130b0c56c9dafb377ce7f6e0be3d9edcc`. El diff final contiene 37 rutas frente a `main` (2.677 adiciones y una línea eliminada en `SHA256SUMS`; no se elimina contenido de investigación). `git diff --check origin/main...HEAD` pasa. El protocolo, `piloto.csv`, recibos de índices, corpus, #3 y #207 no cambian en este diff. La matriz y sus controles salientes ya están en la última ruta de la rama; no duplico sus 37 filas aquí.

La recuperación de 16 celdas de #240 ya está en `main` mediante la fusión de #240. El verificador integrado confirma **22/22 celdas**, no 6/22 más 16 pendientes, para el corte histórico de 26 páginas y 2.241 apariciones. El texto de los estados previos que describe 6/22 y 16/22 es historial de ese corte, no el estado actual de cobertura.

## Puertas E-05 y evidencia

| Puerta | Evidencia en el corte integrado | Qué falta y qué no se infiere |
|---|---|---|
| Recuperación y parada por consulta | 22 celdas; 2.241 apariciones, P/D/A = 124/1.012/1.105 y 1.915 claves de deduplicación (no obras). El resultado conserva las condiciones históricas por página. | La discrepancia de Crossref-03 p2 queda documentada: 7/100 P históricos, 11/100 bajo la relectura titular uniforme y una lectura previa propuesta de 17/100. No se sustituye el histórico ni se reconsulta. Las 300 filas p3–p5 son excedente condicional; con p2=11 se llega al tope de 500, no a agotamiento. No hay motivo para una página adicional ni para convertir esos cortes alternos en cobertura operativa. |
| Selección y lectura textual | `piloto.csv` en `main` conserva 30 I: siete históricas y 23 nuevas. El verificador de selección prueba motivos y localizadores, 13 I de la cohorte inicial, un comparador contextual fuera de inclusión y E-CARGO en A. En la pasada textual R4 hay cuatro textos completos que pasan a contraste; una aparición duplicada conserva su procedencia. | La pasada deja 19 P y seis D con acceso/texto o identidad pendientes. El protocolo requiere conciliar recuperados, duplicados, obras únicas, excluidos, pendientes e incluidos; **no exige que esos 25 se conviertan en inclusiones**. La cola de 14 priorizados, seis diferidos solo en prioridad y cinco que necesitan metadatos no es una regla de elegibilidad. Cada expediente debe recibir una disposición sustentada o permanecer explícitamente pendiente; ningún título/dudoso se vuelve exclusión automática. Los cuatro contrastes ya leídos tienen pasajes y límites en el artefacto previo; no se vuelven a leer aquí. |
| Citas salientes | El cotejo ya publicado documenta las seis ediciones y sus referencias: 36 destinos con coincidencia exacta en el inventario más una coincidencia de familia que no cuenta como arista exacta. Hay además seis aristas de otros cinco orígenes en el cotejo R4 y relaciones históricas puntuales en el mapa. | Esas apariciones son verificaciones locales, no una pasada exhaustiva de bibliografías de todas las obras elegibles. Queda el cotejo saliente de las demás fuentes elegibles con texto y bibliografía verificables; las seis bibliografías del último bloque no se repiten. SRC-0178 no produjo DOI/título exacto en el inventario fijado, lo que no significa cero citas. |
| Citas entrantes | El inventario `piloto.csv` tiene 30 I únicas. Los recibos guardados cubren 15 como semilla (siete históricas y ocho nuevas); los recibos en cero real también cuentan como cobertura de ejecución. | Las otras 15 I sin recibo localizado son: `W1577370705`, `W2213201536`, `W2019546779`, `W2130485792`, `W2171475148`, `W4387492937`, `W4400020954`, `W4385073874`, `W4311858218`, `W4405376743`, `W7140189198`, `W4319881075`, `W3199651620`, `W2145906432` y `W2160536524`. No encontré artefactos de recibos entrantes posteriores al balance 15/30; la incorporación posterior que sí existe es de referencias salientes. Por ello no reejecuté ni reclasifiqué recibos. R1–R4 son lotes acotados, no una ronda completa sin nuevas obras elegibles. |

La lista de 25 textos/accesos es una cola de disposición; no se presenta como 25 inclusiones ni como un único requisito de fusión. Para cerrar fase 1 se debe demostrar el flujo reconciliado y reportar sus pendientes de forma explícita. La cláusula de citas del protocolo pide, para cada texto elegible, revisar referencias y citas entrantes, y repetir sobre nuevas incorporaciones hasta **una ronda completa sin nuevas obras elegibles**. Llegar al total declarado de una consulta, tener un recibo por alguna semilla o cotejar algunas bibliografías no satisface esa condición por sí solo.

### Único siguiente bloque de consulta pendiente de autorización

Si se autoriza continuar con citas entrantes, el bloque mínimo es ejecutar una vez `cites:<OpenAlex ID>,to_publication_date:2026-12-12` para las 15 IDs enumeradas arriba, con el corte E-05 y 100 resultados por página, guardando cada página/total/estado y clasificando resultados antes de avanzar. Reutilizar los 15 recibos ya completos; no repetirlos. Solo obras nuevas que pasen selección se convierten en semillas del siguiente ciclo. La parada es una ronda completa de las semillas elegibles sin obras elegibles nuevas; si aparece alguna, continúa el siguiente ciclo. No ejecuté consultas, no amplié proveedor y no incluí Scopus.

## Huella heredada E-08

El manifiesto del paquete contiene para `auditoria-alcance-E08.md` el SHA-256 `241c1c75a0f292287d05ef992f9591a11a4edfa823dd16f20aeb9d2506d2bf07`; el archivo real en `main` y en esta rama es `25bdd5cec7e18f9d66b30126b3532a2994f150cd68195d9ea73fbd6e97292145`. La diferencia es idéntica en ambas referencias y, por tanto, no entra en el diff de integración de #222.

Su origen está en el commit [`a9cdf333ea4ca9b1d078b2a178e2ffcaa98861f9`](https://github.com/xiidigital/PartyRole-Spec/commit/a9cdf333ea4ca9b1d078b2a178e2ffcaa98861f9), que añadió ocho líneas de adenda de identidad/continuidad al archivo y no cambió su línea de `SHA256SUMS`. En el padre con el texto anterior, `184bea100dfc41d479845b7598de8b100076313f`, el hash declarado y el real coincidían. No corregí el artefacto histórico ni su checksum para fabricar una prueba verde.

## Reproducción aislada de la rama

Reproduje `fd4e3d5` en un worktree temporal separado del checkout de trabajo. Resultados offline:

| Verificador/prueba | Resultado |
|---|---|
| `e05-relaciones-pendientes-20261219/verificar_22.py` | Pasa: 22 celdas; 2.241 filas; cruce, parada, procedencias y conteos. |
| `verificar_condicional_crossref03.py` y `probar_condicional_crossref03.py` | Pasan: sensibilidad separada, dos regeneraciones, negativos de omisión/duplicación/etiqueta. |
| `probar_verificador_lectura.py` | Pasa: seis CSV protegidos, dos reconstrucciones y negativos sin mutar evidencia. |
| `adjudicacion-cohorte-15-20261220/verificar_seleccion.py` | Pasa: 7 I históricas + 23 nuevas, 30 IDs y localizadores. |
| `verificar_conciliacion_r4_main.py`, `verificar_pasada_textual_p_d_r4.py` | Pasan: 110 IDs/111 apariciones y estados 40 P/47 D/23 E1; la subcohorte textual de 30 conserva 4 contrastes, 19 P y 6 D pendientes. |
| `verificar_salientes_cuatro_comparadores.py`, `verificar_salientes_inventario.py` | Pasan; el segundo confirma 36 coincidencias exactas y una de familia, con negativos. |
| `verificar_solicitudes_documentales_r4.py`, `verificar_enfoque.py` | Pasan; cero nuevas solicitudes/consultas y estados E-08 conservados. |
| `verificar_restantes_E08.py` y `probar_verificador_restantes_E08.py` | **Fallan de forma reproducible** al validar la huella heredada indicada arriba. La prueba positiva aislada no puede empezar con el manifiesto incoherente. |

Comprobé las 56 rutas de `SHA256SUMS`: 55 coinciden; la única discrepancia es el archivo E-08 anterior. No se llamó a proveedores. Estas son pruebas offline, no CI.

## Dictamen preintegración

La revisión del contenido del branch puede continuar y el avance documental puede integrarse parcialmente sin declarar completa la fase 1, siempre que se mantenga explícita la excepción heredada de E-08. Si el criterio de integración exige que todos los verificadores del repositorio pasen, la incoherencia ya presente en `main` sigue siendo un bloqueo; esta rama no la causa ni la corrige. Revisión de PR, fusión y cierre de fase son decisiones separadas. No fusioné ni cambié el estado borrador. La fase 1 no está cerrada: la cobertura de recuperación sí está conciliada; selección pendiente y, sobre todo, la ronda completa de citas aún no están demostradas.


## Adenda · procedencia y corrección de SHA E-08 · 2026-12-21

La discrepancia quedó resuelta con trazabilidad de Git. En el padre de `a9cdf333ea4ca9b1d078b2a178e2ffcaa98861f9`, el archivo `auditoria-alcance-E08.md` tiene blob `bf5084a0020a25d6c8c465d6e26b397a917f6bd0` y SHA-256 `241c1c75a0f292287d05ef992f9591a11a4edfa823dd16f20aeb9d2506d2bf07`. El commit fue authored y committed por César Benjamín el 2026-12-18 15:55:42−06:00; el diff es de ocho líneas añadidas a la adenda «Identidad y continuidad». El blob resultante es `3cc0ca0a849154f0fb258e26642df0b473fc4c5b`, SHA-256 `25bdd5cec7e18f9d66b30126b3532a2994f150cd68195d9ea73fbd6e97292145`. No hay diferencias del archivo entre `a9cdf333` y este head, y el mismo blob está en `origin/main`; `a9cdf333` es antecesor de `main`. Esto acredita que el hash previo correspondía al texto anterior, y que el archivo vigente es exactamente el resultado de ese commit, sin cambios posteriores inexplicados.

Actualicé **solo** la línea de `auditoria-alcance-E08.md` en `SHA256SUMS` al SHA-256 vigente `25bdd5…`. No toqué el archivo E-08 ni hashes de capturas, reglas o criterios. En el head siguiente, los dos verificadores que antes fallaban pasan. El conjunto de 13 pruebas se reprodujo de nuevo en un worktree aislado del head final; el resultado y el negativo con bytes distintos quedaron registrados en el comentario de #222. El control negativo añade bytes solo a una copia temporal, espera el error exacto de SHA-256 y comprueba que el verificador no reescribe esos bytes.
