# Bitácora de campaña E-05 · 2026-12-23

## Integración de #253

Se revalidó el PR #253 en head `544a891e6702726a0216e1f5cabb4cb9ca933fb5`, con revisión limpia exacta `7978921705`, base `327c63a1a8ecc6770999e7e86bd3e5b3dd223086` y `mergeable=true`. GitHub confirmó la integración squash `fff85a8886dbe901a2ab1aa21cbb3bd490c19180`. La matriz de piloto conserva el prefijo anterior de 377 filas byte por byte y añade dos filas: 379 en total, 75 I. El saldo formal comunicado queda en 366 decisiones; las 13 A permanecen separadas. No se interpreta el cambio como saturación ni cierre de fase.

## Consultas exactas autorizadas

Autorización expresa del dueño: 2026-12-23 03:53 America/Mexico_City, fuente Sentinel `Sentinel_26c9db9104e881918bca8cdbfd69f981`, en respuesta a `Sentinel_550b5746eba481918e507fb85adf8795`: “Síguele pues”. Se ejecutó solo el alcance del manifiesto de transporte SHA-256 `f07163675065ed156cec92182a430252011db5acb56d7fbd2c655af2a578a603`: 1.407 IDs y 301 DOI exactos, agrupados en 15 llamadas de IDs y 4 de DOI. Se registraron 19 HTTP 200, sin reintentos, entre 2026-12-23 03:57 y 03:58 CDMX. `OPENALEX_API_KEY` se comprobó por presencia; su valor nunca se imprimió ni se guardó.

`attempts.jsonl` tiene 38 eventos (19 inicios y 19 resultados); `response-ledger.csv` contiene 1.708 identidades. Las 19 respuestas raw se guardan bajo `responses/raw/` y sus hashes están en `respuestas-reconstruidas-manifest.json`. Se reconstruyeron y conciliaron 1.708 filas por ID/DOI exactos: 1.170 abstracts asignables a la edición, 522 registros sin abstract, 13 coincidencias solo en `locations[].doi` y 3 faltantes. Los abstracts que solo aparecen en otra ubicación no se asignan a la edición solicitada. No se hizo ninguna llamada adicional.

## Adjudicación propuesta, no formal

Se revisaron los 18 lotes lógicos disjuntos (17×100 y uno de 8) y se dejó una fila por solicitud. La propuesta conservadora contiene 18 E1 y 1.690 P. Cada E1 exige respuesta HTTP 200, resumen asignable, hash de resumen UTF-8 y motivo específico. Los P se conservan ante ausencia de resumen, desajuste de edición, datos bibliográficos en lugar de resumen, incertidumbre o mecanismo potencialmente transferible. No se propone I ni E2. El caso SRC-S-0173 se conserva P porque el campo era una referencia bibliográfica; W3136796399 se conserva P por su discusión explícita de módulos, interfaces y composición de componentes.

La salida `adjudicacion-propuesta-1708.csv` conserva la respuesta fuente completa y la propuesta por identidad; SHA-256 `46df15227ef532e473f4d20929a2d88089c3dc447ee80bd5a548f78e9b82cb4c`. El manifiesto registra los cuatro CSV de adjudicación, hashes de entrada/salida y saldos. Controles negativos rechazan ID/DOI sustituido, duplicación, omisión, cambio a I y E1 sin abstract asignable. Ninguna decisión se escribió en `piloto.csv`.

## Denominadores y límites

El inventario fijo es de 1.969 filas pendientes en su corte (1.280 P R6 y 689 P/D de #247) y 13 A separadas. La campaña consultó 1.708 identidades exactas; los restantes 261 no se añadieron ni se reinterpretaron. El universo de cohorte de 2.346 se conserva como denominador del proyecto; #253 eleva las decisiones formales indicadas de 364 a 366, con su piloto de 379 filas y 75 I. Estos cortes no se suman entre sí y no se presenta porcentaje global de cierre.

Próximo paso: revisión del paquete y sus pruebas en copia limpia, luego una única rama/PR de avance desde `main` vigente. La propuesta no debe fusionarse sin revisión limpia y autorización específica. Fase 1 no se declara cerrada ni saturada.

## Correcciones de revisión de #254

La revisión del head `879dff88d20afc3c5b1f175e9eaa9bcd4f8c153a` detectó P1 `discussion_r5031152351`: `REPO=PKG.parents[4]` hacía depender las claves del manifiesto del nombre del checkout. Se cambió a la raíz del repositorio (`PKG.parents[3]`) y se regeneró `manifest.json`; las entradas conservan sus hashes y ahora son rutas relativas a la raíz real. `verificar_inventario_limpio.py` crea un checkout temporal llamado `PartyRole-Spec-renamed-clean`, pasa `verify → build → verify` y compara byte por byte las salidas del inventario con las versionadas.

También se corrigió P2 `discussion_r5031152364`: la verificación de `SHA256SUMS` se ejecuta dentro del paquete (`cd .../campana... && sha256sum -c SHA256SUMS`), porque las rutas son relativas al paquete. Se renovó el manifiesto de 56 archivos y la suite completa pasó: inventario, transporte, fixtures sin red, reconstrucción de las 19 respuestas, adjudicación, reproducción limpia y SHA256SUMS. Ambas observaciones están corregidas en la misma rama; se solicitará revisión exacta del nuevo head.
