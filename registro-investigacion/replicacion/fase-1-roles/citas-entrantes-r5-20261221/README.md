# Citas entrantes R5 · quince IDs autorizados

**Seguimiento:** [#76, reclamo 7913585701](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7913585701) · [#76, revisión titular 7914295798](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7914295798) · [PR borrador #222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · [mapa #222](../mapa-dependencias-cierre-20261219.md) · corte de publicación `2026-12-12`.

## Alcance y recuperación

Consulté únicamente las quince semillas autorizadas, por separado, con OpenAlex `/works`, `filter=cites:<ID>,to_publication_date:2026-12-12`, `per_page=100`, cursor inicial `*`. Los recibos registran parámetros saneados, hora CDMX, total declarado, página, estado HTTP, campos guardados y hash del contenido saneado. La clave se envió solo en el encabezado Bearer; no se conserva en el paquete. Las 15 primeras páginas respondieron HTTP 200. Trece consultas se agotaron en la primera página; W2130485792 y W4400020954 requirieron la segunda, ambas HTTP 200, y se agotaron allí. No se guardan cursores opacos. El corte terminó en **17 páginas, 464 apariciones** (464 totales declarados sumados); no hubo error confundido con cero.

| Semilla | Total declarado | Apariciones | Páginas | Estado y parada |
|---|---:|---:|---:|---|
| W1577370705 | 31 | 31 | 1 | HTTP 200, agotada |
| W2213201536 | 6 | 6 | 1 | HTTP 200, agotada |
| W2019546779 | 1 | 1 | 1 | HTTP 200, agotada |
| W2130485792 | 137 | 137 | 2 | HTTP 200, agotada |
| W2171475148 | 26 | 26 | 1 | HTTP 200, agotada |
| W4387492937 | 31 | 31 | 1 | HTTP 200, agotada |
| W4400020954 | 112 | 112 | 2 | HTTP 200, agotada |
| W4385073874 | 54 | 54 | 1 | HTTP 200, agotada |
| W4311858218 | 3 | 3 | 1 | HTTP 200, agotada |
| W4405376743 | 7 | 7 | 1 | HTTP 200, agotada |
| W7140189198 | 6 | 6 | 1 | HTTP 200, agotada |
| W4319881075 | 7 | 7 | 1 | HTTP 200, agotada |
| W3199651620 | 21 | 21 | 1 | HTTP 200, agotada |
| W2145906432 | 21 | 21 | 1 | HTTP 200, agotada |
| W2160536524 | 1 | 1 | 1 | HTTP 200, agotada |

La etapa de citas entrantes de E-05 exige completar la consulta por cada semilla y repetirla sobre nuevas incorporaciones hasta una ronda completa sin nuevas obras elegibles. Por ello no se aplicó a estas listas la regla de rendimiento de las páginas de búsquedas temáticas. Este paquete cubre exactamente el bloque autorizado de quince IDs; **no prueba una ronda global sin nuevas obras, saturación ni cierre de fase 1**.

## Cribado y deduplicación

`cribado-r5.csv` conserva una fila por arista semilla→citante, incluida página y ordinal. D indica ID OpenAlex exacto presente en R1–R4 y conserva la nueva arista sin volver a sumar la obra. Las otras filas se mantienen P provisional porque el rastreo de citas no hereda la regla de parada de una búsqueda temática y el título por sí solo no basta para excluir ni confirmar elegibilidad. No se adjudicaron E1 por un cribado automático de palabras. P no concede inclusión; resúmenes y textos siguen pendientes de lectura editorial. No se revisó texto completo en este bloque.

| Unidad | Conteo |
|---|---:|
| Apariciones / pares dirigidos | 464 |
| IDs citantes únicos | 445 |
| D: IDs citantes exactos ya presentes en R1–R4 | 67 apariciones |
| P provisional: restantes apariciones sin exclusión por título adjudicada | 397 / 383 IDs |
| E1 formal por título | 0 |
| Elegibles confirmados por texto | 0 |

Las 19 apariciones que exceden los 445 IDs únicos conservan su procedencia por semilla. El [cruce por ID y DOI](cruce-r5-r1-r4.csv) compara cada arista con R1–R4 y mantiene las procedencias; registra 67 apariciones con ID previo, 57 con DOI previo (algunas coinciden con el match por ID) y 395 sin match por esos campos. Ninguna coincidencia por DOI con ID diferente se fusiona; queda como variante a revisar. El CSV mantiene pares repetidos entre semillas. El verificador exige 17 páginas, 464 filas, 15 IDs de semilla, suma de páginas igual al total declarado por semilla y claves semilla/página/ordinal únicas. Controles negativos en copias temporales detectaron omisión de fila, duplicación de una fila y alteración de etiqueta; el manifiesto de huellas también fija la clasificación reproducida. Los P quedan pendientes de evidencia de resumen/texto; el corte no modifica la selección oficial.

## Reproducción

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221
(cd "$p" && sha256sum -c SHA256SUMS)
python3 -B "$p/cruce_r5.py"
python3 -B "$p/cribar_r5.py"
python3 -B "$p/verificar_r5.py"
```

Las capturas contienen solo ID, DOI, título, año y autorías; la clave y el cursor de continuación no se versionan.


## Disposición editorial por obra citante

`disposicion-editorial-r5.csv` deduplica las 397 apariciones P provisionales a **383 IDs** conservando todas las semillas y locators. Distingue ocho prioridades de contraste técnico entre los IDs nuevos por el mecanismo explícito de su título, variantes de DOI por cotejar sin fusión y casos cuyo título no permite decidir y requieren resumen/texto. No formaliza exclusiones ni inclusiones. Los títulos de roles sociales/socioculturales sin mecanismo formal transferible permanecen fuera de cualquier propuesta de inclusión; cuando el título no lo permite, se exige texto antes de disponer. No se realizaron nuevas consultas.

## Cotejo dirigido de diez IDs · bloque siguiente

`cotejo-prioridades-r5.csv` registra los ocho títulos priorizados y las dos coincidencias de DOI. Solo reutilicé material local y páginas primarias exactas ya identificables; no hice búsquedas de índices ni abrí rutas alternativas tras respuestas bloqueadas. Springer confirmó en sus páginas primarias metadatos y descripción de W1835068889, W3011860000 y W4406052262, pero los enlaces PDF entregaron HTML y no se pudo leer el texto. IEEE devolvió 202 para W2110775909 y W7155166244. W115226266 y W2066516484 no dieron ficha legible; W2181673868 carece de DOI/enlace local. No se acreditan páginas/secciones del cuerpo donde no hubo texto.

W3011860000 ofrece un **contraste de software**: la página Springer describe acceso y permisos asociados a roles/objetos, pero no acredita que esas posiciones correspondan a parties reales, autoridad jurídica o ejercicio. W4406052262 plantea una **candidata de contraste** sobre identidad relacional de organizaciones, sin pasaje que resuelva membresía o asignación de roles. W2008588182 conserva el dictamen de título ya fijado en la matriz E-05 (fila DOI en `cruce-filas-validas-22.csv`); el mecanismo exacto sigue pendiente de texto. Los otros cinco casos de prioridad no permiten acreditar mecanismo por texto.

Las coincidencias de R4/R5 para **W7138059259** (DOI `10.1177/15705838261421489`, Nardi, 2026) y **W7155166244** (DOI `10.1109/access.2026.3683445`, Bilal, 2026) concuerdan en DOI, título, autor y año en los dos recibos. Reutilizo la exclusión histórica de etapa 1 por el tema explícito en el título; cada relación R5 permanece como procedencia adicional, sin fusionar los archivos. No son obras nuevas ni candidatas para otra ronda.

**Resultado de elegibilidad:** este lote no aporta una elegibilidad nueva confirmada por texto completo. W3011860000 y W4406052262 pueden discutirse como comparadores solo si se obtiene y coteja su texto; ninguna de las dos propuestas es inclusión oficial. El resto queda como contraste de alcance, ambiguo o pendiente de texto según la fila.

Verificación específica:

```sh
python3 -B "$p/verificar_cotejo_prioridades_r5.py"
```

El verificador exige exactamente los diez IDs, una fila por ID, locator/procedencia no vacíos y estado permitido; negativos temporales de omisión, duplicación y cambio de disposición deben fallar.

## Revisión titular integral de los 373 restantes

La [matriz titular integral](evaluacion-titular-integral-r5.csv) cubre, por ID, título, DOI, autor inicial, año, semilla y página/ordinal, los 373 registros que antes estaban agrupados como `RESUMEN_TEXTO_NECESARIO`. El generador [evalua_titular_integral_r5.py](evaluar_titular_integral_r5.py) cruzó cada identidad con los archivos versionados de inventarios y decisiones fuera de este paquete, usando ID, DOI normalizado y, cuando coincidió literalmente, título + autor inicial + año. No se fusionaron identidades ni se heredó una decisión solo por título aproximado.

El cruce encontró 16 IDs ya presentes en búsquedas temáticas o en la tanda R4. `W2154107215` conserva `DUDOSO_EN_ESPERA` en `consultas-modelado-conceptual-20261218/decisiones_titulo.csv`; `W2016310468` conserva `DUDOSO_TITULO` y una propuesta D→P no final en `e05-relaciones-pendientes-20261219/registro-segunda-lectura.csv`; `W7130622159` conserva la E1 por título de R4, reutilizada aquí sin repetir la lectura. Para los otros 13, las coincidencias archivadas son de identidad/cobertura y no se halló un dictamen de selección reutilizable. El registro cruzado incluye rutas exactas para los 16 casos. Las coincidencias de búsqueda no cuentan como elegibilidad ni nueva obra.

Resultado titular aditivo, siempre separado del cribado `cribado-r5.csv` y de la selección oficial:

| Propuesta editorial titular | IDs | Consecuencia |
|---|---:|---|
| E1 titular propuesta | 66 | El título identifica un objeto específico ajeno a parties/roles y no expone un mecanismo formal transferible. Es propuesta de etapa 1, todavía no incorporada a la selección oficial. |
| E1 titular reutilizada de R4 | 1 | Se preserva el dictamen previo exacto para W7130622159; no se crea una segunda decisión. |
| P titular hacia resumen | 29 | El título apunta a una posible relación, asignación, organización, identidad o participante; se requiere resumen/texto para confirmar unidad y mecanismo. |
| Ambigua hacia resumen/texto | 277 | El título por sí solo no resuelve alcance; se conserva abierta con su título y acción individualizados. |

Las bases de las E1 propuestas nombran el objeto concreto de cada título. Los pases incluyen comprobaciones que impiden equiparar *role* con PartyRole: por ejemplo, minería de roles para recomendación debe mostrar si asigna un rol a una party o solo crea un segmento de usuarios; `W4388555827` se propone E1 porque sus “roles” son funciones de ontologías en IA explicable. Se conservan como ambiguas las fuentes de fundamentos ontológicos, tipos, modelado conceptual, relaciones jurídicas, organizaciones y agentes aunque el título no diga “role”. La capa no declara elegibilidad, inclusión ni exclusión formal y no cambia E-05, la captura ni la selección.

**Impacto conceptual pendiente:** las 29 propuestas P podrían afectar, si el texto confirma mecanismos, las distinciones de identidad, tipo de party, rol tipado, asignación, responsabilidad, relación jurídica y participación. No se trasladan aún al modelo. Las 66 E1 propuestas no sostienen por título una diferencia Party–Role; las 277 ambiguas no permiten anticipar si añadirían una distinción. Este corte no adjudica ningún candidato de inclusión formal.

Reproducción y controles de la capa:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221
(cd "$p" && python3 -B evaluar_titular_integral_r5.py && sha256sum evaluacion-titular-integral-r5.csv)
(cd "$p" && python3 -B verificar_titular_integral_r5.py)
```

El verificador es de solo lectura y comprueba 373 IDs únicos, los cuatro balances, 16 cruces archivados con rutas existentes y la huella de la matriz previa `disposicion-editorial-r5.csv`. Sus controles en memoria detectan omisión, duplicidad y cambio de decisión sin escribir evidencia. Se regeneró la matriz dos veces en este corte y se compararon sus bytes/hash; los originales permanecieron iguales.

## Cruce corregido de citantes contra R1–R4 · 2026-12-21

La lectura amplia que produjo `cruce-r5-r1-r4.csv` no distinguía el papel de cada campo: elegía el primer encabezado que contuviera `id` y trataba el objeto `seed` de R2 como citante. Ese CSV, sus huellas y las fuentes originales se conservan sin cambios como historial; sus conteos de coincidencia por ID no deben usarse como resultado corregido. El cruce aditivo `cruce-r5-r1-r4-corregido.csv` sustituye esa inferencia únicamente para este cotejo, no las etiquetas originales.

El método usa solo fuentes canónicas de pares dirigidos con esquemas fijados: R1 `seed_openalex_id → citing_openalex_id`; R2 `seed_id → citing_work.openalex_id`; R3/R4, `seed_id → results[].citing_openalex_id` en los recibos por página. La semilla nunca se selecciona como citante. El [inventario de esquemas](inventario-esquemas-r1-r4.csv) separa estos archivos de agregados por obra, manifiestos de semillas y cribados derivados; esos últimos no se vuelven a sumar como aristas. No hubo un esquema canónico ilegible en las cuatro rondas. Los archivos agregados que no contienen un par dirigido se registran como tales, no se reinterpretan como aristas. DOI normalizado es corroboración/alias aparte; un DOI común no fusiona IDs ni prueba por sí solo identidad editorial.

| Medida del cruce | Resultado |
|---|---:|
| Aristas canónicas R1–R4 | 790 (R1 167, R2 467, R3 2, R4 154) |
| IDs citantes distintos R1–R4 | 698 |
| Apariciones R5 / IDs citantes distintos | 464 / 445 |
| ID citante exacto previo en R5 | 70 apariciones / 65 IDs |
| Coincidencia DOI previo | 57 apariciones / 53 IDs; todas coinciden también por el mismo ID citante |
| Alias DOI a un ID citante diferente | 0 |
| Coincidencia solo con ID de semilla | 0 en R5; el control sintético verifica que no cuenta como cita previa |
| Sin match por ID citante ni DOI | 394 apariciones |
| Correspondencia directa R4 | 29 apariciones / 25 IDs |

Entre esos 25 IDs de R4, la etiqueta histórica por obra es P=18, D=4 y E1=3. En apariciones R5 que vuelven a tocar R4 hay P=21, D=5 y E1=3, porque algunas procedencias se repiten. Los tres E1 exactos son W7155166244, W7138059259 y W7130622159; el tercero no tiene DOI. Sus locators R4 y decisión histórica quedan en la matriz nueva. En R5 permanecen las etiquetas P originales: este cruce no reescribe clasificación. Las 67 apariciones D de R5 siguen siendo coincidencias exactas por ID; el total correcto sube a 70 al incluir los tres P históricos E1, no por una ampliación de alcance.

La [matriz titular de 373 IDs](evaluacion-titular-integral-r5.csv) se adjunta como campo separado: 387 apariciones por repetición de procedencia corresponden a 373 IDs. La disposición editorial de 383 IDs aparece en 397 aristas. Ninguna se fusiona con la decisión histórica R5 ni con el match de identidad. La comparación reduce trabajo de deduplicación: 65 IDs de R5 ya tienen al menos un antecedente exacto por ID y tres coincidencias E1 de R4 pueden reutilizarse con sus locators. Quedan 380 IDs R5 sin citante-ID exacto previo; el cruce no decide su elegibilidad. Dentro del bloque titular de 373, 66 son propuestas E1 aún no oficiales, una E1 es reutilizada, 29 requieren resumen por posible mecanismo y 277 siguen ambiguas. Las propuestas P/ambiguas precisan evidencia de resumen o texto; las propuestas E1 requieren la adjudicación prevista por E-05. No se declara saturación ni cierre de la ronda de citas.

Reproducción desde la raíz:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221
python3 -B "$p/reconstruir_cruce_r5_corregido.py"
python3 -B "$p/verificar_cruce_r5_corregido.py"
```

La reconstrucción se ejecutó dos veces; CSV, inventario y JSON dieron bytes idénticos. El verificador es de solo lectura y detecta omisión, duplicidad y alteración de clase; incluye un negativo donde el candidato solo coincide con una semilla, prueba el esquema R2, verifica las 464 aristas y los tres casos R4, sin DOI para W7130622159. También pasan `verificar_r5.py` y `verificar_titular_integral_r5.py`. Las entradas `cribado-r5.csv`, `disposicion-editorial-r5.csv` y `evaluacion-titular-integral-r5.csv` conservan sus SHA-256 originales.


## Disponibilidad de resúmenes y textos archivados · 2026-12-21

Inventarié en modo offline los recibos y decisiones R5, el enriquecimiento R4, exportaciones de metadatos versionadas y referencias locales. El [inventario por ID](inventario-evidencia-textual-r5.csv) mantiene la identidad OpenAlex como clave y usa DOI normalizado como corroboración; una coincidencia DOI no fusiona versiones. Cada fila enlaza sus apariciones R5 reales por semilla/página/ordinal, antecedentes R1–R4, metadatos exactos y el dato concreto que falta.

El denominador editorial es de **383 IDs**. Tres obras son exactas y reutilizables desde R4 (W7130622159, W7138059259, W7155166244; las tres tienen E1 titular histórico, W7130622159 sin DOI). Una vez separadas quedan **380 IDs únicas**: 29 `P_TITULAR_A_RESUMEN`, 8 `MECANISMO_TECNICO_POTENCIAL`, 277 ambiguas y 66 propuestas E1. El cribado R5 de origen contiene además 464 apariciones/445 IDs: **62 IDs en 67 apariciones están etiquetados D titular y fuera de la matriz editorial de 383**. [D-fuera-universo-editorial-r5.csv](D-fuera-universo-editorial-r5.csv) conserva sus IDs, razones originales y localizadores; no los suma al saldo ni vuelve a evaluar títulos. Así, 397 apariciones dentro de los 383 candidatos más 67 D externos reconcilian las 464 apariciones.

En los archivos locales no se identificó por ID un resumen textual para ninguno de los 383 IDs ni texto completo candidato. Los recibos R5 guardan metadatos, no resúmenes. Los lotes de enriquecimiento R4 registran disponibilidad, número de palabras y hash de 110 resúmenes, pero no el contenido; ninguno de sus IDs coincide con estos candidatos. Ocho registros primarios locales son solo metadatos; una mención bibliográfica (W2252710622, `SRC-0007_gufo.ttl`) tampoco proporciona texto. Las 16 coincidencias del cruce de cobertura/identidad no son resúmenes. Por tanto, este corte no permite confirmar mecanismo ni tomar decisiones de inclusión: conserva propuestas, etiquetas históricas y límites.

El siguiente avance editorial requiere incorporar un resumen textual identificable por versión para los 29 P y los 8 mecanismos potenciales; cuando no baste para distinguir mecanismo formal de mención contextual, se necesita texto de esa edición con página/sección. Los 277 ambiguos requieren al menos resumen; los 66 E1 propuestas requieren adjudicación conforme a E-05 y la selección oficial, con evidencia textual si el resumen contradice el título. Aparte, una ronda de citas entrantes completa sigue condicionada a sus recibos/cribados faltantes; este inventario offline no satisface la parada E-05 ni acredita saturación.

La captura tiene 464 apariciones: 13 semillas se agotaron en una página y 2 en dos (17 páginas). La reproducción del inventario no hace llamadas de red:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221
python3 -B "$p/inventariar_evidencia_textual_r5.py"
python3 -B "$p/verificar_evidencia_textual_r5.py"
```

El generador se ejecutó dos veces y los tres productos fueron byte por byte idénticos. El verificador read-only comprueba los 383 IDs/397 locators editoriales, 62 IDs D/67 locators externos, 464 apariciones/445 IDs de captura, los tres exactos previos, denominadores, etiquetas, locators contra los recibos y hashes de insumos. Los negativos detectan omisión, duplicación y evidencia textual alterada.

**Discrepancia heredada R2:** el `SHA256SUMS` histórico nombra para su README `f2854bb9cba8a6874e2471288d6b3c6b202f2bc77f0ae7a05611bc310d0a1601`, mientras el README archivado en este checkout calcula `b80f38843a99415d04b9cff4982689cd3d681b4dc5e818ba8fbba11f440b8f93`. No afecta las comprobaciones de identidad/texto de este bloque; queda reportada sin cambiar ese manifiesto.


## Adjudicación E1 de etapa 1 y priorización de mecanismos · 2026-12-21

Apliqué el texto operativo literal de E-05, `protocolo-investigacion.md` §§89–100. E1 puede decidirse por título/metadatos cuando el título identifica de forma inequívoca un objeto ajeno; ante duda se conserva P para resumen/texto. E2 no se asigna por título: requiere inspeccionar estructura conceptual. E-08 de `enmiendas.md` §15 sigue como propuesta pendiente y no cambia este umbral. La matriz anterior y el cribado `cribado-r5.csv` quedan byte por byte intactos; esta es una decisión aditiva de etapa 1, no una modificación de la selección oficial ni una inclusión.

Revisé las **66 propuestas E1** en `adjudicacion-e1-titular-e05-r5.csv`, vinculando cada ID al título, DOI cuando consta, autor/año, aparición por semilla/página/ordinal, decisión histórica y causa. **60** satisfacen E1 titular con el objeto ajeno explícito; **6 quedan P** porque sus títulos permiten una relación/colectivo/función transferible y E-05 manda resolver la duda con resumen o texto: W3183471112, W4411614679, W4413680168, W4415369499, W7167806904 y W7197011458. No asigné E2 ni I. Los siete restantes que se ven parecidos a contexto social/cultural no se resuelven por una palabra: el criterio se aplicó al objeto concreto del título y a la posibilidad de estructura formal, no a una lista léxica.

La [lista ordenada de 37 mecanismos](prioridad-37-mecanismos-r5.csv) une exactamente los 29 P titulares y 8 mecanismos técnicos previos; preserva los 31 DOI disponibles y deja los seis restantes vacíos cuando el registro no los confirma. Ordena primero 18 candidatos de impacto directo en identidad/tipos de party, relaciones organizacionales, asignación o responsabilidad; otros 19 son contexto, comparadores o posibles solapamientos y no son requisito de obtener todos antes del contraste. El capítulo y artículo con el mismo título sobre actualización de role mining (W4246608295 y W2606728753) tienen DOI distintos: se mantienen separados y se verifica por resumen si son redundantes conceptualmente. Ningún registro se fusiona por familia temática.

Para esos 37, la pieza mínima inicial es un resumen textual de la edición identificada; solo si ese resumen sostiene un mecanismo que podría entrar al modelo se requiere texto completo con el pasaje/localizador. Cada fila indica el mecanismo, la distinción que podría cambiar y el límite de transferencia. No se requieren 37 PDFs por anticipado. Los 277 títulos ambiguos siguen siendo una cola por obra, no una orden de conseguir 277 PDFs; los 62 IDs D externos al universo editorial no son documentos pendientes. Los seis P retenidos tampoco se convierten en una nueva lista de inclusiones.

### Puertas de cierre y bloques siguientes

- **Cobertura:** la recuperación E-05 está conciliada en **22/22 celdas** en `main`; el corte operativo es 26 páginas y 2.241 apariciones, con 1.915 claves de deduplicación (no obras). Se conserva Crossref-03 p2 **7/100** como cifra histórica y **11/100** como sensibilidad de una relectura uniforme; las 300 filas de p3–p5 son excedente condicional. Con p2=11 se alcanza el tope de 500, no agotamiento. Ninguno de esos escenarios requiere página adicional; conservar ambos y su distinción, no sustituir recibos.
- **Selección:** `piloto.csv` conserva las 30 I oficiales sin cambios. En R5, 60 nuevas E1 aditivas y 6 P ante duda se separan de los 29 P, 8 mecanismos y 277 ambiguos; 3 identidades E1 de R4 se reutilizan. La etapa de texto debe dejar para cada caso una disposición, evidencia textual con pasaje cuando corresponda o estado A/L explícito. Las propuestas de inclusión requieren texto completo y localizador; no hace falta que todos los P se vuelvan I ni que los 25 pendientes de R4 se conviertan en inclusiones. La segunda revisión de dudas y cada décimo por orden de ingreso prevista en E-05 se registra con discrepancias y pasaje; E-06 sobre segunda persona sigue pendiente de ratificación.
- **Citas:** los 15 recibos R5 HTTP 200 cubren exactamente las **15 I que la matriz preintegración enumeraba sin recibo**; junto con las 15 ya cubiertas, hay recibo de semilla para **30/30 I**. Son 17 páginas/464 apariciones; los verificadores de R5 preservan las decisiones titulares. Esto cierra el faltante de recibos, pero no la ronda. E-05 §106 requiere revisar referencias y citas entrantes de cada texto elegible, registrar pares dirigidos y repetir sobre nuevas incorporaciones hasta una ronda completa sin obras elegibles nuevas.

Microbloques: (1) obtener resúmenes de las 18 prioridades directas; decidir individualmente si ameritan full text; (2) resolver seis P conservados por duda mediante resumen de edición exacta; (3) cotejar por resumen los 19 comparadores/contextos y solo adquirir texto para un mecanismo no duplicado que pueda cambiar el modelo; (4) ordenar los 277 ambiguos por resumen/identidad, reteniendo A cuando no haya acceso y sin solicitar PDFs en masa; (5) una vez fijada selección, terminar las bibliografías salientes de las nuevas obras elegibles y ejecutar citas entrantes solo para las seeds nuevas; no repetir las 15 consultas R5 ni las seis bibliografías ya cotejadas.

Reproducción desde la raíz:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221
python3 -B "$p/consolidar_adjudicacion_r5.py"
python3 -B "$p/verificar_adjudicacion_prioridad_r5.py"
```

El generador conserva insumos; el verificador es read-only y comprueba 66 identidades, 60 E1/6 P, 37 IDs exactos (29+8), DOI y localizadores, 30/30 semillas y los 17 HTTP 200. Negativos detectan omisión, duplicidad, etiqueta improcedente e identidad repetida. El JSON fija hashes de las fuentes históricas y de los 17 recibos usados.
