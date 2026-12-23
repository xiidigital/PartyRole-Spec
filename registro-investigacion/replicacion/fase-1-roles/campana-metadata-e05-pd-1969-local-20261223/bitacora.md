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


## Revisión exacta de propuestas E1 y prioridades · 2026-12-23

Se cotejaron las 259 claves lote:identidad entregadas, por igualdad exacta con `adjudicacion-semantica-1708.csv`; 259/259 están presentes una vez, sin uniones por título. Se registran 59 propuestas E1 y 200 P; 55 E1 usan abstract asignable a la edición con hash UTF-8 y puntero de resumen, y 4 se justifican por título inequívoco. Todos los P conservan su estado ante duda o falta de mecanismo de parties/roles. El bloque no crea I/E2 ni nuevas fuentes. Se preservó byte por byte el snapshot semántico previo de 1.708 filas (SHA-256 `2ce58045f59b3f75e5ebdbf25fd5ed5cb4d1e4badb7388aea2b464a20e7196de`). La salida propuesta pasa a 125 E1/1.583 P; las 259 revisadas son 59 E1/200 P. `piloto-propuesto-438.csv` añade solo esas 59 E1 a las 379 filas actuales; el prefijo histórico es idéntico y `piloto.csv` no fue modificado.

El usuario corrigió que 61 de las 88 filas del subconjunto validado pertenecen al conjunto previo de 320 y las otras 27 quedan fuera; las 259 claves nuevas dan 320 en el balance comunicado. El checkout conserva las 88 decisiones (51 E1/37 P), pero no la lista original de 320 claves ni una marca por fila que permita saber cuáles 61 coinciden. Se preservó esta discrepancia como límite verificable: no se infiere membresía ni se formaliza ninguna de las 51 E1 anteriores como parte del bloque de 320 hasta contar con las 61 claves exactas o un artefacto que las vincule.

La entrada de prioridades contiene 274 claves únicas cotejadas con la misma campaña. De ellas, 14 ya aparecían en `prioridades-tecnicas-top20.csv`; se agregan 20 prioridades nuevas de lectura agrupadas por identidad/rol/organización/asignación, autoridad/normas/compromisos y membresía/selección/coalición/contratos. Las otras 240 siguen P y no se excluyen. Se verificó que ninguna prioridad nueva coincide con la lista anterior; seis filas antiguas del top20 no pertenecen al conjunto 274 y no se suman.

La reproducción `adjudicar_propuestas_e1_259.py` seguida de `verificar_propuestas_259_y_prioridades_274.py` pasó dos veces con salidas byte idénticas. Se rechazaron nueve controles negativos: identidad sustituida, duplicación, omisión, categoría inválida, SHA sustituido, prefijo mutado, sufijo truncado, prioridad sustituida y clave prioritaria duplicada. No hubo llamadas de red.


## Conciliación exacta 61+259 y piloto propuesto local · 2026-12-23

El dueño suministró la lista exacta de 61 claves históricas; se conciliaron por lote/identidad con el CSV de 88 filas. Resultado: 61 dentro (30 E1, 31 P) y 27 fuera (21 E1, 6 P). Se unieron a las 259 claves nuevas sin coincidencia: 320 únicas, 89 E1/231 P. Las 30 E1 históricas ya se encuentran dentro de las 66 E1 de la capa semántica anterior; no se suman de nuevo. Las 259 nuevas aportan 59 E1/200 P.

La capa semántica vigente contiene 125 E1/1.583 P sobre 1.708; preserva las 66 E1 previas y suma las 59 recientes. De las 125, 89 están en el bloque de 320 y 36 en otros registros semánticos válidos. La propuesta del piloto añade las 125 una sola vez a las 379 filas vigentes: 504 filas. Cotejo de ID exacto contra piloto, DOI esperado dentro del conjunto, y alias de OpenAlex: cero colisiones/alias sin resolver. No se deduplicó por título. El antiguo `piloto-propuesto-438.csv` se conserva como snapshot intermedio y queda supersedido; `piloto.csv` no se toca.

El verificador `verificar_piloto_propuesto_504.py` pasó diez negativos (sustitución/duplicación/omisión de claves 61 y 259, cambio de decisión, omisión de E1 anterior, mutación del prefijo, DOI duplicado y pérdida de E1 semántica previa). El denominador de 2.346, las 366 decisiones formales y las 13 A se conservan en cortes separados; P permanece pendiente y no se declara saturación ni cierre. No hubo consultas, publicación ni acción remota.

Se regeneró el piloto propuesto dos veces y los CSV/manifest de salida fueron idénticos byte por byte. El verificador de 259 propuestas/274 prioridades pasó: 14 coincidencias con shortlist previa, 20 nuevas prioridades dentro de las 274, 240 sin prioridad inmediata y seis elementos previos fuera del conjunto. El verificador general de la capa semántica no pudo crear su fixture temporal: el filesystem estaba lleno y quedaban 312 KB; por ello no se atribuye un pase a esa suite. Los controles específicos del bloque 61+259 y la conciliación con la capa semántica sí pasaron. No se borraron worktrees ajenos para liberar espacio.

## Formalización en la rama de #254 · 2026-12-23

Con autorización directa, se sustituyó el contenido de `registro-investigacion/piloto.csv` en la rama del PR por la salida reproducible de 504 filas. El snapshot `piloto-base-379-snapshot.csv` conserva intacto el instrumento previo: SHA-256 `4a145c3fb0b5ac1f2c62968d3ea8748e3e196cd32e3adaa5fac5a85e6f968fdf`. El nuevo instrumento tiene SHA-256 `bc29f7d63580aa1fb4ad4814b2b765827ccac29b1651837af053c4b5ccf89e37`, 75 I, 406 E1, 7 E2, 3 D y 13 A. El subtotal I+E1+E2+D asciende a 491; frente al universo fijo 2.346, quedan 1.855 pendientes. Las 13 A permanecen separadas. `main` no cambia hasta integrar el PR.

El generador reconstruye desde el snapshot fijo y registra el estado/hash del instrumento formal. El verificador exige igualdad exacta entre `piloto.csv` y la salida propuesta, conteo 504/491, prefijo idéntico y rechaza doce mutaciones negativas. La suite semántica general pasó con copia temporal de 12 MiB en `/dev/shm`; no hubo llamadas de red. No se tocaron worktrees sin seguimiento.
