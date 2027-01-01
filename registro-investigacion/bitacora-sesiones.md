# Bitácora de sesiones

## PR-10 · OFBiz · relación sintética y lectura tras reinicio · 31-12-2026 UTC

[Expediente](replicacion/29-ofbiz-relacion-vigente-reinicio-20261231/README.md). Se verificó una llamada a `createUpdatePartyRelationshipAndRoles` con HTTP 200 / `success` y una fila igual antes/después, con `fromDate` original pese a un parámetro de inicio distinto. Después de un reinicio del contenedor de prueba, una lectura GET, sin repetir la actualización, halló la misma fila; al momento de esa lectura el reloj ya había superado `thruDate`, por lo que se registra persistencia de la fila y no vigencia actual. El par negativo continuó vacío. #462 documenta el mismo servicio con una relación vencida y dos filas; #461 documenta otra llamada (`updatePartyRelationship`). Los resultados no son una comparación pareada ni una regla universal. Sin cambio de E-05 ni de cobertura global; #29 sigue abierta.

### 30-12-2026 · E-05 · propuesta I parcial de W41333509

César Benjamín · Se prepara para revisión una I parcial de etapa 2 para Johannes de Jong, *A Method for Enterprise Ontology based Design of Enterprise Information Systems*, tesis doctoral de TU Delft (2013), DOI 10.4233/uuid:66c177e8-9da2-407a-83b4-fa80789a676e. Dos lecturas concordantes se limitan a §4.5.1 y tabla 4.1, pp. impresas 68–69, y §5, pp. 79–80. La comparación se restringe a diseño, asignación de sujetos/agentes a `actor roles`, ejecución operacional, delegación y responsabilidad conceptual. Fecha UTC de consulta analítica: 2026-12-30. No se divulgan datos de custodia. La etapa 1 permanece P; la etapa 2 se propone como I parcial, sin identidad persistente, continuidad, autoridad jurídica, mandato ni acto real. `SRC-0476` es provisional; reserva en [#76, comentario 8239844753](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8239844753).

### 01-01-2027 UTC · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · F-0001 · Testigos finitos locales · PR #464

El [expediente](replicacion/f0001-pro-pso-testigos-locales-20261229/README.md) registra un control reproducible de restricciones seleccionadas en PRO 1.6.3 y PSO 1.8.3. Los casos muestran que, con los mismos atributos, los nombres de `RoleInTime` admiten interpretaciones co-denotantes o distintas; en PSO se representa adquisición y pérdida sin orden ni sucesor impuesto por el fragmento. Pasaron los cuatro controles negativos especificados. Es una prueba acotada de testigos finitos: no se usó razonador, no se resolvieron importaciones ni se estableció consistencia OWL global; ese análisis queda pendiente. F-0001 sigue provisional y E-05 no cambia. El seguimiento está en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [PR #464](https://github.com/xiidigital/PartyRole-Spec/pull/464).

## PR-10 · Runtime OFBiz C1/C2 · PR #461 · 28-12-2026 UTC

[Expediente y trazas saneadas](replicacion/29-ofbiz-c1c2-runtime-20261228/README.md): 18 llamadas del dispatcher real sobre fixture sintético (17 `success`, una excepción de actualización C1); seis lecturas previas al reinicio y doce lecturas de solo lectura en una nueva serie tras reabrir el mismo contenedor. El expediente separa la captura postreinicio nueva del resumen inicial cuyos HTML no se preservaron, conserva entradas completas, salidas saneadas, filas y hashes de 36 fuentes HTML. Verificador reproducible: 1/0/1 intervalos C→D y 1/1/1 control E→F. Contenedor detenido con volúmenes intactos; cobertura global #29 sigue 0/6 pendiente de revisión, sin cambio E-05 ni de los recuentos científicos. Esta entrada corresponde al runtime de #461; el ensayo discriminante separado de [#462](https://github.com/xiidigital/PartyRole-Spec/pull/462) se registra al final de esta bitácora.

## 2026-12-30 (CDMX) · W2288284502 · lectura localizada de tesis
[Expediente](replicacion/fase-1-roles/e05-w2288284502-20261230/README.md): cotejo de la manifestación institucional de capítulo 2, ocho páginas físicas, con dos lecturas concordantes. §2.2, p. 10 impresa, sustenta una I parcial de etapa 2; P de etapa 1 se conserva. El PDF queda en almacenamiento local privado y no se incorpora por la restricción de uso comunicada. Reserva SRC-0453 en [#76, comentario 8205862125](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8205862125); revisión exacta pendiente. Sin cambios integrados a 815/2.346 ni a 1.531 P/A.

## E-05 · tres disposiciones puntuales · 30-12-2026
[Expediente](replicacion/fase-1-roles/e05-tres-dictamenes-w185-w300-w201981-20261230/README.md): se proponen I parcial de etapa 2 para W1853045484, conservando P en etapa 1, y E1 de etapa 1 para W3008751917 y W2019818855. El paquete no incorpora PDF, abstracts literales, datos de adquisición ni respuestas crudas. Proyección acumulada tras #474: 863/2.346, 1.483 P/A (1.472 P + 11 A), 333 I globales, 947 filas piloto y 453 fuentes; main sigue 815/2.346. Revisión exacta pendiente; no integrada.

## E-05 · lote textual y cruce bibliográfico · 30-12-2026
[Expediente](replicacion/fase-1-roles/e05-i-parciales-manifestaciones-20261230/README.md): sobre el predecesor acumulado #471 se proponen 13 I parciales de etapa 2 y una E2 limitada a JADEL; las catorce conservan P de etapa 1. Se reutilizan cotejos y localizadores archivados, incluidos los anclajes de la segunda lectura de JADEL y el cruce bibliográfico de W7148305360. Se mantienen separados los dos DOI, sin equivalencia binaria; no se incorpora el PDF. W41333509 y W7143260395 permanecen P. Proyección acumulada condicionada tras #472: 860/2.346 (301 I, 501 E1, 43 E2 y 15 D), 1.486 P/A (1.475 P + 11 A), 332 I globales, 944 filas de piloto y 452 fuentes; no integrada.

## E-05 · Conciliación administrativa del saldo 1.531 · 27-12-2026 CDMX

[Expediente](replicacion/fase-1-roles/e05-conciliacion-administrativa-saldo1531-20261228/README.md): Sobre #458 y la proyección #447 actualizada por tres I, concilié 35 claves únicas previamente sin cierre administrativo heredado: 10 rutas literales con impedimento/no reconsulta y 25 gestiones sin URL solicitada literalmente acreditada. De 1.135 NO_CIERRE_ACCESO, 142 reservas no exportadas, 351 de 993 restantes con antecedentes, 35 positivos; otras 958 no certifican cierre nuevo. Proyección administrativa aditiva: 360 heredados +35 (10 rutas/25 gestiones) =395, 1.100 sin esta conciliación, 25 otros límites y 11 A. No nuevas solicitudes ni resolución científica; 815/2.346 definitivas, 1.531 P/A, 314 I globales, 430 fuentes, 898 piloto, 297/314 recibos y 298/314 listas. Fase abierta.

## RM-ODP · Fundamentos y arquitectura · 27-12-2026 CDMX

[Expediente](replicacion/fase-1-roles/contraste-normativo-rm-odp-x902-x903-20261228/README.md): X.902 (10/2009, ISO/IEC 10746-2:2010) y X.903 (10/2009; fichas ISO :2009, encabezado PDF :2010) son antecedentes normativos de X.911/X.906: separan objeto persistente, rol, relación contextual, establecimiento/terminación y correspondencias de vistas. No resuelven por sí solos identidad de adscripción ni acreditan mandato, ejercicio o H-11. Catálogo +2 complementarias (430); 815/2.346 decisiones fijas, 1.531 P/A, 314 I globales, 898 piloto, 297/314 recibos y 298/314 listas, sin cambios de selección. Fase abierta.

## 2026-12-27 (CDMX) · Actualización del corte parcial

[Expediente](corte-parcial-v2/README.md): Actualización aditiva #430→#456: 24 dictámenes posteriores, 18 fijos (16 I y 2 E1), 6 I externas. 815/2.346 definitivas fijas (34,74 %), 1.531 P/A, 314 I globales, 428 fuentes, 898 filas piloto, 297/314 recibos y 298/314 listas. Matriz de 22 mecanismos, cuatro negativos y 2 normas complementarias separadas. Fase abierta; no saturación ni revisión exhaustiva. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Contraste UML y frontera de #455

[Norma](replicacion/fase-1-roles/contraste-normativo-itu-x906-20261228/README.md) · [Frontera](replicacion/fase-1-roles/e05-frontera-455-13-20261228/README.md): X.906 (10/2014) idéntica ISO/IEC 19793:2015, representación UML de X.911, referencia 5 SRC-0217, ejemplo informativo distingue pedido, delegación, entrega y confirmación; no H-11 ni identidad de episodio. Frontera #455: 21 contrapartes, 8 históricos, 13 títulos exactos, tres reservas, dos RFC, dos prioridades, seis otras; cuatro gestiones P, una copia autoral privada. Si se integra: catálogo 428, piloto898, 314 I globales, 297/314 recibos y 298/314 listas, 815/2.346 fijas y 1.531 P/A intactas, fase abierta. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Contraste normativo, citas y seis gestiones

[Norma](replicacion/fase-1-roles/contraste-normativo-itu-x911-20261228/README.md) · [Citas](replicacion/fase-1-roles/e05-citas-propias-w4407248674-20261228/README.md) · [Gestiones](replicacion/fase-1-roles/e05-gestiones-seis-454-20261228/README.md): Contraste primario ITU-T X.911 (09/2014) idéntica ISO/IEC 15414:2015, seis ejes conceptuales, antecedente de W440 y SRC-0217, fuente complementaria fuera E-05; citas propias W440 (17 salientes y cuatro citantes terminales, 21 pares, uno histórico, cero P/A en cruce); seis gestiones posteriores conservan P, diez prioridades secundarias sin gestión. Si se integra: catálogo 427, 297/314 recibos y 298/314 listas; 815/2.346 definitivas fijas, 1.531 P/A y 314 I globales intactas, Fase 1 abierta. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Segunda lectura titular de frontera #452

[Expediente](replicacion/fase-1-roles/e05-segunda-lectura-frontera-452-20261228/README.md): Segunda criba de 979 posibles; unión de 27 prioridades, 11 gestiones, una I parcial externa W4407248674 en manifestación de conferencia delimitada y diez P. Dos originales en privado, sin extrapolar VOR, ODP-EL atribuido al estándar. Si se integra: 314 I globales, 898 filas piloto, 426 fuentes, 815/2.346 definitivas fijas (34,74 %), 1.531 P/A, 296/314 recibos y 297/314 listas; fase abierta. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Citas propias de #452

[Expediente](replicacion/fase-1-roles/e05-citas-propias-dos-452-20261228/README.md): Dos listas, dos recibos entrantes terminales, 42 salientes, un citante, 43 pares; dos coincidencias exactas en subconjunto de 25.846 y un P fijo W2071644147 con cierre histórico, no reabrir. Si se integra: 296/313 recibos y 297/313 listas; sin cambio de 815/2.346 ni 1.531 P/A, Fase 1 abierta. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Frontera de citas de #451

[Expediente](replicacion/fase-1-roles/e05-frontera-451-1573-20261228/README.md): 1.573 contrapartes fuera del subconjunto histórico y exclusiones explícitas, 1.572 metadatos mínimos, cuatro prioridades titulares; dos I parciales externas con doble lectura y custodia privada y dos P. Sin reintento ni ampliación de cohorte. Si se integra: 313 I globales, 897 filas piloto, 425 fuentes; 815/2.346 definitivas (34,74 %), 1.531 P/A. Recibos/listas propias 294/313 y 295/313 hasta nuevas capturas; Fase 1 abierta, sin prueba de saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Citas propias W2799899844

[Expediente](replicacion/fase-1-roles/e05-citas-propias-w2799899844-20261228/README.md): 17 solicitudes en cuota gratuita, 154 salientes, 1.478 citantes en 15 páginas, 1.632 pares, cinco coincidencias históricas. Cruce 25 P de 1.531 pendientes con restricciones históricas. Cobertura propuesta 294/311 y 295/311, sin cambio de 815 definitivas ni maestros. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · W2799899844, contraste de organización multiagente

[Expediente](replicacion/fase-1-roles/e05-w2799899844-20261228/README.md): cruce de #449 con saldo fijo, tres P, dos no reabiertas y una copia de autor por ruta distinta. Doble lectura §V-F pp.13–15, I parcial secundaria, original privado. 815/2.346 si se integra; sin saturación ni cambio de aristas. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Citas propias de #448

[Expediente](replicacion/fase-1-roles/e05-citas-propias-dos-448-20261228/README.md): cinco solicitudes cuota gratuita para dos IDs exactos, 59 salientes y 16 entrantes, 75 pares distintos y cuatro coincidencias. Cobertura propuesta 293/310 recibos y 294/310 listas; 17/16 reservas históricas sin reintento. 814 decisiones fijas, sin cambios de maestros. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Resultados textuales y administrativos de 17 gestiones

[Expediente](replicacion/fase-1-roles/e05-resultados-17-dos-fijas-20261228/README.md): dos I fijas por doble lectura, W4389000967 (custodia histórica, copia de taller) y W2282664606 (coautor, DOI impreso). 15 P, incluidas dos reservas de manifestación y vías terminales; no repetir. Se registra el antecedente omitido corregido en #447. Si se integra: 814 definitivas/1.532 pendientes, 310 I globales. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Conciliación de 1.534 pendientes y antecedentes

[Expediente](replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/README.md): 1.549 menos 15 dictámenes integrados (13 I, 2 E1) verificados en piloto #445. Cruce de 22 registros: 940 referencias, 785 claves; W2145548735 HTTP403/no reintento y W1512603003/W4389000967 custodia previa, entre otros. 17 claves iniciales no operativas; 1.523 P, 11 A. No nuevas consultas en este cruce ni cambio de decisiones. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Citas propias de #445

[Expediente](replicacion/fase-1-roles/e05-citas-propias-tres-445-20261228/README.md): 201 referencias, 56 citantes, 257 pares distintos y cinco coincidencias exactas en 23.896 pares históricos cotejados. Tres W nuevas, seis capturas documentales completas, cuota gratuita verificada; captura privada y proyección mínima sin credencial. Cobertura propuesta 291/308 y 292/308. 812 decisiones fijas; no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Tres inclusiones parciales y una reserva E-05

[Expediente](replicacion/fase-1-roles/e05-compromisos-dos-fijos-20261228/README.md): W2908020756 (tesis, entidades y roles explícitos) y W3013986085 (agrupación y asignación contextual, no aporte independiente de W3138187926), ambas fijas; W2139056146 externa (compromiso, asignación/delegación), W2795096336 P externa. Cuatro originales cotejados, custodia con derechos delimitados. De integrarse: 812 definitivas, 1.534 pendientes; 308 I globales; no se alteran recibos, maestro de aristas ni protocolo. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · E-05 · Citas propias de #443

Consulta dirigida de dos W nuevas I externas con cuota gratuita, ambas listas y recibos terminales completos. [Expediente](replicacion/fase-1-roles/e05-citas-propias-dos-443-20261228/README.md) verifica 44 referencias, 78 citantes, 122 pares distintos y dos coincidencias históricas exactas; no sumar éstas de nuevo ni afirmar novedad global de las restantes. Cobertura propuesta 288/305 entradas, 289/305 listas; selección fija 810/2.346 y 1.536 P/A, 305 I globales. Sin maestro de aristas ni cierre de Fase 1. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · E-05 · Dos contrapartes externas de #442

A partir de las 28 directas, recuperé copias completas autorales de Collins y Ye/Zhang/Sutanto por vías primarias, con doble lectura acotada. [Expediente](replicacion/fase-1-roles/e05-dos-contrapartes-externas-20261228/README.md): dos I parciales externas propuestas, dos fichas SRC-0433/0434, cinco negativos y manifiesto exacto. Preservo versiones, límites conceptuales y originales restringidos fuera de Git. No se añaden identidades al universo fijo; 810/2.346, 1.536 P/A. Si se integra, 305 I globales y citas aún 286/287. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Sin saturación ni cierre de fase.

## 2026-12-27 · E-05 · 1.190 contrapartes #439 y 28 prioridades

Del lote de citas propio de #439, 1.190 W no localizadas en el alcance histórico cotejado. Consulté 12 lotes exactos de metadatos: 1.176 devueltas, 14 ausentes del corpus core; cuatro bloques de 294 asignaron provisionalmente 28 directas, 645 posibles, 119 reservas y 384 ajenas (no E1). De las 28 directas, 16 resúmenes indexados y 12 nulos; cuatro cotejos acotados y huellas verificadas en [expediente](replicacion/fase-1-roles/e05-criba-contrapartes-439-1190-20261227/README.md). Sin resúmenes protegidos en Git, sin consulta temática o reintentos, sin crear nuevas decisiones en piloto. #441 conserva 810/2.346 y 1.536 P/A, 303 I. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). No saturación, Fase 1 abierta.

## 2026-12-27 · E-05 · W83426704 y citas propias OBAA++

Dos frentes independientes sobre #440: [copia autoral W83426704](replicacion/fase-1-roles/e05-w83426704-20261227/README.md) íntegra, doble lectura concordante y propuesta E1 por objeto temático (no falta de acceso); [citas propias W7124211771](replicacion/fase-1-roles/e05-citas-propias-obaapp-20261227/README.md) autenticadas dentro de cuota gratuita, 8 salientes y cero citantes terminales a fecha de corte, un par histórico exacto. Verificadores y siete controles negativos entre ambos expedientes. Proyección condicionada a revisión: 810/2.346 definitivas, 1.536 P/A, 303 I, 286 recibos y 287 listas; no maestro de aristas, sin PDF restringido ni ampliación de cohorte fija. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Fase 1 abierta.

## 2026-12-27 · E-05 · OBAA++ W7124211771

Sobre los datos de #438 preservados en #439, recuperé la copia autoral pública de Case y DeLoach mediante ruta KSU distinta de las actas fallidas; doble lectura concordante. El [expediente](replicacion/fase-1-roles/e05-obaapp-w7124211771-20261227/README.md) delimita la participación simultánea en grupos y la persona de software por contexto, sin inferencia jurídica, identidad persistente ni equivalencia editorial. Propone una I parcial de etapa 2, P etapa 1 y SRC-0431; prueba exacta de adiciones y cinco negativos, incluidos cambios de ambas tablas históricas del candidato, sin incorporar el original restringido. Si se integra, 809 definitivas de 2.346, 1.537 P/A; citas de #439 siguen 285 y 286. [#275](https://github.com/xiidigital/PartyRole-Spec/issues/275). Fase 1 abierta.

## 2026-12-27 · E-05 · Citas propias de diez I

Captura autenticada de OpenAlex, con cuota gratuita comprobada, para diez I de #435/#436 sobre corte #438. Verifiqué 27 respuestas (10 listas y 17 páginas entrantes con total y cursor terminal), 554 referencias, 863 citantes, 1.417 pares distintos. El [expediente](replicacion/fase-1-roles/e05-citas-propias-diez-nuevas-20261227/README.md) coteja 14 insumos Git exactos: 13 pares previos y 1.404 no localizados en ese subconjunto; no se suman éstos como novedad global. Segundo cotejo independiente de listas y terminalidad, tres controles negativos. Cobertura proyectada al corte 302 I: 285 recibos y 286 listas, sin confundir listas impresas. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8131236577). No nuevos dictámenes, sin cambios de catálogo o piloto, Fase 1 abierta.

## 2026-12-27 · E-05 · Diez listas impresas y contraste histórico

Sobre la base integrada #437 (`2679a9af8016ebfc7043cd96bec7af5c5638cd90`) cotejé 903 entradas de diez listas impresas (94 + 288 + 521, excluidos dos controles entrantes). El [expediente y verificador](replicacion/fase-1-roles/e05-referencias-impresas-diez-20261227/README.md) distinguen la posición local impresa de los ordinales del índice y verifican siete observaciones dirigidas históricas en R6/G3 que no se recuentan; cuatro destinos constan por W/DOI en el cruce R6, sin el par dirigido correspondiente en sus 1.497 filas. Las otras entradas no acreditan aristas nuevas. No hay nuevas altas de dictámenes, aristas o recibos; se conservan el piloto y el catálogo. [Resultado publicado en #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8129617555). Fase 1 abierta, sin saturación.

## 2026-12-27 · E-05 · diez cotejos textuales y límites de versión

Sobre la base integrada #435 se cotejaron diez identidades fijas del saldo con lecturas independientes concordantes (tres para SRC-007 y dos para las demás). Se proponen nueve I parciales y una E1 de etapa 2; las diez conservan P en etapa 1. La identidad SRC-007 de Seabright–Kurke se vincula a W1997077913 por ancla histórica y se distingue de SRC-0007. Tuomela conserva la clave SRC-S-1071, vinculada a W4213418540 por el registro existente. La propuesta proyecta 808 decisiones definitivas, 1.538 P/A, 885 filas de piloto, 302 I, 47 E1 y 413 fuentes, con el denominador fijo en 2.346. No se distribuyen PDF ni texto de abstract. La nota de Dranseika SRC-S-0707 conserva P/P y registra solo la huella del PDF, sin nueva fila ni adjudicación. No se añaden recibos ni se recalcula su cobertura; no hay cambio de criterio, E-06/E-08 o fase. [Expediente y verificador](replicacion/fase-1-roles/e05-diez-cotejos-textuales-20261227/README.md). La propuesta queda sujeta a revisión exacta.


## 2026-12-26 · F-0001 · contraste de las 139 I residuales

Sobre main `3e471356f3840765fb40b3f8fbabc4f1097e3ae8` cotejé las claves I posteriores a PR-04 que no estaban en la adenda #354. La partición es 198 I actuales = 7 del corte PR-04 + 52 de #354 + 139 residuales únicas, sin solapamientos. Verifiqué 139 anclas físicas hacia `piloto.csv` y 139 notas de etapa 2 presentes; las fechas de las filas son 1 (13-dic), 23 (20-dic), 45 (22-dic), 7 (23-dic) y 63 (24-dic). La síntesis agrupa mecanismos de unidad, asignación/norma, capacidad/participación y correspondencia/versiones, con contraejemplos y límites. Reutiliza los expedientes integrados; no incorpora nuevas lecturas o accesos, nuevas decisiones ni binarios. La adenda deja F-0001 provisional y no modifica piloto o catálogo.

## 2026-12-26 · E-05 · auditoría de las doce A activas

Sobre la base integrada f2e7396f408e0b21a9d317415b1c2c944e007bcf concilié las doce filas A del piloto contra el cierre histórico de fase 0, el expediente de ambigüedades, los pases y los registros existentes de #79 y #131. La segunda lectura de la copia privada exacta de Trubina confirma un contraste parcial entre contexto urbano, potencialidad y elección de roles en pp. 112–114; no documenta asignación ni ejercicio. Se propone corregir su fila P/A a P/I parcial. Las otras once permanecen A porque el cuerpo exacto o la edición objetivo no está cotejado. No se hicieron consultas ni descargas, no se publicó el original y no se atribuyeron licencias de redistribución. El candidato conserva 727 filas y proyecta 676/2.346 decisiones definitivas, 1.670 pendientes, 198 I y 11 A. La cobertura base de recibos 178/197 se mantiene como corte observado; la nueva I no tiene recibo terminal propio archivado. La [auditoría](replicacion/fase-1-roles/auditoria-12-a-activas-20261226/README.md) y el [verificador](replicacion/fase-1-roles/auditoria-12-a-activas-20261226/verificar.py) preservan la diferencia entre evidencia, decisión y gestión de acceso. La fase 1 sigue abierta.

## 2026-12-26 · PR-03 · conciliación acumulativa de salientes

Desde `main` `b2e7535e970692037967926ed1afe8dd5358e745` se añadió `02-bibliografia/conciliacion-salientes-pr03-20261226.md`, una conciliación documental de las 15 menciones y 14 obras delimitadas por el corte histórico de #207. La tabla conserva las claves M/O y separa ocho obras A, dos B, dos C y dos D; el control incluido devuelve 8/8, 2/2, 2/2, 2/3 y total 14/15. Se precisó que ONLY/PARTHOOD en Barton aplica a disposiciones de una sola vía, no a la identidad universal de parties, roles o asignaciones; los pasajes M03/M15 quedan exploratorios frente a una copia local reproducible y sus huellas posteriores no acreditan la primera lectura. No se amplió el rastreo ni se alteraron #207, E-05, el piloto, fuentes o decisiones. La revisión exacta inicial de #349 señaló que faltaban enlaces en `STATUS.md` y esta bitácora; se corrigieron ambos registros y el índice en el head `b38dc1de8c2fa45e7f4106adae7bb3d68c155cf9`. #349 pasó la revisión exacta limpia y se integró en `main` `5a12ad6571f9b8c6ed0ce805168c095a65fb5436`, árbol `b49c061cd53776f348d66faae7fc09b1b64ca61d`. #3 y F-0001 permanecen abiertos.

## 2026-12-26 · ADMIN · 56 gestiones de acceso integradas en #348

El PR #348 se integró en `main` `b2e7535e970692037967926ed1afe8dd5358e745` tras revisión exacta limpia. El paquete contiene 56 gestiones documentales terminales delimitadas (22 NO_ASIGNABLE y 34 OTRAS), todas con P científico; excluye SRC-S-0801 porque la ruta de 2012 no acredita la obra de 1978. La categoría ADMIN acumulada pasa de 322 a 378. No cambia la selección: 675/2.346 definitivas y 1.671 pendientes. El saldo de trabajo es 828 MATRIZ, 285 NO_ASIGNABLE, 378 ADMIN, 118 OTRAS, 50 ASIGNABLE_SIN_MATRIZ y 12 A. No se convierte la gestión de acceso en exclusión.

## 2026-12-26 · E-05 · dos recibos propios exactos y cruce saliente

Desde `main` `c41b0962f29e874e1c3c226b6d442ee4cdcca491` se preservaron, sin repetir llamadas, las dos respuestas terminales HTTP 200 de W4283322020 y W4414847913: siete y cuatro pares exactos, con cuerpos, filtros internos, manifiesto, tablas derivadas y SHA-256 reproducibles. La cobertura propia pasa de 176/195 a 178/197; quedan 19 identidades sin recibo terminal. El cruce de las referencias de SRC-0311 contra el inventario R6 conserva siete P/P sin añadir decisiones. W7166687330 permanece P contextual: el cotejo textual previo se documenta en #131, pero no hay segunda lectura independiente ni copia recuperada en el checkout actual; no se reintentó descarga. Piloto y fuentes siguen en 727 y 295 filas, respectivamente; selección 675/2.346 definitiva, 1.671 pendientes. [Paquete y verificador](replicacion/fase-1-roles/recibos-propios-w428332-w441484-20261226/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8089273015). La fase 1 continúa abierta.

## 2026-12-25 · E-05 · lote MATRIZ de 16 decisiones en preparación

Partiendo del `main` integrado `c50e5d4ef3aafe07570e967e844a1cc33e988a97` (#337), se preparó un paquete reproducible con 16 decisiones de etapa 2 sustentadas por segundas lecturas documentadas en #131: 15 I parciales y una E2; todas conservan P en etapa 1. W4381888725 cambia A→I en su fila existente; 15 claves nuevas se añaden una sola vez. El candidato queda en 723 filas, 289 fuentes, 193 I, 17 E2, 12 A y 671/2.346 decisiones históricas (1.675 pendientes). Dos PDFs CC BY 4.0 explícitos se incorporan sin modificar; otros originales permanecen privados. No se añadieron citas ni se emitió una conclusión de saturación. SRC-S-0234 continúa P fuera del delta; su edición digital y la diferencia de rango impreso requieren verificación de integridad ya identificada. Estado del paquete: local, pendiente de revisión remota exacta; la fase 1 continúa abierta.


## 2026-12-25 · E-05 · ocho cotejos y preflight de identidad/custodia

Sobre main 2589e10ac378928a3b7af46f0e400f1067624518 (#336 integrado), el piloto mantiene 701 filas, 266 fuentes y 172 I; la cohorte histórica contiene 648 decisiones definitivas de 2.346 y 1.698 pendientes. #336 solo incorporó tres artefactos del contraste S-0274; #151 sigue abierto porque faltan originales y no se demostró I01/I02.

Se cotejaron ocho ediciones completas ya conservadas en custodia privada. El paquete local propone seis I parciales y una E2 en etapa 2; siete filas permanecen P en etapa 1. SRC-S-0234 se retira de las decisiones del delta y permanece P por discrepancia de paginación no conciliada: 17 páginas físicas, encabezado 45–62 y última página visible 61. Las otras claves son W1120277747, SRC-S-0262/W1615678625, SRC-S-0107/W1780129034, SRC-059/W1972567977, W3111298435, SRC-S-0198 y SRC-S-0881/W1996579183. Los localizadores, versiones y límites constan por fila en el expediente. Tres ediciones CC BY-NC/ND están materializadas localmente en `ref/pub/`, excluidas de Git y sin redistribuir; un verificador local las coteja con la custodia privada sin imprimir huellas. Los originales privados restantes y sus huellas de custodia no se publican. Proyección del delta revisado: 708 filas de piloto, 273 fuentes, 178 I, 16 E2 y 655/2346 decisiones históricas (1691 pendientes).

El preflight exacto contra el piloto, el catálogo y el saldo distingue claves, alias W y DOI. W3111298435 y SRC-S-0198 no tienen fila ni DOI coincidente en la base y se proponen una sola vez; el manuscrito de SRC-S-0198 no se equipara al VOR ligado por DOI. W2040003745 no tiene copia exacta encontrada y sigue P. SRC-S-0196 continúa P por versión; SRC-S-0246/W4406978847, SRC-S-0879 y SRC-S-0799 no se incorporan sin custodia exacta materializada. W4381888725 sigue en su fila histórica P/A; no se crea un duplicado y cualquier transición futura deberá modificar esa misma fila con evidencia acreditada.

La primera proyección de ocho cotejos (709 filas, 274 fuentes, 178 I y 17 E2) se retiró al detectar la discrepancia de paginación de SRC-S-0234. La propuesta revisada conserva esa identidad P y proyecta 708 filas de piloto, 273 fuentes, 178 I, 16 E2 y 655/2.346 decisiones históricas (1.691 pendientes). La generación preserva los prefijos de piloto, fuentes y referencias; añade preflight, reserva, manifiesto y hashes, con 20 negativos offline. El paquete actualizado está publicado en [PR #337](https://github.com/xiidigital/PartyRole-Spec/pull/337), pendiente de revisión exacta del head corregido. La fase 1 permanece abierta.

## 2026-12-25 · E-05 · comparadores contextuales y participación

Verifiqué #333 en `main` `522bd9ef8f81c14e90af7e68a568ff76642e3ab2`: merge con padres `2344b27e` y `d37133a6`, revisión exacta limpia y árbol `92e27f480369361248dfe2ba4c3733d38f457440`. El corte integrado tiene 700 filas de piloto, 265 fuentes, 171 I, 647/2.346 decisiones definitivas, 1.699 pendientes y recibos 164/171. La primera versión de #334 propuso cinco I parciales y dos E2. La revisión encontró que tres textos públicos citados no estaban preservados en `ref/pub/`; una búsqueda exacta en Library tampoco encontró esas copias. Para cumplir AGENTS.md, SRC-S-0262, SRC-059 y SRC-035 se retienen como P de etapa 2 hasta preservar las ediciones exactas. Se mantienen cuatro decisiones formalizables: I para W2035527853, W1120277747 y SRC-S-0234; E2 para SRC-S-0107. SRC-S-0881 sigue P/A por versión no verificada. El hallazgo también detectó una coma sin entrecomillar en el título de SRC-S-0262; se corrigió y el lector/verificador ahora rechaza filas CSV con celdas sobrantes o faltantes. No se hicieron nuevas búsquedas ni descargas.

El candidato corregido agrega cuatro decisiones (tres I y una E2) y cuatro fichas fuente, preservando por bytes los 700 y 265 registros de la base: 704 filas, 269 fuentes, 174 I, 16 E2 y 651/2.346 decisiones definitivas (1.695 pendientes). El paquete no incorpora filas definitivas para las tres fuentes pendientes de preservación ni para SRC-S-0881. Se añadieron generador, manifest, hashes y once negativos offline; las pruebas cubren CSV con columnas sobrantes/faltantes. [PR #334](https://github.com/xiidigital/PartyRole-Spec/pull/334) está abierto para nueva revisión exacta. Fase 1 sigue abierta y no se declara saturación.

## 2026-12-18 · PR-12 · primera tanda de citas entrantes

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [PR #181](https://github.com/xiidigital/PartyRole-Spec/pull/181) · [paquete, método y límites](replicacion/fase-1-roles/citas-entrantes-r1-20261218/README.md). Se cribó la primera tanda `cites` ya recuperada para cuatro semillas P/I: 167 pares dirigidos corresponden a 163 obras únicas. Etapa 1: 4 D, 12 E1 y 147 P. La salida mantiene la procedencia por par; D conserva sus registros de origen, E1 tiene motivo a nivel de título/metadatos y P queda para seguimiento. Las consultas registradas son de una página por semilla (HTTP 200, corte `to_publication_date:2026-12-12`, `per_page=100`); no se repitieron. Dos corridas del verificador desde árboles limpios produjeron la misma salida byte a byte; `sha256sum -c` y `git diff --check` pasan sobre el contenido versionado. No se consultaron resúmenes ni textos completos, no hay inclusión final y esta tanda no constituye ronda completa, saturación ni decisión E-08. E-05 y sus lotes históricos permanecen intactos.


## 2026-12-18 · PR-12 · segunda tanda de citas entrantes (#184)

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7842355566) · [PR #184](https://github.com/xiidigital/PartyRole-Spec/pull/184) · [paquete R2](replicacion/fase-1-roles/citas-entrantes-r2-20261218/README.md). R2 contiene 467 pares dirigidos/467 IDs de obra; 43 obras coinciden con R1 (#181), 30 prioridades B1 se mantienen separadas y 394 ordinales B2–B8 quedan P=391, E1=3, A=0, D=0. Inclusión formal=0; R1+R2 conserva 634 pares y 587 IDs OpenAlex distintos de citantes; ese conteo no adjudica equivalencia bibliográfica ni de edición. El paquete y sus dos corridas están publicados en el PR, pendiente de revisión independiente. La tanda no acredita ronda completa, agotamiento ni saturación; no cambia E-05, E-06 o E-08.

La navegación se registra en la fila PR-12 de STATUS y del índice, y aquí en un ancla separada de la adenda EDGAR de #175. Una prueba aislada aplicó ambos bloques en los dos órdenes y produjo los mismos contenidos; el `merge-tree` completo de #175 contra main sigue señalando el conflicto preexistente de bitácora por su base antigua/apéndice, ajeno a esta ubicación. No se editó #175 ni se resolvió ese conflicto. Próximo paso: revisión del head de #184; mantener cualquier integración separada hasta reconciliar #175.

**Actualización de integración (2026-12-19).** La condición anterior se conserva como antecedente: se planteó para no pisar la bitácora de #175. El [cotejo contra `main` `11bfe92`](https://github.com/xiidigital/PartyRole-Spec/pull/184#issuecomment-7875127391) no detectó rutas solapadas; el conflicto de #175 corresponde a su propia rama. La [revisión independiente de R2](https://github.com/xiidigital/PartyRole-Spec/pull/184#issuecomment-7875461225) verificó las cuatro observaciones de contenido sin cerrar hilos ni aprobar formalmente el PR. Propongo tratar #175 por separado: cuando #184 salga de borrador y se verifiquen sus requisitos de integración, no usar el conflicto de #175 como condición para integrar R2. Después, verificar #215 desde `main`. No se cambia el estado de ningún PR ni se acredita inclusión, ronda completa o saturación.

## 2026-12-19 · PR-12 · conciliación de citas entrantes R1/R2

Integré [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184) en [`ae8c448`](https://github.com/xiidigital/PartyRole-Spec/commit/ae8c44824aafbe6e9e3bb2115f5ee18156ec0059) por separado de #175. Reproduje [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215) desde una copia que descargó solo `main`; conserva 634 pares dirigidos, 587 IDs OpenAlex distintos y 425 DOI normalizados distintos no vacíos. Dos corridas y tres controles negativos concordaron; [comandos y huellas](replicacion/fase-1-roles/conciliacion-r1-r2-20261219/README.md). Este ensayo no decide inclusión ni demuestra ronda completa o saturación.

## 2026-12-19 · PR-12 · evaluación textual de cinco fichas R2

[#217](https://github.com/xiidigital/PartyRole-Spec/pull/217) recoge la [matriz de calidad](replicacion/fase-1-roles/evaluacion-conjunta-etapa2-calidad-20261219.md) de cinco obras del R2 integrado: cuatro candidatas a contraste textual (Hulstijn, Weigand–Johannesson–Guizzardi, Oruç–Aßmann y Grote), y E-CARGO provisional por versión y cardinalidad. Se conservan los estados históricos de etapa 1 y las reservas de procedencia. No se decide inclusión consolidada ni se acredita ejercicio real, ronda completa o saturación.

## 2026-12-24 · PR-12 · conciliación de la ficha de E-CARGO (R2, ordinal 278)

[#213](https://github.com/xiidigital/PartyRole-Spec/pull/213) conserva el [cotejo](replicacion/fase-1-roles/seguimiento-etapa-2-W4213032647-278.md): confirmé W4213032647, DOI 10.1002/9781119693123.ch4 y P de origen en `screening-batch-06.csv`, blob `a07c2a66310d2dba6f81f5876febb99fd88b086f`, línea 39. La lectura previa de contenido atribuido al autor distingue cualificación, rol potencial/actual, despacho y servicio; versión exacta y discrepancia de cardinalidad siguen pendientes. La ecuación 4.36 no se usa ni se valida. No cambia P histórica ni A por versión del corte #240 ni piloto, no hay consulta adicional ni se conserva un PDF. La revisión identificó §4.1.3 (Agents and Groups), no §4.3.1, para la definición 4.8; se corrigen ambos localizadores en la ficha, sin nueva apertura del texto ni resolver la ecuación o versión.

## 2026-12-18 · PR-12 · corte finito evaluativo propuesto para E-08

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7827482005) · [PR #177](https://github.com/xiidigital/PartyRole-Spec/pull/177) · [paquete reproducible](replicacion/fase-1-roles/corte-propuesto/README.md). Se versionó una clasificación propuesta de las 300 filas ya recuperadas, sin consultas ni cambios en etiquetas/hashes E-05 o estados E-08. Se distinguen filas proveedor y obras; 5 filas/4 obras con lectura técnica previa, 4/3 de antecedentes parciales o dirigidos, 3 filas de dos antecedentes sin contenido cotejado en espera, tres seguimientos preexistentes, dos comparadores formales, un contexto, dos exclusiones con base de contenido y 280 filas ambiguas en el cruce. El mínimo de evaluación es 7 obras/8 filas, no una decisión de corpus. Dos corridas byte a byte idénticas; SHA256SUMS y `git diff --check` pasan. La parada descrita aplica al lote/cadena, no a las once cadenas del protocolo. E-08 sigue propuesta y #3/F-0001, #8 y #29 permanecen pendientes.


## 2026-12-17 · PR-04 · Síntesis RQ-03–RQ-06

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7825730807) · [comentario de alcance](https://github.com/xiidigital/PartyRole-Spec/issues/8#issuecomment-7825742553) · [síntesis](../08-vacios-investigacion/sintesis-pr04-rq03-rq06.md) · corte de evidencia PR-04 `main` `ec0f4defc5d4ab12bf832d63f8583000c099e40a`; árbol reconciliado sobre `main` `80abbc4a4416691a74aa2d94acda817f95d89b1d`.

Se explicita por RQ-03–RQ-06 el aporte y el límite de los artefactos integrados #156 y #167, con referencias a la matriz de semillas, BFO, gUFO y DnS. La decisión acotada es que el ID operativo y el contexto de un registro no deciden la identidad de un particular ontológico; la proyección de #156 muestra pérdida en su fixture, pero deja indeterminado si P2 en dos contextos es el mismo o dos roles BFO. #157 solo corrige trazabilidad. #167 trata ausencia acotada, vacancia declarada y falta de evidencia de ejercicio en un fixture sintético, sin inferir vacancia por ausencia ni conducta real.

No se añadieron fuentes ni se recontó literatura, no se repitieron pruebas y no se afirma una corrida nueva. F-0001 sigue provisional: #3 mantiene el pendiente de reproducibilidad del rastreo/conteos; las lecturas de Turner/Mizoguchi ya se enlazan desde #82/#83. No se cierran #3 ni #8.


### Adenda · corrección de correspondencia RQ/ejes (PR #178)

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7828954637) · [PR #178](https://github.com/xiidigital/PartyRole-Spec/pull/178). Se alinearon las filas de la síntesis con el texto oficial de RQ-03–RQ-06 y se aclaró en la matriz de semillas que identidad, dependencia, realización/participación y contexto/temporalidad son ejes analíticos, no nombres de preguntas. La corrección reorganiza la presentación de evidencia existente; no añade fuentes ni cambia su nivel. Distingue evidencia primaria localizada de fixtures sintéticos (#156/#167) y mantiene indeterminadas la equivalencia entre ontologías, la identidad de P2 y cualquier inferencia de ejercicio a partir de ausencia. #8 permanece abierto; F-0001 permanece provisional bajo #3.

### Adenda · cierre del alcance PR-04 (2026-12-17)

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) se cerró como completado tras integrar [PR #178](https://github.com/xiidigital/PartyRole-Spec/pull/178) en [main](https://github.com/xiidigital/PartyRole-Spec/commit/9aef69249623f756aa7ef22131394b7c43fc5f1e). El contraste localizado comprende BFO SRC-0006 E6.1–E6.4, gUFO SRC-0007 E7.1–E7.3 y DnS E8.1–E8.3; la síntesis distingue formulaciones oficiales RQ-03–RQ-06, ejes analíticos y resultados sintéticos #156/#167. No implica equivalencia global ni conclusión de ejercicio empírico. F-0001 y el rastreo/conteo permanecen provisionales y se continúan únicamente en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3); no se cierra la fase 1 ni se ratifica E-08.

## 2026-12-17 · PR-10: enlace estructural Claim–PractitionerRole

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7824355946) · [PR #174](https://github.com/xiidigital/PartyRole-Spec/pull/174) · [ficha FHIR](../02-bibliografia/fhir.md#claim-y-referencia-a-practitionerrole) · [paquete reproducible](replicacion/29-fhir-claim-practitionerrole/README.md). Cotejo acotado del paquete HL7 FHIR R5 Core 5.0.0, SRC-0119, licencia CC0-1.0. La extracción conserva los elementos pertinentes con huellas de los JSON originales: careTeamSequence → careTeam.sequence → careTeam.provider (targetProfile PractitionerRole) y campos opcionales de PractitionerRole; Claim.use admite claim, preauthorization y predetermination. Dos ejecuciones en copias limpias coincidieron byte a byte con SHA-256 `55429983beea15e07f53c2d2ccc4b135af78957b2967facddeb75771f7032f06`; mutaciones negativas quitando targetProfile y careTeamSequence fallan como se esperaba; SHA256SUMS pasa. El resultado es capacidad de representación, no instancia de Claim ni acto observado. Sin validación completa, integridad referencial o cruce temporal de Claim.item.serviced[x] con PractitionerRole.period. #29 sigue abierto.


## 2026-12-17 · PR-10: enlace entre asignación, autoridad y ejercicio

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7823191660) · [PR #173](https://github.com/xiidigital/PartyRole-Spec/pull/173) · [paquete reproducible](replicacion/29-enlace-asignacion-autoridad-ejercicio/README.md). El contraste reutiliza Open-edi (SRC-0040/SRC-0160/SRC-0168), UBL 2.1 y evidencia ya registrada en #160/#166 y #169. La observación visual de Raskin/Vote 001 remite al comentario #29 7821663387; no se guardan ni se cotejan de nuevo los PDF. Siete casos y trece mutaciones separan selección, rótulo/función declarada, participación, mandato y ejercicio enlazado. Dos corridas en copia limpia comparan byte a byte con run-1/2 y pasan SHA256SUMS. Una mutación negativa de procedencia con manifiesto recalculado falla `--check-references` como se espera. Las salidas sintéticas no verifican fuentes ni conformidad. El P1 de conservación/cotejo reproducible de #169 sigue abierto; #29 no se cierra.


## 2026-12-17 · S-0272 · Cotejo dirigido exploratorio

[#145](https://github.com/xiidigital/PartyRole-Spec/issues/145) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [PR #170](https://github.com/xiidigital/PartyRole-Spec/pull/170) · [registro S-0272](replicacion/fase-1-contrastes/S-0272/README.md) · [cotejo dirigido](replicacion/fase-1-contrastes/S-0272/cotejo-dirigido.md). El visor web público mostró seis páginas del PDF alojado en el directorio académico de un coautor. En las páginas 2–4 del visor se observaron selectivamente §3 tras Fig. 1 y §4/Fig. 2 con dos entradas KUOS en G4/G5 y fechas distintas. El texto diferencia especificación de rol, grupo/contexto, estado organizativo, uso, adquisición y permisos de acceso/compartición; no prueba una asignación empresarial continua, mandato jurídico o ejercicio por virtud del rol. El visor no permitió identificar la versión exacta; no se descargó ni archivó el PDF y no se acreditó permiso de conservación o redistribución. El resumen/metadatos siguen como evidencia confirmatoria; pasajes observados quedan exploratorios, sin SRC. No cambia el cribado, sus conteos ni la parada E-05.

## 2026-12-15 — PR-10: derivación reproducible del SHACL EPCIS

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29). [#116 cerró](https://github.com/xiidigital/PartyRole-Spec/issues/116#issuecomment-7757861900) con el XSD aportado como línea base; seis casos válidos y un rechazo esperado. En [#117](https://github.com/xiidigital/PartyRole-Spec/issues/117), el [derivado completo del SHACL](replicacion/29-epcis-shacl-derivado/README.md) cumplió MetaSHACL y evaluó trece casos sintéticos en dos corridas idénticas: siete conformes y seis no conformes. Las doce expectativas determinadas se cumplieron. El original se conserva intacto y su carga sigue fallando; el resultado no es una corrección de GS1.

## 2026-12-15 — PR-11: alcance separado para la evaluación de especificación abierta

[PR-11 · #119](https://github.com/xiidigital/PartyRole-Spec/issues/119) y [reclamo de coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7752125322). Se delimitó una hipótesis falsable y una secuencia con puertas de evidencia: primero contrastar si estándares existentes preservan las distinciones en escenarios federados; solo si persiste una brecha transversal, comparar vías institucionales mediante fuentes oficiales fechadas. Se registró un resultado negativo válido y se dejó explícito que aún no se ha realizado ninguno de esos contrastes. La enmienda E-07 mantiene esta línea separada de RQ-01–RQ-09, del piloto y de PR-10 · #29. El issue ya estaba en Track en Backlog, sin milestone ni iteración; no se añadieron fechas.

```mermaid
flowchart LR
  T[Contraste técnico separado] --> G{¿Brecha sustentada?}
  G -->|No| N[Sin especificación nueva en el alcance estudiado]
  G -->|Sí| I[Evaluar vía institucional después]
```

## 2026-12-12 — Recuperación documental de PR-01

- Se avanzó desde el `main` más reciente (`1484aac`, «Restaurar nombres canónicos de documentos») tras actualizar la referencia remota y hacer avance rápido de `work`.
- Se consolidó la secuencia histórica de marzo–mayo, julio y noviembre a partir de la nota retrospectiva de la sesión del 2026-12-12, y se separó de las decisiones metodológicas vigentes. Las propuestas anteriores de modelos, componentes, estándares y Arches permanecen como candidatos, no como requisitos.
- Se documentaron procedencia y límites: no están las transcripciones originales ni la especificación de Django de julio; las fuentes SRC-0001–SRC-0003 aún no se han leído críticamente y no verifican por sí mismas las conversaciones.
- Se actualizaron `00-proyecto/antecedentes.md`, `00-proyecto/discusiones-previas.md`, `incidencias/borradores/PR-01-antecedentes.md`, `incidencias/indice.md`, `STATUS.md` y `CHANGELOG.md`.
- **Identidad Git:** `git var` informó un nombre efectivo distinto del nombre del perfil GitHub; el correo efectivo sí coincide con el del perfil. La identidad remota se confirmó por separado. Al no coincidir el nombre de autoría, no se crearon commits ni se hizo push. Pendiente: confirmar que el nombre de Git corresponde al investigador o configurar el `user.name` efectivo con el nombre confirmado.
- **Pendiente de PR-01:** cotejar documentos originales si se recuperan y verificar fuentes primarias de cada estándar o sistema mencionado.

## 2026-12-12 — Inicio documental y búsqueda piloto

- **Trabajo realizado:** revisado repositorio inicial (solo archivo LEEME inicial); creado documento principal del proyecto, instrucciones, estado, hoja de ruta, preguntas RQ, protocolo borrador, registro semilla, BibTeX/CSV, plantilla de ficha, registro de hallazgos y bitácora de búsqueda.
- **Fuentes consultadas:** registros editoriales/institucionales y PDFs primarios localizados para Steimann (2000), Masolo et al. (2004), Toyoshima (2021), Petersen et al. (2008) y Petersen et al. (2015).
- **Hallazgos preliminares:** las fuentes apuntan a concepciones distintas de rol; el SMS y la SLR responden a objetivos diferentes.
- **Decisiones metodológicas:** propuesta secuencial SMS + análisis crítico focalizado + revisión multivocal diferenciada; DSR reservada para una fase posterior.
- **Limitaciones:** textos principales aún no leídos en profundidad; las búsquedas fueron exploratorias; no hubo cribado sistemático ni acceso declarado a bases cerradas.
- **Punto de continuación:** leer fuentes primarias y refinar/congelar protocolo antes del cribado formal; recuperar antecedentes previos de PartyRole.

## 2026-12-12 — Convenciones de idioma y atribución

- **Trabajo realizado:** se tradujeron al español los títulos y encabezados documentales; se documentó la convención lingüística vigente junto con la atribución de toda acción remota a la cuenta del usuario.
- **Decisión:** mantener en inglés solo nombres propios, títulos originales de publicaciones, términos técnicos necesarios, identificadores y nomenclatura de implementación internacional.
- **Pendiente:** revisar nombres de archivo/rutas solo si el usuario también desea traducirlos; por ahora se mantienen como identificadores de organización ya existentes.

## 2026-12-12 — Trazabilidad dinámica mediante issues

- **Trabajo realizado:** `STATUS.md` ahora organiza el trabajo por línea con estado, referencia trazable, fecha, siguiente paso y bloqueo. Se creó `incidencias/indice.md` como índice maestro y borradores locales PR-01–PR-03 para antecedentes, protocolo y teoría de roles.
- **Decisión:** ningún número de issue se inventa. Los borradores se quedan marcados como pendientes hasta confirmar que la publicación se hará bajo la cuenta del usuario.
- **Pendiente:** convertir PR-01–PR-03 en issues remotos y completar la columna de enlaces cuando se confirme su creación; mantener índice y estado sincronizados con comentarios y cambios de estado.

## 2026-12-12 — Consolidación de antecedentes y criterio editorial

- Se incorporaron el planteamiento del problema y un registro de antecedentes de discusión en `00-proyecto/`.
- La consolidación delimita la biblioteca Django como posible aplicación futura y mantiene abierta la necesidad de formular un modelo nuevo.
- Se estableció una voz documental académica y se reformularon la plantilla y los borradores de issues para presentar problemas, bases documentales y resultados esperados, sin listas de cumplimiento.
- PR-01 permanece en curso: el material disponible permitió redactar una primera síntesis, pero la recuperación de conversaciones y documentos anteriores aún no está completa.

La recuperación histórica incorporó conversaciones de marzo–mayo, julio y noviembre de 2026. En ellas aparecen propuestas provisionales de modelos Party, comparaciones de estándares empresariales y una especificación previa para Django. La consulta recuperó síntesis fechadas, no transcripciones completas; por ello, las atribuciones se resumen y las decisiones de diseño se conservan como antecedentes sujetos a cotejo.

## 2026-12-12 — Convención de nombres canónicos

- **Trabajo realizado:** se renombraron los documentos principales a `README.md`, `STATUS.md`, `ROADMAP.md` y `CHANGELOG.md`; se actualizaron sus referencias y se precisó la convención de nombres de archivo, separándola del idioma del contenido.
- **Decisión:** esos nombres se mantienen en inglés por convención del repositorio. La documentación continúa en español.
- **Seguimiento:** PR-09 quedó registrado en el índice; el issue remoto está pendiente de apertura.

## 2026-12-12 — Protocolo y piloto

[PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2). La versión 1.0 fija las reglas del piloto. En el [registro](piloto.csv) pasaron tres títulos distintos de tres, sin exclusiones. Los tres esperan lectura completa. S-0005 y S-0006 devolvieron HTTP 403. Falta la muestra externa de diez registros.

[PR-03](https://github.com/xiidigital/PartyRole-Spec/issues/3). El enlace institucional de Masolo y los DOI de Steimann y Toyoshima devolvieron 403 incluso al reintentar. Se desconoce el régimen de acceso de los textos. F-0001 sigue provisional.

[OPS-01](https://github.com/xiidigital/PartyRole-Spec/issues/5). Se verificaron cuenta, autor y confirmador. Las consultas GraphQL y REST del proyecto fallaron por permisos. Se asignaron cuatro incidencias a dos hitos y se definió el [calendario](../CALENDARIO.md).

[OPS-02](https://github.com/xiidigital/PartyRole-Spec/issues/7). GitHub atribuye el PR #6 al investigador, pero no enlazó d6ff3cf ni 103011b con su perfil. Se configuró la dirección privada derivada del identificador de GitHub para las publicaciones posteriores. Se conserva el historial original.

## 2026-12-12 — PR-04

[Incidencia #8](https://github.com/xiidigital/PartyRole-Spec/issues/8). La consulta dirigida S-0007 recuperó [SRC-0006](../02-bibliografia/SRC-0006.md). Se verificaron identidad del archivo y declaraciones OWL. Falta contrastar otra ontología. El PR #6 continúa abierto y el acceso a Projects sigue denegado.

## 2026-12-12 — Contraste de ontologías en PR-04

[Incidencia #8](https://github.com/xiidigital/PartyRole-Spec/issues/8). S-0008 incorporó [gUFO](../02-bibliografia/SRC-0007.md). Se comprobó la identidad del archivo y se verificaron con RDFLib siete triples en gUFO y tres en BFO sobre clasificación, disyunción y participación. La revisión de F-0001 sigue abierta a las fuentes de PR-03. No se realizó una prueba de consistencia global.

## 2026-12-12 — PR-05

[Incidencia #9](https://github.com/xiidigital/PartyRole-Spec/issues/9). Se verificó el archivo SRC-0008 contra el objeto Git 38a70b5c58c42a24ae609b92f0dcb82618f742bb. Tres variantes aceptadas y una rechazada en la [prueba de referencias](../02-bibliografia/SRC-0008.md). La continuidad de identidad entre publicaciones queda pendiente para PR-07.

## 2026-12-12 — PR-07

[Incidencia #10](https://github.com/xiidigital/PartyRole-Spec/issues/10). Cinco publicaciones sintéticas superaron la validación estructural de SRC-0008. Se verificaron diez referencias locales. Los casos r2 y r3 muestran por qué la coincidencia local y la registral deben evaluarse por separado. No se consultaron registros reales.

## 2026-12-12 — PR-06

[Incidencia #12](https://github.com/xiidigital/PartyRole-Spec/issues/12). Se verificaron dos copias de SRC-0009 contra sus identificadores Git y se evaluaron tres fechas en dos escenarios. La inferencia de vacante depende de la cobertura del registro. Pendiente la integración del caso en la validación posterior.

## 2026-12-12 — PR-08

[Incidencia #13](https://github.com/xiidigital/PartyRole-Spec/issues/13). Se cotejaron los tres archivos de SRC-0010 con sus identificadores Git. Se verificaron las claves del modelo y cinco variaciones respecto de un caso base. El ensayo no cubre reglas de servicios.

## 2026-12-12 — Control del piloto

[PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2). Se normalizaron las comillas CSV de S-0001 y S-0002 y se verificaron las consultas literales. Se corrigió la procedencia de SRC-0009 en E-04. El [balance](balance-piloto.md) concilia diez fuentes. S-0012 a S-0015 documentan el rechazo del proxy antes de alcanzar los índices.

## 2026-12-12 — PR-09

[Incidencia #14](https://github.com/xiidigital/PartyRole-Spec/issues/14). La revisión confirmó los nombres canónicos en Git, la distinción editorial vigente y los destinos locales de los enlaces Markdown. Las rutas existentes se conservaron.

## 2026-12-12 — Trazabilidad editorial

Se vincularon las once filas del [índice](../incidencias/indice.md#registro-maestro) con su estado y su evidencia. El [PR #11](https://github.com/xiidigital/PartyRole-Spec/pull/11) reúne los casos OCDS, Popolo y OFBiz, el balance del piloto y el control documental. Se conservaron los bloqueos y los criterios de avance de la [hoja de ruta](../ROADMAP.md).

## PR-02 — Ensayo offline de fase 0

El 2026-12-12 se conciliaron doce entradas ficticias. El [registro de relectura](ensayo-sintetico/README.md#relectura-y-límites) documenta la decisión sobre versiones y la propuesta de columnas. Continúan pendientes las comprobaciones externas de [#2](https://github.com/xiidigital/PartyRole-Spec/issues/2).

## PR-02 — Adopción del instrumento

2026-12-12. Se migraron las tres filas del piloto conservando sus siete valores históricos por fila y sus estados P/A. La [enmienda](../01-protocolo-investigacion/enmiendas.md#instrumento-de-selección) vincula la decisión al ensayo; la [lista de reanudación](balance-piloto.md#lista-de-reanudación) identifica las entradas externas pendientes.

## Cotejo parcial de julio

La especificación de implementación del 2026-07-12 permite precisar las distinciones entre parte y rol, la vigencia de las asignaciones y la prioridad histórica de los referentes. El [cotejo por afirmación](../00-proyecto/discusiones-previas.md#cotejo-julio) delimita los detalles pendientes de julio. Las conversaciones restantes de marzo–noviembre siguen pendientes en [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## Cotejo parcial de noviembre

El [registro por fecha y afirmación](../00-proyecto/discusiones-previas.md#cotejo-noviembre) distingue las hipótesis de la propuesta 0.5 del 11 de noviembre y el papel opcional de Arches discutido el día 14. [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4) mantiene pendientes las atribuciones restantes.

## Cotejo de marzo–mayo

La [cronología de marzo–mayo](../00-proyecto/discusiones-previas.md#cotejo-marzo-mayo) fecha las opciones de diseño y delimita qué atribuciones siguen pendientes. Se propone consolidar el registro de los pasajes disponibles. El cotejo de las discrepancias restantes continúa en [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## 2026-12-12 — Piloto literal de índices y enmienda E-05 (PR-02)

[PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2). A las 19:56, hora de México, OpenAlex y Crossref respondieron a la consulta literal tras los HTTP 403 de S-0005, S-0006 y S-0012 a S-0015. A las 20:34 se descargó la primera página completa de cada índice (S-0016: 100 de 31 552 declarados; S-0017: 100 de 3 501 970 declarados), con parámetro de selección de campos declarado como desviación instrumental. Precisión por título: OpenAlex 36 % (70 %, 55 % y 14 % por tramo); Crossref 0 %, sin solape de DOI entre ambas páginas. Decisiones de primera etapa de los diez primeros de OpenAlex en `piloto.csv`: 8 pases, 1 exclusión E1 y 1 duplicado de SRC-0002. Con esa evidencia se formuló la enmienda E-05 de recuperación para la fase 1 y la convención de registrar en hora de México. Pendiente: cotejo de guías SRC-0004 y SRC-0005, relectura de dudosos y de cada décimo ingreso, contraste de resúmenes de los pases. La fase 0 sigue abierta. [Véase el corte complementario posterior](#piloto-diez-registros-nuevos).

## 2026-12-12 — Resúmenes, relectura y cotejo de guías (PR-02)

[PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2). Hacia las 20:50, hora de México, se comprobó la disponibilidad de resumen para los 8 pases del piloto: 7 pasan a lectura completa y Fales (1977) queda en acceso pendiente sin resumen accesible. La relectura de dudosos y décimos (56 registros únicos, mismo responsable, sin estimación de acuerdo entre revisores) resolvió 7 discrepancias; la precisión por título de OpenAlex queda en 39 % tras la resolución. SRC-0004 se cotejó en texto completo; SRC-0005, en resumen y metadatos, con la referencia secundaria sin identificar y el texto completo pendiente de que Niji entregue el documento. Del cotejo resulta la enmienda E-06. La fase 0 sigue abierta. [Véase el corte complementario posterior](#piloto-diez-registros-nuevos).

## 2026-12-13 — PR-01 · Alcance del diseño de julio

Se precisó el [renglón pendiente de julio](../00-proyecto/discusiones-previas.md#detalle-julio) mediante el cotejo de §§ 3.4–3.7 y 6.3. El mecanismo de procedencia y el cronograma completo requieren evidencia adicional. [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## 2026-12-13 — Recuperación dirigida de PR-03

El [inventario](../02-bibliografia/registro-fuentes.md#recuperación-de-textos-sobre-roles) reúne seis candidatos de descarga y la obra de 2021 pendiente en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). Se conservaron SRC-0001–SRC-0003 y se añadieron SRC-0011–SRC-0014. La identificación en línea precede al control de integridad y a la lectura crítica.

## 2026-12-13 — Recepción de siete textos de PR-03

Se conservaron los originales y se verificó la extracción de 143 páginas. El [inventario](../02-bibliografia/registro-fuentes.md#recuperación-de-textos-sobre-roles) distingue la copia con permiso explícito. La lectura crítica sigue en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3).

## 2026-12-13 · Lectura dirigida de PR-03

[Incidencia #3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Fichas y matriz](../02-bibliografia/semillas.md#matriz-rq-03-rq-06). Cotejo visual de SRC-0001 (pp. 98–99), SRC-0002 (PDF 6–7) y SRC-0003 (pp. 166–167). F-0001 conserva carácter provisional. Pendientes el rastreo de citas y la comprobación de antecedentes. Sin búsquedas ni cambios en el piloto.

## 2026-12-13 · Rastreo retrospectivo de PR-03

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [14 obras identificadas](../02-bibliografia/rastreo-semillas.md#referencias) en los pasajes delimitados. Ninguna disponible para cotejo bilateral. Sin consulta externa ni altas en el piloto.

## 2026-12-13 · Contraste dirigido de PR-03

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [SRC-0011 a SRC-0014](../02-bibliografia/complementos.md). Se distinguieron capacidad y ejercicio, dependencia del portador y persistencia de posiciones. Sin altas en el piloto. Los 14 originales del rastreo siguen pendientes.

## 2026-12-13 · PR-10

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Mapa empresarial](../02-bibliografia/estandares.md). S-0024 a S-0052 registran las consultas con resultado retenido. Solo se registra la fecha local de consulta. El buscador no devolvió coincidencias útiles para DID, ODRL y vCard en el primer intento y se consultaron las páginas directamente. La consulta de UBL 2.5 quedó sin resolver. No se modifica el piloto.

## 2026-12-13 · PR-10 y la interrupción de una asignación

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · S-0053 a S-0059. [Contraste manual](../02-bibliografia/episodios.md). Dos actividades o notas admiten continuidad. Las membresías fechadas permiten explicitar la interrupción bajo cobertura completa. Multiplicidades del informe oficial, sin ejecutar esquemas.

## 2026-12-13 · PR-10 y renovación empresarial

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Contraste manual](../02-bibliografia/renovaciones.md). S-0060 a S-0069. Dos contratos OpenAPI y dos transacciones IBM complementan el mapa. La regla de TCA se limita a relaciones de la misma expresión y partes. No se ejecutaron operaciones de escritura en productos.

## 2026-12-13 · PR-10 y OMG Commons

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/commons.md#prueba-reproducible). S-0070 a S-0076. Cuatro módulos Turtle legibles mediante lector web. Dos periodos no fuerzan dos situaciones distintas. Pendiente el contraste de procesos y transacciones.

## 2026-12-13 · PR-10 y la representación en compras

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · S-0077 a S-0082. [Ensayo manual](../02-bibliografia/procesos.md#prueba-reproducible) con tres envíos y dos pedidos. BPMN 2.0.2 cotejado por sección. ISO/IEC 14662 y 15944-4 limitadas a fichas y resúmenes.

## 2026-12-13 · PR-10 e identificación de partes

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/identificacion.md#prueba-manual). S-0083 a S-0089. Se contrastó la mudanza con identificadores separados y combinados. Los campos de UNECE proceden de extractos oficiales indexados. Sin consulta de entidades reales.

## 2026-12-13 · PR-10 y pagos

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/pagos.md#prueba-manual). S-0090 a S-0093. CCTS 3.0 por extractos. V11 identificada en archivo. C34–C36 cotejadas en borrador, sin validar XSD.

## 2026-12-13 · PR-10 y temporalidad

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Cuatro grafos y dos formas](../02-bibliografia/tiempo.md#ensayo-ejecutado). S-0094 a S-0096. Cinco conformidades y tres violaciones previstas. Sin inferencia OWL.

## 2026-12-13 · PR-10 y autorización

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Cuatro variantes manuales](../02-bibliografia/autorizacion.md#prueba-manual). S-0097 a S-0103. Se aislaron la política y el alcance del mandato. RBAC por fuente explicativa de NIST. Sin pruebas en sistemas.

## 2026-12-13 · PR-10 y trámites

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Cuatro variantes manuales](../02-bibliografia/tramite.md#prueba-manual). S-0104 a S-0108. Se distinguieron pertenencia de la unidad, destinatario de lectura, uso por terceros y alcance del mandato.

## 2026-12-13 · PR-10 y perfiles

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/perfiles.md#prueba-manual). S-0109–S-0113. Dos páginas admiten tanto una asignación continua como dos separadas. Se comprobó la diferencia entre las cadenas exactMatch y closeMatch.

## 2026-12-13 · PR-10 y doble función comercial

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/empresa.md#prueba-manual). S-0114–0126. Se contrastaron dos historias con operaciones idénticas mediante lectura estática de Odoo y ERPNext.

## 2026-12-13 · PR-10 y responsabilidades

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/conceptos.md#prueba-manual). S-0127–0138. Dos entregas admiten uno o dos encargos. Se cotejaron SBVR y FIBO. UML, ArchiMate y REA conservan límites documentales.

## 2026-12-13 · PR-10 y facturación

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/facturas.md#prueba-manual). S-0139–0147. Lectura del subconjunto XSD CII, del diccionario UBL 2.4 CS01 y de reglas europeas para CII y UBL 2.1. No se comprobó equivalencia con CCL.

## 2026-12-13 · PR-10 y cobro por terceros

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Ensayo](../02-bibliografia/cobro.md#ensayo-reproducible). S-0148–0149. Las dos transformaciones detectaron la omisión de cuenta para 30 y 58 con diagnósticos distintos. Los fragmentos tienen errores de base.

## 2026-12-13 · PR-10 y facturas completas

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Validación](../02-bibliografia/instancias.md#resultados). S-0150–0152. Dos ejemplos CII superaron XSD y reglas europeas. El paquete XSD de UBL 2.1 quedó inaccesible.

## 2026-12-13 · PR-10 y ebXML

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/ebxml.md#prueba-manual). S-0153–0155. Tres mensajes se agrupan en dos conversaciones bajo dos CPA. El número de pedidos depende de la correlación de negocio.

## 2026-12-13 · PR-10 y corrección de vigencia

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Ensayo](../02-bibliografia/asignaciones.md#ensayo-sin-conexión). S-0156–0159. ARTS separa clave y fecha. Dos comprobaciones parciales de TMF669 admitieron id duplicado. La recursión del validador impidió confirmar OpenAPI integralmente.

## 2026-12-13 · PR-10 y procedencia de UBL 2.1

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Control](../02-bibliografia/instancias.md#control-de-procedencia-ubl). S-0160–0163. El ZIP europeo no incluye el XSD. Su XSLT incorpora UBL-SR-59 frente al de Git. Sin validación integral de UBL.

**Adenda de 2026-12-16 · réplica local (#121).** La copia versionada de UBL 2.1 permitió compilar las 65 raíces y ejecutar 39 casos (36 ejemplos y 3 mutaciones sintéticas): 39/39 expectativas en cada una de dos corridas, con salidas normalizadas iguales. El grafo `schemaLocation` da 14 archivos en la clausura de Invoice: su raíz y 13 módulos comunes; los 65 conteos de la matriz excluyen su propia raíz. El HTTP 403 anterior se conserva como hecho histórico de acceso. La huella del XSD Invoice coincide con la registrada en #102, pero no se verificó el ZIP OASIS completo ni la procedencia byte a byte del árbol. Véase [PR #121](https://github.com/xiidigital/PartyRole-Spec/pull/121).

```mermaid
flowchart LR
  R[Raíz documental] --> C[13 módulos comunes]
  R --> T[Clausura: 14 archivos]
  T --> V[Conteo común excluye la raíz]
```

## 2026-12-13 · PR-10 y comparación transversal

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Matriz de extracción](../02-bibliografia/matriz-contrastes.md). Relectura local de los casos hasta #48. Se separaron claves, intervalos, referencias documentales y permisos. El [registro de dependencias](../02-bibliografia/matriz-contrastes.md#dependencias-de-prueba) recoge los dos 403 previos de ISO 20022. Sin consultas nuevas ni repetición de ensayos.

## 2026-12-13 · PR-10 e intercambio BIM

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Siete variantes IFC 4.3 ADD2](../02-bibliografia/ifc.md#ensayo-reproducible). S-0164–0169. Se distinguieron identidad de relación, agrupación de tareas y vigencia. Cuatro variantes sin diagnóstico y tres controles negativos.

## 2026-12-13 · PR-10 y administración de tierras

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [LADM](../02-bibliografia/ladm.md#dos-episodios). S-0170–0174. Dos modelos XMI cotejados. Se distinguieron pertenencia, ejercicio recurrente y versión sin validar instancias.

## 2026-12-13 · PR-10 y FHIR R5

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Periodos por ubicación](../02-bibliografia/fhir.md#dos-ubicaciones). S-0175–0188. Ocho entradas cotejadas estáticamente, dos con fechas invertidas. Pendiente el paquete terminológico del validador.

## 2026-12-13 · PR-10 y relevo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Relevo ORG y Popolo](../02-bibliografia/relevo.md#resultados). S-0189–0194. Se ejecutaron cuatro grafos y los esquemas de cargo y membresía. Se aisló la hipótesis local de cobertura.

## 2026-12-13 · PR-10 y entrega por partida

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Seis controles OCDS](../02-bibliografia/proveedor.md#seis-controles). S-0195–0200. Se distinguieron forma de la dirección y resolución del proveedor.

## 2026-12-13 · PR-10 y trazabilidad de transferencias

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [EPCIS y CBV](../02-bibliografia/epcis.md#contraste-sintético). S-0206–0213. Dos transferencias y dos controles locales. Pendiente validación estructural.

## 2026-12-13 · PR-10 y versiones de SID

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PartyRole por edición](../02-bibliografia/sid.md#evidencia-de-clase). S-0214–0219. Separación entre atributos de clase e informes de distribución. Sin repetir los ensayos de API.

## 2026-12-13 · PR-10 e intercambio educativo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [OneRoster](../02-bibliografia/oneroster.md#dos-episodios). S-0220 y S-0221. Dos historias organizativas con las mismas matrículas. Controles locales de fechas, referencias e identificadores.

## 2026-12-13 · PR-10 y tarjetas de grupo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [vCard y JSContact](../02-bibliografia/tarjetas.md#un-contacto-y-dos-historias). S-0222–0224. Proyecciones locales y referencia de organización sin inferir vigencia.

## 2026-12-13 · PR-10 y partes comerciales

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [BSP frente a CII](../02-bibliografia/bsp.md#extracción-local). S-0225–0230. Ocho identificadores del vocabulario. No se obtuvo UN/CCL 16B.

**Adenda de 2026-12-16 · cotejo CCL 16B (#122).** La extracción de solo lectura fijó Buyer y Payee en CCL 16B y sus asociaciones de Message-BIE para CII; la reproducción coincidió con los resultados guardados. CII D16B sitúa Buyer bajo acuerdo y Payee bajo liquidación, con `TradePartyType` compartido. Las referencias cruzadas de componente de CCL están vacías; el resultado es correspondencia contextual, no `exactMatch`, identidad de parte ni asignación persistente. El bloqueo histórico de acceso al libro se conserva como antecedente, no como estado actual. Véase [PR #122](https://github.com/xiidigital/PartyRole-Spec/pull/122).

```mermaid
flowchart LR
  A[CCL Buyer: Trade Agreement] --> B[CII BuyerTradeParty: acuerdo]
  C[CCL Payee: Trade Settlement] --> D[CII PayeeTradeParty: liquidación]
  B --> E[TradePartyType compartido]
  D --> E
  E -. no establece equivalencia exacta .-> F[sin UID de enlace explícito]
```

## 2026-12-13 · PR-10 y delegación de procedencia

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Tres grafos y dos alcances de un mandato supuesto](../02-bibliografia/delegacion.md#control-de-contexto). S-0231–0233. Se distinguieron cierre OWL RL y política local.

## 2026-12-13 · PR-10 y relaciones en Fusion

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Cinco controles locales](../02-bibliografia/fusion.md#cinco-controles). S-0234–0236. Se separaron identidad de fila, relación y validaciones de negocio no observadas.

## 2026-12-13 · Conciliación de OPS-01

La verificación del tablero y el cotejo independiente de la API del repositorio coinciden en las [asignaciones y eventos hasta el #62](../CALENDARIO.md#cronología-real). La segunda comprobación cubrió hitos y eventos de GitHub sin lectura directa de la vista. [Pauta visual](../README.md#diagramas-de-investigación).

```mermaid
flowchart LR
  Total[12 incidencias] --> Plan[11 con hito]
  Total --> Libre[PR-10 sin hito]
```

## 2026-12-13 · PR-10 y FIX

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [SRC-0135 y S-0237](../02-bibliografia/fix.md#control-local). Cuatro controles sobre ternas ficticias.

```mermaid
flowchart LR
  A[Dos entradas iguales en un grupo] --> B[Una repetición]
```

## 2026-12-13 · PR-10 y composición en TMF669

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [S-0238 y nueve controles](../02-bibliografia/asignaciones.md#control-de-herencia). El diagnóstico de definición no distingue obligación heredada y ausente.

```mermaid
flowchart LR
  P[Solo id] -->|Obligación heredada| F[Falla]
  P -->|Obligación eliminada| A[Pasa]
```

## 2026-12-13 · PR-10 y tipos de referencia

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [S-0239](../02-bibliografia/asignaciones.md#tipo-de-referencia-y-tipo-referido). Dos controles de documento y diez de cuerpos sintéticos.

```mermaid
flowchart LR
  A[Diez casos] --> B[Siete pasan estructura]
  B --> C[Cinco pasan también la regla local]
```

## 2026-12-13 · PR-10 y validación de EPCIS

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [SRC-0137 y S-0240](../02-bibliografia/epcis.md#validación-json). Huella del JSON normalizado. SHACL pendiente.

**Adenda de 2026-12-16 · reconstrucción EPCIS/CBV (#123).** En siete fixtures reconstruidos se observaron XSD 6/7 y JSON Schema 5/7. El SHACL original falló al cargar sus formas antes de evaluar datos; un fragmento derivado se probó solo como diagnóstico experimental y no sustituye el original. No es reproducción de #104 ni una declaración de conformidad. Las solicitudes #116 y #117 permanecen abiertas. Véase [PR #123](https://github.com/xiidigital/PartyRole-Spec/pull/123).

```mermaid
flowchart LR
  F[7 fixtures reconstruidos] --> X[XSD: 6/7]
  F --> J[JSON Schema: 5/7]
  S[SHACL original] --> E[error al cargar formas]
  D[fragmento diagnóstico derivado] -. experimental .-> S
  E --> N[sin evaluación SHACL ni conformidad]
```

```mermaid
flowchart LR
  A[Cuatro documentos] --> B[Tres aceptados]
  A --> C[Uno sin destination rechazado]
```

## 2026-12-13 · PR-10 y DDEX ERN

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [S-0241–0244 y cuatro controles locales](../02-bibliografia/ddex.md#cuatro-controles-locales). Pendientes XSD y AVS.

```mermaid
flowchart LR
  A[XML bien formado con P8] --> B[Cero coincidencias locales]
```

## 2026-12-13 · PR-02 y lectura de segunda etapa

[#2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Pases](../02-bibliografia/pases-piloto.md). Hora de México. Loebe, Boella y van der Torre, Calafiore et al. y Asuquo y Usip leídos e incluidos; Trubina, Natanson y Witt en acceso pendiente documentado; SRC-0001 a SRC-0003 incluidas con pasajes. Fales y SRC-0005 siguen pendientes de que Niji entregue los documentos. [Véase el corte complementario posterior](#piloto-diez-registros-nuevos).

## 2026-12-13 · PR-03 y originales del rastreo

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Originales](../02-bibliografia/originales-rastreo.md). Hora de México. Donnelly y Bird cotejados; Turner en acceso pendiente. F-0001 reforzado y matizado, sigue provisional.

## 2026-12-13 · PR-04 y DOLCE-Lite/DnS

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [SRC-0142, SRC-0143 y S-0245–0246](../02-bibliografia/dolce.md#seguimiento-pr-04). Los PR #71 y #72 se fusionaron durante el ciclo y este trabajo se reconcilió sobre el `main` resultante. El rol de DnS es un concepto definido por una descripción; tercera unidad de comparación para F-0001. Pendientes: vigencia del desempeño sin índice temporal en el artefacto y cotejo de F-0001 con PR-03.

## 2026-12-13 · PR-03 y salientes prioritarias

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Salientes](../02-bibliografia/salientes-prioritarias.md). Hora de México; tras la pausa de trabajo registrada hasta las 00:40 del 2026-12-14. Vieu et al. (2008, SRC-0145) y Barton et al. (2018, SRC-0146) cotejados en texto completo; Mizoguchi et al. (2015, SRC-0144) en acceso pendiente con resumen y antecedente de 2012 corroborados. F-0001 reforzado y precisado, sigue provisional. Rama apilada sobre `pr-04-dolce` (PR #73); orden de fusión #73 → este PR.

## 2026-12-14 · PR-04 y archivos OWL en el repo

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [DOLCE-Lite/DnS](../02-bibliografia/dolce.md#seguimiento-pr-04). Hora de México. A petición expresa de César Benjamín, los artefactos SRC-0142 y SRC-0143 se copiaron a `ref/pub/` tras descargarlos de las URL citadas y verificar su SHA-256 contra el registrado el 2026-12-13. Sin licencia declarada en cabecera; se conservan URL y huella en la ficha y en `fuentes.csv`.

## 2026-12-14 · Cotejo cruzado F-0001

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [PR #73](https://github.com/xiidigital/PartyRole-Spec/pull/73) · [F-0001](../08-vacios-investigacion/registro-hallazgos.md#seguimiento-pr-03). Hora de México. Se verificaron las copias locales de SRC-0142 y SRC-0143 por SHA-256 y se integró en F-0001 la nota de que DnS representa el rol como concepto definido por una descripción. La representación puede conservar una posición sin desempeñante ni situación satisfaciente, pero `played-by` no aporta índice temporal propio. BFO, gUFO y DnS quedan como unidades no equivalentes; F-0001 conserva carácter provisional. Textos pendientes: Turner (2011), Mizoguchi et al. (2015) y rastreo reproducible con conteos.

## 2026-12-14 · PR-01 e inventario de atribuciones pendientes

[#4](https://github.com/xiidigital/PartyRole-Spec/issues/4) · [Inventario](../00-proyecto/discusiones-previas.md#inventario-pendientes). Hora de México; reclamo registrado en el issue de coordinación OPS-03 y en #4, sin tomar la línea PR-10 reclamada en #75. Ocho atribuciones de marzo–noviembre quedan inventariadas con el original que resolvería cada una; ninguna es discrepancia localizada, sino respaldo retrospectivo sin original disponible. Se corrigieron dos filas de procedencia que habían quedado desactualizadas: SRC-0001 a SRC-0003 ya están leídas e incluidas con pasajes, y la evaluación de estándares tempranos avanza en PR-10 sin acreditar su mención histórica. Cierre propuesto por dos vías: cotejo con originales o decisión explícita de consolidar con el alcance cotejado. Rama apilada sobre `pr-04-dolce` (que ya incorpora las salientes de PR-03 tras fusionarse el #74 en esa rama el 2026-12-14); orden de fusión #73 → este PR.

## 2026-12-14 · PR-10 y distinción entre posición, obligación y ejercicio

[#105](https://github.com/xiidigital/PartyRole-Spec/issues/105) · [Síntesis conceptual](../02-bibliografia/posicion-obligacion-ejercicio.md). Hora de México. El cotejo dirigido de Witt y Mizoguchi et al. permite distinguir ocupación, aplicabilidad normativa, expectativa de evento, participación y ejercicio documentado. La matriz separa además obligación, mandato legal y permiso técnico. Se enlazan los criterios de no completitud de #84 y de enlace explícito de #85 sin repetir sus casos. Este bloque no ejecutó pruebas ni modificó PR-03, F-0001 o los bloques UBL y EPCIS.

## 2026-12-15 · PR-10 y clasificación de errores EN 16931

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Réplica EN 16931](../registro-investigacion/replicacion/29-ubl/EN16931/README.md) · [PR #109](https://github.com/xiidigital/PartyRole-Spec/pull/109). Se abrió el ZIP desde los mismos bytes cuya huella se verificó; los errores de transformación se cuentan aparte de las aserciones y por separado para ejemplos y mutaciones. La réplica procesó 27 casos y produjo 26 SVRL; la mutación D conserva `XPTY0004` del diagnóstico nativo y la ruta sin código queda sin clasificar. No se ejecutó XSD: la descarga oficial de OASIS respondió HTTP 403.

```mermaid
flowchart LR
  P[Bytes del ZIP con SHA verificado] --> X[XSLT EN 16931]
  X --> R[27 casos; 26 SVRL]
  X -. HTTP 403 .-> N[XSD UBL 2.1 pendiente]
```


## 2026-12-16 · Conciliación de versiones SID e ISO 20022 (#124)

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [#124](https://github.com/xiidigital/PartyRole-Spec/pull/124) · [Resultado por solicitud y paquete reproducible](../registro-investigacion/replicacion/29-versiones-110-117/README.md#resultado-por-solicitud) · [Cotejo SID v26.0.0](../02-bibliografia/sid.md#sid-v26-0). GB922-72 v26.0.0 quedó leído y cotejado en #115; 25.5.0 se retiró en #114 sin lectura ni comparación longitudinal. En ISO 20022, el MDR aprobado y XSD .12 se refieren a `pain.001.001.12`; el XSD .11 de #112 permanece como evidencia estructural separada. En ese corte anterior aún no se habían verificado las cláusulas de Open-edi; véase la [actualización de la serie 15944](#open-edi-15944). En EPCIS, #116 conserva la discrepancia de huella y #117 el error de carga SHACL; no se informan conformidad ni cierre de esas solicitudes.

```mermaid
flowchart LR
  SID26["SID GB922-72 v26.0.0 leído: #115"] --> SID1["evidencia de una edición"]
  SID25["SID v25.5.0 retirada sin cotejo: #114"] --> NO["sin comparación longitudinal"]
  MDR["MDR aprobado + XSD pain.001.001.12"] --> V12["alcance .12"]
  X11["XSD pain.001.001.11"] --> V11["evidencia estructural separada"]
  O["Open-edi: corte anterior de #124"] --> P["#110 actualizado en el cotejo siguiente"]
  S["SHACL EPCIS original"] --> E["error de carga; sin evaluación"]
```

<a id="open-edi-15944"></a>

## Serie Open-edi 15944 · PR-10

15 de diciembre de 2026 (CDMX). [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [#110](https://github.com/xiidigital/PartyRole-Spec/issues/110#issuecomment-7760127341) · [Cotejo y localizadores](../02-bibliografia/open-edi.md#evidencia-por-parte). Se verificó la Parte 4:2015, SRC-0040; sus cláusulas sobre colaboraciones, estados y reglas respaldan el cierre documental. Se registraron doce referencias complementarias, SRC-0160–0171, con niveles por edición. La Parte 7 base y Amd 2 quedan en ficha; Amd 1 tiene lectura selectiva. No se redistribuyeron los PDF ni se declaró conformidad. El [contraste con BPMN, PROV, EPCIS y UBL](https://github.com/xiidigital/PartyRole-Spec/blob/45fa3d8f0f10bd3934e350bcc6260404808f2875/registro-investigacion/salida-fase-0.md#open-edi-frente-a-cuatro-casos-ya-documentados) está en #129; #29 sigue abierto.

```mermaid
flowchart LR
  C["Cotejo dirigido: Parte 4:2015"] --> D["#110 cerrado"]
  B["Doce referencias complementarias"] --> E["Nivel de lectura por edición"]
  D --> P["#29: contraste e integración"]
  E --> P
```

<a id="piloto-diez-registros-nuevos"></a>

## 2026-12-15 · PR-02: diez registros nuevos y cotejo posterior

[#2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Criterios de salida y reproducción](salida-fase-0.md#piloto-décimo-registro-nuevo). No se repitió la consulta. En la exportación archivada de OpenAlex, la posición 11 (W3012288473, Witt 2020) completa diez registros nuevos tras descontar el duplicado de SRC-0002: diez nuevos son un E1 y nueve pases. El capítulo de 2020 no se ha leído completo y no sustituye al libro de 2023. Se conservaron las 13 filas históricas y la procedencia separada de Crossref. La comprobación usa las exportaciones existentes.

El cotejo posterior confirma SRC-0005 ([#77](https://github.com/xiidigital/PartyRole-Spec/issues/77#issuecomment-7716470370)), Trubina ([#79](https://github.com/xiidigital/PartyRole-Spec/issues/79#issuecomment-7716474816)) y el libro de Witt ([#81](https://github.com/xiidigital/PartyRole-Spec/issues/81#issuecomment-7716478534)). Fales y Natanson no se leyeron por falta de acceso. Las entradas previas permanecen como cortes históricos. El piloto no ratifica E-06 ni cierra el mapa.


## 2026-12-16 · Cierre metodológico de fase 0

[Verificación final en main](salida-fase-0.md#verificación-final-y-relevo-a-fase-1) · [Conciliación del piloto](piloto-cierre-fase-0.csv) · [Hoja de ruta](../ROADMAP.md). Se verificó el piloto en el árbol integrado, se conservó el corte histórico y se documentaron las decisiones de la segunda etapa. Comienza fase 1 bajo E-05; E-06 no se ratifica y se mantienen explícitos los límites de cobertura y de acceso.

## 2026-12-16 · PR-12: primer lote E-05 de fase 1

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · S-0260–S-0262 · [Programa, exportaciones, decisiones y regla de parada](replicacion/fase-1-roles/README.md). Se cribaron 100 registros de OpenAlex y 100 de Crossref por separado. OpenAlex tuvo 22 pertinentes y devolvió HTTP 401 al seguir el cursor sin clave; Crossref tuvo 7 pertinentes, por lo que se detuvo conforme a E-05. Cuatro DOI compartidos; no se modificó el piloto ni se consultó Scopus. Dos reproducciones locales con las entradas archivadas coincidieron byte a byte.

## 2026-12-16 · Ruta independiente OpenAlex p. 2 y S-0268

[#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [PR-12/#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · revisión de [#141](https://github.com/xiidigital/PartyRole-Spec/pull/141), [#139](https://github.com/xiidigital/PartyRole-Spec/pull/139), [#138](https://github.com/xiidigital/PartyRole-Spec/pull/138) y [#140](https://github.com/xiidigital/PartyRole-Spec/pull/140). En una copia limpia del head `4b291cc2`, OpenAlex p. 2 se reprodujo con 100 títulos por ID estable y su CSV coincidió byte a byte; S-0268 reconstruyó sus 33 decisiones y pasó ocho verificaciones. Sus únicos insumos son la primera página ya integrada en #132 y las trazas por DOI; ambos bloques se reproducen sin archivos ignorados. No se reanudó E-05: hay 200/270 obras declaradas y se paró por 0/100 pertinentes. Crossref no se repitió y Scopus no se consultó.

El control limpio encontró que el manifiesto antiguo de PR-14 requería un PDF SRC-0175 ausente. No hay destino autorizado de conservación durable identificado; por ello #141 excluye el análisis SRC-0175, su ficha y sus derivados, además de PR-13 y SRC-0172/0173. Esos avances permanecen en la cadena original; no se elimina ni se reescribe allí trabajo. El P1 de recuentos de #140 sigue abierto.

```mermaid
flowchart LR
  M[main: #132] --> P2[#136 · OpenAlex p. 2]
  M --> D[#138 · S-0268, cruce DOI p. 1]
  P2 --> ALT[#141 · solo p. 2 + S-0268]
  D --> ALT
  R[#139 · cadena original] --> Q[#138]
  Q --> H[#140 · S-0269; P1 abierto]
```

#141 no debe integrarse junto con #138/#139 sin retirar duplicados. Si #141 se elige para `main`, no fusionar #138 (S-0268 ya incluido); cotejar #139 para conservar únicamente su contenido todavía ausente, tras resolver los P1 de archivo de PR-13 y de acceso/retención de SRC-0175. Mantener #140 fuera hasta revisar su P1 de recuentos; no se fusionó ningún PR.

## 2026-12-16 · S-0270 · 03:10 CDMX

Se leyó de forma dirigida la versión publicada de Friedrichs y Sommer (2025), DOI 10.1177/13540661241304533, depositada por LSE Research Online bajo CC BY 4.0. El PDF de repositorio se verificó como VoR, 27 páginas, SHA-256 `265d2b50da3675d6e30d43597f55db8effe6582f69a5837bbe8fe5bb34476994`; se archivó con atribución en `ref/pub/pdf/`. La ruta del PDF editorial devolvió un control anti-bot; se conserva la procedencia institucional real. S-0270 (#142) y SRC-0178 documentan que concepción/expectativas no equivalen por sí mismas a ejercicio del rol. No se replicó el análisis de 250 documentos ni el apéndice. E-05 y su parada no cambiaron; #29 conserva su alcance. La integración conserva por separado el cribado S-0268 publicado por #141 y el contraste de S-0270.

Extensiones de S-0270: [#149](https://github.com/xiidigital/PartyRole-Spec/pull/149) separa expectativa comunicada e interpretación recibida. [#150](https://github.com/xiidigital/PartyRole-Spec/pull/150) documenta una rectificación enlazada que conserva las lecturas previas y distingue episodios con mensajes idénticos. Son controles sintéticos reproducibles: no acreditan asignación ni ejercicio. Se conserva el registro S-0268 en la bitácora de búsquedas sin duplicarlo.

## 2026-12-16 · S-0272 · Cotejo acotado de KIMAS

[#145](https://github.com/xiidigital/PartyRole-Spec/issues/145) · [#146](https://github.com/xiidigital/PartyRole-Spec/pull/146) · [Registro y reproducción](replicacion/fase-1-contrastes/S-0272/README.md). Se cotejó la identidad bibliográfica del DOI `10.1109/KIMAS.2003.1245051` y su resumen. Su interés es la relación entre agentes, roles y contexto organizativo; lo disponible no verifica una asignación Party–Role ni evidencia de ejercicio. No se acreditaron la versión exacta de la copia localizada ni permisos de archivo/redistribución, por lo que no se incorporó PDF ni se asignó SRC. El límite de evidencia es metadatos y resumen. No se reanudó E-05, no se repitió la búsqueda Crossref por cadena y no se consultó Scopus.

## 2026-12-16 · S-0275 · compromisos en Comma

[#153](https://github.com/xiidigital/PartyRole-Spec/issues/153) · [PR #154](https://github.com/xiidigital/PartyRole-Spec/pull/154) · [SRC-0179](../02-bibliografia/SRC-0179.md) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Contraste complementario de #135; no sustituye el cotejo de Boella. Se añadieron el expediente, el diagrama, la prueba y el seguimiento, sin alterar PR-12, S-0268, S-0270 ni S-0272.

El archivo de referencia conserva el elemento JATS PMC4634947.1, 101128 bytes, SHA-256 `6d4610d2ab455029b92a12a1d13ca90afaa5a15a1cd326019826f361f5eb3928`, DOI `10.1371/journal.pone.0141202`, CC BY 4.0. No se conservan los gráficos, el suplemento, el PDF ni la captura HTML antigua en el árbol de integración. La historia previa de la rama del PR no forma parte del cambio que se integra por squash.

El fixture sintético se ejecutó dos veces con salidas idénticas a `resultado.json`: cuatro casos, 28 aserciones, SHA-256 `a43e4aef3626308eb58b7fa78653bb7f8e4f18033e208e6fa281b1e5132da25d`. No replica la evaluación empírica ni acredita nombramiento, autoridad, delegación o ejercicio. No se reanudaron búsquedas.

## 2026-12-16 · PR-04 · proyección de tipo, portador y contexto

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PR #156](https://github.com/xiidigital/PartyRole-Spec/pull/156) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7791727069) · [registro y reproducción](replicacion/08-unidades-partyrole-contexto/README.md). El fixture sintético separa una etiqueta/tipo común, dos pares portador–tipo y tres asignaciones representadas por separado. Al verificar la tabla primaria ARTS ODM 7.3 se confirmó que PartyRoleAssignment enumera PartyRoleAssignmentID, PartyID, PartyRoleTypeCode, estado y fechas, sin columna de contexto; context_id se declara solo en el fixture, no como campo nativo ARTS ni TMF669. La proyección contextual conserva ahora los IDs técnicos del recurso PartyRole TMF y de la fila PartyRoleAssignment ARTS. La agrupación por tipo o por par portador–tipo pierde IDs y distinciones de origen, por lo que conservar tres filas en una proyección no se presenta como transformación reversible. El diagrama deja como incógnita cuántos roles BFO, si alguno, corresponden a P2 entre C1/C2. Reproducción: dos ejecuciones temporales se cotejan con resultado.json y repeticion.json, entre sí, y con SHA256SUMS. No prueba equivalencia ontológica, ejecución de TMF/ARTS ni identidad ontológica de IDs técnicos. Próxima acción: en #8 decidir si la prueba añade cobertura frente a #29. PR #156 permanece abierto para revisión independiente.

## 2026-12-16 · PR-04 · conciliación editorial de #156

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [PR #156](https://github.com/xiidigital/PartyRole-Spec/pull/156) · [PR #158 integrado](https://github.com/xiidigital/PartyRole-Spec/pull/158) · [commit de integración de #156](https://github.com/xiidigital/PartyRole-Spec/commit/ca334796dcc969311c8692a03f1cfa138c5b67c2). La nota del 16 de diciembre se conserva como registro del estado observado entonces. PR #156 se fusionó en main en el commit indicado; #8 sigue abierto para decidir si el caso añade cobertura frente a #29. Esta conciliación actualiza la trazabilidad editorial, sin cambiar la evidencia ni esa decisión.

## 2026-12-17 · #29 · Correspondencia W3C ORG y TMF669

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Decisión provisional en el tesauro de perfiles](../02-bibliografia/perfiles.md#decision-org-role-tmf-partyrole) · SRC-0023 · SRC-0045. Se cotejaron W3C ORG REC 2014-01-16 (§§2.2, 5.3.4–5.3.5) y TMF669 Party Role Management v5.0.0 (`#/components/schemas/PartyRole`, revisión fijada en la ficha). La clase ORG Role se distingue de Membership; el esquema TMF define un recurso contextual de PartyRole con participante y rol. No se propone una relación SKOS entre esos elementos. El contraejemplo y diagrama son sintéticos; no prueban correspondencia entre Membership y PartyRole ni ejercicio observado. No se asignaron IDs nuevos ni se reanudaron búsquedas.

## 2026-12-16 · PR-10 · matriz direccional Party–Role

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PR #160](https://github.com/xiidigital/PartyRole-Spec/pull/160) · [reclamo aditivo en #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7795650731). Se añadió en STATUS y el índice un enlace a la matriz direccional y su reproducción; esta adenda enlaza la matriz comparativa con el paquete. En C1 se aclara que el contexto externo y el ID omitidos corresponden a una decisión sintética de proyección, no a una limitación general de TMF669, y que la función contable UBL no es equivalente al tipo ARTS VENDOR. Se verificaron las columnas y localizadores de W3C ORG, TMF632/669, ARTS ODM y UBL 2.1; la fila ARTS no incorpora un campo de contexto que la fuente no declara. El fixture continúa siendo sintético: no valida XSD completo, conformidad TMF, autoridad ni ejercicio.

## 2026-12-17 · PR-10 · Parte 7 y servicios PartyRelationship

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · coordinación [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [registro por fuente](../02-bibliografia/open-edi.md#evidencia-por-parte) · [cotejo estático OFBiz 24.09.09](replicacion/29-ofbiz-relaciones/README.md). La ficha oficial de ISO confirma la base 15944-7:2009, edición 1, publicada en 2009-12 y confirmada en 2025; la ficha de Amd 2 confirma edición 1, 2026-09, 93 páginas y aplicación a la base. No se verificaron entradas, cláusulas o páginas para Persona, función, participación, delegación o contexto; tampoco se decide si Amd 2 agrega, reemplaza o deja intacto un término. Amd 1 queda separado. El cotejo de OFBiz está fijado a código y rutas en una revisión oficial; no se instaló ni ejecutó el sistema y no se observó persistencia ni EntityAuditLog. No se cerró #29.


## 2026-12-17 · PR-10 · seguimiento de revisión de OFBiz

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PR integrado #163](https://github.com/xiidigital/PartyRole-Spec/pull/163) · [nota y reproducción](replicacion/29-ofbiz-relaciones/README.md) · [manifiesto SRC-0010](../ref/pub/SRC-0010_ofbiz-71067f24_manifest.json). Sobre main `4f3d5d97ab9f927dcd738c490157d463302a0c2f`, se verificó en un bare checkout limpio del tag oficial `release24.09.09` que `git rev-parse <commit>:<ruta>` y `git show <commit>:<ruta>` resuelven los blobs y localizadores documentados. Los rangos de alta/actualización/baja y auditoría se precisaron por símbolo; no se confió en el visor web. Se archivaron seis fuentes textuales con encabezados ASF y Apache-2.0; los blobs y SHA-256 del modelo, LICENSE y NOTICE ya existentes coinciden exactamente, por lo que no se duplicaron. Dos verificaciones desde copias limpias pasan byte a byte y por rango. Esto corrige la trazabilidad de fuentes; no ejecuta OFBiz ni demuestra persistencia o conducta. La observación sobre archivo de fuentes queda documentada con un candidato de seguimiento; la revisión automática de rangos se contrasta con los objetos exactos y permanece sujeta a revisión independiente. No se retomó ISO ni se incorporaron PDFs.

## 2026-12-17 · PR-04 · cobertura, vacancia y ejercicio

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [PR #167](https://github.com/xiidigital/PartyRole-Spec/pull/167) · coordinación en [#76, reclamo PR-04](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7800545007) y [registro del orden de archivos compartidos](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7800840506) · [paquete reproducible](replicacion/08-cobertura-vacancia-ejercicio/README.md)

La revisión automática del head inicial señaló dos P1. Se corrigió el criterio temporal de las filas de asignación: coincidencia exacta de posición, tipo y contexto más intersección no vacía entre intervalos ISO semiabiertos [inicio, fin); las declaraciones de vacancia mantienen alcance exacto y exigen el tipo explícito `explicit_vacancy_declaration`. Se añadieron los casos G (asignación del 10–20 de abril, solapamiento parcial) y H (inicio exactamente en el fin exclusivo, sin intersección); F permanece fuera del intervalo. Una declaración no tipada no cuenta. La evidencia contradictoria para el mismo alcance se rechaza como fuera del fixture.

Se tradujeron al español las explicaciones, resultados narrativos y límites; claves, IDs y códigos técnicos se conservaron. El paquete solo usa datos sintéticos y los artefactos ya integrados; no afirma una regla universal, una vacancia ontológica ni que no haya ocurrido ejercicio. Dos ejecuciones limpias coinciden entre sí, con el resultado esperado y las trazas; SHA256SUMS verifica seis archivos. STATUS actualiza únicamente la fila PR-04; no se modifican la fila PR-12, el índice ni el resto del seguimiento. #8 permanece abierto y queda pendiente la revisión independiente del nuevo head.

## 2026-12-17 · PR-03 · seguimiento del cotejo de Duncan (04:01 CDMX)

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [reclamo acotado #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7802281488) · [PR #168](https://github.com/xiidigital/PartyRole-Spec/pull/168) · [ficha del rastreo](../02-bibliografia/originales-rastreo.md#duncan-2017) · [tabla de llamadas](../02-bibliografia/rastreo-semillas.md).

Se actualizó solo la fila PR-03 de STATUS y se añadió esta adenda conforme a AGENTS.md. Duncan (2017), DOI 10.3233/AO-170175, §2.4, pp. impresas 16–17, coteja en una copia de autor visible el caso de un artefacto físico que no cumple la especificación; la ficha SAGE confirma los metadatos editoriales y declara derechos reservados. No se archivó el artículo. Duncan ya está incluido en las 14 obras distintas, de modo que el denominador no cambia; el cotejo no vuelve a inspeccionar visualmente la llamada en SRC-0003. F-0001 permanece provisional. La frase del registro de originales que presenta Turner (2011) como pendiente corresponde al corte histórico del 2026-12-13: el issue [#82](https://github.com/xiidigital/PartyRole-Spec/issues/82#issuecomment-7716477249) se cerró después tras cotejar las pp. 144 y 147 directamente, y STATUS ya lo enumera entre los cotejos (#82). Este PR no modifica ese archivo ni otros estados compartidos; queda como corrección editorial separada. No se modificaron otras filas ni el índice. No se cerraron #3 o #8.


### #169 · Alternativa al P1 de conservación · 2026-12-17

La página oficial del evento 115267 confirma metadatos y enlaces al roster y a Vote 001, pero el acceso de revisión a ambos PDF fue 403 y no hay aviso/licencia específica verificable para esos documentos. Los términos generales de House no establecen por sí solos derechos de cada archivo. No se archivan copias. Las transcripciones manuales previas de esas dos piezas quedan expresamente sin cotejo independiente; el join roster→voto y cualquier conclusión basada en ese join quedan exploratorios/no verificados. El acta GPO CHRG-118hhrg51118 se conserva descrita solo como fuente distinta de corroboración, no como sustituto. Se mantienen los controles P2 de campos, contexto, estado y mutaciones GPO. La fila y la adenda S-0272 de main se preservaron al reconciliar estos registros. El P1 continúa abierto.

## 2026-12-17 · E-08 · Auditoría retrospectiva del alcance de PR-12

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [enmienda E-08](../01-protocolo-investigacion/enmiendas.md#e08--alcance-tematico-de-la-recuperacion-de-roles) · [auditoría por fuente/derivado](replicacion/fase-1-roles/auditoria-alcance-E08.md). Se revisaron los lotes OpenAlex 1–2, Crossref 1, el cruce DOI S-0268 y los derivados #148/#155/#170/#149/#150. La coincidencia léxica no determina pertinencia. Solo SRC-0178 y S-0273/#148 se proponen fuera del corpus/síntesis activos tras lectura registrada; se preservan sus fichas y registros. OCS y KIMAS son candidatos formales acotados; Miyata es contextual; los demás no decididos quedan ambiguos y no activos. #149/#150 siguen sintéticos. Exportaciones, cursores, hashes, decisiones históricas y parada E-05 se conservan (OpenAlex 200/270; Crossref 7/100); no hubo consulta nueva. E-06 sigue propuesto. El verificador offline comprueba integridad/conteos/campos, no exhaustividad ni lectura integral.


## 2026-12-17 · Ampliación de E-08: cobertura de 300 filas recuperadas

[PR-12 / #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7815484404) · [PR #171](https://github.com/xiidigital/PartyRole-Spec/pull/171). Sobre las exportaciones originales (OpenAlex p. 1 y p. 2, Crossref p. 1) verifiqué 300 filas, 267 con DOI, 263 DOI distintos y cuatro coincidencias exactas entre índices; las cifras históricas por título siguen 22/33/45, 0/10/90 y 7/67/26. Separé las 33 filas S-0268 ya auditadas y enumeré las 267 restantes: 236 tienen DOI, 233 DOI distintos en la porción residual y 31 no tienen DOI. Las etiquetas E-05 y los archivos crudos/hash no cambiaron.

La nueva capa no convierte títulos en elegibilidad: 264 filas quedan ambiguas por metadata solamente; SRC-0172/0173 se conservan como candidatos de #139, 10.1007/s10670-025-01036-1 como lectura ya priorizada solo por título y 10.3233/apo-2007-043 se vincula al contraste previo #137 para evitar duplicación. Siete títulos con señales léxicas de género/cultura se marcan como alertas sin exclusión. #148 conserva su exclusión solo por lectura registrada; #155 queda desglosado por artefacto (OCS candidato, Miyata contextual). La [auditoría por fila](replicacion/fase-1-roles/auditoria-lotes-E08.md) distingue esos seguimientos, y propone seis expresiones OpenAlex con una sola primera página y sin cursor; no se ejecutó ninguna consulta.

Los verificadores E-08 existente y nuevo pasaron desde un árbol temporal limpio. Las dos salidas del inventario residual son idénticas, SHA-256 `a670dd8e62166e1c4b137f8966626b56db834de349c821101633ccd84a174f78`. La actualización propuesta del PR #171 conserva la misma rama; E-08 sigue pendiente de revisión. No se fusionó. El hallazgo P1 de revisión que exige reconciliar STATUS/índice/bitácora con #169 queda registrado en las filas PR-12; #169 no se modificó.

## 2026-12-17 · E-08 · Reemplazo limpio tras #169

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7817668866) · [PR #171 histórico](https://github.com/xiidigital/PartyRole-Spec/pull/171). Se abrió la ruta de reemplazo desde `main` `44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b`, preservando los lotes, hashes, S-0268 y el estado E-05; no se ejecutaron consultas y E-06 no se ratifica. De 267 filas residuales, 264 quedan ambiguas por metadatos y tres mantienen seguimiento previo: dos SRC-0172/0173 en #139 y una referencia ya cubierta por #137. #169 quedó integrado; sus P2 están atendidos, y la conservación/cotejo independiente (P1) sigue pendiente. S-0272/#170 y los avances de #169 se conservaron. El [PR #172 limpio](https://github.com/xiidigital/PartyRole-Spec/pull/172) queda sujeto a revisión independiente; #171 permanece abierto como historial. Texto nuevo referido a parties y roles.


## 2026-12-17 · E-08 · Corrección de cobertura de lecturas piloto PR-02

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación y plan](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7819702363) · [PR #172](https://github.com/xiidigital/PartyRole-Spec/pull/172) · [auditoría por fila](replicacion/fase-1-roles/auditoria-lotes-E08.md).

La revisión del P1 contrastó la matriz E-08 contra pases-piloto.md y piloto-cierre-fase-0.csv, sin repetir lecturas ni abrir fuentes. Por ID/DOI exacto se hallaron cinco filas de proveedor que representan cuatro obras: Loebe (W2121939662, DOI 10.3233/APO-2007-031; §§2.1–2.2, 3.1–3.7; RQ-03/06), Boella y van der Torre (W2099405401, DOI 10.1007/s10506-007-9030-8; manuscrito de autor de 2005, pp. 1–15, §§3–6; RQ-05), Calafiore et al. (W2760571717, DOI 10.4230/LIPIcs.COSIT.2017.6; §§3–5; RQ-03/04) y Asuquo y Usip (W2804814898, DOI 10.25046/aj030235; OpenAlex p. 1 y Crossref p. 1, misma obra por DOI; §3.1 y reglas 1–6; RQ-03/05/06). Los mecanismos y límites están enlazados desde cada fila a los pases existentes. Las cuatro tienen lectura completa registrada en el piloto; ninguna recibe inclusión/exclusión automática E-08. E-05, sus etiquetas y exportaciones permanecen sin cambios.

El recuento activo de las 267 filas residuales queda corregido: 259 ambiguas solo por metadatos, cinco filas/cuatro obras con lectura piloto previa pero sin adjudicación E-08, y tres seguimientos previos (#139 ×2; #137 ×1). Un control de mutación falla si un antecedente exacto vuelve a clasificarse como solo metadatos. Verificadores reproducidos dos veces; salida residual idéntica en ambas, SHA-256 db96235dbba3bfa53ad830a9d04c8b952313e245addb4885e4495956774acbb0. Manifiesto E-05: 26/26 entradas pasan. La revisión independiente de cobertura permanece pendiente.

## 2026-12-17 · E-08 · Enmienda del cruce exhaustivo con el piloto

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76, coordinación](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7820704837) · [PR #172](https://github.com/xiidigital/PartyRole-Spec/pull/172) · [cruce de 300 filas](replicacion/fase-1-roles/cruce-piloto-E08.csv) · [auditoría](replicacion/fase-1-roles/auditoria-lotes-E08.md).

La revisión independiente del segundo P1 motivó cotejar las 267 filas residuales y las 33 de S-0268 con IDs/DOI, `piloto.csv`, `piloto-cierre-fase-0.csv`, `semillas.md`, `pases-piloto.md`, bibliografía y notas de cierre ya versionadas. Sin consultas nuevas ni relectura de fuentes, el cruce reconoce 13 filas de proveedor/capa con identificador exacto o duplicado explícito, correspondientes a 10 obras: 12/9 en residuales y 1/1 en S-0268. Se preservan nivel y versión: cinco filas de lectura completa (cuatro obras), cinco de lectura dirigida/parcial (cuatro obras) y tres filas de metadatos/título sin contenido leído (dos obras). Masolo W7250647378 se une a SRC-0002 solo por el campo explícito `duplicado_de`, sin DOI propio. Trubina W4405285128 usa el cierre/#79 para pp. 112–114, no el pase inicial de resumen como si fuese su estado final. Witt 2023 W4381888725 queda lectura dirigida, no libro completo, y en espera S-0268; Witt 2020 W3012288473 es un capítulo distinto sin lectura completa. Una fila S-0268 comparte el título del libro Witt sin ID/DOI coincidente y permanece como ambigüedad separada.

Esta adenda corrige los conteos de la nota de seguimiento inmediatamente anterior, que reflejaba solo las cinco lecturas completas ya reconocidas. Recuento residual actualizado: 252 filas sin cruce piloto exacto y ambiguas solo por metadatos; 12 filas/9 obras con antecedente exacto; tres seguimientos previos (#139 ×2, #137 ×1). Del total de 300, 287 no tienen cruce exacto ID/DOI; dentro de ellas hay una coincidencia de título no resolutiva. La capa conserva las 33 decisiones S-0268, incluida su distribución histórica, y no toca las etiquetas/exportaciones E-05. Ninguna correspondencia resuelve inclusión o exclusión E-08 ni ratifica E-06. Dos corridas offline del verificador dieron el mismo SHA-256, `f6b2b1891e5b4081e29f7eaeb1c02cad0cc101d6fb0d7e2adf80864bf9c39914`; el manifiesto de 30 archivos y los tres hashes de exportación E-05 pasan. Los P1 quedan sin resolver hasta la revisión del head exacto y el cotejo independiente de Muse; no se fusiona.

## 2026-12-18 · PR-12 · Cobertura parcial de recuperación

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #180](https://github.com/xiidigital/PartyRole-Spec/pull/180) · [matriz de cobertura](replicacion/fase-1-roles/cobertura-plan-20261218.md).

La conciliación documental registra ejecución E-05 para 1 de las 11 cadenas y 2 de las 22 combinaciones cadena–proveedor: OpenAlex p. 1 y p. 2, y Crossref p. 1. Diez cadenas no tienen ejecución documentada en los registros revisados; esto no prueba que no se consultaran fuera de ellos. Las 300 filas recuperadas son registros de proveedor, no obras distintas. Las páginas completas activaron la parada E-05 por rendimiento, no por agotamiento de los totales declarados.

El intento OpenAlex p. 2 con HTTP 401 permanece como S-0262. La continuación HTTP 200 de 100/270 está documentada en consultas.json y en los artefactos de página, con sus huellas; la fila de éxito en la bitácora de búsquedas sigue pendiente de conciliación y no se modifica en esta adenda. No se documentó una consulta de citas entrantes ni una ronda saturada; no se concluye ausencia de citas.

Los 267 registros residuales y las 33 filas S-0268 conservan estados de la propuesta E-08: no constituyen una decisión de inclusión ni un corpus final. E-05 no cambia, E-06 no se ratifica, y esta conciliación no cierra #131 ni la fase 1. No hubo consultas nuevas.

## 2026-12-18 · PR-12 · dos variantes de modelado conceptual

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7836330594) · [PR #183](https://github.com/xiidigital/PartyRole-Spec/pull/183) · [paquete y método](replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/README.md). Se documentaron las consultas ya ejecutadas `"role" "conceptual modelling"` y `"role" "conceptual modeling"` en OpenAlex/Crossref; no se reejecutaron. El conjunto tiene 600 filas de proveedor y 37 apariciones etiquetadas `PERTINENTE_TITULO`: 16 para cada variante OpenAlex, 4 en Crossref `modeling` y 1 en Crossref `modelling`. El cruce de esas filas da 18 valores de clave de deduplicación, no un conteo verificado de obras únicas. OpenAlex paró en p. 2 con 4/100 por variante; Crossref paró en p. 1 con 1/100 y 4/100. Los totales declarados no prueban agotamiento. Sin lectura de texto completo, selección ni inclusión final; E-05 permanece igual, E-06/E-08 no se ratifican. La verificación desde el árbol versionado confirmó huellas, 600 filas, los 37 registros, las 18 claves y dos reproducciones limpias idénticas. STATUS e índice añaden adendas sin sustituir la fila histórica PR-12 ni los seguimientos de otros PR.


## 2026-12-19 · PR-12 · recuperación E-05 de las combinaciones pendientes

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete de evidencia y verificador](replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/README.md). El entorno nuevo tuvo 30 GB libres y el conector GitHub confirmó `cesarbenjamindotnet`. Se verificó presencia booleana de `OPENALEX_API_KEY`, sin leer ni guardar el valor. Crossref se consultó con las ocho cadenas literales, `query.title`, corte 2026-12-12, 100 filas y cursor inicial `*`. Tras revisar títulos y corregir falsos positivos, las paradas E-05 válidas quedaron en 100 filas para siete celdas y 200 para la consulta de agentes/ontología organizacional: 900 filas, 38 P por título y 100 claves de obra por celda, 900 sumadas entre celdas. Las filas P son candidatas de lectura, no inclusiones; no se consultaron resúmenes ni texto completo. Las páginas sobrantes ya recuperadas se conservan separadas y no se cuentan. La paginación automática quedó suspendida hasta que una revisión humana registrada de la página previa autorice continuar. OpenAlex devolvió HTTP 400 en las ocho consultas porque no admite `title_and_abstract.search`; los errores no se registran como cero y no se sustituyeron por búsqueda de texto completo. El verificador offline confirmó filas, recibos, recuentos de cribado y parada E-05. No se cambió el protocolo ni se cerró #131.


## 2026-12-19 · PR-12 · corrección de sintaxis OpenAlex y cierre de recuperación E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [datos, recibos y verificador](replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/README.md). Se cotejó el protocolo E-05 y las guías oficiales de OpenAlex: title_and_abstract.search debe ir integrado al parámetro filter como filter=to_publication_date:2026-12-12,title_and_abstract.search:<consulta>. Los ocho HTTP 400 anteriores se debieron a que el cliente los envió como parámetros separados; se conservaron en archivos *-http400.json. Con urlencode y la clave solo en Authorization: Bearer, las ocho consultas corregidas devolvieron HTTP 200. Se recuperó y revisó la primera página de cada consulta; hubo páginas completas bajo 10 % P o agotamiento real antes de 100 filas. OpenAlex suma 441 filas/20 P; Crossref, 900/38 P. El cero de OpenAlex para la cadena 4 se distingue de los errores históricos. Los P son candidatos de título, no inclusión; no se consultaron resúmenes ni texto completo. El verificador offline pasó en 16/16 celdas. No se modificó E-05 ni se cerró #131.

### 2026-12-22 · PR-03 · cotejo dirigido O12 Toyoshima (2020b)

Sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`, registré en STATUS y el índice la lectura contenida en [#228](https://github.com/xiidigital/PartyRole-Spec/pull/228), sin modificar su evidencia ni cambiar #207. Comprobé el localizador frente a la nota versionada: §2.2, definición y realización en p. 65 con continuación del ejemplo en p. 66; la distinción de disposiciones de individuo/tipo está en p. 66. El localizador corregido responde al hallazgo; no resolví su estado de hilo. La identidad editorial se asocia al DOI `10.3233/AO-190219`; el registro atribuye la carga pública a Toyoshima y conserva el aviso de copyright. No hay copia versionada ni igualdad de bytes con la edición editorial demostrada. Sigue separado #227 por las dos micro-ubicaciones de SRC-0003, que no se reabrió. Esta lectura de O12 no añade obra, mención ni inclusión. En el contraste con #241, los pares de su cohorte de 30 I no sustituyen el original ni las llamadas de O12. No consulté fuentes ni descargué archivos.

### 2026-12-20 · PR-12 · precisión del corte de cobertura E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete, datos y verificadores](replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/README.md) · [conciliación de alcance](https://github.com/xiidigital/PartyRole-Spec/commit/c44480f7660355fb1de65ad79c700da316812dc7). Se precisa el estado documental sin alterar la cronología previa: las 22 combinaciones están documentadas, con 16 en este branch de #240 y seis ya integradas. Las 26 páginas y 2.241 apariciones corresponden al corte operativo histórico. Crossref-03 p2 conserva 7/100 P en su traza; la relectura homogénea 11/100 no la reemplaza ni adjudica la discrepancia. Si se adoptara ese 11/100, las páginas 3–5 ya archivadas llevarían condicionalmente al tope de 500 filas, no al agotamiento del total declarado. Las sobrelecturas no se agregan al corte histórico. No se cierra la adjudicación, #131 ni la fase 1; no hubo consultas nuevas.

### 2026-12-20 · PR-12 · citas entrantes de cuatro candidatas con P de texto

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete, recibos y verificador](replicacion/fase-1-roles/citas-entrantes-r3-20261220/README.md). Tras cotejar título, DOI, autor inicial y año en los registros R2, se consultó OpenAlex una vez por cada candidata con P de etapa 2 usada para contraste: Hulstijn, Weigand et al., Oruç–Aßmann y Grote. Se usó `filter=cites:<ID>,to_publication_date:2026-12-12`, `per_page=100`, cursor inicial `*`, y solo ID/DOI/título/año/autorías. La clave viajó exclusivamente en el encabezado Bearer; se verificó presencia sin leer ni guardar su valor. HTTP 200 en las cuatro; tres ceros reales y dos pares para Weigand, todos en una página. El cribado por título dio una P y una E1. La P (COMPASS, W7166826703) se cotejó de manera dirigida en el resumen y §§3, 3.1 y 7 de la edición ACL 2026; se decidió E1 por alcance porque evalúa políticas organizacionales para chatbots y no representa parties ni asignaciones o ejercicio de rol. El otro título de Weigand fue E1 bibliométrico. No hay inclusión formal ni nuevas obras elegibles en esta tanda; no equivale a saturación global. El verificador offline confirmó cuatro recibos, dos pares únicos y las dos decisiones. La fase 1 y #131 siguen abiertos.

### 2026-12-20 · PR-12 · cinco candidatas de R1/B1 para comparación

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [matriz de cotejo](replicacion/fase-1-roles/evaluacion-r1-b1-candidatas-20261220/README.md). Se verificaron las cinco propuestas de etapa 2 de [#235](https://github.com/xiidigital/PartyRole-Spec/pull/235) contra sus localizadores fijados. Cuatro ya tenían P en título/metadatos; W3161906559 estaba como prioridad B1 pendiente de resumen. Su ficha editorial y repositorio institucional muestran en el resumen roles y role mixins, por lo que agregué P de etapa 1 en el registro nuevo sin cambiar el estado histórico B1. Las cinco obras pasan como P de etapa 2 a comparación; sus procedencias se concilian en 10 pares R1/R2. No se cambia `piloto.csv`, no se aprueba inclusión formal y se conserva el límite de que el mecanismo conceptual no acredita asignación o acto real. Verificador offline y huellas pasan. Siguiente paso: ronda `cites` por estos cinco IDs, una página revisada antes de continuar.

### 2026-12-20 · PR-12 · recuperación y cribado inicial de citas R4

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete, recibos y verificador](replicacion/fase-1-roles/citas-entrantes-r4-20261220/README.md). Se verificaron las cinco semillas del cotejo R1/B1 y se consultó `cites` una vez por ID con corte E-05, cursor inicial y 100 por página. OpenAlex respondió HTTP 200 en todas: 14, 86, 0, 53 y 1 filas. Cada respuesta quedó agotada en la página 1; la de 0 es cero real. El paquete conserva 154 aristas y cribó las 154: 111 P pendientes de resumen/texto, 23 E1 por título/metadatos y 20 D por ID ya presente; W3199651620 aparece en dos semillas y queda una sola obra con dos procedencias. No se infiere inclusión ni saturación. Verificador read-only confirmado. La siguiente tarea es revisar las P por resumen/texto y conciliar versiones antes de cualquier decisión final de inclusión.

### 2026-12-20 · PR-12 · adjudicación de la cola prioritaria de #131

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [adjudicación y reproducción](replicacion/fase-1-roles/adjudicacion-cohorte-15-20261220/README.md). Apliqué el instrumento vigente a la cola de 15 IDs que #131 identificó. Se registran nueve I en `piloto.csv`: cuatro textos ya evaluados, cuatro de las cinco candidatas R1/B1 y la lectura previa de Boella reutilizada sin repetirla. W2998269553 se conserva como comparador contextual. E-CARGO queda A por versión; Kozaki, Meertens, Guizzardi y Fukazawa quedan pendientes de texto/versión, sin inferir inclusión o exclusión desde el resumen. La R3 de las cuatro I textuales produjo cero nuevas elegibles. La R4 queda recuperada, aunque sus 111 apariciones P corresponden a 110 IDs únicos y requieren etapa 2. No se cambió E-05, no se ratificó E-08 y no se declara finalizada la fase 1.


### 2026-12-24 · PR-12 · conciliación del cotejo de procedencia Kühn 2014

[#231](https://github.com/xiidigital/PartyRole-Spec/pull/231) conserva la [adenda](replicacion/fase-1-roles/cotejo-procedencia-r1-kuhn-2014-qucosa.md). Verifiqué la fila R1 de W1895539387 y DOI 10.1007/978-3-319-11245-9_8 en `cribado-163-obras.csv`, blob `24dcbaa73dcc914e91d74dde736f712424c98393`, línea 13. Se distingue la coincidencia de fichas Qucosa/Springer del cotejo previo de pasajes (#131, comentario 7832400269). El PDF no fue legible en ese cotejo de metadatos, no se reintentó y no hay permiso de redistribución comprobado. Se conserva P de origen y no se añade una decisión formal. CROM 2015 (#188) sigue siendo otra obra.

### 2026-12-20 · PR-12 · relectura aditiva de citas entrantes R4

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete, recibos y verificador](replicacion/fase-1-roles/citas-entrantes-r4-20261220/README.md). Se enriquecieron por ID las 110 obras únicas que tenían P en el cribado histórico, con tres lotes OpenAlex HTTP 200 de 40, 40 y 30 IDs; se conservaron únicamente metadatos bibliográficos, presencia/longitud/huella de resumen y recibos saneados. No hubo nueva consulta de citas. Había resumen para 79 obras y faltaba para 31. El cribado aditivo por título/resumen dio 40 P que requieren texto completo, 47 D sin exclusión definitiva y 23 E1; las 111 apariciones R4 originales preservan sus procedencias y no se reetiquetan. El verificador confirma 110 IDs, 111 apariciones, 40/47/23, referencias a recibos y controles negativos. No hay inclusión formal de estas citas; 40 textos completos y 47 dudosas aún requieren revisión, así que la fase 1 permanece abierta.


### 2026-12-20 · PR-12 · localización de textos R4

Para los 40 IDs P se consultó OpenAlex por ID exacto y solo para campos `open_access`, ubicaciones y versión. El recibo [acceso-texto-completo-p.json](replicacion/fase-1-roles/citas-entrantes-r4-20261220/acceso-texto-completo-p.json) devuelve 40/40; 26 están marcados como Open Access con ubicación y 14 no tienen ubicación OA registrada. La clasificación no implica que el PDF se haya abierto o que su versión sea la pertinente; la revisión textual permanece pendiente.

### 2026-12-21 · PR-12 · reconciliación de la cohorte y bloqueos de revisión

En el head de revisión `ad44347` confirmé 30 I únicas en `piloto.csv`: siete I heredadas de `main`, sin cambios, y 23 altas, todas con motivo de etapa 2 y localizador. La cola inicial de 15 tiene 13 I, W2998269553 como comparador contextual fuera de inclusión directa y E-CARGO (W4213032647) en A por versión. Diez I adicionales corresponden a comparadores R4 posteriores. El verificador de selección se actualizó para validar ambas capas con controles negativos en memoria. La adjudicación de cobertura [a751aed](https://github.com/xiidigital/PartyRole-Spec/commit/a751aed194b8df0ca2160b0c538bfe45f63cd27f) mantiene 7/100 P como histórico, 11/100 solo como sensibilidad y 300 excedentes fuera. La fase 1 sigue abierta: faltan selección, cotejos salientes y una ronda de citas completa. Verificadores offline, huellas y `diff --check` se comprueban en este corte; no se afirma ejecución de CI.

### 2026-12-22 · PR-03 · límites de conservación de O03/O05/O14

Sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`, actualicé la ficha de [#225](https://github.com/xiidigital/PartyRole-Spec/pull/225) para responder al P1 de conservación: O03 (copyright reservado) y O14 (permiso no verificado) se mantienen exploratorios en lo tocante a reproducción local del texto. Las páginas/número de bytes/SHA-256 versionadas identifican las copias servidas el 19-dic, no prueban igualdad con el primer archivo leído y no conceden permiso. O05 queda limitado al resumen editorial en #225; la vista HTML de tercero descrita en #239 es otra manifestación y su procedencia/bytes siguen sin verificarse. Mantengo la diferencia sin resolver, no agrego fuentes y no convierto falta de acceso en exclusión. STATUS recoge los límites y este registro responde al P1 de seguimiento. No alteré el corte 15 menciones/14 obras de #207, la selección ni el protocolo; las 38 aristas de #241 pertenecen a la cohorte E-05 de 30 I y no reemplazan estos cotejos PR-03.

### 2026-12-22 · PR-12 · conciliación de D aditivos R4

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7904515727) · [matriz](replicacion/fase-1-roles/evaluacion-disposiciones-r4-d-20261222.csv) · [verificador](replicacion/fase-1-roles/reconciliar_d_r4.py). Concilié los 47 IDs D contra el cruce de `main` y los dictámenes ya versionados, sin relecturas ni consultas a índices. Resultado: 5 I formales ya reutilizables, 36 disposiciones aditivas preexistentes sustentadas en el expediente y 6 pendientes reales: cinco por texto/versión y W15871500 por falta del cuerpo de la edición exacta. La cifra anterior de 41 era el saldo sin decisión formal reutilizable en `main`, no el número actual sin evidencia. Verificador: 47 IDs únicos, disjunción con las 35 P, negativos de omisión/duplicación detectados; cero cambios a etiquetas históricas y cero inclusiones formales añadidas. No se modificó E-05, #207 ni `piloto.csv`; quedan selección textual formal, salientes y ronda completa de citas para cerrar fase 1.

### 2026-12-21 · PR-12 · pasada directa de textos pendientes R4

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7904707282) · [adenda/lista mínima](replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.md) · [matriz](replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.csv) · [reporte](replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.json) · [verificador](replicacion/fase-1-roles/verificar_pasada_textual_p_d_r4.py). Revisé una vez 24 P y seis D reales mediante textos completos y rutas directas ya constaban en el expediente. Cuatro P pasan a contraste técnico; W1529717444 es duplicado de W2399729479 y conserva su procedencia; quedan 19 P y seis D sin texto exacto suficiente. No se añadieron inclusiones ni se cambiaron etiquetas, selección o E-05. Los controles offline comprueban 30 IDs únicos, balance, cero I y negativos de omisión, duplicación y dictamen; el JSON fija huellas de insumos. En W1555191384, W2167427590, W1769989737 y W2057509737 la captura no conservó HTTP/cuerpo, por lo que no se asignó estado y no hubo reintento. Los nombres históricos `20261222` se preservan; esta entrada corresponde al 21 dic. Ciudad de México. Fase 1 sigue abierta; falta obtener los 25 textos/datos listados y después decidir formalmente, sin tratar un pase a contraste como inclusión.

### 2026-12-21 · PR-12 · contraste comparativo y orden de recuperación R4

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7905495933) · [adenda](replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.md). Crucé los cuatro textos ya leídos con los pasajes de las I de `piloto.csv`: Rumer aporta instancias de relación con participantes tipados e invariantes conjuntos, y Pradel/Scala colaboraciones entre objetos rol con binding dinámico; propongo ambos como comparadores técnicos, no I oficiales. Tinnemeier y Baldoni/JADE corroboran mecanismos organizacionales/operativos ya cubiertos. La matriz ordena los 25 expedientes por impacto técnico: 14 posibles solicitudes futuras, seis diferidos solo por prioridad y cinco con metadatos por confirmar. No se envió solicitud, no se reintentó acceso y no se tocó #207, E-05 o la selección. Los controles reproducen la partición exacta, las propuestas y el negativo de categoría; fase 1 continúa abierta. El manifiesto completo conserva una discordancia histórica no relacionada en `auditoria-alcance-E08.md`, idéntica al head previo; los ocho hashes de este corte sí pasan.

### 2026-12-21 · PR-12 · cotejo de issues para documentos R4 prioritarios

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · [resultado por ID](replicacion/fase-1-roles/solicitudes-documentales-prioridad-r4-20261221.md) · [CSV y generador](replicacion/fase-1-roles/solicitudes-documentales-prioridad-r4-20261221.csv) · [reporte reproducible](replicacion/fase-1-roles/solicitudes-documentales-prioridad-r4-20261221.json). Cotejé issues abiertos y cerrados por DOI/título y variantes ya registradas para los 14 IDs prioritarios; no apareció issue documental específico. La auto-review rechazó la primera creación intentada, para W2167427590, y su respuesta pidió no abrir issues públicos y dejar la referencia en #76/#131/#222 o en artefactos. No creé ningún issue, no reutilicé uno general como duplicado ni intenté los otros 11 casos precisos por otra vía. Dos expedientes se retuvieron antes de pedir documento: W1769989737 requiere fijar edición/páginas y W2012264922 resolver conflicto de paginación. El verificador confirma 14 IDs únicos, 0 issues creados/reutilizados y detecta negativos de omisión, duplicación y cambio de estado. No procesé los 11 casos de menor prioridad. Se puede avanzar aparte con el cotejo de referencias salientes de Tinnemeier, Balzer/Rumer, Baldoni/JADE y Pradel/Scala. No cambió la selección, E-05 ni la fase abierta.

### 2026-12-21 · PR-12 · cotejo de referencias salientes de cuatro comparadores

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7906163349) · [informe y matriz](replicacion/fase-1-roles/salientes-cuatro-comparadores-20261221.md) · [CSV/JSON](replicacion/fase-1-roles/salientes-cuatro-comparadores-20261221.csv) · [verificador](replicacion/fase-1-roles/verificar_salientes_cuatro_comparadores.py). Revisé el inventario local: existen notas de lectura con pasajes/cuerpo y mecanismos para Tinnemeier, Balzer/Rumer, Baldoni/JADE y Pradel/Scala, pero no sus copias completas ni bibliografías. No inferí destinos ni convertí la falta de bibliografía guardada en un cero de citas. La matriz deja 4 orígenes y 0 aristas verificadas; separa cita en cuerpo, bibliografía sola, coincidencia exacta y coincidencia de familia/tema como no cotejadas. Conserva W1529717444 como alias/procedencia de W2399729479, una obra y no una cita. El verificador offline reproduce CSV/JSON y detecta omisión, duplicación y destino inventado. No hubo red, nuevas obras, cambios a capturas, E-05, selección, #3 o #207. Con los PDF guardados SRC-0012 y SRC-0178 podría prepararse otra tanda de salientes tras fijar pertinencia; para terminar estos cuatro faltan las cuatro versiones con bibliografías/paginación.


### 2026-12-21 · PR-12 · cotejo saliente de seis fuentes contra inventario

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · [adenda](replicacion/fase-1-roles/salientes-inventario-20261221.md) · [matriz y manifiesto](replicacion/fase-1-roles/salientes-inventario-20261221.csv) · [verificador](replicacion/fase-1-roles/verificar_salientes_inventario.py). Verifiqué primero el historial de referencias salientes: no había aristas de estos seis orígenes/ediciones ya cotejadas; los seis registros estaban bloqueados o reservados como potenciales. Revisé las cuatro versiones directas públicas ya identificadas y los dos PDF archivados; registré 36 coincidencias exactas con el inventario y una relación de familia no exacta. SRC-0178 aporta cero títulos/DOI exactos al inventario fijado, no cero citas. Preservé alias/procedencias y distingo bibliografía de mención en cuerpo y tema de mecanismo formal. El verificador confirma integridad y negativos de omisión, duplicación y cambio de etiqueta. Eliminé los PDF temporales y no los incorporé. No usé índices ni nuevos textos y no cambié E-05, selección, #3 o #207. Este cotejo no es una ronda E-05 ni cierre de fase.


### 2026-12-21 · PR-12 · revisión preintegración E-05

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · [matriz de puertas y prueba aislada](replicacion/fase-1-roles/revision-preintegracion-20261221.md). Comparé `main` `b5f3f04` con `fd4e3d5` y reproduje la rama en un worktree temporal. Pasan los verificadores de cobertura 22, sensibilidad, lectura, selección 30 I, R4, salientes y solicitudes; `diff --check` pasa. El único error de hash es `auditoria-alcance-E08.md`, también presente en main: `a9cdf333` añadió ocho líneas sin actualizar `SHA256SUMS`; no alteré ese historial. Reutilicé el balance de recibos 15/30 porque no hay recibos entrantes nuevos posteriores; enumeré las otras 15 semillas. Aclaré en el artefacto qué puertas de E-05 están cubiertas, cuáles permanecen abiertas y por qué R1–R4 no son una ronda completa. No consulté índices, no repetí cotejos de seis bibliografías, no toqué selección/protocolo/#3/#207 y no fusioné. La ronda de citas requiere autorización concreta para 15 consultas exactas; revisión, integración parcial y cierre de fase son distintos.


### 2026-12-21 · PR-12 · procedencia de huella E-08 y control negativo

En el reclamo [#76, comentario 7907105207](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7907105207) verifiqué `a9cdf333` contra su padre y el `main` vigente. El SHA anterior `241c1c75…` coincide con el archivo del padre; `a9cdf333` añade ocho líneas, produce blob `3cc0ca0a…` y SHA vigente `25bdd5ce…`, idénticos a `main`, sin cambios posteriores del archivo. Actualicé la entrada de `SHA256SUMS`, no el artefacto E-08. Agregué al test E-08 un control negativo que altera bytes en temporal y confirma rechazo por hash sin mutación adicional. Se reprodujo el conjunto aislado, sin red.

### 2026-12-21 · PR-12 · revisión titular integral R5

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76, comentario 7914295798](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7914295798) · [matriz por obra](replicacion/fase-1-roles/citas-entrantes-r5-20261221/evaluacion-titular-integral-r5.csv) · [método y verificadores](replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md). Crucé los 373 IDs pendientes con los artefactos versionados de main y #222 mediante ID, DOI normalizado y título+autor inicial+año exactos, sin fusionar por semejanza. Encontré 16 coincidencias exactas; una E1 previa de R4 se reutiliza, y dos filas conservan propuestas históricas no finales. La lectura titular aditiva da 66 propuestas E1 individualizadas, 29 pases a resumen por mecanismos plausibles y 277 casos ambiguos. La capa no es selección oficial. Dos generaciones dieron SHA-256 idéntico; verificadores existentes y nuevos pasan, con negativos de omisión, duplicidad y cambio de decisión. No hubo consultas, descargas, cambios a R5 original, protocolo o selección; siguen faltando resúmenes/textos y una ronda completa de citas entrantes.

### 2026-12-21 · PR-12 · cruce corregido de citantes R5 contra R1–R4

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76, comentario 7915679939](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7915679939) · [método, matriz e inventario](replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md#cruce-corregido-de-citantes-contra-r1r4--2026-12-21). Detecté que el cruce anterior elegía el primer encabezado que contenía `id` y, en R2, agregaba también el objeto semilla como citante. Dejé intactos ese CSV, los recibos y las etiquetas y añadí un cruce con esquemas canónicos fijados por ronda. R1 (pares CSV), R2 (`seed_id` + `citing_work.openalex_id`) y R3/R4 (recibos de página) suman 790 aristas y 698 IDs citantes. Frente a las 464 apariciones/445 IDs R5: 70/65 son matches exactos por ID; 57/53 comparten DOI y todas también coinciden en ID; alias a otro ID=0; coincidencias solo por semilla=0. R4 confirma 29 apariciones/25 IDs, con P18/D4/E1=3 por identidad; las 21 P, 5 D y 3 E1 por apariciones incluyen repeticiones de procedencia. W7155166244, W7138059259 y W7130622159 son los tres exactos E1 históricos, el último sin DOI. El cruce incorpora separadamente 387 apariciones/373 IDs de la matriz titular y 397/383 de la disposición editorial. Dos reconstrucciones dieron bytes idénticos; el verificador nuevo detecta omisión, duplicidad y etiqueta, y pasan los verificadores R5 y titular existentes. El resultado reduce revisión de identidad pero no cambia decisión, elegibilidad ni selección: 380 IDs siguen sin citante-ID exacto previo y requieren el tratamiento editorial ya registrado. No hice consultas, descargas ni cambios a E-05; no se concluye saturación o cierre de fase 1.


### 2026-12-21 · PR-12 · inventario offline de disponibilidad textual R5

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76, comentario 7916193176](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7916193176) · [adenda, CSV y reproducción](replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md#disponibilidad-de-resúmenes-y-textos-archivados--2026-12-21). Cotejé por ID y DOI corroborado los recibos, decisiones, metadatos y fuentes textuales ya versionados, sin búsquedas ni descargas. En los 383 IDs editoriales no encontré resumen textual ni texto completo candidato identificable. Tres E1 exactos de R4 se reutilizan; el saldo único es 380 (29 P, 8 mecanismos, 277 ambiguos, 66 E1 propuestas). Separé 62 IDs/67 apariciones ya D por título fuera de esa matriz; junto con 397 apariciones editoriales reconcilian 464 apariciones/445 IDs sin reclasificar ni borrar procedencia. Ocho registros exactos aportan solo metadatos y una mención bibliográfica no aporta texto. El verificador confirma locators/etiquetas/hashes y negativos de omisión, duplicidad y evidencia alterada; dos generaciones dieron los mismos bytes. La discrepancia SHA del README R2 se reporta aparte y no se alteró. Falta material textual por versión, adjudicación de E1 conforme al protocolo y completar la ronda de citas; no se declara saturación ni cierre de fase.


### 2026-12-21 · PR-12 · adjudicación titular E-05 y saldo de citas

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamos [#76/7917124702](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7917124702) y [#131/7917121960](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7917121960) · [matriz E1, prioridad 37 y ruta de cierre](replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md#adjudicación-e1-de-etapa-1-y-priorización-de-mecanismos--2026-12-21). Apliqué E-05 por título/metadatos: 60 de las 66 propuestas E1 se adjudican como E1 de etapa 1; seis pasan a P porque el título deja duda sobre party, colectivo, trabajo en plataforma o relación social. No asigné E2 ni I, no reescribí `cribado-r5.csv` ni la selección oficial. Ordené 37 mecanismos potenciales (29 P y ocho registros técnicos) según impacto, con 18 directos y 19 contextuales/posibles solapamientos; para cada uno indiqué evidencia mínima y resultado que podría cambiar. Los 15 recibos R5 HTTP 200 coinciden exactamente con las 15 I sin recibo del balance previo: 30/30 I tienen recibo de semilla. La ronda de citas sigue abierta porque los resultados deben resolverse y repetirse sobre nuevas incorporaciones hasta completar una ronda sin nuevas elegibles, con salientes revisadas para cada texto elegible. La cobertura permanece en 22/22 celdas. No se consultaron proveedores ni se descargó o solicitó texto. Verificadores nuevos y existentes pasan; dos generaciones idénticas.

### 2026-12-22 · PR-12 · adjudicación R4 y cotejo saliente integrado

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241) · [#242](https://github.com/xiidigital/PartyRole-Spec/pull/242) · [#243](https://github.com/xiidigital/PartyRole-Spec/pull/243) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7940205877). Fecha y hora de cierre documental: 22-12-2026, CDMX. En el corte saliente fijado de 30 I concilié 38 aristas distintas y 16/16 orígenes previamente sin traza, sin convertir bibliografías parciales en exhaustivas. Dos ejecuciones del verificador Python, cinco huellas y dos ejecuciones del verificador aditivo en Node 24.24.0 confirmaron el saldo y el negativo de duplicación, desde head `6093728` limpio; #241 integrado en `c54dce4`. [Artefactos salientes](replicacion/fase-1-roles/salientes-30i-20261221/README.md) y [veredicto](https://github.com/xiidigital/PartyRole-Spec/pull/241#issuecomment-7939465448).

Consolidé las 47 D de R4: 5 I reutilizables de main, 6 A y 36 propuestas (29 E1, 1 E2, 1 D, 5 I propuestas), con [matriz](replicacion/fase-1-roles/adjudicacion-r4-d-20261222.csv) y [verificador](replicacion/fase-1-roles/verificar-adjudicacion-r4-d-20261222.mjs). Desde copia limpia, head `3009d5d`, dos ejecuciones de Node v24.24.0 (la segunda sin lazy-fetch) reprodujeron el mismo saldo; la sustitución de ID manteniendo cardinalidad se rechazó. #242 fusionado `58776a1`. Para las 35 P restantes, [matriz](replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv) y [verificador](replicacion/fase-1-roles/verificar-adjudicacion-r4-p-20261222.mjs) en #243, head comprobado `a2016017`, Node v24.24.0: dos corridas reproducen 21 I propuestas, 5 E1, 1 D y 8 A; 15 familias descriptivas y sustitución de ID rechazada. Estado git limpio en ambas copias. El balance vigente de los 110 IDs de R4 distingue 10 I previas, 23 E1 etapa 1, 63 propuestas y 14 A. Las 26 I propuestas no tienen todavía recibo propio de semilla entre R1–R5; no equivalen a altas formales ni mecanismos independientes. No se consultaron índices, no se cambió `piloto.csv` ni se declaró clausurada la fase. Se documentan ahora las observaciones de seguimiento de #242 y #243 en estos dos archivos, sin alterar sus evidencias. Siguiente: revisión de pertinencia por mecanismo y genealogía, integración formal y completar el rastreo saliente y la comprobación de parada conforme E-05.


### 2026-12-22 · PR-03 · seguimiento de O05 y cotejo de #241

Sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`, incorporo seguimiento aditivo para el P1 de #239 en `STATUS.md`, este registro y el índice; no cambio el paquete de lectura ni sus cifras. El corte histórico de [#207](https://github.com/xiidigital/PartyRole-Spec/pull/207) sigue siendo 15 menciones/14 obras, ocho con cotejo directo y seis sin cotejo directo en ese corte; la revisión exacta de su head `9552d9f97ca8dcfdf3f504e91d0909af504948e2` tuvo resultado limpio. La adenda [#239, O05](replicacion/pr03-adenda-o05-turner-2005-20261219.md) identifica editorialmente el artículo de Turner (2005), DOI `10.1093/logcom/exi052`, pp. 623–662; preserva la discrepancia de pp. 623–663 en la referencia citante. La adenda informa pasajes de una vista HTML pública de tercero, pero no acredita identidad del cargador, procedencia, licencia ni bytes. La ficha conjunta [#225](https://github.com/xiidigital/PartyRole-Spec/pull/225) refiere resumen/ficha editorial y declara no haber localizado pasajes del artículo. Mantengo esa diferencia entre manifestaciones como pendiente de reconciliación; no promuevo la lectura del cuerpo a evidencia reproducible, no excluyo por acceso y no transfiero contenido del informe de 2004. El bloqueo de procedencia de [#226](https://github.com/xiidigital/PartyRole-Spec/issues/226) sigue abierto.

Concilié las 38 aristas salientes ya integradas por [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241) contra el corte PR-03: son una cohorte distinta, de citas dirigidas desde las 30 I de fase 1. En su CSV base aparece `W3135634956 → W7250647378` como referencia bibliográfica sola; no es una de las 15 menciones O01–O14 de #207 y no sustituye el cotejo O05. No hay identidad de origen/destino que convierta esos datos en la misma evidencia de pasaje, versión o licencia. No se hicieron búsquedas, no se descargaron fuentes, no se cambió selección ni protocolo.

### 2026-12-22 · PR-12 · Selección R4-P, CDMX

Sobre `972e4dc`, y sin consultar índices, contrasté las 21 propuestas con las 30 I vigentes por mecanismo y familia ([#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7941039101)). Apliqué los criterios de elegibilidad vigentes al [conjunto de 35 P](replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv) preservando cada fila previa de [piloto.csv](piloto.csv), las procedencias y la evidencia localizada. La selección propuesta en esta rama suma 21 I de contraste, cinco E1, ocho A y un D con destino W2399729479; 72 filas totales y 51 I si se integra. No se cuentan como 21 mecanismos independientes. Los casos de acceso y reservas de edición se mantienen explícitos, sin equiparar manifestaciones. Control de conjunto exacto, conservación de filas, enlace de duplicado y pruebas negativas en [verificador](replicacion/fase-1-roles/verificar-seleccion-formal-r4-p-20261222.mjs). R4-D sigue bajo revisión separada; no se alteró el protocolo, las capturas o los recibos históricos. Siguiente: verificar el expediente e integrar tras revisión; cotejar salientes y recibos propios de las nuevas I y completar parada E-05. No se ejecutaron nuevas consultas.


### 2026-12-22 · PR-12 · conciliación finita E1 R4/R5 (#245)

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [artefacto reproducible](replicacion/fase-1-roles/conciliacion-e1-r4-r5-20261222/README.md). Concilié las 23 E1 históricas de R4 con las 60 E1 propuestas de etapa 1 R5 usando los IDs exactos y razones/localizadores ya registrados. No hay IDs repetidos entre conjuntos, en `piloto.csv` de `main` `972e4dc55ff833672e90890c32ce9b83bddc5788` ni en las 35 disposiciones R4-P de #244; tampoco DOI duplicado o clave título/autor/año repetida cuando no hay DOI. W7130622159 es una E1 R4 reutilizada en R5 pero queda fuera de las 60 propuestas; no se fusionaron familias ni títulos ambiguos. Las razones de E1 etapa 1 están respaldadas por metadatos y la regla de E-05 §§89–100; esto no formaliza altas en `piloto.csv`, no resuelve los demás estados R5 y no acredita una ronda completa sin nuevas obras.

El verificador independiente reconstruye de forma inmutable los cuatro CSV de entrada con `git show <SHA-base>:<ruta>`, para que cambios posteriores del checkout no cambien el cotejo. Dos corridas en copias limpias reprodujeron 83 filas y pasaron negativos de ID, razón y omisión; `sha256sum -c` también pasó. En el relevo se recuperó la lista de 17 IDs, cruzada en [#131/7943073177](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7943073177): cero están en `piloto.csv` base; W4250862576 aparece en #244; la matriz E1 de #245 no los contiene; no coinciden con los destinos versionados de #241. El original privado y su SHA no están disponibles/verificados, y la cohorte de 21 localizadores sigue incompleta: el relevo comunica tres de W2108234081 y dos apariciones de W4296437970, pero los archivos actuales solo corroboran una de W429. Los localizadores R2/R4/R5 citados en el comentario son otros registros de llegada y no se suman como localizadores de ese corte. El cotejo #241 tiene 38 pares/12 destinos y 16/16 orígenes con alguna arista, no bibliografías completas; #207 conserva otro corte de 15 menciones/14 obras. En #240 ya están cubiertos 1.131 registros D/cada décimo (1012 + 223 − 104 solapados), en 20 celdas con casos y dos vacías; todas las segundas lecturas siguen como `PROPUESTA_NO_FINAL`. Próximo paso: cotejar las P ya registradas por ID/DOI y resolver propuestas no finales según E-05, sin repetir la cobertura ni inventar bibliografías exhaustivas. No se editó `piloto.csv` ni el PR #244.

### 2026-12-22 · PR-12 · adjudicación R4 y cotejo saliente integrado

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241) · [#242](https://github.com/xiidigital/PartyRole-Spec/pull/242) · [#243](https://github.com/xiidigital/PartyRole-Spec/pull/243) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7940205877). Fecha y hora de cierre documental: 22-12-2026, CDMX. En el corte saliente fijado de 30 I concilié 38 aristas distintas y 16/16 orígenes previamente sin traza, sin convertir bibliografías parciales en exhaustivas. Dos ejecuciones del verificador Python, cinco huellas y dos ejecuciones del verificador aditivo en Node 24.24.0 confirmaron el saldo y el negativo de duplicación, desde head `6093728` limpio; #241 integrado en `c54dce4`. [Artefactos salientes](replicacion/fase-1-roles/salientes-30i-20261221/README.md) y [veredicto](https://github.com/xiidigital/PartyRole-Spec/pull/241#issuecomment-7939465448).

Consolidé las 47 D de R4: 5 I reutilizables de main, 6 A y 36 propuestas (29 E1, 1 E2, 1 D, 5 I propuestas), con [matriz](replicacion/fase-1-roles/adjudicacion-r4-d-20261222.csv) y [verificador](replicacion/fase-1-roles/verificar-adjudicacion-r4-d-20261222.mjs). Desde copia limpia, head `3009d5d`, dos ejecuciones de Node v24.24.0 (la segunda sin lazy-fetch) reprodujeron el mismo saldo; la sustitución de ID manteniendo cardinalidad se rechazó. #242 fusionado `58776a1`. Para las 35 P restantes, [matriz](replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv) y [verificador](replicacion/fase-1-roles/verificar-adjudicacion-r4-p-20261222.mjs) en #243, head comprobado `a2016017`, Node v24.24.0: dos corridas reproducen 21 I propuestas, 5 E1, 1 D y 8 A; 15 familias descriptivas y sustitución de ID rechazada. Estado git limpio en ambas copias. El balance vigente de los 110 IDs de R4 distingue 10 I previas, 23 E1 etapa 1, 63 propuestas y 14 A. Las 26 I propuestas no tienen todavía recibo propio de semilla entre R1–R5; no equivalen a altas formales ni mecanismos independientes. No se consultaron índices, no se cambió `piloto.csv` ni se declaró clausurada la fase. Se documentan ahora las observaciones de seguimiento de #242 y #243 en estos dos archivos, sin alterar sus evidencias. Siguiente: revisión de pertinencia por mecanismo y genealogía, integración formal y completar el rastreo saliente y la comprobación de parada conforme E-05.
### 2026-12-22 · PR-12 · adjudicación conservadora de 1.131 filas E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [matriz completa, conteo por celda y verificador](replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/README.md). Tras la revisión limpia del head `026decc497`, construí una disposición aditiva del CSV de #240 desde el blob fijado `972e4dc55ff833672e90890c32ce9b83bddc5788`. Validé por el título completo y documenté individualmente 36 apariciones como E1 por procesos biológicos, médicos, ecológicos, hidrológicos, climáticos o mecánicos sin party ni asignación; las 36 son 18 IDs que aparecen en variantes `modeling`/`modelling`, conservadas como procedencias. Preservé las 1.131 claves y la matriz original (1.012 D, 223 décimos y 104 intersecciones). El saldo queda 560 D dudosas, 501 propuestas `AJENO_TITULO` sin ratificar y 34 P sin promoción. Cruces fijados a base `972e4dc`, #244 `a08523be` y #245 `026decc4`: tres matches de identidad con el piloto (I previa W2121939662; P W4381888725 y W4405285128), cero con las 35 disposiciones R4-P y cero con las 83 E1 del PR. Se preservan todos los estados previos. El cruce offline adicional de las 13 aristas salientes y 12 referencias delimitadas de #210/#211 arroja cero ID/DOI exactos contra las E1 nuevas. No repetí los tres DOI que el cotejo previo ya declaró ausentes, no consulté índices ni textos y no inferí cobertura bibliográfica de una arista. El generador reproduce desde blobs Git y comprueba motivos, cardinalidad, conteos, colisiones y negativos de omisión/ID/título/razón/promoción. La selección del piloto y #244 siguen intactos; E-05 no cambia, no hay ronda completa sin nuevas obras y la fase 1 sigue abierta. Próxima acción: revisar el saldo 501 solo en los casos donde títulos y metadatos existentes permitan una razón final exacta; reservar lectura textual para los 560 D que no se resuelvan con evidencia ya disponible.

### 2026-12-22 · PR-12 · segunda lectura E-05 completa: 501 AJENO + 560 D

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [matriz y reproducción](replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/README.md). Tras comprobar que terminó la revisión del head anterior `026decc497`, completé la pasada finita sin consultas ni nuevos textos. En las 501 filas AJENO restantes adjudico 12 E1 por objeto titular explícito, 405 P para nivel textual, 83 D por insuficiencia/ambigüedad del título y una coincidencia exacta con W4405285128, ya P/A en piloto. Conservé la fila de origen, localizador e identidad exacta; 67 componentes internos cubren 135 apariciones y 68 excedentes. En las 560 D, 526 pasan a revisión textual por mecanismo/objeto explícito, 33 continúan D pendientes de texto y una coincide con W4381888725, ya P/A. Son 50 componentes exactos, 100 filas y 50 excedentes; no se encuentran coincidencias con R4-P ni con las E1 revisadas. No asumí acceso ni convertí proveedor-fil a documento requerido. El corte integrado conserva las 1.131 claves, las 36 E1 anteriores byte por byte, la matriz original de 1.012 D/223 décimos/104 compartidas y las 34 P. Suma 48 E1, 931 P revisadas, 2 duplicados P/A, 34 P originales y 116 D; no hay inclusión nueva ni cierre de fase. `verificar_lote_completo.py` escribe matriz íntegra, recuento por celda, resultados JSON y huellas; los negativos comprueban omisión, duplicación y promoción prohibida. Los próximos pasos son resolver las 116 D con evidencia textual admitida y procesar las unidades P en el nivel correspondiente, manteniendo #244/piloto/protocolo intactos. No se repitieron ni ampliaron búsquedas de índices.

### 2026-12-22 · PR-12 · cola exacta y referencias locales E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [cola y verificador](replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/README.md). Tras revisar el resultado automatizado del head `3bef819b`, confirmé dos hallazgos sustantivos nuevos. La revisión siguiente del head `0c52230e` encontró que los localizadores CSV no contaban la cabecera y apuntaban una fila antes; cambié la numeración a línea física, verifiqué la fila física 9 y el puntero `fuentes_s0268/10` de W4405824083, y añadí el control de cabecera. Dos worktrees limpios reproducen el head final, la segunda pasada con `GIT_NO_LAZY_FETCH=1`. Fijé R4-P al blob del commit `972e4dc55ff833672e90890c32ce9b83bddc5788`, disponible en el historial local; el validador ahora compara las 12 claves y motivos E1 nuevos, por lo que no acepta permutar una E1/P con igual recuento. No cambié estados de hilos ni los dictámenes de las 36 E1 anteriores. El cruce offline de 1.083 apariciones produjo 965 identidades exactas y 3.573 localizadores de evidencia ya versionada. Reutilicé la evidencia exacta para dos E1 aditivas: W4405883415 (SRC-0178, texto completo, pp. 6–10 y 16–20) y W4405824083 (registro de revisión de texto completo de `fuentes-corte.csv`, fila física 9; sin copia local del original). En ambos casos la exclusión se basa en el objeto y la ausencia de mecanismo técnico, no en género aislado; no se ratifica E-08 ni se altera la matriz original. El saldo por identidad es 872 P (961 apariciones), 87 D (116 apariciones), dos I preexistentes y dos P/A. La expansión por alias exacto reconcilia W1577370705 y W2121939662 con sus I en `piloto.csv`; W4381888725 y W4405285128 siguen A. El cruce de las 38 aristas dirigidas de #241 encuentra cuatro aristas a W2121939662 ya I. El inventario de referencias de SRC-0012 conserva tres destinos exactos: W1577370705 y W2121939662 ya I, y W2768146385 P, citado en p. 10 ref. [43]; esa referencia sola no adjudica mecanismo ni promueve el caso. El cruce de los 18 resúmenes R5 no identifica casos de esta cola. No hubo consultas ni documentos nuevos; no se alteró piloto, #244, main ni protocolo. Siguiente paso: conservar el resultado y atender hallazgos sustantivos de la revisión del head corregido; no cambiar el estado de los hilos existentes. La fase 1 y la ronda E-05 siguen abiertas.

### 2026-12-22 · PR-12 · abstracts versionados por identidad exacta

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [matriz y reproducción](replicacion/fase-1-roles/resumenes-json-exactos-e05-20261222/README.md). Después de la revisión limpia del head `a0778e00` (comentario 7947321774), examiné offline los 213 JSON/JSONL/JSON-LD versionados y uní por ID OpenAlex/DOI exactos con las 965 identidades de la cola; no volví a consultar índices ni fuentes. Encontré 156 ubicaciones de campo resumen para 80 identidades; 79 contienen abstract sustantivo y W2536062772 solo tiene una descripción breve de sesión. En 54 identidades (104 apariciones) el resumen describe un objeto/relación fuera de PartyRole, por lo que E1 queda sustentada por contenido y alcance, no por una palabra o disciplina; 26 (52 apariciones) permanecen P, incluido W3185748721 por su mención de stakeholders y participación, y W2536062772 mantiene su P histórico por insuficiencia del campo descriptivo. Ninguna se incluye formalmente. La cola resultante queda en 840 P (901 apariciones) y 65 D (72); conserva además dos E1 textuales anteriores, dos I y dos P/A. Los resúmenes R5 separados no coinciden exactamente. La inspección de los 20 PDF locales solo repitió el texto ya usado de SRC-0178 y los destinos del inventario SRC-0012; las 84 entradas descritas como bibliografías completas no están preservadas como inventario íntegro local nuevo, así que no hay una tarea bibliográfica offline distinta de la ronda ya registrada. La matriz, el generador y SHA-256 conservan localizadores, campos y texto; controles negativos rechazan título-solo y joins ambiguos. Próxima acción: seguir con las 840 P/65 D restantes solo cuando exista evidencia autorizada, completando lo que los registros locales permitan sin declarar saturación. No se cambió `piloto.csv`, #244, `main` ni el protocolo.

**Corrección de revisión de abstracts JSON · 2026-12-22.** La revisión del head exacto `4a019ae169c88670479b65eb88886391beb96662` señaló dos exclusiones E1 no sustentadas por los resúmenes y un motivo genérico que no correspondía al contenido. W/SRC-S-0640 (*Conceptual Modelling and Ontology*, DOI `10.4018/jdm.2003070101`) describe el uso de teorías ontológicas para orientar investigación/práctica de modelado; W/SRC-S-0643 (*Pattern-Based Conceptual Data Modelling*, DOI `10.3233/978-1-61499-472-5-1`) describe soluciones de estructura de base de datos que se repiten entre aplicaciones. No resuelvo su elegibilidad por ausencia de palabras ni del texto completo: quedan P para cotejo. El generador fija ahora el conjunto exacto de 52 decisiones E1, asigna razones con título y pasaje del resumen y rechaza IDs no adjudicados; ambos negativos de identidad siguen activos. Resultado reproducido: 80 identidades/156 apariciones de resumen, 52 E1 (102 apariciones), 28 P (54), saldo 842 P (903), 65 D (72); ningún alta I. Se actualizaron matriz, JSON, README, STATUS y huellas. Las decisiones históricas previas siguen en la bitácora; este saldo las corrige explícitamente. La fase 1 sigue abierta.

### 2026-12-22 · PR-12 · corregir insumos circulares en conciliación CSV E-05

La revisión del head exacto `ebe57121522e6494488b2c44318e8cbbab0b67a0` señaló que `conciliar_identidad_evidencia.py` incorporaba `resumenes-json-exactos-e05-20261222/resumenes-json-exactos.csv`, producto derivado del mismo corte, y que al reconstruir cambiaban de 3.573 a 3.653 las filas de evidencia. Excluí todo ese subdirectorio derivado del indexado CSV y lo declaré como capa separada en el README. La reconstrucción mantiene 3.573 registros, 965 identidades y 1.083 apariciones; el verificador conserva 872 P/87 D, sin omisiones ni promoción formal. Actualicé `SHA256SUMS`. Dos generaciones idénticas en copia limpia de `20d2121c`, la segunda con `GIT_NO_LAZY_FETCH=1`, reprodujeron bytes iguales; el verificador integrado dio `OK` y todas las huellas pasaron. #245 permanece abierto y no fusionado, sin cambios a piloto, #244 ni protocolo; se solicitó revisión del head nuevo. No cambié estados de conversaciones de revisión.


### 2026-12-22 · Integración formal R4-P y nueva base de #245

[#244](https://github.com/xiidigital/PartyRole-Spec/pull/244) se integró en `3e1fbc91048a1f6a9b46e561f8b97c43aa4fff80` después de la revisión limpia del head `a08523be8bcb391db372c4a42a1079d923d974b9`. El piloto conserva sus 37 filas anteriores y suma 35 expedientes; el verificador de conjunto exacto y sus controles negativos quedan incorporados. Al actualizar #245 sobre el main resultante, los únicos conflictos fueron adiciones concurrentes en STATUS y bitácora; se conservaron ambas trazas y se actualizó el estado de R4-P. El E-05 continúa con 842 P/65 D y sin una ronda completa demostrada; no se cambió protocolo ni se adjudicaron altas adicionales. El head actualizado de #245 deberá recibir revisión exacta antes de integrarse.

### 2026-12-22 · PR-12 · corregir reproducibilidad de manifiesto en E-05

La revisión del contenido de #245 en el head `1c4a4b3dcc7208fc362ace479da36391c07b3de0` pidió dos correcciones P3. En `e05-segunda-lectura-adjudicada-20261222/conciliar_identidad_evidencia.py` reemplacé el nombre incorrecto `apariciones_con_evidencia_csv_exacta` por `identidades_con_evidencia_csv_exacta`: son 965 identidades. El JSON informa por separado que esas identidades reúnen 1.083 apariciones. Se regeneraron resultados y `SHA256SUMS`, sin modificar disposiciones.

`verificar_lote_completo.py --check-manifest` ahora compara el manifiesto versionado sin escribirlo, exige exactamente los 18 archivos declarados, y detecta entradas ausentes, sobrantes, duplicadas, archivos no disponibles o hashes distintos. Dos copias limpias fijadas al nuevo contenido regeneraron todos los resultados, verificaron el manifiesto y las 18 huellas, y terminaron con `git diff --exit-code` limpio; la segunda usó `GIT_NO_LAZY_FETCH=1`. Los negativos rechazaron tanto una línea README omitida del manifiesto como el README ausente aunque siga listado; ambos worktrees se restauraron y volvieron a pasar el control positivo. El saldo científico permanece 842 P y 65 D (sin altas nuevas); no se fusionó #245. Siguiente: revisar el nuevo head exacto y atender solo hallazgos materiales.


### 2026-12-22 · PR-12 · P2 de líneas físicas en localizadores CSV

Corregí `enumerate(rows, 2)` en `conciliar_identidad_evidencia.py`: el contador confundía ordinales de registros con líneas físicas en CSV multilínea. El lector usa el límite de `DictReader.line_num` entre registros. Comprobé que no hay líneas físicas vacías en los CSV de `registro-investigacion/` y `02-bibliografia/` que alimentan el cruce; si aparece una en una reconstrucción futura, el proceso falla para exigir ajuste explícito. El negativo sintético contiene un campo entrecomillado de dos líneas y demuestra inicios físicos `[2,4]` contra ordinales `[2,3]`.

El ID exacto SRC-001 “Farewell to the Party Model?” queda en líneas físicas 865 y 1069 del cruce de 22 archivos válidos (antes 863 y 1067). Se regeneraron cola, evidencia CSV, resultados JSON y manifiesto. Conteos de dictamen sin cambio: 842 P y 65 D; conciliación: 965 identidades, 1.083 apariciones. Pendiente reproducir dos copias limpias con `--check-manifest` y solicitar revisión de este head exacto.


### 2026-12-22 · Integración secuencial #185 / #245 y actualización #206

Tras revisar los heads exactos y comprobar que la integración no pierde cambios, integré #185 (`7b1bc3b4516a14a41a9a0bc23600ec685182ae03`) en `0eab2d664b0b7129bf1abefe2a8364dcf5ab6356` y #245 (`5eeba6df2af81611807ba1ca5f97efe17abcbb73`) en `3bd3c1db9d0e8aa0b1db272117dc304ae91cdecd`. La conciliación de #245 conserva 842 P/65 D; la ronda completa sin nuevas obras elegibles sigue sin demostrarse.

Conservo el seguimiento de #204–#205: los materiales de #204 permanecen bloqueados para redistribución sin permiso versionado; #205 distingue 263 y 349 DOI, cero comunes y unión de 612, con 101 filas sin DOI fuera del cálculo. El lanzador #205 corrió dos veces en una copia limpia con los cuatro blobs fijados (Node v24.24.0), salida igual a traza y SHA-256 `c778284425cc87414c6d5b36d6329af55e54f37412bb71c958d59f80e63bccb3`; constan los negativos de ID compartido y bytes alterados. #201/#202 siguen como contrastes propuestos, no actos reales.

Actualicé aditivamente STATUS y bitácora sobre el main que ya incluye #185/#245, preservando ambos aportes y los históricos. #206 tiene ahora un candidato de integración actualizado; se verificará su contenido y se solicitará revisión del head exacto antes de integrarlo. No alteré el protocolo ni `piloto.csv`.

### 2026-12-22 · Sincronización de #233 tras integrar #206 y #205

Actualicé la rama existente de #233 sobre el `main` que ya incluye #206 y #205. El paquete R1/R2 conserva 43 IDs, 46 aristas R1, 43 aristas R2, sus identidades por DOI/OpenAlex y la conciliación de tres seguimientos textuales; no se deduce elegibilidad de una arista ni se cambia `piloto.csv`. Los conflictos quedaron limitados a las adendas finales de STATUS y bitácora y se resolvieron conservando el main y reanexando el resultado de #233. Esta integración documental crea un head nuevo y requiere revisión exacta; no alteré hilos de revisión.

### 2026-12-22 · Sincronización final de #234 después de nuevas integraciones

Actualicé la rama existente de #234 sobre `main` `3fab650a55bddf725ff4db7a5cf835f003a919ad`, preservando sus cinco rutas materiales. Confirmé de nuevo la huella SHA-256 del PDF editorial W3204449497 (`fed44c8c45c7ff435bd5c4ce10bec8b2a3eb850dd85626ac9595f0fde2c88eed`) y el límite de los pasajes sobre axiomas 21/23: distinguen asociación y existencia de evento, pero no identifican por sí solos acto observado ni autoridad. No cambia la decisión de comparador de etapa 2, la selección formal o el protocolo. Solicitar revisión sobre el nuevo head antes de integrar.

### 2026-12-22 · Resincronización final de #237 tras #234

Actualicé #237 sobre `main` `0cf9925e6dbc5f4417b1ee090ba73da559849ea6`, preservando las seis rutas del PR. El verificador mantiene 120 ordinales/1.680 comparaciones y su salida coincide con la traza SHA-256 `84beaa8052a3ac1d07abec72ae817ce3e01b2ee7c03e1808220ddcefce97c3b9`. No aporta decisiones de selección, textos, inclusión formal ni saturación. El nuevo head debe revisarse antes de integrar.

### 2026-12-22 · Dictámenes completos por cohorte y conciliación con #245

La rama de #247 incorpora las diez tablas recibidas sin regenerarlas: P001–P842 y D065, 907 claves únicas y 975 apariciones. Se verifican 238 E1, ocho E2, 20 I, 604 P y 37 D. El control une únicamente por grupo exacto, compara ID, DOI, apariciones y estado base con `cola-identidades-exactas.csv` de #245 (SHA-256 `97bfe03525a02d176d1c25fba0e57d3937bb58e4c2d5b43d7e188dfd3750b80f`), y valida cada saldo de cohorte y la capa 842 P/65 D. Las veinte I se enlazan 1:1 con sus filas fuente, incluidas SRC-S-1017 y SRC-S-1119. `i-propuestas-localizadas.csv` separa las seis huellas de PDF consignadas de una huella UTF-8 de resumen; no hay hashes de resumen consignados en estas filas. Para SRC-S-0704 se conserva el GET binario 403 sin hash. Los controles negativos prueban sustitución de ID/DOI, duplicación, omisión, categoría y apariciones; se comparan salidas de dos copias limpias. Las propuestas no alteran `piloto.csv`, no convierten I/E1/E2 en altas formales ni declaran cierre o saturación. #247 sigue abierto y requiere nueva revisión del head; no se fusiona sin autorización específica.

Secuencia de integraciones autorizadas verificada en GitHub: #185 → `0eab2d664b0b7129bf1abefe2a8364dcf5ab6356`; #245 → `3bd3c1db9d0e8aa0b1db272117dc304ae91cdecd`; #206 → `7a0adbcd26555284390a61ca9f9491b1d30a6a14`; #205 → `60d0b61e592bb533295435cf6a336e60d60dd046`; #233 → `3fab650a55bddf725ff4db7a5cf835f003a919ad`; #234 → `0cf9925e6dbc5f4417b1ee090ba73da559849ea6`; #237 → `d1907becd9824ca6f91c1921f2dc1718014fee60`; #207 → `e9c4c538c67379905de6a39568e5e1746ea3163f`.


### 2026-12-22 · Adjudicación trazable de propuestas E-05 en #247

Se conservaron sin modificación las 907 filas propuestas y sus 975 apariciones (238 E1, 8 E2, 20 I, 604 P, 37 D). La revisión fila por fila confirma 188 E1 y 6 E2; 52 propuestas se retienen y retornan a P/D según estado base (48 P y 4 D). Entre 20 I propuestas, seis se confirman con huellas previamente consignadas. SRC-S-0217 pasa a I tras cotejar copia editorial exacta, identidad/DOI/edición y licencia CC-BY; su PDF atribuido queda preservado. Las otras nueve elegibles por texto, y las cuatro en rectificación, permanecen P. SRC-S-0909 queda P: la copia de autor exacta pesa 800229 bytes, SHA-256 `3e2f9f1b2bf84ef7a6abcc710178e56703c1e203f82f85175fb09ae1a790c587`, data de Crossref 2020-05-05 y fechas AAMAS 9–13 de mayo de 2020, pero el PDF prohíbe redistribución; no se conserva. No se adjudica I por analogía ni se reintenta ninguna denegación.

`adjudicacion-final.csv` deja el saldo 188 E1, 6 E2, 7 I, 665 P y 41 D. `verificaciones-fuentes.csv` documenta diez descargas directas desde enlaces ya identificados, con bytes, SHA, edición y derechos; solo se incorpora el PDF CC-BY de SRC-S-0217. El cotejo por ID/DOI exactos de las siete I finales con el piloto no halla duplicados. El verificador conserva las 907 claves frente a #245, revisiones/localizadores y los diez saldos. Se corrigió el hallazgo P1 sobre el README: encabezado, diez cohortes y total tienen diez celdas, con E1 etapa 2 cero salvo P643–742=2; cada valor compara con `cohortes.csv`. Dos worktrees limpios regeneraron idéntico CSV de adjudicación (SHA-256 `29f3034d205021202c9ef31d272152defb1b58a1cb627fbbfe5c0d88cf6ae4fd`) y verificaron manifiesto y diez controles negativos. #247 permanece sin fusionar y sujeto a revisión del head exacto.


### 2026-12-22 · Separación de elegibilidad científica y derechos en #247

Cotejé el protocolo vigente, §§ “Criterios de elegibilidad” y “Selección y calidad”, y `AGENTS.md` §5. El protocolo exige estructura conceptual inspeccionable y evaluación separada de procedencia, evidencia, versión y limitaciones de acceso; no condiciona elegibilidad a permiso de redistribución. `AGENTS.md` §5 regula conservación de copias y la ubicación privada de fuentes restringidas, pero no formula exclusión científica por derechos. En consecuencia, apliqué las diez filas `I_ELEGIBLE_DOCUMENTO_PEND` (SRC-S-0023, 0200, 0217, 0219, 0223, 0305, 0887, 0909, 1017 y 1119) como I científicas; las seis `I_CONFIRMABLE` permanecen I y los cuatro `P_RECTIFICAR_EVIDENCIA` (0704, 0774, 0779, 0894) permanecen P. El saldo derivado es 188 E1, 6 E2, 16 I, 656 P y 41 D; las 907 propuestas originales no se alteran.

Amplié `verificaciones-fuentes.csv` en español con diez URLs/versiones/fechas/pasajes/bytes/SHA, decisión científica, copia publicada y límites de derechos independientes. Solo SRC-S-0217 se publica bajo CC BY con atribución. Se conservan localmente en `ref/priv/` (ruta `.gitignore`) las copias de SRC-S-0305 —permiso de autor para investigación/educación no comercial— y SRC-S-0909 —uso personal, sin redistribución—; el resto queda representado por evidencia/hash sin PDF versionado. No se realizaron consultas nuevas ni se reintentaron denegaciones. En dos snapshots limpios del commit `1a5acc9a74e752a9ef1f68fdcc5fd21eecebad51`, `adjudicacion-final.csv` fue idéntico (SHA-256 `1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70`); pasaron diez controles negativos y el manifiesto. El primer intento de dos worktrees completos se detuvo en el segundo por falta de espacio; se eliminaron esos worktrees y la repetición en snapshots mínimos del commit superó ambos controles. Debe actualizarse la revisión de #247 al nuevo head; sigue sin autorización de fusión.

### 2026-12-22 · PR-12 · Selección R4-D en CDMX

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [resultado](replicacion/fase-1-roles/seleccion-formal-r4-d-20261222.md). Revisé los 36 dictámenes de #242 utilizando el expediente archivado, sin consultas externas, y conservé las cinco I reutilizables y seis A. Propongo 5 I, 28 E1, 1 E2, 1 D y 1 P sin cerrar; 72 filas preservadas, 108 totales y 56 I si se integra. Dos reproducciones del núcleo JS con negativos de identidad, localizador, decisión, pérdida e historial; queda comprobar wrapper Node/Git en copia de la rama. Siguiente: revisión exacta del head, vincular las cinco I nuevas al rastreo y adjudicar W2740307432. No se modifica E-05 ni se declara cierre.

### 2026-12-22 · PR-12 · Dictamen complementario WOA, CDMX

[Dictamen #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7956948925) · [#246](https://github.com/xiidigital/PartyRole-Spec/pull/246). Resuelvo la P anterior W2740307432 como I técnica con evidencia archivada de precondiciones posteriores; distingo vinculación, traza compatible derivada, ejercicio y autoridad. El [control sintético](replicacion/fase-1-roles/resultado-woa-compatibilidad-contextual-20261222.json) no reproduce literalmente WOA. Se mantienen las 72 filas anteriores; 36 nuevas, 6 I/28 E1/1 E2/1 D, 108 filas/57 I propuestas. Nueve negativos del núcleo JS y dos ejecuciones idénticas. Sin consultas nuevas, sin cambiar el protocolo; rastreo de seis I y ronda E-05 pendientes.

### 2026-12-22 · S-0269 · delta de #155 sobre main vigente

Reconcilié el reemplazo limpio de #140 sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`, conservando solamente sus dos fichas, tres artefactos con licencia CC BY 4.0, comparación y controles de versión. Los hashes publicados se mantienen: PDF OCS v1-001 `4d1042b97c381ac7711bc0fb39279dc1993f7294425594576b2d3086d6dff2ff`; OWL v1-002 `9a648bdcfea281349b3d0dcd75920ecac25f88c356e6afbb016b2ab93f056f4c`; preprint Miyata `231a81dae5751aed7f908a2e1e4e3a48174b7db517d491d378e5b94143ec9153`; script `7332e0d2815907d4d134e0e74d2e0cff92619fe7a65bea3f3e4897d5d19f3f07`; resultado `316d9c65626eebd1e2ef2e271b463367f6f4079c231f4d07b6dc8a94ddd2cfba`. No se armonizaron v1-001/v1-002, no se expandió BFO y no se reclasificó contenido por etiqueta. La revisión de Muse en el head histórico `d60d622` permanece como antecedente, no como revisión de este head. La prueba debe reproducir huellas y conteo antes de pedir revisión exacta.

### 2026-12-22 · Formalización de 210 dictámenes adjudicados de #247

Desde el `main` fijado `bc05cc6923ed158e99926b29ee9fcccab87487d9` formalicé en una rama limpia las 210 decisiones ya adjudicadas en #247: 188 E1 de etapa 1, seis E2 y 16 I de etapa 2. El registro preserva por identidad exacta ID/DOI, apariciones, fuente, localizador, motivo, versión, huella de archivo y huella de resumen en campos separados, así como límites de derechos; no se publican archivos protegidos. El piloto añade esas filas a un prefijo histórico de 108 entradas conservado byte por byte (SHA-256 `fb942b2d36b1a078a9d2ba85a10047f328525f99ff97789bfe2ae1b5ae10099f`): resultado 318. Conciliación: cero IDs/DOI duplicados internos o con el piloto previo; 221 apariciones. El verificador offline pasa los controles positivos y seis negativos (inclusión/categoría injustificada, ID sustituido, duplicación, omisión, DOI sustituido y apariciones alteradas). Las 656 P y 41 D permanecen pendientes, sin alta formal. Las I no equivalen a mecanismos independientes ni las apariciones a citas. Véase el [expediente reproducible](replicacion/fase-1-roles/formalizacion-e05-247-20261222/README.md). No se declara cierre ni saturación de fase 1 y no se fusiona el PR sin autorización específica.

### 2026-12-22 · Consolidación E-05 de recibos, #246/#248 y cruce 364

Reutilicé `27ed3efc06e51a06726cc9e882ba6aeababb1c45` sobre el `main` fijado `8143925a40c3157b96a46313f1eb6dd7de0d78a2`, conservando `dd482dd49bd0cccf537418b80891956ba22f4c37`. A partir del comentario exacto de [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7968034817) y de recibos R1–R5 versionados corregí la matriz: las seis altas efectivas #246 son W2272042402, W2740307432, W4405775388, W4390048845, W4415421906 y W4405931524; cinco obras atribuidas antes eran parte de las 30 históricas. Concilié 73 I = 30 con recibo propio íntegro + 43 sin recibo propio; las 21 I de #244 tienen 35 apariciones incidentales exactas (R4 21, R2 11, R5 3), y la matriz correcta de 22 registra nueve apariciones incidentales. Se excluye W2998269553 de las I. La lista residual conserva 32 IDs OpenAlex y 11 claves DOI sin ID OpenAlex verificado; el mínimo por fila serían 54 solicitudes, pero no se consultó ningún proveedor.

Se incorporó el expediente de 19 con ocho E1 de etapa 2 formalizadas por localizador, siete P conservadas y cuatro I retenidas como propuestas. SRC-029 sigue P; Trubina y Witt se mantienen como procedencia anterior. El cruce 364 conserva 30 coincidencias exactas por ID con el piloto y cero adicionales por DOI; frente a #247 solo coincide SRC-029/W2108234081, P. El piloto de 318 filas no se alteró. Los verificadores offline pasan: conciliación 318/73, 30/43, 35 pares, matriz de 22, expediente 8/7/4 y seis negativos; SHA256SUMS de ambos paquetes validan. No implica saturación o cierre de fase 1.
### 2026-12-22 · Corrección de revisión #250 y conciliación de las 1.467 citas

La revisión exacta del head #250 `8de2460ff57c58ff3d12427852d6b0331aa12bde` encontró dos defectos reproducibles. Para P2, sustituir el destino W1515209525 por W0000000000 dejaba pasar el validador. `verificar_post249.py` ahora reconstruye cada par desde sus localizadores: comprueba las 44 aristas de recibo contra el objeto JSONL/JSON y la combinación exacta citante→semilla, comprueba 22 aristas bibliográficas contra su fila de DOI/título/IDs y localizador, y valida la unión de 58 con solo tres alias explícitos de #241. Se añadieron negativos para destino, origen/semilla, identidad, duplicación y omisión. `verificar_post249.py` pasó al correr localmente.

También se actualiza `STATUS.md` y esta bitácora con piloto 318→326, 73 I conservadas, ocho E1 de etapa 2, 43 terminales/53 páginas/1.497 pares y ausencia de saturación. El cruce offline ampliado de las 1.467 identidades contra el corte piloto, 907, histórico 364, E-05 y R1–R5 encontró 136 coincidencias exactas y 1.331 sin coincidencia en ese corte; entre las 136: 14 I, 19 E1 de etapa 1, 19 E1 de etapa 2, 1 E2, 1 D y 82 P/históricos. Las fuentes se solapan; no se suman. El nuevo expediente reproducible es un checkpoint local aparte `036e55dad39c5370912df7b406820b949c4509ae`, no incluido en #250. Las páginas archivadas verifican 43/43 terminales, seis ceros y 53 páginas, pero diez enlaces de cursor opaco no son verificables porque no se conservaron el cursor/hash de continuidad. No se adjudicó ninguna cita entrante ni se hizo consulta nueva. Próximo paso: actualizar hashes, reproducir verificadores y negativos en checkout sparse limpio, comentar la corrección en cada hilo y solicitar revisión del head nuevo. La fase y E-05 siguen abiertas.

### 2026-12-22 · Corrección P2 de DOI destino e histórico en #250

Reproduje el par señalado por review, W4200230695 → W2130485792: el recibo conserva el DOI del citante (`10.3233/ao-210256`), mientras el ID citado es un destino histórico. El constructor ya no copia el DOI del recibo a `destination_doi`; lo obtiene solo del registro exacto por ID o de una entrada bibliográfica exacta, y lo deja vacío si ninguna lo acredita. Para W2130485792 conserva `10.1007/978-3-540-25975-6_10` del registro exacto del piloto. El verificador enlaza cada DOI publicado con esos datos exactos, coteja todos los IDs/pares y rechaza el DOI del citante sustituido como destino. El mismo verificador exige exactamente 30 claves únicas de `historicos-30.csv` bajo la columna real `openalex_id` y confirma seis destinos históricos (31 aristas); se añadieron negativos para columna ausente y etiqueta histórica equivocada. Se mantuvieron 58 pares nuevos, intersección cero y unión 96 frente a #241; las decisiones y capturas R6 no cambiaron. La reproducción, todos los verificadores y `sha256sum -c SHA256SUMS` pasaron en checkout sparse limpio, también `git diff --check`. Se responderán los dos hilos y se pedirá revisión del head exacto; no hubo consultas nuevas y #250 no se fusiona sin autorización específica.


### 2026-12-22 · Revisión manual de las 76 E1 iniciales R6 · P2 #251

Atendí el P2 de review exacta de #251 (W7204453864), que mostró que una regex podía excluir por error un título con `Knowledge-Graph`, `SHACL` y `Metamodell`. Conservé en `propuestas-iniciales-145.csv` el conjunto y los 76 dictámenes/motivos originales; `revision-titular-76.csv` registra la revisión individual con ID, DOI, línea física, decisión y motivo basado en el objeto de título. Se dejan 51 E1 propuestas solo cuando el título identifica un objeto fuera de alcance; 25 de las 76 iniciales vuelven a P porque el objeto, modelo o mecanismo no queda inequívoco por el título. W7204453864 queda P por el metamodelo de grafo formal no resuelto. Saldo: 136 históricas, 51 E1 propuestas, 1.280 P en 1.467 identidades; 1.331 nuevas = 51 E1 + 1.280 P. El conjunto de 145 originales se mantiene como historial.

El generador aplica la tabla de dictámenes explícitos; no usa expresiones regulares para decidir elegibilidad. Los 76 motivos y descripciones de objetos de revisión están redactados en español, salvo títulos originales y nombres técnicos. El verificador conserva el conjunto fijo de 145 IDs y rechaza la sustitución de W1491346139 por W100123578. El saldo separa 25 retornos a P dentro de las 76 revisiones de 94 P entre las 145 candidatas (69 P iniciales + 25 revisadas). Catorce controles negativos cubren identidad, omisión/duplicación, categoría, títulos estructurales, promoción injustificada y este saldo. No hay resumen ni texto en R6; no cambia `piloto.csv`, no se repiten consultas, y diez discontinuidades de cursor opaco continúan sin verificar. #251 queda pendiente de nueva revisión; no se afirma cierre ni saturación.

### 2026-12-23 · Preparación local de 51 E1 R6

Desde el head revisado de #251 preparé en rama aislada una formalización local de 51 E1 de etapa 1. Cotejé cada fila con la revisión titular versionada, el ID/DOI y título de R6 y la línea física de la captura de entradas; ninguna coincide con el piloto histórico por ID o DOI. El piloto conserva byte por byte sus 326 registros anteriores y recibe 51 filas E1; las 73 I permanecen iguales. La conciliación conserva 1.280 P R6, 689 P/D residuales de #247 (tras ocho E1 etapa 2 ya formalizadas) y cero intersección activa. Se trasladan las 20 prioridades: cinco comparadores siguen P contextual, dos impedimentos no se reintentan y trece IDs quedan enumerados sin consulta. Construcción y verificación son offline; no se abrió PR ni se consultó proveedor. El checkout fue sparse por falta de espacio, sin borrar material existente. El siguiente paso es integrar #251 y entonces conciliar esta preparación con el main vigente; no se afirma cierre ni saturación. [Expediente y controles](replicacion/fase-1-roles/formalizacion-r6-51-e1-etapa1-20261223/README.md).

### 2026-12-23 · Integración #251 y cotejo dirigido de trece registros

Por autorización expresa se revalidó #251: head `08abd98cb35a2bc616f5fa450a6a6b39419fbeb5`, base `79225f367e13b6de215f9510474075b0278d8ab4`, revisión limpia exacta `7973912915`, mergeable; GitHub confirmó la integración squash `7fc5126b2cb8f7c900c5b690cd2dafafbf678a50`. Después se ejecutó exactamente un GET por cada uno de los trece IDs autorizados; no hubo reintentos ni otros IDs. El ledger conserva endpoint con clave redactada, ID y DOI de respuesta, fecha/hora America/Mexico_City, HTTP y SHA-256 de respuesta. Hay 13 HTTP 200, siete resúmenes con SHA-256 del texto UTF-8 reconstruido y seis respuestas sin resumen. Las 13 decisiones E-05 quedan P: los resúmenes pertinentes justifican lectura del texto exacto, no formalización por sí solos, y la ausencia de resumen deja evidencia insuficiente. No cambia el saldo de las 1.280 P R6, 689 P/D de #247, 51 E1 locales ni las 13 A fuera de esas colas. El paquete conserva 326 filas previas del piloto byte por byte y 73 I. Próximo paso: sincronizar la rama local con el main posterior a #251, verificar limpio y abrir un solo PR de avance para revisión. No fusionarlo sin autorización; fase 1 no se declara cerrada ni saturada. [Expediente reproducible](replicacion/fase-1-roles/formalizacion-r6-51-e1-etapa1-20261223/README.md).

### 2026-12-23 · Corrección de P1 de revisión en #252

El P1 `discussion_r5026850333` reproducía una sobrescritura: `formalizar.py` de #247 dejaba `piloto.csv` en 326 filas y su verificador exigía ese total. Cambié la reproducción histórica para escribir `formalizacion-e05-247-20261222/piloto-propuesto-326.csv`, derivado por bytes de la salida versionada de #250, y para verificar ese snapshot en su propio paquete. No escribe el instrumento compartido. #252 valida el prefijo byte por byte de 326 y el conjunto exacto de 51 IDs E1 de etapa 1, con etapa y localizador; `verificar-secuencia.py` ejecuta dos ciclos #247→#252 y dos #252→#247 y confirma que el piloto vigente no cambia. Los negativos cubren pérdida del prefijo, truncado de 51, sustitución de ID, categoría/etapa indebida, fila formal #247 omitida, sufijo #250 truncado o sustituido y mutaciones históricas previas. Se regeneraron los dos manifiestos y la prueba se repetirá en worktree sparse limpio; no hay consultas nuevas ni cambios de decisión. #252 permanece abierto y requiere revisión del head corregido.


### 2026-12-22 · Adjudicación textual de dos tesis R6

Tras integrar #252, se cotejaron únicamente las dos obras autorizadas mediante acceso institucional exacto. Lekeas, W1485087672, *Regulating competence-based access to agent societies* (2011), City Research Online: lectura dirigida de §§1.2, 1.2.2, 3.9, 3.10 y 5.4, pp. 3–5, 50, 55 y 89. El texto distingue rol solicitado, evaluación de competencias/protocolo, decisión de admisión y provisión de protocolo; reconoce la asignación posterior, que §5.4 no desarrolla como regla contextual general porque trata descomposición del protocolo en roles. No afirma mandato jurídico general. El repositorio marca la copia como versión no especificada. García Marqués, W1677686081, DOI 10.4995/thesis/10251/28588 (2013), UPV: §§3.3.3 pp. 84–85, figura 3.27 p. 89 y §5.2.2 pp. 134–137. Se verificaron contratos por rol y entre roles, derechos/deberes, y autoridad Government/Basin basada en legislación dentro del caso mWater. No se confunde con el artículo homónimo de 2014 ni con otra paginación. Los PDFs temporales fueron 1,788,517 bytes / SHA-256 `a802f7cb2157d1d0964e6e26d9c62f05ac4f023c6d7bea9b45b856870bb0bfea` y 2,147,540 bytes / SHA-256 `8aa0051d9943536433a98f7b782d0df8edf1e3bdc128dba659d9e312c5901a03`; no se guardaron en Git. Se proponen dos I de etapa 2, no se modifica E-05 ni se infiere autoridad jurídica universal. El piloto queda en 379 filas / 75 I, con las 377 filas anteriores preservadas. El verificador valida identidad, localizador físico de captura, prefijo, dos filas y siete negativos. Véanse [SRC-0180](../02-bibliografia/SRC-0180.md), [SRC-0181](../02-bibliografia/SRC-0181.md) y [paquete reproducible](replicacion/fase-1-roles/adjudicacion-textual-dos-tesis-20261222/README.md). No se declara cierre ni saturación.

### 2026-12-23 · Corrección P1/P2 de #253 y snapshot no destructivo #252

En el mismo PR #253 registré que la copia local de investigación de Lekeas está en `ref/pub/SRC-0180_lekeas-2011.pdf` (1,788,517 bytes; SHA-256 `a802f7cb2157d1d0964e6e26d9c62f05ac4f023c6d7bea9b45b856870bb0bfea`), excluida por una regla específica de `.gitignore` y sin redistribuirse en Git. El registro bibliográfico y el README documentan ubicación, atribución y límite de derechos; los manifiestos de los dos paquetes se actualizaron.

Para el P2, #252 ahora reconstruye su snapshot propio `piloto-propuesto-377.csv` desde las 326 filas históricas y 51 E1, con huella local; ya no escribe `registro-investigacion/piloto.csv` ni exige que el archivo compartido termine en 377 filas. El verificador coteja el snapshot exacto y exige que el piloto compartido lo conserve como prefijo. La suite de #252 pasó 22 negativos. `verificar-secuencia.py` repitió dos ciclos #247→#252 y dos #252→#247, ejecutando los verificadores respectivos; los bytes del piloto compartido permanecieron idénticos en los cuatro ciclos. La suite #253 conserva el prefijo histórico de 377 filas, verifica 379 totales y dos propuestas textuales; sus siete negativos y SHA256SUMS pasan. No hubo nuevas consultas ni cambios de dictamen. Las cinco prioridades nuevas se revisaron únicamente contra inventario local: hay copias temporales de texto de Lekeas y García Marqués, y solo resúmenes/metadatos guardados para SRC-029, SRC-097, SRC-S-0103, SRC-S-0144 y SRC-122; siguen sin adjudicación nueva.

### 2026-12-23 · Integración de #253 y campaña de metadata E-05

Se revalidó #253 en head `544a891e6702726a0216e1f5cabb4cb9ca933fb5`, con revisión limpia exacta `7978921705`, base `327c63a1a8ecc6770999e7e86bd3e5b3dd223086` y mergeabilidad positiva. GitHub confirmó el squash `fff85a8886dbe901a2ab1aa21cbb3bd490c19180`. El piloto posterior tiene 379 filas y 75 I; sus primeras 377 filas son idénticas a las de la base. Las 366 decisiones formales y las 13 A separadas se conservan en sus denominadores correspondientes.

Por “Síguele pues”, autorización del dueño del 2026-12-23 03:53 CDMX, ejecuté solo las 19 llamadas agrupadas previstas en el hash de plan `f07163675065ed156cec92182a430252011db5acb56d7fbd2c655af2a578a603`: 1.407 IDs OpenAlex y 301 DOI, sin reintentos. Resultado: 19 HTTP 200; `response-ledger.csv` contiene 1.708 filas, `attempts.jsonl` 19 inicios y 19 terminaciones y se conservan 19 JSON raw con SHA-256. La reconstrucción por identidad exacta arroja 1.170 abstracts asignables a edición, 522 sin abstract, 13 DOI que solo aparecen en `locations[]` y 3 registros no devueltos. Una coincidencia secundaria de DOI no hereda el contenido de otra edición.

La lectura de los 18 lotes lógicos dejó 18 E1 propuestas y 1.690 P. Cada E1 se liga a resumen asignable, hash, DOI/ID y razón en español; el caso SRC-S-0173 se mantiene P porque solo trae una cita bibliográfica y W3136796399 porque la composición de módulos de software conserva un comparador potencial. No se adjudican I/E2 ni se altera el piloto. `adjudicar_respuestas.py --verify` y una regeneración en directorio limpio coinciden en el SHA-256 `46df15227ef532e473f4d20929a2d88089c3dc447ee80bd5a548f78e9b82cb4c`; negativos para sustitución de ID/DOI, duplicación, omisión, categoría y E1 sin evidencia asignable son rechazados. Fixtures de transporte reportan `network_calls: 0`; la reconstrucción coteja hashes de las 19 capturas.

El paquete reproducible está en [campana-metadata-e05-pd-1969-local-20261223](replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/README.md). El corte fijo sigue siendo 2.346; las 1.969 pendientes del inventario y las 1.708 consultas ejecutadas no se suman a las 366 decisiones. La campaña no cierra fase 1 ni demuestra saturación. Próximo paso: revisión exacta de un solo PR de avance, sin fusionarlo hasta recibir autorización específica.

### 2026-12-23 · Correcciones P1/P2 de revisión en #254

La revisión automática exacta de #254 (`879dff88d20afc3c5b1f175e9eaa9bcd4f8c153a`) señaló P1 `discussion_r5031152351`: `construir.py` calculaba el raíz del repo con `PKG.parents[4]`, haciendo que `source_hashes` dependiera del nombre del checkout. Se corrigió a `PKG.parents[3]` y se reconstruyó el manifest congelado con las mismas fuentes/hash, rutas relativas a raíz. Un checkout temporal renombrado ejecutó `verify → build → verify`; los artefactos de salida coincidieron byte por byte.

También se corrigió P2 `discussion_r5031152364`: el comando del README ahora ejecuta `sha256sum -c SHA256SUMS` desde la carpeta del paquete, donde resuelven las rutas registradas. Se renovó el manifest de 56 archivos. Pasaron la suite completa, las verificaciones del inventario/transporte, fixtures sin red, hashes de las 19 respuestas, adjudicación en copia temporal limpia, reproducción de inventario en checkout renombrado y `sha256sum -c`. No hubo consultas nuevas ni cambios de decisión; se solicitará nueva revisión exacta del mismo PR y no se fusiona.


### 2026-12-23 · Adjudicación semántica ampliada de la campaña E-05 · #254

Sobre `adjudicacion-propuesta-1708.csv` se completó lectura semántica offline por los 18 lotes disjuntos. Se preservó el snapshot de 18 E1/1.690 P. Las cuatro tablas nuevas conservan identidad, título, DOI, asignabilidad y localizador/hashes, y añaden el objeto descrito por cada resumen, su mecanismo o tarea y el motivo concreto frente a E-05; los casos sin abstract se evalúan solo por los metadatos capturados. El verificador une exactamente 1.708 claves y rechaza sustitución de ID/DOI, duplicación, omisión, pérdida de E1 original y motivo vacío.

El saldo propuesto de la capa semántica es 66 E1/1.642 P. El snapshot histórico de 18 E1 se conserva; una fila, W4411095839, vuelve a P por un resumen exacto que menciona asignación de expertos a revisión. Se añaden 49 E1 nuevas en los subconjuntos cotejados; entre 1.170 abstracts asignables hay 53 E1/1.117 P y entre 538 sin abstract hay 13 E1/525 P. No se propone I/E2, no se modifica el piloto ni se cuenta una propuesta como decisión formal. Los P incluyen modelos y organizaciones de agentes/roles, aplicaciones técnicas sin asignación explícita, dudas de identidad/relación y títulos o respuestas insuficientes. Los candidatos de texto de mayor prioridad incluyen W45942704, W49619584, W2056265290, SRC-S-1035 y W7155966901; son prioridades derivadas de los resúmenes guardados, no inclusiones ni nuevas búsquedas.

La revisión de #254 en `e9327430984d1ec3f45a51b50bd06771aeb93e78` detectó P2 `discussion_r5031275114`: el modo `verify` de reconstrucción reemplazaba artefactos. Se implementó comparación en memoria; el verificador limpio acepta los bytes vigentes y rechaza CSV y manifest corruptos sin modificarlos (`network_calls: 0`). Las dos observaciones anteriores del mismo PR se conservan respondidas. El bloque semántico ya está consolidado en la rama del PR, sin modificar las decisiones formales ni el piloto. Después de incorporar los cuatro suplementos, regenerar `SHA256SUMS` y verificar de nuevo desde una copia limpia, se responderá el P2 y se solicitará revisión exacta del head actualizado. #254 sigue abierto y sin fusionar.


### 2026-12-23 · Cotejo de propuestas adicionales de exclusión E1 · #254

Sin consultas externas se cotejaron por identidad exacta 88 propuestas de exclusión recuperables en el bloque de propuestas disponible: 51 quedaron E1 y 37 P. Se retuvieron W2647408970 (agentes que representan instalaciones en plantas virtuales dinámicas), W4411095839 (asignación de expertos a revisión), W2912402120 (modelo parte-todo), W1480865297 (coaliciones/asignación) y W1506480526 (roles en equipos robóticos). El verificador aplica una excepción explícita y hash-ligada para volver W4411095839 de E1 histórico a P; la decisión anterior permanece en el snapshot de fuente. El informe de los seis procesos enumera 320 propuestas adicionales; 232 aún requieren cotejo individual. No se integra el subconjunto como si cubriera las 320 ni se toca el piloto. El P2 de W2647408970 (`discussion_r5031683366`) está corregido localmente: se volvió a P por agentes que representan instalaciones en una organización dinámica y se añadió un negativo que rechaza E1. Los verificadores aceptan regeneración limpia y rechazan cambio de decisión en el crosswalk. Se ordenaron 20 prioridades técnicas entre las 274 reportadas; todas siguen P. La publicación/revisión del nuevo head queda después del cotejo del resto de propuestas.


### 2026-12-23 · cotejo de 259 propuestas E1 y auditoría de prioridades · #254

Se comprobaron las 259 claves restantes entregadas contra el snapshot de 1.708 identidades de la campaña. Todas coinciden una vez por identidad y lote. Se proponen 59 E1 y se conservan 200 P; 55 exclusiones tienen abstract exacto asignable, SHA y puntero, y 4 se fundan en títulos inequívocos. El CSV de revisión conserva los campos de identidad, edición, resumen, motivo y localizador. La capa semántica propuesta queda en 125 E1/1.583 P; el snapshot anterior de 1.708 filas conserva SHA-256 `2ce58045f59b3f75e5ebdbf25fd5ed5cb4d1e4badb7388aea2b464a20e7196de`. Un piloto separado de 438 filas añade solo las 59 nuevas y deja byte idénticas las 379 filas actuales; no se modifica el piloto compartido.

En la auditoría de 274 prioridades exactas, 14 repiten el top20 previo, se eligen 20 lecturas nuevas por mecanismos técnicos concretos y 240 quedan fuera de prioridad inmediata, manteniéndose P. No se cuentan los seis elementos del top20 previo que quedan fuera de las 274 claves.

El dueño corrigió el cruce anterior: 61 de 88 filas validadas pertenecen al bloque de 320 y 27 están fuera; las 259 nuevas completan el total informado de 320. Aunque el CSV de 88 tiene 51 E1/37 P, el checkout no guarda la lista original de 320 ni la marca de membresía que identifica las 61. No se adivinaron claves ni se formalizaron las 51 anteriores en este lote. El artefacto y verificador declaran el límite.

Reproducción offline dos veces, byte idéntica, y nueve negativos rechazados (sustitución, duplicación, omisión, categoría, hash, prefijo, sufijo y prioridades). Sin consultas nuevas. #254 sigue bajo revisión, sin fusionar; el próximo insumo requerido para completar conciliación del bloque histórico es la lista exacta de 61 claves.


### 2026-12-23 · conciliación 61+259 y piloto local propuesto de 504 filas · #254

Se recibió la lista exacta de las 61 claves históricas y se cruzó con las 88 filas revisadas: 61 en el bloque (30 E1/31 P), 27 fuera (21 E1/6 P). Con las 259 filas nuevas se obtiene unión de 320 claves por lote/identidad, 89 E1/231 P. Las 30 E1 de las 61 ya son parte del snapshot semántico de 66 E1, de modo que no se contaron dos veces. Se conservan las 66 E1 previas y se añaden las 59 nuevas, total semántico 125 E1/1.583 P en 1.708 filas.

La propuesta local completa añade las 125 E1 vigentes a las 379 filas históricas del piloto, para 504 filas; 36 de las E1 semánticas pertenecen a otras entradas fuera de las 320, pero cuentan como válidas en la misma capa semántica. Se verificaron cero colisiones de ID contra el piloto, cero DOI esperado duplicado entre las 125 y cero alias OpenAlex sin resolver. No hay unión por título. El piloto compartido y las 366 decisiones formales permanecen intactos; 13 A y el denominador fijo 2.346 permanecen separados. Diez controles negativos pasaron. Se preparó commit local, sin subirlo ni publicar comentario/revisión/fusión mientras se resuelve la autorización explícita para publicar a GitHub.

### 2026-12-23 · formalización de las 125 E1 en #254

Tras confirmación directa del dueño, la rama existente de #254 incorpora las 125 E1 de la capa semántica vigente en `piloto.csv`. Se conserva el prefijo de las 379 filas históricas con SHA-256 `4a145c3fb0b5ac1f2c62968d3ea8748e3e196cd32e3adaa5fac5a85e6f968fdf`; el instrumento de la rama contiene 504 filas y SHA-256 `bc29f7d63580aa1fb4ad4814b2b765827ccac29b1651837af053c4b5ccf89e37`. El conteo por categorías es 75 I, 406 E1, 7 E2, 3 D y 13 A. Las primeras cuatro suman 491 decisiones definitivas propuestas; quedan 1.855 pendientes del universo fijo de 2.346. Las A no son decisiones y se conservan aparte. `main` sigue en 379/366 hasta la fusión.

El verificador específico pasó 12 negativos, incluida sustitución del instrumento, cambio de categoría y pérdida del prefijo. El verificador semántico general regeneró 1.708 identidades byte por byte y rechazó sustituciones, omisiones, duplicados, overrides inválidos y cambio de prioridad, sin llamadas de red. Para esa única prueba se usó un temporal propio de 12 MiB en `/dev/shm` y se retiró al terminar. No se borraron worktrees ajenos ni se amplió el universo.


### 2026-12-23 · cotejo textual de W2130863642 · #258

Se cotejó la versión editorial Springer de Grossi, Royakkers y Dignum (2007), DOI 10.1007/s10506-007-9054-0, recuperada desde la página exacta del editor y registrada como SRC-0182. El PDF tiene 377445 bytes y SHA-256 `84b1252fe177842f04ec3e02da1d2f96f5abf76f1499e5881281fb637c0e4ff7`; la ficha registra CC BY-NC 2.0. §§2.1, 3.1–3.2 y 5.3 distinguen relaciones entre roles, agentes, enactment, asignación de tareas y deberes ligados a responsabilidad. Se añadió una fila al piloto: etapa 1 P y propuesta etapa 2 I. El piloto queda en 505 filas; 76 I, 406 E1, 7 E2, 3 D y 13 A. Hay 492 decisiones definitivas más 13 A, con 1.854 pendientes sobre 2.346. Sin extrapolar a mandato jurídico general. #258 aún abierto hasta integrar el registro; los otros siete textos no se aportaron y quedan pendientes sin nueva consulta.


### 2026-12-23 · cotejo de cuatro obras prioritarias (#256, #257, #259, #260)

Se documentaron cuatro textos completos; tras la revisión de conservación se guardaron las cuatro copias localmente con huellas, 14 anclas y localizadores de página. Para #259 se conservó la versión aceptada de arXiv, distinta del DOI editorial, con cotejo coincidente de constructos. Se reevaluó #260: sus Defs. 1–3 y cláusulas por parte constituyen un modelo de participantes y relaciones contractuales dentro de E-05; no se exige asignación dinámica de roles en todos los comparadores. El [paquete reproducible](replicacion/fase-1-roles/cotejo-cuatro-textos-20261223/README.md) verifica cuatro I y prefijo de 505 filas, 509 proyectadas en el PR #264. No se redistribuyen los textos; no se alteran las decisiones precedentes ni el protocolo.

### 2026-12-23 · tres comparadores técnicos y corrección de DOI · #131

Se cotejaron las copias editoriales conservadas de W7155966901 y W2056265290. Se confirma huella previa del capítulo Baldoni y se registra DOI impreso de Wang distinto del DOI archivado (se preservan ambos y las fechas de índice y de edición). Se verificaron nueve anclas de página. W49619584 presenta un mecanismo de coaliciones pertinente, pero no pudo conservarse copia de autor: queda P, sin atribuirle equivalencia con asignación de rol. El paquete de cotejos reconstruye dos I de etapa 2 en una adenda sobre el prefijo de 509 filas: 511 propuestas en la rama. Tres negativos rechazados, no se modifica main hasta revisión e integración. W2519125769 ya es I de etapa 2 por #264, no se volvió a incluir. No nuevas campañas ni ampliación de semillas.

### 2026-12-24 · R2 B2, ordinales 1–30 · PR #193

Sincronicé la rama existente con `main` `85da858aa6b230a8967a14ed66f3b49d49360d0b`. Actualicé el verificador para leer la exportación fijada de #184 desde el árbol del repositorio, comprobar su hash Git y cotejar los seis campos de procedencia fila por fila. Dos ejecuciones fueron idénticas; `sha256sum -c SHA256SUMS`, 7/7, y `git diff --check` pasaron. En copias temporales, el verificador rechazó mutaciones de posición y de OpenAlex ID. El README ya describe las pruebas reales y elimina la nota de falta de espacio que quedó obsoleta. La selección se conserva: 21 P, 6 A, 3 E1; cero I formal. Se solicitó revisión del head nuevo; no se fusionó.


### 2026-12-24 · Adenda E-05

Sobre main 85da858, se reconstruyó el paquete de seis dictámenes a partir de 192 resúmenes ya versionados y los comentarios #131. Cinco E1 de alcance, 187 P preservadas y una I de texto previamente cotejado (SRC-0189). 511 filas intactas, 517 propuestas, 504/2346 definitivas, 73/83 recibos propios; diez aristas incidentales sin recibo propio. No nuevas consultas, no reintentos ni binarios. La copia temporal se perdió al reiniciar; se documenta reconstrucción y no identidad binaria del paquete anterior. [Paquete reproducible](replicacion/fase-1-roles/adenda-seleccion-y-recibos-20261224/README.md).


### 24 de diciembre de 2026 — Revalidación de #201

[Contraste sintético de elegibilidad, asignación, facultad y acto](replicacion/fase-1-roles/contraste-elegibilidad-facultad-acto-20261218/README.md), asociado a #29. Ejecuté dos veces el lanzador Node v24.24.0 sobre los cinco archivos fijados en 0c5d1fbb: 16/16 aciertos, ambas trazas idénticas a las históricas (SHA-256 f54b338fee13a5017a7064efa1c6b34d3d53a24067a50d718976615833f3ef8a). No se prueba un acto real, competencia, firma ni conformidad. Se mantiene el paquete propuesto hasta su revisión.

### 2026-12-24 · revalidación de #224 sobre main vigente

Sincronicé la rama existente con `main` `e3414b37a9171c74069407a39328d5fcdcd23162`, preservando los cambios ya integrados de #201 y #213. Resolví la concurrencia de bitácora conservando las entradas de `main` y esta adenda de Merrell. SRC-0190 continúa separado de AMOD SRC-0189; la copia CEUR y su huella permanecen intactas. El verificador de adenda E-05 y 11/11 huellas pasan. Se requiere revisión exacta del head nuevo; no fusioné el PR.


### 24 de diciembre de 2026 — Revalidación de #199

[R2 B6 181–210: 30 P históricas, 3 cotejos acotados, 27 títulos/metadatos; 210 claves previas, cero coincidencias de ID/DOI; 4 vínculos de controles, 3 negativos históricos rechazados y cero inclusiones.](replicacion/fase-1-roles/resumenes-r2-b6-181-210-20261218/README.md) Se verificó el blob fuente #184 y 9 campos de 30 registros (270 comparaciones); una mutación de ID en memoria fue rechazada. Se reprodujeron las dos trazas y sus huellas archivadas. Próximo paso: revisión exacta de esta propuesta; el control no reproduce contenido ni permisos de las fuentes leídas. No modifica E-05 ni el instrumento de selección.


### 2026-12-24 · PR-03 · Revalidación y custodia privada de Miranda (#223)

[#223](https://github.com/xiidigital/PartyRole-Spec/pull/223) · [ficha](replicacion/pr03-cotejo-miranda-2016-20261219.md). Recuperación autorizada de la copia oficial exacta del Vol. 1862, paper-01: HTTP 200, 659088 bytes, 12:22:10 CDMX, SHA-256 `3f0fcb048332bf10ddce408dcac7f36395759d67236bc7a7dcafd0807fe2cc57`. Una segunda lectura local confirma la huella, 12 páginas, título y cuatro autores. Se corrigieron §§3.1 (impresas 14–15, físico 4–5) y 4.3 (impresas 18–19, físico 8–9); §2 impresa 12–13, física 2–3. Se conserva de forma privada bajo la política CEUR de uso académico de volúmenes antiguos; no se presume CC BY 4.0 ni redistribución. No se publica el PDF ni se reintenta el HTML del volumen. Se conserva el alcance conceptual y no cambia #207 ni la selección.


### 24 dic. 2026 · PR #197 · recuperación de custodia

[Paquete](replicacion/fase-1-roles/resumenes-r2-b4-121-150/README.md). R2 B4 ordinales 121–150: 30 P históricas, 23 resúmenes/textos cotejados y siete pendientes; no se fusionan 150/178, sin inclusión decidida. Fuente #184, blob fijado, 270 comparaciones de nueve campos, negativo ID rechazado; ambas trazas reproducidas byte a byte. Se recuperaron en custodia privada autorizada las dos copias exactas de los ordinales 142 y 143 (AAAI/CEUR), verificadas portada, edición, 8 pp. cada una, localizadores, bytes y SHA-256; no se redistribuyen. Manifestación histórica no igualada byte a byte. Dos recuperaciones dirigidas, cero búsquedas nuevas; no cambia E-05 ni piloto. Revisión exacta del paquete y verificador privado.


### 2026-12-24 · Conciliación de #139, PR-13/PR-14

[Saldo documentado](https://github.com/xiidigital/PartyRole-Spec/pull/139#issuecomment-8041968985). Se preserva main 5d325c11004564dd212fe7bc9d4d7d930cee6f46 y las ocho rutas exactas de OpenAlex p. 2 ya integradas por #141, sin duplicar selección ni exportaciones. Se trasladan artefactos textuales PR-13/14. SRC-0172/0173 custodia privada exacta, [registro](replicacion/fase-1-roles-contexto/custodia-privada-2026-12-24.json), no redistribución. SRC-0174 solo resumen/notas. SRC-0175 se preservó a partir del blob histórico exacto ya poseído y autorizado, 374385 bytes/43 páginas, SHA-256 coincidente y 13 anclas verificadas; [custodia y procedencia](replicacion/pr-14-compromisos/S-0267.json). No se reincorpora el PDF reservado, no se acredita redistribución ni versión editorial final. El manifiesto público valida artefactos textuales presentes y el README permite comprobar separadamente el ejemplar privado facilitado por el titular; no se reintenta el editor 403. No cambia piloto, E-05 ni parada.

### 2026-12-24 · Verificación reproducible de custodia local de #202

Se preservaron los dos PDF ya cotejados mediante enlaces físicos privados bajo `ref/pub/`, fuera de Git y sin duplicar bytes. El verificador `verificar_custodia_privada.py`, parametrizable por raíz privada y respaldado por `custodia-privada.csv` y `SHA256SUMS`, comprueba identidad documental, tamaño, SHA-256, número de hojas y encabezados en los localizadores. Pasó dos corridas; una copia temporal con un byte alterado fue rechazada por la huella. El verificador no imprime contenido ni ruta privada. Esta custodia local satisface la regla de conservación de AGENTS.md; no se publica el PDF ni se afirma permiso de redistribución o identidad binaria con el texto indexado del 18/12. Se corrigieron los localizadores sustantivos de L-SIG-GGD-04 §§5.1.2, 5.3 y 5.7. No se observaron actos reales ni se valida el sistema.


### 24 de diciembre de 2026 · Segunda lectura focalizada E-05 (#131)

[Expediente reproducible](replicacion/fase-1-roles/segunda-lectura-focalizada-20261224/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8043462777) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8043742014). Responsable: César Benjamín; autorización explícita de publicación e integración condicionada a revisión. El corte 176 de los 359 P fuera de evaluaciones dedicadas conserva 172 P y formaliza cuatro E1 de etapa 1 en la rama candidata: W7120497295, W3122888072, W4404816453, W4404938648. Se preservan las 517 filas históricas a nivel de bytes; candidato 521 filas (83 I, 415 E1, 7 E2, 3 D, 13 A), 508 definitivas/2346 identidades trazadas, 1838 pendientes. No es porcentaje de cierre de fase 1; E-05 no se modifica, sin nuevas consultas ni nuevas decisiones fuera del corte. Siguiente: revisión independiente y conciliación serial de integración.

### 24/12/2026 — Cotejo dirigido de doce textos (#131)

La segunda revisión del lote autorizado de doce identidades exactas propone cuatro I de etapa 2 (W4410404941, W2497874741, W1911903701, W201563358, fichas SRC-0192–0195) y conserva ocho P sin filas nuevas. Se preservan las 521 filas del piloto base byte por byte; candidato 525 filas (87 I, 415 E1, 7 E2, 3 D, 13 A), 512 decisiones definitivas de 2346 identidades trazadas y 1834 pendientes. Matriz y verificación: [registro-investigacion/replicacion/fase-1-roles/cotejo-dirigido-12-textos-20261224](/registro-investigacion/replicacion/fase-1-roles/cotejo-dirigido-12-textos-20261224/README.md). No se publica PDF restringido, ni se afirma equivalencia ontológica, mandato, cierre de fase o recibos propios nuevos de citas. Revisión y fusión condicionadas al control exacto.

### 24/12/2026 — Cuatro inclusiones de la campaña 171 (olas 01–05, #131)

Tras integrar #268 sobre `2bf9661979b79dfdfdbb36d2205638010dd94c34`, el [#269](https://github.com/xiidigital/PartyRole-Spec/pull/269) añade cuatro I de etapa 2, W7161224003, W2952245401, W2400648181 y W2131590212 (SRC-0196–0199), con revisión independiente de las manifestaciones exactas. El candidato conserva las 525 filas de la base byte por byte y las SRC-0192–0195: 529 filas únicas (91 I, 415 E1, 7 E2, 3 D, 13 A), 516 decisiones definitivas de 2.346 identidades trazadas y 1.830 pendientes del universo. Ningún otro estado P/E2 se ratifica ni cambia. El cotejo identifica mecanismos y pasajes; no acredita una ontología universal de rol, mandato jurídico, nuevas aristas de citas ni recibos propios de bibliografías completas. No se publican PDF restringidos ni rutas privadas. La fase 1 sigue abierta: este saldo no es su porcentaje de avance; integración condicionada a la revisión exacta y preservación del corte. [Expediente y verificación](replicacion/fase-1-roles/adenda-171-olas01-05-20261224/README.md). Dos corridas de la propuesta coincidieron; ocho pruebas negativas rechazaron alteraciones de los prefijos, identidades y apéndices. Próximo paso: revisión del nuevo head exacto y, si es limpia, integración serial; continuar el saldo de la campaña sin ampliar consultas ni declarar saturación.

### 24/12/2026 — Saldo de la campaña de 171 identidades (#131)

Tras la integración de #269, el corte base `803f003e2614f62f3362adae5c8de7ebcc5a6ef8` contiene 529 filas y 91 I. La matriz completa de la campaña de 171 conserva las cuatro I ya integradas de #269 y 155 P sin promoción, y propone ocho I de etapa 2 (SRC-0200–0207) y cuatro E2. El candidato asciende a 541 filas únicas (99 I, 415 E1, 11 E2, 3 D, 13 A), 528 decisiones definitivas de 2.346 identidades trazadas y 1.818 pendientes del universo. Preserva byte por byte las 529 filas y las fuentes previas; no excluye por dominio ni por falta de texto completo. Se verificaron los 171 registros históricos y las 30 constancias privadas de PDF; los pasajes y límites constan individualmente en la matriz. Se conservan dos versiones editoriales CC BY 4.0 exactas de SRC-0202 y SRC-0203 en ref/pub, con atribución y huellas públicas verificadas; no se publican binarios restringidos, huellas de PDF privados ni rutas privadas. Sin nuevas consultas, sin nuevas aristas/recibos propios de bibliografías completas, sin inferir mandato jurídico ni cierre de fase 1. La revisión exacta y la integración serial siguen pendientes. [Paquete](replicacion/fase-1-roles/adenda-171-saldo-12-20261224/README.md). [Reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8046114765) y [referencia #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8046117571). Dos corridas de verificación pública y dos de custodia privada fueron idénticas; diez negativos públicos se rechazaron. Próxima acción: revisar head exacto y, si procede, integrar serialmente; las 155 P se mantienen sin ampliar ni reintentar accesos denegados.

### 24/12/2026 — Cola dirigida de 45 identidades (#131)

Tras #270 integrado, el corte de 45 identidades exactas propone diez I de etapa 2 (SRC-0208–0217), mantiene 35 P con motivos individualizados y ninguna E2 nueva. Candidato 551 filas únicas (109 I, 415 E1, 11 E2, 3 D, 13 A), 538 decisiones definitivas de 2.346 identidades trazadas y 1.808 pendientes. Se preservan las 541 filas y fuentes anteriores byte por byte; las 45 identidades se contrastaron con sus metadatos P, 45 resúmenes y 11 JSON archivados. Once copias exactas cotejadas; dos CC BY 4.0 inequívocas (SRC-0216/0217) se conservan en ref/pub, las demás siguen privadas o P. No hay nuevas consultas ni publicación de binarios restringidos, huellas privadas o rutas privadas. No se acreditan mandatos legales, nuevas aristas/recibos propios de bibliografías completas ni cierre de fase 1. Revisión exacta e integración serial pendientes. [Expediente](replicacion/fase-1-roles/cotejo-45-diez-i-20261224/README.md). Reclamos #76 comentario 8046403381 y #131 comentario 8046406584. Dos corridas públicas iguales, diez negativos rechazados. Próximo paso: revisión del head exacto e integración serial si procede; las 35 P no se reabren sin evidencia/permiso.


### 24/12/2026 — Conciliación offline de 251 identidades (#131)

Tras #271 integrado en `4bb370ffece134e3f41a2782be86ae29fcbb1829`, se concilian dos bloques independientes de resúmenes archivados asignables (120 y 131). Revisión independiente de 14 E1 propuestas: cuatro ratificadas (2+2) y diez retenidas P; 247 registros continúan P sin nuevas filas. El candidato añade sólo cuatro E1 de etapa 1: 555 filas únicas (109 I, 419 E1, 11 E2, 3 D, 13 A), 542 decisiones definitivas de 2.346 identidades trazadas y 1.804 pendientes. Preserva byte por byte las 551 filas previas y fuentes existentes; no añade fuente, PDF, citas ni acceso nuevo. SRC-S-0254 = W3169639103 = DOI 10.14483/23448350.17644 se representa mediante una sola fila canónica. Cotejo exacto de 251 registros y resúmenes SHA-256; E1 por delimitación positiva del objeto, nunca por ausencia terminológica, dominio o acceso fallido. Sin cierre de fase 1. Revisión exacta e integración serial pendientes. [Expediente](replicacion/fase-1-roles/conciliacion-e05-251-diez-e1-20261224/README.md). Reclamos #76 comentario 8046552927 y #131 comentario 8046556677. Dos pases concordantes y quince negativos rechazados. Próxima acción: revisión exacta e integración serial si procede. Rectificación #272: W2071647554 permanece P por modelado del entorno basado en agentes; no se agrega su fila. Segunda revisión #272 (5050302030): cinco identidades adicionales conservan P por posible modelado/implementación conceptual de agentes (W2234660643, W2299131875, W2325860717, W2338242991, W4411143959); únicamente cuatro E1 de objeto inequívocamente delimitado permanecen.


### 24/12/2026 — Conciliación offline de 345 identidades (#131)

Tras #272 integrado en `ab3714c879910771be4d94ebf095bf575b6555ca`, se concilian dos bloques disjuntos de 218 y 127 P históricos con resúmenes archivados asignables. Revisión conservadora E-05: dos E1 de objeto delimitado, W2997863742 (prototipo GUI de síntesis/evaluación de decisiones de software) y W4288716088 (investigación conceptual/metodológica del desarrollo cognitivo y paradigmas de aprendizaje). 343 registros permanecen P sin nuevas filas; no se confunde duda con exclusión. Candidato de dos E1 etapa1: 557 filas (109 I, 421 E1, 11 E2, 3 D, 13 A), 544 decisiones definitivas de 2.346 identidades y 1.802 pendientes. Preserva las 555 filas anteriores byte por byte y fuentes existentes, incluidas las cuatro E1 y 247 P de #272. Cotejo archivado de 345 resúmenes con identidad, localizadores y SHA exactos; tres variantes de título ancladas en P, sin inferir identidad por título. No se añaden fuentes, citas, PDF ni nuevas consultas; no se excluye por dominio, ausencia de vocabulario o acceso fallido, ni se declara cierre de fase 1. Revisión exacta e integración serial pendientes. [Expediente](replicacion/fase-1-roles/conciliacion-e05-345-dos-e1-20261224/README.md). Reclamos #76 comentario 8046952801 y #131 comentario 8046955079. Dos pases concordantes y trece negativos rechazados. Próxima acción: revisión exacta e integración serial si procede.


## E-05 · #131 / #76 · 24 de diciembre de 2026

Responsable: César Benjamín. 225 cotejos dirigidos; cinco I, dos E2 y 218 P conservadas. Los 61 pasajes son subconjunto de los 205 históricos, sin doble conteo. Base #273: 557 filas, 544 definitivas. Resultado: 564 filas, 551 definitivas de 2346, 114 I, 421 E1, 13 E2, 3 D, 13 A y 1795 pendientes. Fase 1 abierta. Sin nuevas consultas ni recibos de citas.

[Expediente y fichas](replicacion/fase-1-roles/adenda-e05-225-siete-dictamenes-20261224/README.md). Próxima acción: continuar cotejos exactos pendientes; acceso, versión, permiso o mecanismo insuficientes conservan P.

## 2026-12-24 · PR-12 · cuatro I candidatas

**PR-12 · cuatro I de texto completo (candidato):** desde main 27b37ab32d26, tras integrar #274, se proponen cuatro I etapa2 (SRC-0223, SRC-0224, SRC-0225, SRC-0226); 568 filas (118 I, 421 E1, 13 E2, 3 D, 13 A), 555 decisiones definitivas de 2346 identidades trazadas, 1791 pendientes. Preserva prefijos históricos de piloto y fuentes, cuatro nuevas fuentes CC BY con custodia privada; 4 copias CC BY aprobadas para candidato, no agrega citas nuevas. W7134024130 se acota a preservación semántica de colectivo/relación. No cierre de fase, no ratificación E-06/E-08; sujeto a revisión e integración serial. [Expediente](replicacion/fase-1-roles/adenda-residual175-cuatro-i-20261224/README.md).


## 24 de diciembre de 2026 · Recepción dirigida E-05 #131 / #76

Responsable: César Benjamín. Ronda dirigida E-05 #131/#76 (corte 2026-12-12, autorización expresa 24-XII-2026): de 40 W, 39 recibos terminales (7 ceros reales), 1 parcial W2514588022 con 100/1440 y 1340 no recuperadas. Resolución ECGI SRC-003 discordante: capítulo Cambridge 2019 como DOI primario; cero recibos exactos de esa edición, no cero citas. 560 pares, 538 W, 470 DOI únicos, 68 sin DOI; 39 coincidencias exactas y 499 sin coincidencia exacta provisional tras cruce archivado, no nuevos globales definitivos. 43 solicitudes físicas, incluidas dos recapturas exactas por fallo de custodia local y una resolución DOI; no duplicar pares. De 118 I históricas: 73 recibos previos + 39 terminales por W = 112; 111 inequívocos por edición (W2056265290 discrepante), 6 sin recibo propio terminal W (4 altas posteriores sin consultar, 1 parcial, 1 ECGI) y 7 sin propio inequívoco por edición. 555 decisiones definitivas/2346, 1791 pendientes, 118 I; sin cambio de piloto, fuentes o denominador. No adjudicar candidatos, no cerrar Fase 1 ni iniciar ampliación. La continuación de cursor requiere autorización y acceso legítimo.

[Expediente de recibos](replicacion/fase-1-roles/ronda-entrantes-dirigida-40W-20261224/README.md). Próximo paso: completar sólo con autorización y credencial legítima, y después conciliar las obras resultantes sin alterar selección.


## 24 de diciembre de 2026 · Cotejo preliminar de 25 prioridades E-05 #131/#76

Responsable: César Benjamín. Cotejo de 25 prioridades exactas de la ronda archivada: 24 respuestas HTTP 200 concordantes, 17 índices presentes, 7 nulos y 1 intento sin respuesta verificable W7119525918, sin reintento. 25 P preliminares no adjudicadas, ninguna I/E1/E2; 474 prioridades diferidas del conjunto provisional de 499 sin coincidencia exacta, no ampliación del universo. Seis gestiones de texto exacto cerradas administrativamente según #131, comentario 8048815516, sin exclusión científica y sin texto íntegro recuperado; total de 112 cierres administrativos separados. Selección, piloto y fuentes intactos, 118 I, 555 decisiones definitivas de 2346 y 1791 pendientes. Fase 1 abierta.

[Expediente y verificación](replicacion/fase-1-roles/cotejo-prioridades25-20261224/README.md). Próxima acción: cotejos legítimos autorizados de evidencia exacta, sin reintentos de rutas fallidas.

## 2026-12-24 · PR-12 · adenda de recibos R7

**PR-12 · recibos entrantes R7 (adenda candidata):** se completa W2514588022 (1440 citantes, 100 ya capturados en #277 exactamente coincidentes) y los recibos propios de cuatro I de #276 (20 pares). Delta 1360; R7 1920 pares, 1897 W, 1685 DOI presentes y 212 sin DOI: 39 coincidencias previas y 1858 provisionales sin coincidencia exacta, no novedad definitiva. 117/118 recibos propios terminales por W, 116 inequívocos por edición; ECGI edición discordante y W2056265290 conserva DOI discrepante. Se preservan piloto y fuentes: 118 I, 555 decisiones definitivas de 2346, 1791 pendientes. No se adjudican candidatos ni se declara cierre de fase. Revisión independiente pendiente. [Expediente](replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/README.md). [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8049005406) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8049003835).


## 24 de diciembre de 2026 · E-05 #131/#76, cotejo 32 y alta R7

Responsable: César Benjamín. Cotejo de 32 prioridades R7: 32 respuestas HTTP 200, 29 índices presentes y 3 nulos; las 32 P históricas quedan registradas sin reescribir su cotejo. Una nueva I parcial comparativa W4415532933/SRC-0227, ajena al universo original de 2346 (sin coincidencia W/DOI/título en 1969+377 históricas ni piloto/fuentes anteriores). 31 P restantes, propuesta E1 W7210725957 no ratificada. Tres gestiones administrativas cerradas por ruta no verificable, total 115, sin exclusión científica. 555 decisiones históricas/118 I/1791 pendientes de 2346 permanecen; 556 definitivas y 119 I en total al incluir la nueva R7 fuera del denominador histórico, 569 filas/214 fuentes. Fase 1 abierta. No ampliar retrospectivamente denominador ni contabilizar 1327 diferidas como adjudicadas.

[Expediente](replicacion/fase-1-roles/cotejo-delta32-20261224/README.md). Siguiente acción: revisión e integración serial, continuar P mediante evidencia autorizada sin reintentar rutas fallidas.


## 24 de diciembre de 2026 · R7, cuarenta prioridades E-05 #131/#76

Responsable: César Benjamín. Cotejo bibliográfico: 40 HTTP 200, 23 índices presentes y 17 nulos; 40 P sin adjudicación, cuatro DOI ausentes, 41 aristas en 13 páginas. W7152552949 se conserva P documental: lectura comparativa plausible, pero copia pública reproducible no acreditada; ninguna nueva I/E, ficha de fuente ni copia. Diecinueve gestiones de ficha impedidas/restringidas/antibot, sin nuevos cierres de texto; acumulado 117 por dos gestiones históricas separadas. No cambia piloto, fuentes, universo ni denominador. Base main posterior a #280 `9a96882f4da3861f0ea50de3ae032fd1d8a87129`; anclas de selección y 41 orígenes comprobados. El expediente contiene el comando de verificación reproducible.

[Expediente](replicacion/fase-1-roles/cotejo-R7-40-20261224/README.md).


## 24 de diciembre de 2026 · E-05 R7: 50 cotejos y una I comparativa propuesta #131/#76

Responsable: César Benjamín. Base `f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b`. Se conserva el corte histórico de 50 P (32 previas y 18 delta), 40 índices presentes/10 nulos, 52 aristas/21 páginas. Dos cierres administrativos de intentos de texto (#131 comentario 8051678819) elevan a 119 sin excluir obras; gestiones de ficha aparte. Única I parcial propuesta W3154360074/SRC-0228, fuera de universo histórico; W4309402490 P documental, W7167026317 P contextual y otras P conservadas. Proyección si se integra: 570 filas, 215 fuentes, 557 definitivas y 120 I; histórico 555 definitivas/118 I/1791 pendientes de 2346 intacto. Nueva fuente con edición académica derivada CC BY 4.0, no PDF original ni datos privados. [Expediente](replicacion/fase-1-roles/cotejo-R7-50-20261224/README.md). Sin nueva búsqueda ni cita, revisión exacta antes de integrar.


## 24 de diciembre de 2026 · PR-12 · conservación documental R2 (ordinales 105 y 374)

Responsable: César Benjamín. Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Se rescataron exclusivamente los bytes de dos ediciones licenciadas previamente versionadas en las ramas de [#196](https://github.com/xiidigital/PartyRole-Spec/pull/196) y [#200](https://github.com/xiidigital/PartyRole-Spec/pull/200). Se conservaron derivados académicos atribuidos CC BY, con contactos y pictogramas depurados, y en Hulstijn se omitió únicamente la imagen acreditada de figura 8.1, sin reconstruirla y manteniendo su leyenda/crédito. Los originales no se incorporan a main. Identidades: 105/W2277366276, conserva P; 374/W7138911676, ya I formal. **0 decisiones nuevas y 0 nuevos cierres administrativos de texto.** No modifica piloto, fuentes ni denominadores, no abre una adjudicación ni una ronda de citas. Los demás impedimentos de #196 y el ordinal 383 de #200 permanecen abiertos; no se afirma resolución general de sus P1 ni cierre de PR.

Base fijada tras integrar #282: `45848885118c9fdc60ef25aca403d022a635e02e`. Recuperación por identidad y blob de las ramas ya conocidas, sin consultar los editores. Dos ejecuciones concordantes de cada transformación y verificación espacial: texto académico intacto; cambios de píxel limitados a las zonas reveladas. [Expediente, hashes, receta y pruebas](replicacion/fase-1-roles/rescate-r2-105-374-20261224/README.md).


## 24 de diciembre de 2026 · E-05 R7: dos recibos propios de inclusiones nuevas

Responsable: César Benjamín. Base de integración `9b5690265da1c0f001230ed5a358155469ad30e5`; anclas del corte de preparación tras #282 intactas. Series propias exactas por W de SRC-0227/W4415532933 y SRC-0228/W3154360074, corte 2026-12-12: dos peticiones públicas sin clave, HTTP 200 terminales 2/2 y 20/20, 22 pares y 22 W, 20 DOI y dos ausentes; 0 coincidencias identificadoras W/DOI con cruce R7 anterior e instrumentos históricos/vigentes, 22 P provisionales sin adjudicación. Unión R7 proyectada 1942 pares/1919 W frente a 1920/1897; no amplía denominador histórico ni afirma novedad absoluta o saturación. Cobertura congelada #279 117/118 W y 116/118 edición; tras altas #280/#282 117/120 y 116/120; estas dos series exactas elevan a 119/120 y 118/120. Salvedades ECGI edición exacta sin recibo y W2056265290 edición/DOI ambigua permanecen. Coste proveedor USD 0.0002 del presupuesto gratuito, sin prepago ni credencial. Piloto, fuentes, 555/118/1791 históricos de 2346 y 557/120 globales intactos. [Expediente reproducible](replicacion/fase-1-roles/adenda-recibos-r7-dos-I-20261224/README.md). Sin nueva adjudicación ni consulta adicional.


## 24 de diciembre de 2026 · E-05 R7/R8: dos I parciales comparativas propuestas

Responsable: César Benjamín. Base exacta `21436fa3d0fd04476c355462960cebe47a78a111` (#284). Cotejo R8 de tres citantes P: uno con texto y dos fichas HTTP403 sin intento de texto, permanecen dos P; W7225742120/SRC-0230 propone I parcial por compatibilidad conceptual de roles simultáneos, §§2–3 y Tabla 1 textual propia, perspectiva sin datos empíricos nuevos. W7152552949/SRC-0229, candidata P documental del cotejo #281, propone I parcial únicamente a partir de la prosa §2.5 pp11–12, figura omitida; licencia v1 oficial reacreditada. Ambas CC BY4, edición académica derivada exacta y revisión independiente, no originales privados. No inferir identidad persistente, autoridad, mandato, acto real ni implementación. Preservados los cortes históricos de 40 P y 22 P. Se anexan sólo dos filas I y dos fuentes; proyección 572/217, 559 definitivas/122 I, histórico 2346/555/118/1791 intacto. Cobertura congelada #284 119/120 W y 118/120 edición, tras dos altas 119/122 y 118/122 hasta nuevas series; no se ejecutó consulta. Cero nuevos cierres de texto. [Expediente y pruebas](replicacion/fase-1-roles/adenda-R7-R8-dos-I-20261224/README.md). Revisión exacta antes de integrar.


## 24 de diciembre de 2026 · PR-12 · conservación de expedientes históricos de once PR

Responsable: César Benjamín. Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Se preservan 61 rutas históricas y 57 blobs de once PR mediante 50 objetos de conservación, referencias inmutables y derivados que no sustituyen las fuentes originales. Las cuatro referencias a los dos rescates previamente publicados en #283 se mantienen sin duplicar sus PDF ni fichas. Se conserva el marco de contraste y un microanexo de once P pertenecientes a la unión histórica; no hay nuevas adjudicaciones, nuevas fuentes de catálogo ni cierres administrativos. Los once P1 siguen abiertos; las evidencias no recuperadas y los verificadores históricos sin dependencias reproducibles permanecen explícitos. El expediente no modifica los CSV ni el universo de la revisión. Próxima acción: examinar los impedimentos documentales residuales de cada P1 sin reconstruir fuentes ausentes o repetir denegaciones.

Se comprobaron recuentos, hashes de los objetos preservados y 21 controles negativos entre la verificación principal e independiente. [Expediente y reproducción sin red](replicacion/fase-1-roles/conservacion-11pr-61-20261224/README.md).


## 24 de diciembre de 2026 · E-05 R8: recibos propios de las dos inclusiones de #285

Responsable: César Benjamín. Corte de preparación `b85e3464dcf8b084d1c6816d213c6329a5c0f578` (#285). Series entrantes propias por W exacto de SRC-0229/W7152552949 y SRC-0230/W7225742120, corte 2026-12-12: dos peticiones públicas sin clave, HTTP 200 terminales 1/1 y 0/0 respectivamente. Un nuevo par dirigido y W citante, con DOI, sin coincidencia identificadora exacta con R7 anterior, #284, inventario histórico, piloto ni fuentes; P provisional, sin lectura ni estudio operativo, no implica elegibilidad ni novedad absoluta. Unión 1943 pares/1920 W frente a 1942/1919. El cero es un dato del índice con ese corte, no ausencia absoluta de citas. Corte congelado #284: 119/120 W terminales y 118/120 ediciones inequívocas; tras #285 antes de estos recibos: 119/122 W y 118/122 ediciones; tras los recibos: 121/122 W terminales y 119/122 ediciones conservadoras. La ficha oficial acredita v1 única de SRC-0229 y correspondencia documental con DOI arXiv base, pero la consulta al índice por W no acredita precisión por versión: 120/122 sólo si la revisión acepta esa correspondencia explícitamente. Persisten la edición ECGI exacta sin recibo y la ambigüedad DOI/edición de W2056265290. Coste reportado USD 0.0002 del presupuesto gratuito, saldo USD 0.0996, prepago cero; sin credencial ni consulta adicional. Sin cambios de piloto/fuentes, 555 decisiones definitivas, 118 I y 1791 P históricas de 2346 y 559 definitivas/122 I globales al corte #285. Dos ejecuciones offline idénticas, nueve anclas comprobadas y doce mutaciones negativas rechazadas. [Expediente reproducible](replicacion/fase-1-roles/adenda-recibos-r8-dos-I-20261224/README.md). No ampliar denominadores ni declarar saturación.


## 24 de diciembre de 2026 · E-05 R7/R8: cotejo documental de salientes de cuatro I

Responsable: César Benjamín. Corte congelado posterior a #285, `b85e3464dcf8b084d1c6816d213c6329a5c0f578`. Cotejo offline y acotado a pasajes pertinentes de SRC-0227, SRC-0228, SRC-0229 y SRC-0230: 32 registros documentales (31 entradas bibliográficas y una mención no resuelta), 18 aristas con DOI impreso y 17 DOI distintos. Dos DOI exactos conocidos, correspondientes a tres aristas: Abbott 2017 conserva P histórica y Valenzuela 2025 conserva I efectiva SRC-0227; 15 DOI distintos sin coincidencia identificadora exacta al corte. Trece referencias sin DOI/W se conservan literalmente y con procedencia, sin deducción, fusión ni alta de identidad; la mención no resuelta permanece separada. No contar la atribución propia de una tabla como arista externa. Se preserva la diferencia entre cita documental saliente y serie entrante de índice: estos resultados no se suman a los 1943 pares/1920 W de la unión R7/R8 de citantes. Cero peticiones externas, cero nuevas semillas, cero decisiones, sin cambio de piloto/fuentes ni universo histórico. Dos pruebas CLI offline idénticas con once anclas exactas y diez mutaciones rechazadas en función Python; verificación adicional JavaScript separada. [Expediente de cotejo saliente](replicacion/fase-1-roles/cotejo-salientes-4I-20261224/README.md). El alcance no es bibliografía exhaustiva ni prueba de elegibilidad o saturación.


## 24 de diciembre de 2026 · E-05: adenda OA11 y relectura focalizada

Responsable: César Benjamín. Base exacta 439471fc7d18948c01f004eefa222f3550482d67 (#287). E-05 #76/#131: 11 primeras aperturas OA11 (tres 403, cinco 503, una ficha sin intento PDF, dos PDF CC BY4), 8 gestiones textuales nuevas terminadas sin exclusión por falta de acceso (119 previas + 8 = 127), 10 P y E1 etapa 2 W4411095839 con revisión independiente (aporte propio de plataforma/recomendación, representación ajena). W4309569911 conserva P por edición no certificada. En grupo disjunto de 661 P se preseleccionaron títulos/categorías y releyeron sólo 40 resúmenes exactos; E1 etapa 1 W4389238056 por alcance afirmativo, 39 P conservadas (incluida W4410159612), 621 P no releídas íntegramente. Cero nuevas I o fuentes. #145 KIMAS: un cierre administrativo de issue separado, no gestión OA11 ni exclusión; once PR conservados en #287 no son cierres de texto. Proyección conjunta 574 filas, 561 decisiones globales definitivas (423 E1, 122 I, 13 E2, 3 D; 13 A aparte), 557 históricas y 1.789 pendientes de 2.346; fuentes217 intactas. No modifica el denominador ni declara fase completa. Revisión exacta e integración pendientes. [Expediente](replicacion/fase-1-roles/adenda-historicas-oa11-20261224/README.md).


## 24 de diciembre de 2026 · E-05: disposición documental del saldo histórico completo

Responsable: César Benjamín. Seguimiento [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8053113090) y [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8053111691). Se conserva el corte congelado #287 `439471fc7d18948c01f004eefa222f3550482d67`: 1791 claves históricas exactas (1659 de la unión, 132 complemento disjunto, 13 A preexistentes, 1778 sin fila formal: 1737 P y 41 D de inventario no formales). El delta real #288, main `8f7533695ba4153bc2c09ba1d6326479e134d4a6`, acredita dos E1 de ese PR: W4411095839 etapa 2 y W4389238056 etapa 1, 574 filas de piloto con 572 anteriores intactas, 557 decisiones históricas y 1789 pendientes de 2346. Global: 561 definitivas y 122 I, cuatro I externas fuera del universo histórico. El mapa congelado permanece intacto; la disposición documental no equivale a adjudicación ni modifica piloto/fuentes. OA4: dos gestiones exactas terminadas sin PDF (HTML 200 y 403, sin licencia ni texto conceptual verificados), dos diferidas sin apertura por 503 previo de otro artículo del host. Cuatro P, cero efecto en saldo, no reintentar negativas; las diferidas no son cierres. En la conciliación administrativa separada, 129 gestiones previas (122 referencias y siete issues) más dos rutas OA4 sin coincidencia previa exacta en los registros auditados totalizan 131 gestiones (124 referencias y siete issues); no son decisiones científicas. Esta documentación no certifica acceso actual ni recuperación de fuentes, no declara completa la fase. Próxima acción: priorizar evidencia conceptual legítima y conciliaciones, sin extrapolar plazos ni forzar dictámenes.

[Expediente reproducible](replicacion/fase-1-roles/disposicion-saldo-historico-1791-20261224/README.md).


## 24 de diciembre de 2026 · E-05: cobertura de citas de 122 I

Responsable: César Benjamín. Base a036045cab1782ec3911da692e2622310029a046 (#289), seguimiento #76/#131. 122 I exactas conciliadas: 121 series propias terminales por W, 119 ediciones inequívocas conservadoras; ECGI no tiene W exacto, W2056265290 DOI discordante, W7152552949 recibo por W/DOI base no por arXiv v1. Tres gestiones de cobertura cerradas administrativamente con límite, no intentos textuales adicionales, exclusiones ni cero citas. Se conserva corte109 y delta13. Clases salientes mutuamente exclusivas: 50 B documentales acotadas, 54 A incidentales de índice (no bibliografía), 14 Ø, 2 negativas acotadas, 2 ambigüedades. Diez ediciones con 478 posiciones impresas enumeradas (incluidas 47 sensibles sólo ordinal, 58 reservas técnicas, 19 insuficientes y una abreviada irresuelta); dos cotejos acotados con 40 referencias pertinentes aparte. Metadatos variables, no inventar DOI/W ni afirmar novedad ni adjudicación exhaustiva; 0/122 bibliografías íntegramente adjudicadas. F-0001/Muse sigue separado. 53 vínculos exactos de inclusión al maestro, 69 sin vínculo exacto. No cambian piloto, fuentes, 122 I ni 2.346 históricas; no nueva consulta ni nueva fuente. Revisión exacta antes de integrar, sin cierre de Fase 1. [Expediente](replicacion/fase-1-roles/adenda-cobertura-citas-122-20261224/README.md).

### E-05 · Conciliación documental de 69 inclusiones sin vínculo maestro (#131)

Sobre `70e2433fe151035ccb880a4fec028c3eb882cd8d` (#290), el [registro individual de 69 I](replicacion/fase-1-roles/adenda-vinculos-documentales-69I-20261224/README.md) conserva 53 vínculos maestro exactos existentes de las 122 I y documenta los 69 casos restantes: 51 actas históricas, 16 grupos instrumentales SRC-S exactos y 2 fichas públicas que no son altas en el maestro. Tres copias/derivados públicos versionados, cuatro custodias privadas históricas y otras reservas diferenciadas; no se afirma custodia actual de las copias históricas. Cero enlaces maestro nuevos, altas, consultas o decisiones. 561 definitivas/122 I; 557 definitivas históricas/1789 pendientes. Sin cierre de fase ni cambio de piloto/fuentes.


### E-05 · Resolución bibliográfica dirigida de diez DOI salientes (#131)

Responsable: César Benjamín. Sobre el [inventario publicado en #290](replicacion/fase-1-roles/adenda-cobertura-citas-122-20261224/README.md), base exacta `70e2433fe151035ccb880a4fec028c3eb882cd8d`, la ronda resolvió diez DOI impresos: diez GET exactos Crossref sin clave, nueve HTTP 200 con identidad bibliográfica congruente y un HTTP 429 (Calhau et al., sin reintento ni alternativa). Los diez permanecen P sin adjudicación; no son altas del piloto. La fecha publicada de Ferber/Gutknecht no está declarada por Crossref y la forma corta del título Chopra/Singh omite el subtítulo impreso. Los metadatos no acreditan texto íntegro ni elegibilidad. Posteriormente se realizó una sola primera apertura editorial exacta de Shoham/Tennenholtz (rank 10, CC BY-NC-ND VOR declarada por Crossref, no verificada en manifestación): HTTP 403, HTML sin PDF obtenido, cierre administrativo de la ruta exacta sin reintento. Grosz/Kraus (rank 8) se difirió sin apertura por 403 de otra obra del mismo proveedor; no constituye denegación propia ni cierre. Una gestión administrativa de texto adicional, distinta del 429 de metadatos, sin exclusión científica. El [expediente de resolución](replicacion/fase-1-roles/adenda-resolucion-salientes-10doi-20261224/README.md) conserva diez recibos derivados con huellas, anclas verificadas y 18 mutaciones negativas rechazadas; sin originales, nuevas W, SRC, semillas, decisiones ni ampliación del universo. Se conservan 561 decisiones definitivas globales/122 I y 557 históricas/1789 pendientes de 2346. Sin cierre de fase.


### E-05 · Relectura dirigida de 387 claves del saldo histórico (#76/#131)

Responsable: César Benjamín. Corte de incorporación `37c9d0a95c22cd087fa56863e5180444337857ea` (#292), cohorte congelada `70e2433fe151035ccb880a4fec028c3eb882cd8d`. Tres grupos disjuntos de 129 identidades exactas, 387 conciliadas: 365 relecturas sustantivas (112 + 124 + 129), 22 reservas/retiradas o fichas sin contenido suficiente (17 + 5 + 0). Una propuesta E1 etapa 1 con ratificación independiente: SRC-S-1129, W2610312603, DOI 10.4018/ijirr.2017070104, objeto afirmativo de extracción de roles lingüísticos y construcción automática de ontologías documentales, no estructura de ParteRole. Se preservan 386 P, incluidas las ratificaciones previas, sin excluir por dominio, idioma o ausencia de léxico. Las 130 claves del cuarto grupo asignado a Muse no se cuentan como examinadas por este expediente. Sin nuevas consultas a proveedores, originales reproducidos, nuevas I, W incorporadas, SRC, semillas ni cambio de universo. Proyección condicionada a integración: piloto 575 filas, con prefijo exacto de 574 anteriores, 562 decisiones definitivas globales/122 I, 558 decisiones históricas y 1788 pendientes de 2346; 217 fuentes intactas. [Expediente reproducible](replicacion/fase-1-roles/adenda-relectura-387-20261224/README.md). No equivale al cierre de Fase 1 ni a 387 decisiones científicas.


### E-05 · Doce P históricas: cuatro I parciales y dos E1 etapa 2 (#76/#131)

Responsable: César Benjamín. Base integrada #293 `4e5ad17b32e18704b79ed9bc780e0ec600858d70`. Doce identidades históricas disjuntas, P de primera etapa preservada en nuevas decisiones. Epstein SRC-S-1070/SRC-0231, Ferraris/Torrengo SRC-S-1032/SRC-0232, NCI SRC-S-0001/SRC-0233 y Román W4380486257/SRC-0234: cuatro I parciales ratificadas independientemente. BCIO SRC-S-0011 y SRC-S-0043: dos E1 etapa 2 por objetos estadísticos poblacionales positivos; ambas exclusiones revisadas concordantemente, código E2 sugerido por revisores y E1 ratificado por raíz por precedencia D→E1→E2. Sánchez Ávila/Ormeño/Dietrich: tres gestiones PDF concluidas (403/403/503) sin PDF; Aarhus ficha institucional 403, sin intento textual ni cierre de texto; Maestro/Ross lectura resuelta P comparadora. No exclusión científica por acceso, reintentos, altas de W, originales, derivados, huellas privadas ni nueva búsqueda. D41 cero nuevas D, separado. Proyección 581 filas de piloto, 221 fuentes, 568 definitivas globales, 126 I, 426 E1, 564 definitivas históricas y 1.782 P de 2.346; 13 A intactas. Cobertura 122 I congelada. Sin cierre de fase.
[Expediente](replicacion/fase-1-roles/adenda-historicas-oanc-epstein-20261224/README.md).


### E-05 · Cuatro recibos propios de nuevas inclusiones · 24-12-2026

Sobre main `e2488f231684bb8bbc4ce7ab6462a7df6027b635`, [recibos de SRC-0231–0234](replicacion/fase-1-roles/citas-propias-4i-20261224/README.md): cuatro series terminales al corte 12-12-2026, 23/32/0/0 pares, 55 W citantes distintas y 296 referencias salientes de índice separadas de referencias impresas. Cruce de 55 con anclas de inventario, disposición, piloto y fuentes, sin coincidencia directa ni alta automática. 125/126 W con recibos propios al sumar las cuatro al corte anterior; no saturación. El piloto y las fuentes no cambian: 564 históricas y 1.782 pendientes. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8055511420), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8055512242).


### E-05 · Frontera 55 citantes, 16 decisiones externas · 24-12-2026

Sobre main `7d36ebdf945667239028c11c432f36c5033db273`, [adenda de frontera](replicacion/fase-1-roles/adenda-frontera-55-20261224/README.md): 55 W exactas, 15 E1 y 1 I parcial con revisión independiente, 39 P. No altero 564/2.346 decisiones históricas ni las 1.782 pendientes; 584 definitivas globales/127 I y 222 fuentes proyectadas, 20 decisiones externas acumuladas. Se preserva corte de recibos anteriores, nueva I requiere su propio recibo y nueva ronda, no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056031796) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056030560).


### E-05 · Reasignación histórica 130 · 24-12-2026

[Cuatro tramos independientes](replicacion/fase-1-roles/adenda-reasignacion-130-20261224/README.md) completados: 122 exámenes sustantivos, cinco reservas y tres retiradas; 13 propuestas E1, diez ratificadas tras cotejo de antecedentes, 120 P conservadas. Histórico 574/2.346 y 1.772 pendientes tras integrar la propuesta. Adenda de frontera simultánea 16 decisiones externas, no resta saldo histórico; totales combinados 594 globales, 127 I, 222 fuentes. El recibo de la nueva I externa sigue pendiente. [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056039535) · #131.


### E-05 · Dos I fundacionales históricas y un recibo de frontera · 24-12-2026

[Adenda](replicacion/fase-1-roles/adenda-dos-I-fundamentales-y-recibo-0235-20261224/README.md): dos I parciales históricas SRC-0236/0237 con textos editoriales CC BY 4.0, cotejo independiente; W7169571064 P por gestión 503 sin texto. Proyección histórica 576/2.346 y 1.770 pendientes; global 596 definitivas/129 I,224 fuentes. Recibo propio terminal SRC-0235 66 pares al corte, 33 referencias de índice separadas. Las dos nuevas I requieren recibos propios; cobertura proyectada 126/129 W, no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056481517) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056482382).

### 24-dic-2026 · Dos recibos propios terminales SRC-0236/0237

[Expediente reproducible](replicacion/fase-1-roles/citas-propias-2i-0236-0237-20261224/README.md): dos respuestas terminales explícitas con cero citas entrantes al corte; 42 pares de referencias salientes de índice (41 W), separados. Cobertura actual 128/129 W propias; permanece una limitación previa y no se declara saturación. Las dos consultas por sí mismas no alteran el piloto ni las fuentes: en la base, 576/2.346 históricas definitivas, 1.770 pendientes, 596 definitivas globales y 129 I. La adenda siguiente se cuenta separadamente. Base integrada #297, `ddd940c`.

### E-05 · Cuatro I históricas y dos recibos · 24-12-2026

[Adenda](replicacion/fase-1-roles/adenda-cuatro-I-y-dos-recibos-20261224/README.md): SRC-0238 (Apodaka), SRC-0239 (FORT), SRC-0240 (BEAR), SRC-0241 (TOOI), I parciales con texto editorial y cotejo independiente. W1491753525 conserva P por impedimento de acceso. Proyección histórica 580/2.346, 1.766 pendientes; 600 definitivas globales/133 I, 228 fuentes. Recibos SRC-0236/0237 terminales; cobertura proyectada 128/133 W, cinco sin recibo propio terminal; no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056716704), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056717484).

### E-05 · Siete I históricas y cuatro recibos de #298 · 24-12-2026

[Adenda](replicacion/fase-1-roles/adenda-siete-I-y-recibos-298-20261224/README.md): siete inclusiones parciales con cotejo editorial e independiente, SRC-0243/0245–0250; doce identidades conservan P, incluidas dos propuestas retiradas por falta de custodia (SRC-0242/0244 reservadas sin alta). Proyección 587/2.346 históricas, 1.759 pendientes; 607 definitivas globales/140 I, 235 fuentes. Cuatro recibos propios terminales de #298 (4+0+0+0 entrantes al corte), 106 pares salientes de índice separados; 132 de 140 inclusiones proyectadas con serie terminal por W, no saturación. SRC-003/SRC-0222 permanece sin W exacta independiente, no cero. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056899927), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056899190).

### E-05 · Cuatro I, dos E1 y siete recibos de #299 · 24-12-2026

[Adenda](replicacion/fase-1-roles/adenda-cuatro-I-dos-E1-recibos-299-20261224/README.md): cuatro I parciales SRC-0251–0254 y dos E1 positivas por objeto (SRC-033, W7239632339) con evidencia y cotejo independiente; 74 identidades conservan P documentadas, tres I anteriores no se cuentan de nuevo. Proyección 593/2.346 históricas, 1.753 pendientes; 613 definitivas globales/144 I, 239 fuentes. Siete recibos propios terminales de #299, 32 entrantes al corte (3 coincidencias históricas y 29 frontera sin adjudicar), 535 pares salientes de índice separados; 139/144 inclusiones proyectadas con serie terminal por W, no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8057274549), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8057282519).

### E-05 · Balance de pendientes y gestiones de acceso · 24-12-2026

[Expediente](replicacion/fase-1-roles/balance-admin-179-y-recibos-300-20261225/README.md): 179 cierres administrativos con motivo y localizador (128 antecedentes y 51 designaciones adicionales), sin convertirse en exclusiones; partición disjunta proyectada 1.752 pendientes: 13 A,179 ADMIN,986 MATRIZ,348 NO_ASIGNABLE,57 ASIGNABLE_SIN_MATRIZ,169 OTRAS. Una I histórica con PDF CC BY y cotejo independiente SRC-0255; proyección 594/2.346 definitivas históricas,614 globales/145 I,240 fuentes. Cuatro recibos #300 terminales,26 pares entrantes/116 salientes de índice; 143/145 inclusiones proyectadas con serie por W, no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8057537152), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8057535904).

### E-05 · Recibo SRC-0255 y frontera consolidada 61 · 24-12-2026

[Expediente](replicacion/fase-1-roles/recibo-0255-frontera61-20261225/README.md): recibo propio terminal SRC-0255, ocho citantes al corte sin coincidencia de anclas, 23 referencias salientes de índice separadas. 144 de 145 inclusiones con serie terminal por W; única ECGI sin W exacta, total nulo, no reintentar. Frontera disjunta 61 de los tres últimos cruces, diez gestiones externas sin texto/edición y 51 sin adjudicar, fuera del universo; sin decisiones nuevas. Saldo histórico intacto 594/2.346,1.752 pendientes,179 ADMIN. No saturación.

### E-05 · Crossref24 y delta administrativo 23 · 25-12-2026

[Expediente](replicacion/fase-1-roles/conciliacion-crossref24-admin202-20261225/README.md): 24 DOI históricos exactos consultados en dos lotes sin credenciales (24 HTTP200,2 resúmenes exactos preprint,22 sin resumen); 23 gestiones textuales cerradas con límite, una sin resultado verificable no cerrada. Todos P, sin nuevas decisiones. Registro acumulado proyectado 202 ADMIN, balance 13 A/202 ADMIN/986 MATRIZ/325 NO_ASIGNABLE/57 ASIGNABLE_SIN_MATRIZ/169 OTRAS. Saldo científico intacto 594/2.346,1.752 pendientes; piloto/fuentes y 144/145 recibos propios terminales intactos. No saturación.

### E-05 · DataCite exacto y conciliación D41 · 25-12-2026

[Adenda](replicacion/fase-1-roles/datacite-cam-y-d41-20261225/README.md): un resumen DataCite exacto y una gestión de acceso terminal P; ADMIN proyectado203, NO_ASIGNABLE324, saldo científico intacto 594/2.346,1.752 pendientes. Cotejo 41 D históricas de insuficiencia (37 preservadas/4 restauradas), cero duplicados protocolarios formalizables, no se restan. Piloto/fuentes y144/145 recibos propios intactos. No saturación.

### E-05 · Frontera12: ocho E1 externas y ADMIN205 · 25-12-2026

[Adenda](replicacion/fase-1-roles/frontera12-ocho-e1-admin205-20261225/README.md): 12 W de frontera exactas, 8 E1 de resumen y 4 P con revisión independiente; cola61 queda ocho E1/53 P, fuera del histórico. Dos gestiones textuales históricas P adicionales, ADMIN205 proyectado, MATRIZ984. Saldo histórico intacto594/2.346,1.752 pendientes; global proyectado622 definitivas/145 I/461 E1,635 piloto/240 fuentes;144/145 recibos por W. No saturación.

### E-05 · I histórica BFO, frontera12b y ADMIN206 · 25-12-2026

[Adenda](replicacion/fase-1-roles/bfo-historica-frontera12b-admin206-20261225/README.md): SRC-0256 histórica I con PDF CC BY4 y dos cotejos; segunda frontera12 exacta, cinco E1 externas/siete P, cola61 13 E1/48 P. Otra gestión textual histórica P (W4392988614), ADMIN206. Proyección 595/2.346 históricas,1.751 pendientes;628 definitivas globales/146 I/466 E1,641 piloto/241 fuentes. 144/146 inclusiones con recibo W terminal, una nueva y ECGI previa pendientes. No saturación.

### E-05 · Recibo SRC-0256 y frontera8c · 25-12-2026

[Adenda](replicacion/fase-1-roles/recibo-0256-frontera8c-20261225/README.md): recibo terminal propio W7239627625, dos entrantes/20 salientes índice, una entrante nueva P. Ocho externas exactas, dos E1/seis P. Histórico 595/2.346, 1.751 pendientes, ADMIN206; proyección 630 definitivas globales/146 I/468 E1, 643 piloto/241 fuentes. Frontera62:15 E1/47 P;145/146 recibos W terminales, ECGI sin W exacta. No saturación.

### E-05 · Frontera5d y tres gestiones textuales · 25-12-2026

[Adenda](replicacion/fase-1-roles/frontera5d-tres-gestiones-20261225/README.md): cinco externas exactas, cuatro E1/una P; tres gestiones textuales P terminales externas. Frontera62 19 E1/43 P. Histórico595/2.346,1.751 pendientes y ADMIN206; proyección634 definitivas globales/146 I/472 E1,647 piloto/241 fuentes,145/146 recibos W. No saturación.

### E-05 · Dos I históricas Zenodo y ADMIN210 · 25-12-2026

[Adenda](replicacion/fase-1-roles/zenodo-dos-I-admin210-20261225/README.md): SRC-S-1015 y SRC-S-1037 I parciales desde versiones exactas ya custodiadas (IsVersionOf declarado); se reutilizan SRC-0176/0177. Cuatro gestiones históricas terminales P, ADMIN210. Proyección 597/2.346, 1.749 pendientes,636 definitivas globales/148 I/472 E1,649 piloto/241 fuentes. Frontera62 intacta;145/148 recibos W, dos nuevas I y ECGI pendientes. No saturación.

### E-05 · Dos recibos propios de DOI concepto y ADMIN211 · 25-12-2026

[Adenda](replicacion/fase-1-roles/recibos-concepto-0176-0177-admin211-20261225/README.md): dos W exactas,0 entrantes filtradas cada una,15 salientes de índice totales, un cruce histórico P. Cobertura por W 147/148, ECGI sin W exacta. SRC-S-0704 gestión GET403 previa conciliada, ADMIN211. Histórico597/2.346,1.749 pendientes,636 definitivas globales/148 I/472 E1,649 piloto/241 fuentes intactos. Frontera62 intacta. No saturación.

### E-05 · Frontera4e y ADMIN213 · 25-12-2026

[Adenda](replicacion/fase-1-roles/frontera4e-admin213-20261225/README.md): cuatro W externas exactas,1 E1/3 P; dos gestiones históricas terminales antiguas conciliadas sin cambio científico. Histórico597/2.346,1.749 pendientes,ADMIN213,637 definitivas globales/148 I/473 E1,650 piloto/241 fuentes. Frontera62 20 E1/42 P,147/148 recibos W. No saturación.

### PR-03 · F-0001: homonimia, definición frente a reutilización · 25-12-2026

[Expediente](replicacion/fase-1-roles/f0001-homonimia-definicion-reutilizacion-20261225/README.md): prueba sintética H1/H2/HN, proyección idéntica con 2 vs 1 conceptos definidos y 2 referencias contextuales en ambos; enlace ausente ND. 10/10 controles en dos ejecuciones reproducibles, salidas esperada previa y observadas idénticas. No prueba identidad ontológica global ni equivalencia entre marcos. F-0001 sigue provisional; piloto y fuentes E-05 intactos.

### E-05 · Conciliación de antecedentes estructurados, ADMIN302 · 25-12-2026

[Adenda](replicacion/fase-1-roles/admin302-antecedentes-estructurados-20261225/README.md): 88 gestiones terminales previas y una nueva WU403 reconciliadas, sin nuevas decisiones científicas ni reintentos. Histórico597/2.346,1.749 pendientes; ADMIN302 y MATRIZ886. Global637 definitivas/148 I/473 E1,650 piloto/241 fuentes, frontera62 y147/148 recibos W intactos. No saturación.

### E-05 · Frontera7f y ADMIN304 · 25-12-2026

[Adenda](replicacion/fase-1-roles/frontera7f-admin304-20261225/README.md): 7 externas exactas P, cinco sin resumen y dos sin segunda lectura independiente; dos gestiones históricas conciliadas. Histórico597/2.346,1.749 pendientes y ADMIN304; global637/148 I/473 E1,650 piloto/241 fuentes intactos. Frontera62 20 E1/42 P,147/148 recibos W. No saturación.


## 25 diciembre 2026 · E-05 #131 · Cotejo editorial histórico

Cinco gestiones documentales terminales adicionales (ADMIN309), una copia preprint exacta CC BY cotejada P pendiente de segunda lectura y una discordancia de resumen P. Histórico 597/2346 definitivas y 1749 pendientes científicas; no se alteran piloto ni fuentes, 147/148 recibos W, frontera62 intacta. [Expediente](replicacion/fase-1-roles/saldo309-cotejo-editorial-20261225/README.md).


## 25 diciembre 2026 · E-05 #131 · Recepción limitada y trece gestiones adicionales

ADMIN322 propuesto: trece rutas exactas NO_ASIGNABLE agotadas sin HTTP editorial acreditado, se conserva P. Crossref: 2 de 32 DOI, HTTP200 sin abstract y HTTP429 sin cuerpo, 30 no consultados. Histórico 597/2346 definitivas, 1749 pendientes científicas; piloto y fuentes intactos. [Expediente](replicacion/fase-1-roles/saldo322-recepcion-limitada-20261225/README.md).


## 25 diciembre 2026 · E-05 #131 · Custodia de candidatos históricos

Dos PDF originales públicos CC BY 4.0, W4400932824 y W7235365858, versionados bajo `ref/pub/pdf/` con atribución, versión y huellas verificables. Ambos P hasta segunda lectura, piloto y catálogo de fuentes intactos. [Expediente](replicacion/fase-1-roles/custodia-w4400932824-w7235365858-20261225/README.md).


## 25 diciembre 2026 · E-05 #131 · Rescate de original CC BY W4411095839

La copia editorial exacta W4411095839, E1 de etapa 2 ya integrada en #288, queda versionada íntegra en `ref/pub/pdf/` sin nueva descarga y con atribución, licencia y huellas. Inventario acotado de 41 copias: 31 coinciden con ref/pub, una ya está en otro expediente, una se incorpora y ocho no se publican por custodia privada, derechos limitados o licencia de derivados. Piloto/fuentes intactos. [Expediente](replicacion/fase-1-roles/custodia-w4411095839-20261225/README.md).


## 25 diciembre 2026 · PR-03 #3 · Delta OCS/Miyata

[Contraste](../08-vacios-investigacion/f0001-delta-ocs-miyata-20261225.md): cinco precisiones de reinscripción, rectificación, vacancia, homonimia y participación, sin equivalencia entre marcos ni nuevo axioma. [Evidencia #3](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-8062348876); cotejo de declaraciones OWL v1-002 y ficha de preprint. F-0001 provisional, #3 abierta, próximos pasos: resolver límites fundacionales de identidad y custodia; piloto/fuentes intactos.


## 25 diciembre 2026 · E-05 MATRIZ · textos exactos y selección conservadora

Sobre `main` `a1e7ae4f94fc139b605d1b86a6ec943f500ceb05`, en la rama `codex/e05-matriz-textos-20261225` publicada en [#320](https://github.com/xiidigital/PartyRole-Spec/pull/320), sin modificar las siete identidades reservadas a #315, se cotejaron ocho registros de la cohorte MATRIZ. Cuatro propuestas I con segunda lectura independiente: W4386998813 (SRC-0257, GoOrg y vínculo agente–posición), W4360845889 (SRC-0258, trazas de interacción), W4285794235 (SRC-0259, versión de congreso anterior del mismo linaje) y W2737869184 (SRC-0260, normas de grupo, representante y responsibleAgent). Una propuesta E2 por texto completo: W2891869745; el artículo compara enfoques industriales y holónicos, menciona roles dinámicos, pero declara que no propone solución ni método propio. W2884545890 y W2896838659 quedan P por HTTP 503 sin reintento; W4391591831 permanece P sin cambiar su registro.

El delta propuesto añade 5 filas al piloto y 4 registros de fuente, conserva los 650 registros y 241 fuentes anteriores como prefijos byte por byte, y publica cuatro PDF con licencia CC BY explícita, incluido W2891869745 como evidencia de la propuesta E2. La tesis de W2737869184 queda fuera del repositorio por licencia de redistribución no localizada. Proyección tras integrar: 655 filas, 245 fuentes, 642 decisiones globales (152 I, 473 E1, 14 E2, 3 D), 13 A separadas; histórico 602/2.346 y 1.744 pendientes. La categoría MATRIZ queda en 878 pendientes: 883 antes del delta según el saldo exacto `saldo322-recepcion-limitada-20261225/saldo-historico-1749.csv`; el corte anterior de 886 quedó sustituido. No saturación ni cierre de fase. Verificador offline y negativos en `registro-investigacion/replicacion/fase-1-roles/matriz-e05-textos-selectos-20261225/`.

### E-05 · lote MATRIZ de seis identidades y recibos propios · 25-12-2026

Sobre `main` `34d274100923a55c950d495798acbdd084a29103` (#320 integrado), se cotejaron seis filas MATRIZ disjuntas por ID OpenAlex y DOI normalizado. W111219300 y W1594773397 reciben propuesta I de etapa 2 con localizadores concretos y segunda lectura independiente; W1496126757, W1502679004, W1564001577 y W1597487941 permanecen P por falta de texto/versiones verificables o por impedimentos terminales de acceso. No se publica ninguna copia restringida. Se agregan cuatro recibos públicos no autenticados de las I integradas por #320: HTTP 200, cuatro páginas terminales, 35 pares y 35 IDs citantes distintos; W4360845889→W4285794235 se anota como vínculo entre versiones relacionadas. Para las 152 I post-#320, cobertura 151/152; al integrar las dos propuestas de este PR sería 151/154, con ECGI, W111219300 y W1594773397 aún sin recibo terminal. El piloto candidato conserva 655 filas y fuentes 245 como prefijos byte por byte, añade dos filas y dos fuentes (657/247); proyección histórica 604/2346 definitivas, 1742 pendientes, MATRIZ 876 pendientes. El cruce de recibos y la selección se reportan por separado. Evidencia, huellas, límites y verificador: [expediente](replicacion/fase-1-roles/matriz-e05-lote6-textos-recibos-20261225/README.md) · [PR #321](https://github.com/xiidigital/PartyRole-Spec/pull/321). Revisión exacta solicitada; fase 1 permanece abierta.

### E-05 · recibos propios de W111219300 y W1594773397 · 25-12-2026

Después de integrar #321 (`33ea1a9534f08bba2f3ba694bbb3b1e5b408f34c`), se consultaron solo los dos IDs autorizados con el mismo corte público, sin clave ni autenticación. W111219300 produjo tres referencias terminales (5.431 bytes; SHA-256 `0253a0e83a6c59ad3c446413aad7e187ee4c0ee32c9a687acc7ade6a20c73df4`) y W1594773397 trece (35.626 bytes; SHA-256 `c4591cfb263117cb264d62675369dbb68c8b3d04d2e6df154e339a82c584363d`). El conjunto contiene 16 pares dirigidos y 16 citantes únicos, sin solapamiento. Cobertura proyectada: 153/154; solo ECGI sigue pendiente. El índice de citas no acredita aparición impresa en bibliografía ni elegibilidad de citantes; no cambia selección ni piloto. [Expediente reproducible](replicacion/fase-1-roles/recibos-111219300-1594773397-20261225/README.md).

### E-05 · lote MATRIZ/OTRAS de cinco decisiones propuestas · 25-12-2026

Desde `main` `3bb9d68d783fef19d49efbafe37e6e4ae46a9d0f`, se cotejaron siete registros exactos con texto completo ya disponible: W7235365858, W4400932824, SRC-097/W3029173285, SRC-S-0285, SRC-S-1022/W4413477833, SRC-S-0246/W4406978847 y SRC-S-0283. Se proponen cuatro I parciales de etapa 2 (W723, W440, SRC-097 y SRC-S-0285) y una E1 de etapa 2 (SRC-S-1022); SRC-S-0246 y SRC-S-0283 permanecen P por incertidumbre concreta de transferibilidad. Dos cotejos usan PDF públicos CC BY 4.0 ya versionados; las copias privadas no se publican ni se exponen sus huellas. El candidato conserva los 657 registros de piloto y 247 fuentes previos byte por byte y agrega cinco filas de piloto/cuatro fuentes (662/251). La intersección exacta del saldo congelado (1.749 identidades) con el piloto base confirma siete decisiones históricas; el candidato las conserva y añade cinco, para 12. El balance vigente de 604 definitivas de 2.346 y 1.742 pendientes pasaría condicionalmente a 609 (25,96 %) y 1.737; categorías posteriores: A 13, ADMIN 322, MATRIZ 875, NO_ASIGNABLE 310, ASIGNABLE_SIN_MATRIZ 52 y OTRAS 165. No se verificaron recibos propios nuevos al cerrar este expediente: el corte previo 153/154 no incorporaba las cuatro I propuestas. El verificador reconstruye el cruce exacto de 826 P MATRIZ, deja 825 después de W723 y ejecuta 14 controles negativos, incluidos siete que simulan la pérdida individual de cada decisión formal ya presente en la intersección base/saldo. No hubo consultas ni descargas nuevas. #323 se integró después; véase el apartado siguiente para el estado del merge y los recibos posteriores. Fase 1 sigue abierta.

### E-05 · recibos propios post-#323 · 25-12-2026

#323 se integró en `main` `d35184fde97598ca0259fa60a6277dba67576df3`; piloto 662 filas, fuentes 251, 158 I. El paquete [recibos-e05-i-323-20261225](replicacion/fase-1-roles/recibos-e05-i-323-20261225/README.md) conserva tres capturas terminales no autenticadas y nueve pares dirigidos para W7235365858 (cero), W4400932824 (siete) y W3029173285 (dos). Cobertura post-#323: 156/158; ECGI y SRC-S-0285 sin W exacto siguen pendientes. Verificador: siete controles negativos; hashes del paquete pasan. No se modifica selección, piloto ni fuentes. El paquete se publicó para revisión en [#324](https://github.com/xiidigital/PartyRole-Spec/pull/324).

En el mismo corte se revisaron los comentarios #131/8067279117, #8067868571 y #8068496899. El archivo privado de Library materializado y el inventario `private-evidence/partyrole` no contienen copias exactas verificables para sus quince obras. No se hizo segunda lectura de esos textos, no hubo descarga nueva y no se cambió ninguna propuesta I/E2 ni P. El mínimo para resolver las siete propuestas es disponer de las ediciones exactas W137437123, W1498444112, W1711794216, SRC-S-0196, SRC-S-0316, SRC-S-0332 y SRC-S-0920; las otras ocho conservan P sin nueva gestión.


## Segunda lectura de OTRAS tras #324 · 26-12-2026

Desde main 0ef76c5233a7e7d3b3fe6632fb0e36ac4e111744 se cotejaron en texto completo cuatro copias privadas ya materializadas por la vía autorizada de Library. No hubo consulta, descarga ni búsqueda nueva. Segunda lectura independiente concordó en tres comparadores parciales: W137437123, Udupi y Singh, AAAI-06 2006, PDF pp. 2–4/impresas 722–724 (agente, contrato, compromiso, delegación y cambio del sujeto); SRC-S-0316, Díaz Legaspe, DOI 10.22201/iifs.18704905e.2009.919, Crítica 41(123), pp. 65–93, §§1 y 5, PDF pp. 3–4, 10–12 y 25–28 (criterios sortales, persistencia, discriminación y reidentificación); SRC-S-0332, Galguera Rosales y Hickman Rodríguez, DOI 10.55555/IS.32.714, Intersticios Sociales 32, pp. 49–68, PDF pp. 3, 5, 8, 12 y 18–20 (continuidad individual/colectiva, relaciones, contexto y reconocimiento). Son I parciales, con límites explícitos; no prueban identidad universal, asignación genérica de rol, mandato ni autoridad jurídica.

SRC-S-0196 queda P: la copia de autor (12 páginas) contiene un comparador de equivalencia/subsunción entre conceptos de rol y participación, pero no acredita que sea la versión editorial ligada al DOI 10.1007/978-3-319-13704-9_18. No se transfieren sus pasajes al DOI. Se revisaron también, sin cambio formal, las nueve identidades de #131/8069083242 y #8069094660. W2615603399 sigue P: la nota previa describe el mecanismo en §§3–4, pero no hay copia local para segunda lectura; no se repitió el HTTP 403. Las otras ocho P mantienen sus impedimentos de edición, identidad o acceso ya descritos en esos comentarios.

El candidato anexa tres filas al piloto y tres fuentes, con prefijos byte por byte preservados (662→665 filas; 251→254 fuentes). La proyección pasa de 609 a 612 decisiones definitivas de 2.346 y de 1.737 a 1.734 pendientes; I 158→161 y OTRAS 165→162. No se añaden aristas ni recibos. Los PDF privados, identificadores de Library, huellas y rutas locales no se publican. El expediente y verificador son registro-investigacion/replicacion/fase-1-roles/segunda-lectura-otras-20261226/; sus pruebas validan prefijos/identidades y rechazan ocho alteraciones negativas. En W137437123 se corrige el rango de artículo a pp. 721–726; los localizadores relevantes son pp. 722–724 (PDF físico 2–4), no pp. 722–727 como se anotó antes en #131/8067279117. Fase 1 sigue abierta.
Se conservaron además seis propuestas anteriores sin cambio en pendientes-previas.csv: W1498444112, W1711794216, SRC-S-0920, SRC-S-0638, SRC-S-0921 y SRC-S-0657. No se reabrieron URLs bloqueadas ni se añadió evidencia para ellas.

El expediente se publicó como [PR #325](https://github.com/xiidigital/PartyRole-Spec/pull/325) sobre el head 3520e1ff563ea506ac8133642ecfa86d9f324e0d. La solicitud de revisión exacta quedó en el PR y el avance en #131/#76; al cierre de la sesión no se reportaban revisiones ni checks de GitHub. Se conserva el estado como candidato, sin fusión.

Después, la revisión exacta del head 04cf2f860c2682b68e039bdbd9c2560fe2aac9d8 terminó sin hallazgos y #325 se integró por squash en main 842a25b70535a1c26166b24139049c36532753c3. El árbol remoto coincide con el candidato probado; main queda en 665 filas de piloto, 254 fuentes, 161 I, 612/2.346 definitivas y 1.734 pendientes. En este seguimiento se cambiaron únicamente los estados de SRC-0267, SRC-0268 y SRC-0269 a «Incluida etapa 2»; el verificador exige los tres estados y rechaza la regresión a propuesta. Se conserva la nota de que #325 no revisó recibos nuevos.

### E-05 · recibo propio W137 y segunda lectura SRC-S-0095 · 25-12-2026

Sobre la base verificada tras #326, `ca7e683c80b1c7d4352dbe78e5a241c2b175b676`, se hizo una sola consulta pública, no autenticada, dirigida a la I integrada W137437123: una página terminal, HTTP 200, 24 resultados y 24 pares dirigidos con 24 IDs citantes distintos. La respuesta bruta y el ledger de esa única consulta se conservan en el expediente; no se afirma que el índice de citas equivalga a bibliografía impresa ni que determine elegibilidad. Los otros dos registros nuevos de #325 carecen de W exacto y siguen sin recibo resoluble; no se contaron como cero.

En el mismo expediente se documenta una segunda lectura focalizada de la copia pública expurgada de la tesis de Napleton-King, SRC-S-0095/W2903799494. La p. física 15 (impresa 13), §1.2.2 (pp. físicas 16–18/impresas 14–16) y §2.4.2.3 (p. física 31/impresa 29) distinguen actores y relaciones y describen posiciones de red; la figura 5 y las conclusiones se señalan como localizadores de contexto. Se propone I parcial, con etapa 1 P, porque aporta un comparador de participación y posición contextual derivada de relaciones, no una asignación formal Party–Role, identidad persistente, mandato o autoridad. La copia declara versión `UNSPECIFIED`, el DOI corresponde al registro y no acredita identidad binaria; su licencia es CC BY-NC-ND. No se publica la copia ni su huella privada. La segunda lectura es del mismo responsable y no estima acuerdo interrevisor.

El candidato mantiene byte por byte los 665 registros del piloto y 254 fuentes de base, agrega una fila y una fuente (666/255), y proyecta 162 I, 613 decisiones definitivas de 2.346 y 1.733 pendientes; son cifras condicionadas a revisión e integración. Con el recibo W137, la cobertura terminal se reporta aparte: 157/161 en base y 157/162 si se incluye el candidato; el nuevo W290 aún no tiene recibo consultado. Paquete, constructor, verificador y negativos: [e05-post325-recibo-y-segunda-lectura-20261225](replicacion/fase-1-roles/e05-post325-recibo-y-segunda-lectura-20261225/README.md) · [PR #327](https://github.com/xiidigital/PartyRole-Spec/pull/327) · [#131/8071931946](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8071931946) · [#76/8071930640](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8071930640). No se declara cierre ni saturación.

### 2026-12-25 · E-05 · tres textos OTRAS y dos recibos exactos

Sobre main `fa054ca68d03c2df479cb238df96377775482e9a` (#328 integrado), cotejé los textos completos exactos de SRC-S-0762/W7225023156, SRC-S-0658 y SRC-S-0124/W7222928755 que ya estaban conservados en Library privada. Propongo I parcial de etapa 2 para Zanchin como comparador de identidad diacrónica y para Bachu como caso de asignación contextual de responsabilidad por fase. Propongo E2 de etapa 2 para Stark y Esswein porque las tablas y síntesis del texto tratan hipótesis cognitivas de modelado, sin estructura inspectable de parte, actor, rol, identidad o asignación pertinente a E-05. En los tres registros se mantiene P en etapa 1. La decisión de Bachu corrige la propuesta E2 anterior: la tabla 12 asigna un “Primary Owner” por fase y relaciona al responsable con actividades y duración; el límite es el caso de due diligence de proveedores de IA generativa, sin generalización a una ontología de Party/Role ni a autoridad jurídica. La lectura fue del responsable, sin segunda revisión independiente.

Consulté únicamente los dos W exactos de las I propuestas, mediante una petición pública no autenticada por ID y fecha de corte; ambas respuestas terminaron HTTP 200, una página y cero resultados. Los JSON y ledger conservan cursor, hora CDMX, tamaño, SHA público y respuesta; no se consultó SRC-S-0658 porque no tenía W exacto en la captura. Cobertura: 158/164 en main; 160/166 con las dos I propuestas, seis pendientes. Los archivos de selección conservan los prefijos: piloto 668→671 y fuentes 257→260. Proyección global: 615→618 definitivas de 2.346; pendientes 1.731→1.728. No sumé filas del piloto directamente al denominador global. Los originales de Library, hashes privados y rutas de custodia no se incorporan al repo. [Expediente y negativos](replicacion/fase-1-roles/e05-otras-0762-0658-0124-20261225/README.md) · [ledger](replicacion/fase-1-roles/recibos-entrantes-0762-0124-20261225/ledger.json) · [PR #329](https://github.com/xiidigital/PartyRole-Spec/pull/329) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). La revisión exacta del head posterior a esta actualización se solicita al publicar el commit documental; fase 1 continúa abierta.

La revisión automatizada del head `333e16bb34ab28d36437e2a87d4ee95360f8e626` señaló un P2 en [dos enlaces de la nota histórica de #328](https://github.com/xiidigital/PartyRole-Spec/pull/329#discussion_r5056654071): faltaba `registro-investigacion/` porque `STATUS.md` está en la raíz. Se restauró el prefijo en ambos destinos, se comprobó que los archivos existen y se actualizó la entrada correspondiente de `SHA256SUMS`; no cambiaron las decisiones ni el piloto. El verificador semántico, sus negativos, los 16 checksums y `git diff --check` pasan. Se solicitará nueva revisión del head corregido.
# 2026-12-25 · E-05: relectura de dos identidades OTRAS

Sobre main `fa3af6b6784b4400e88f478ec1bcb4588be0ccc1`, se revisaron dos textos completos exactos ya disponibles en custodia privada; no hubo búsqueda, proveedor ni descarga nueva. SRC-S-0193/DOI 10.11591/telkomnika.v12i4.4887 aporta un comparador técnico de tres posiciones de servicio, estados de comunicación y conmutación condicionada (páginas físicas 2–5, impresas 3248–3251). SRC-S-0963/DOI 10.3156/jsoft.16.160 aporta un comparador de agente, entrada humana, acción y contexto (páginas físicas 2–9, impresas 51–58). Ambos conservan P en etapa 1 y se proponen I parciales de etapa 2; no se afirma que constituyan una ontología general de PartyRole ni que demuestren identidad persistente, mandato o autoridad jurídica. Las copias no se redistribuyen; no se incorporan archivos binarios, hashes privados ni rutas de custodia. El piloto candidato conserva sus 666 filas originales y añade dos: 668 filas, 257 fuentes, 164 I, 615/2346 definitivas, 1731 pendientes; recibos 157/164, siete pendientes. La ausencia de W exacto en las capturas locales no se trata como cero y no se consultó. [Expediente y controles](replicacion/fase-1-roles/e05-otras-0193-0963-20261225/README.md). Revisión exacta pendiente; no cierre de fase 1.


### E-05 · recibo propio W2903799494 · 25-12-2026, 11:59 CDMX

Se usó una sola consulta dirigida al ID exacto W2903799494, con corte `to_publication_date:2026-12-12`, página 1, 100 resultados y cursor inicial `*`. OpenAlex devolvió HTTP 200, una fila y ninguna página siguiente. El registro W7220791789 (tesis de 2024, DOI no informado) contiene W2903799494 literalmente en `referenced_works`; se conserva una arista dirigida. La respuesta cruda mide 8.839 bytes, SHA-256 `582b3762018b628760569fd88dc1520cc715a74757d736280c47af660a26d300`; el ledger registra la URL sin credenciales y omite el valor de `OPENALEX_API_KEY`. No se guardaron encabezados. El recibo actualiza la cobertura de 157/164 a 158/164, seis pendientes; no modifica `piloto.csv`, las decisiones ni la elegibilidad del trabajo citante. No se consultaron otros IDs ni se trata como cero ninguna P sin W exacto. El verificador offline rechazó siete controles negativos y pasaron los SHA-256 y `git diff --check`. [Expediente](replicacion/fase-1-roles/recibo-w2903799494-20261225/README.md) · [PR #328](https://github.com/xiidigital/PartyRole-Spec/pull/328).

### E-05 · comparadores de identidad y rol contextual · 25-12-2026

Sobre `main` `0610fe5ca7f977aaea6efc901eb3217c30bc019d`, revisé en bloque tres obras históricas P con texto exacto. Propongo I parciales de etapa 2 para Müller (predicados de identidad por dominio; pp. 189–196), Naimo (relaciones de enlace, individuación y persistencia; pp. 262–270) y van Capelleveen et al. (actores y rol/interés por dominio; §3.2.1 p. 101 y Fig. 3 p. 111). En las tres se conserva P en etapa 1 y se limita el resultado: comparadores parciales, sin inferir una ontología general de PartyRole, asignación jurídica, mandato o autoridad. Las lecturas adicionales de Müller y Naimo son del responsable; no se atribuye independencia. Van Capelleveen se leyó como versión final en UvA-DARE; el aviso Taverne limita la redistribución. No se guardaron originales ni hashes privados.

Revisé también las notas existentes de SRC-S-0246/W4406978847 y el caso W2912402120: el primero permanece P por transferencia no resuelta, el segundo por texto completo no disponible tras el 403 previo; no se repitió esa ruta. El candidato añade tres filas de piloto y tres fuentes (671→674 y 260→263), proyecta 621/2.346 definitivas y 1.725 pendientes. Recibos propios: el corte base era 160/166; el denominador candidato asciende a 169, con 160 terminales y nueve sin resolver, incluido Müller sin W exacto. No hubo nuevas consultas; la ausencia de W no se trata como cero. La lectura web del texto exacto de W2927031970 verificó el DOI, la versión final y el contenido de §3.2.1/Fig. 3 sin guardar el PDF. Expediente y diez controles negativos: [e05-otras-identidad-contextual-20261225](replicacion/fase-1-roles/e05-otras-identidad-contextual-20261225/README.md). [PR #330](https://github.com/xiidigital/PartyRole-Spec/pull/330). Se usa el issue existente [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131); fase 1 sigue abierta.

### Rectificación documental de recibos del candidato #330 · 25-12-2026

El candidato añade tres I a un corte base con 166 I y 160 recibos propios terminales. Por tanto, el denominador candidato es 169 y el saldo es 160/169, con nueve sin resolver; Müller no tiene W exacto y no se infiere cero. No hubo nuevas consultas de recibos. Se corrigieron el balance en STATUS, el README y el manifest, y se añadió al verificador un control de denominador más un negativo de sustitución. La referencia de #131/8075064392 se precisó como Brodaric et al. y van Capelleveen et al. El head corregido queda sujeto a revisión exacta.

### Merge #330 y recibos propios de dos W · 25-12-2026

Verifiqué que #330 se integró en `main` con merge SHA `6be4bffb1749156d9ad641a1cd0a48e172cc0e7a`, árbol `a8656f1de048f32688ab0cc54af13656c9ea672b`, igual al árbol del head revisado `ed711f3dbecec91f58b38484de7a3e70ecff56c7`. Los prefijos de `piloto.csv` y `fuentes.csv` son idénticos a la base del PR; el piloto queda en 674 filas, 169 I, y el saldo de selección es 621/2.346, con 1.725 pendientes.

Después del merge hice dos consultas dirigidas de recibo, solo para W1551910683 y W2927031970, con filtro `cites:WID,to_publication_date:2026-12-12`, `per-page=100`, cursor inicial `*` y una página terminal por ID. W1551910683 devolvió HTTP 200 y cero filas; W2927031970 devolvió HTTP 200 y 49 filas, cada una con el W objetivo literal en `referenced_works`; son 49 IDs citantes distintos. Los cuerpos JSON miden 655 y 376.346 bytes, con SHA-256 `c78e81d7906705d059d000b54e67afcdeab1866e514e9cfa7b19eccc469c5e53` y `dd29d9781c0d5a6f6078b9184b517cc4aa3949e312250c6f1455c550b44d5bba`. Horas CDMX: 14:31:39–14:31:40. No se guardaron encabezados ni el valor de autenticación. El cero es terminal solo para el filtro/corte consultado, no ausencia universal. No se leyó ni adjudicó obra citante, no se añadió fuente ni decisión. El denominador de recibos pasa de 160/169 a 162/169; siete siguen sin resolver, incluido Müller sin W exacto.

La revisión de #331 reprodujo un P2: el verificador no comprobaba la identidad y fecha dentro de `meta.x_query.oqo.filter_rows` para la respuesta vacía. Se añadió esa comparación exacta para ambas respuestas y un control negativo que sustituye W1551910683 en el JSON y recalcula tamaño/hash de ledger y manifest; la mutación debe fallar por filtro incorrecto. El control total pasa de 10 a 11. Müller permanece en el denominador de 169, sin W exacto y sin recibo terminal en el numerador. Se actualizó el texto de STATUS y README para evitar describirlo como fuera del recuento.
La corrección quedó en el commit `b65389c2e938490856646e0e45f99882fa7975ad`, sobre la base `6be4bffb1749156d9ad641a1cd0a48e172cc0e7a`. El hilo P2 se respondió y resolvió. #331 permanece abierto y mergeable; no hay estados CI configurados. Se solicitó revisión exacta del head más reciente de la rama. No se fusiona hasta recibirla limpia.

El paquete `recibos-propios-w155-w292-20261225` guarda JSON, ledger, dos resúmenes de semilla, 49 aristas, manifest y verificador offline. El PR candidato #331 se prepara sobre el main posterior a #330; no cambia `piloto.csv` ni las decisiones.


### E-05 · identidad individual y ocupación contextual de rol · 25-12-2026

Desde `main` `fa0da1a35fbdca0e257a3721204ff9ef36d0ee55` preparé un cotejo agrupado con el arXiv v1 exacto de Long, Elliott y Kirschen (W3205241569) y el PDF editorial exacto de Tiryaki (SRC-S-0772/W7115949444). El primero describe coaliciones orientadas a metas y posiciones contextuales de líder/seguidor; se propone como comparador parcial de pertenencia y ocupación contextual, sin atribuir autoridad jurídica ni una ontología universal. El segundo distingue identidad y propiedades diferenciadoras; se propone como comparador conceptual limitado, sin extrapolar su ontología filosófica a partes organizativas o asignación de roles. Ambos permanecen P en etapa 1. SRC-137 queda P porque el extracto no acredita objeto ajeno al alcance; no se afirma lectura completa. SRC-097/W3029173285 ya está incluido en main y solo se registra para evitar duplicación.

El candidato añade dos filas I de etapa 2 y dos fichas de fuente: 674→676 filas de piloto, 263→265 fuentes, 169→171 I y 621→623 decisiones definitivas de 2.346 (1.725→1.723 pendientes). Los prefijos históricos de `piloto.csv`, `fuentes.csv` y `referencias.bib` se verifican byte por byte. W320 se cita como arXiv 2110.15390v1, no como la edición final. W711 tiene licencia CC BY-NC-ND 4.0 según la política editorial; no se incorpora binario porque la copia preservada no se materializó en este entorno y no se repite su descarga. No se hicieron nuevas consultas de citas. El saldo anterior de recibos es 162/169; el candidato implicaría 162/171 y nueve casos sin recibo terminal conocido, sin inferir ceros. Los verificadores y quince controles negativos cubren pérdida, sustitución, duplicación, categorías, DOI, localizadores, manifest, hashes y promociones improcedentes. La fase 1 continúa abierta. Expediente: `replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/README.md`; seguimiento en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


### Conciliación adicional de gUFO y SRC-S-0198 · 25-12-2026

Verifiqué que el blob gUFO `a1e4bece9ac9e61c5fd7aa5fe4a8db38f810c1ac` y `ref/pub/SRC-0007_gufo.ttl` son idénticos byte por byte (101.109 bytes). El `SRC-0007` está en `fuentes.csv`, pero no como fila de `piloto.csv`. La regla de `01-protocolo-investigacion/protocolo-investigacion.md`, «Decisiones y control» → «Registro de decisiones», exige que `duplicado_de` identifique otra fila retenida del mismo registro. Por tanto, el cruce W7242598674/SRC-S-0213 se documenta, pero no se registra como D ni se cuenta como decisión. Se distingue del artículo DOI 10.4230/TGDK.4.3.5.

Para SRC-S-0198/DOI 10.4018/jismd.2010040101, la nota del titular en #131/8077209551 aporta identidad, versión AAM y localizadores, pero no pude abrir el PDF desde este entorno y no hay copia materializada disponible. No repetí el acceso; la fila continúa P y no se formaliza I por una nota no inspeccionada. No cambia el saldo del candidato. El bloque se publicó en [PR #332](https://github.com/xiidigital/PartyRole-Spec/pull/332), head `edbf49da3bbc2e07be28d7824051423fbda8cfff`; se solicitó revisión exacta. GitHub confirma mergeable y no reporta estados de CI configurados; el PR sigue abierto, sin revisión todavía.


### Corrección del P2 de fixtures de #332 · 25-12-2026

La revisión automatizada de #332 encontró que los negativos serializaban filas históricas y podían pasar por el rechazo del prefijo, sin alcanzar la condición que debían probar. Reproduje el primer cambio en el byte 706. La prueba ahora preserva los bytes base y modifica solo las filas añadidas; cada uno de los 15 negativos exige el motivo de rechazo esperado. Tras la corrección se ejecutaron de nuevo el verificador, la suite, SHA256SUMS y git diff --check; antes de solicitar revisión exacta del head corregido se repetirá la suite desde una copia limpia.


### Merge #332 y recibos propios de W320/W711 · 25-12-2026

#332 se integró tras revisión limpia exacta del head `d6cb57f10ddbc5cd95bcf39861206328d3268154`. El merge SHA es `2344b27ecc1fef6fa880806d3d183e95458b6aa2`; sus padres son `fa0da1a35fbdca0e257a3721204ff9ef36d0ee55` y el head revisado, y el árbol de `main` es `b65d98254fa59f4a049f518bd03d65463a760c10`. `piloto.csv` queda en 676 filas, `fuentes.csv` en 265 y 171 I; el saldo es 623/2.346 decisiones definitivas y 1.723 pendientes.

Después del merge consulté solo los IDs exactos W3205241569 y W7115949444, con `cites:WID,to_publication_date:2026-12-12`, `per-page=100`, cursor inicial `*` y los mismos campos de identidad, fecha, referencias, ubicaciones y tipo usados en el paquete precedente. Ambas respuestas fueron HTTP 200 y terminales en una página. W320 devolvió 48 resultados y W711 uno; todos contienen su destino literal en `referenced_works`. Los 49 IDs citantes son distintos. No se leyó ni adjudicó ninguna obra citante. Los JSON miden 376.612 y 4.245 bytes; SHA-256 `2811f4d780e6679fd4c8e267bdd025de703be1d0b6fc0158b99fd689cb986473` y `368292a1010501824b09f826624050559ba187dae27ac7c88958b48812ead6e6`. La cobertura anterior de 162/169 pasó a 162/171 al integrar las dos I y a 164/171 tras las consultas; siete siguen sin recibo terminal. No se interpretan como ausencia universal ni se infiere cero para identidades sin W exacto.

El paquete y su verificador comprueban los filtros exactos en el ledger y `meta.x_query.oqo.filter_rows`, referencias dirigidas, mapeo de identidad/DOI/edición, corte, terminalidad, conteos y hashes; sus diez controles negativos son offline. No se guardaron encabezados de respuesta ni credenciales. No se alteraron las decisiones de selección ni el piloto. La fase 1 continúa abierta.


### E-05 · 24 exclusiones E1 de etapa 1 por resumen raw · 25-12-2026

Desde main `2344b27ecc1fef6fa880806d3d183e95458b6aa2` cotejé 24 identidades MATRIZ/P sin fila definitiva con sus resúmenes exactos ya versionados. Las 21 claves W coinciden con su identidad OpenAlex y DOI en el índice raw citado; tres claves históricas SRC-S se preservan como ID de `piloto.csv` y se ligan a W solo como ficha raw: SRC-S-0897/W1974322510, SRC-S-0898/W2537218439 y SRC-S-1055/W4406077121. Una segunda revisión independiente ratificó las 21 W en [#131/8077959048](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077959048) y las tres SRC-S en [#131/8077972035](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077972035). Las razones individualizadas y los localizadores `$.results[index].abstract_inverted_index` están en `e05-e1-raw-24-20261225/decisiones.csv`.

El candidato `piloto.csv` conserva por bytes las 676 filas del corte y añade exactamente 24 registros E1 de etapa 1: 700 filas, 452 E1 de etapa 1 y 171 I conservadas. La cohorte permanece en 2.346; el saldo pasa de 623 a 647 decisiones definitivas y de 1.723 a 1.699 pendientes. No se agregaron filas a `02-bibliografia/fuentes.csv`, ni se declaró lectura de texto completo. W4387007153, W4387776124, W7239510002, W2303689427 y W2939138998 permanecen P tras la revisión independiente. Los 49 pares entrantes del paquete W320/W711 y la cobertura 164/171 no cambian. El generador coteja JSON, DOI, clave del saldo, estados P, raw/index, prefijo histórico y conteos; 11 negativos cubren omisión, duplicación, alta extra, sustitución de SRC por W, DOI/índice erróneos y promociones improcedentes. El bloque está local y aún no publicado ni integrado; siguiente paso: ejecutar suite y hashes desde copia limpia, publicar un solo PR agrupado de las 24 E1 y los recibos, y solicitar revisión exacta. No se declara saturación ni cierre de fase 1.

## 2026-12-25 · Corrección de preservación en PR #334

La revisión P1 `5057922068` pidió que SRC-0282/W1120277747, SRC-0284/SRC-S-0107 y SRC-0285/SRC-S-0234 también cumplieran la regla 5 de AGENTS.md. Se verificaron las fichas bibliográficas disponibles: SRC-S-0234 declara CC BY-NC 4.0; SRC-S-0107 tiene política actual CC BY-NC-SA 4.0, que no prueba la licencia histórica del artículo de 2010; la portada de W1120277747 declara copyright Springer. Ninguna de las tres copias exactas está presente en la custodia local/repositorio disponible. Se regresaron a P sin convertir la falta de copia en exclusión científica. El paquete propone únicamente I parcial para W2035527853, conserva los prefijos 700/265 por bytes y proyecta 701/266, 172 I, 15 E2 y 648/2.346 definitivas (1.698 pendientes). Se agregaron negativos contra promoción de las tres P, se regeneran manifiestos y se solicita revisión del nuevo head. No se publican originales. [PR #334](https://github.com/xiidigital/PartyRole-Spec/pull/334) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).


### E-05 · segunda lectura de tres copias preservadas · 25-12-2026

Sobre `main` `675b15040ac3d20056cca1e4db619644895a3e0c`, verifiqué en custodia local las manifestaciones exactas de SRC-S-0879, SRC-S-0799 y SRC-S-0858. Los dos primeros pasan a I parcial de etapa 2 en propuesta, con P en etapa 1: la encuesta de agentes distingue capacidades/roles y su descubrimiento (SRC-S-0879); arXiv v1 distingue individuación por vehículo y régimen (SRC-S-0799). SRC-S-0858 conserva P porque el texto de autor no resuelve si corresponde a AAM o versión editorial. No se publicaron los originales. El corte base de recibos al integrar #338 era 164/193, 29 pendientes. Se consultaron solo los W exactos documentados para las nuevas I: 11 respuestas quedaron terminales con 26 pares exactos. El primer intento para W4381888725 no pudo archivarse por una ruta local ausente y no se repitió; cobertura candidata 175/193, con 18 pendientes. No se adjudicaron citantes. Proyección condicionada: 673/2.346 decisiones definitivas, 1.673 pendientes. Expediente: `e05-relectura-0879-0799-0858-20261225`.

### 25 de diciembre de 2026 · #340 integrado; recibo y cruce exactos (#131)

La base integrada es `47a46112fb83a69926b4ab4a33c37c4164ad053c`, con 725 filas de piloto, 291 fuentes, 195 I, 17 E2, 673/2.346 decisiones definitivas y 1.673 pendientes. El saldo post #340 es 830 MATRIZ, 307 NO_ASIGNABLE, 322 ADMIN, 152 OTRAS, 50 ASIGNABLE y 12 A; el corte de 1.675 previo al PR era 832 MATRIZ y dos decisiones nuevas de #340 pertenecían a esa categoría.

Realicé una única consulta terminal exacta a W7167065144 con corte 2026-12-12: HTTP 200, un citante W7233603299 y una arista exacta. Al cruzar esta arista con las 26 aristas archivadas de #340, el cotejo W/DOI encuentra cinco identidades: W7166551830, ya E1; W2592577169, W41333509 y W7147015376, P en MATRIZ; W4403793624, P en NO_ASIGNABLE. Las otras 22 obras no encuentran clave exacta en los índices de piloto, saldo, fuentes e inventario de metadata. Tres matches pendientes ya tenían resúmenes en la campaña 1708 y decisión semántica P; W4403793624 no tenía resumen asignable. Ninguna cita cambia una decisión ni se asigna identidad por título. El conteo de recibos pasa de 175/193 a 176/195, con 19 sin recibo terminal; SRC-S-0879 carece de W exacto y W4381888725 permanece desconocido, sin reintento. Evidencia, cruce y verificador: [expediente](replicacion/fase-1-roles/cruce-recibos-26-y-w7167065144-20261226/README.md). La fase 1 permanece abierta.

### E-05 · dos textos CEUR con CC BY 4.0 y retención P · 26-12-2026

Sobre main 3216065e3304241f4d1c43ae3d82985fe0a4ccc7, preservé en ref/pub/ las ediciones CEUR exactas de W7135890419 y W7157077791 después de verificar título, páginas y declaración CC BY 4.0 literal en primera página. La segunda lectura ya archivada en #131 conserva ambas identidades en P: el texto de riesgo no acredita mecanismo de parte/rol transferible y la edición CEUR de generación de ontologías no se equipara con el DOI arXiv del registro. No se modifica piloto.csv, no hay decisiones definitivas nuevas y la cobertura sigue en 176/195 recibos propios. El catálogo gana dos registros propuestos (291→293) si se integra. La reproducción y control de alteración están en e05-preservacion-ceur-20261226; la fase 1 sigue abierta.

### E-05 · dos textos R6; versión W439 no fijada · 26-12-2026

Desde la base `9f586410061c27a727b1a25dc70cf8eea3509f52` concilié tres identidades R6 que seguían P/P_PENDIENTE y no tenían fila definitiva ni DOI en los maestros. W4283322020 aporta una relación temporal de promesa entre agentes (§5, PDF pp. 6–7); W4414847913 define dominio/identidad de procesos colectivos y membresía dinámica de equipos (§4.3, PDF pp. 18–19; §6.2.1, pp. 30–31). Esas dos tienen I parcial propuesta de etapa 2 y P en etapa 1, con límites sobre identidad, mandato y autoridad. W4398796342 permanece P/P: la copia inspeccionada no indica `vN` y no hay huella previa comprobable para fijar la manifestación exacta; no se infiere versión por fecha o extensión ni se repite descarga. La edición publicada de W441 declara CC BY 4.0 en el PDF y se preserva sin modificación en `ref/pub`; W428 no se incorpora. No se ejecutaron nuevas consultas. El candidato proyecta 727 filas de piloto, 295 fuentes, 197 I, 675/2.346 definitivas y 1.671 pendientes; el corte base de recibos permanece 176/195. Reproducción, localizadores, procedencia y controles negativos: [expediente E-05](replicacion/fase-1-roles/e05-textos-r6-participacion-20261226/README.md). La fase 1 sigue abierta.

## 26 de diciembre de 2026 · recibos exactos integrados y gestiones de acceso delimitadas

PR #347 quedó integrado en main `c981448348e3d256c01a824023b4f692d6b456c8` después de revisión limpia de la cabeza exacta. El paquete preserva dos respuestas OpenAlex ya obtenidas para W4283322020 y W4414847913: 11 aristas exactas; cobertura de recibos propios 178/197. La selección permanece en 675/2.346 decisiones definitivas y 1.671 pendientes. W7166687330 sigue P contextual, sin una segunda lectura independiente comprobable.

En la rama `codex/cierres-gestiones-acceso-56-20261226` preparé un delta aditivo de 56 gestiones cotejadas en 24 comentarios públicos de #131. Son 22 NO_ASIGNABLE y 34 OTRAS; las 56 conservan P y no se convierten en decisiones de selección. Se retiró SRC-S-0801 por falta de equivalencia de edición. Se mantienen separados el cierre administrativo de una ruta concreta y el estado científico; no se afirma inaccesibilidad universal. El saldo proyectado de trabajo suma 378 ADMIN y conserva 1.671 pendientes de selección. El piloto, las fuentes y el registro histórico ADMIN322 permanecen byte por byte sin cambios. La fase 1 continúa abierta.

### 26 de diciembre de 2026 · conciliación de 100 candidatas, 77 rutas y siete observaciones HTTP 403

Sobre `main` `2b81d8842719b62a72e967951205c509f3e99f1d` preparé una adenda que reconcilia dos lotes existentes de 50 identidades y 77 respuestas de ruta, sin repetir solicitudes. El cruce exacto reproduce siete coincidencias de la cohorte con ADMIN322 y ninguna con ADMIN56; solo W4407139466 tiene una decisión definitiva vigente (E1), mientras 99 candidatas permanecen sin decisión definitiva. De 12 HTTP 403, siete rutas exactas se proponen para cerrar únicamente el intento concreto; cuatro DOI 10.65109 terminaron en DOI 10.5555 no equivalentes y W4391682072 tiene antecedente, por lo que se excluyen de nuevas gestiones. Las siete propuestas son históricamente MATRIZ/P_PENDIENTE: cuatro con `resumen_asignable_mecanismo_plausible` y tres con `resumen_asignable_otra_categoria`; no son dictámenes, no cambian P ni el saldo científico. Si el delta se integra, ADMIN pasaría 378→385 y MATRIZ 828→821. El corte vigente hasta entonces sigue en 675/2.346 decisiones definitivas y 1.671 pendientes.

El agregado publicado de recibos propios continúa en 178/197. El cotejo local no identifica por fila los 19 casos: hay 20 registros potenciales (18 sin destino exacto mapeado, un intento de resultado desconocido y una respuesta parcial W2514588022 de 100/1.440). No se equipara esa lista local con los 19 pendientes oficiales. Los tres recibos terminales existentes se verifican desde blobs de `HEAD`, sin sumar nuevos recibos. El verificador y SHA256SUMS pasan; los maestros `piloto.csv` y `02-bibliografia/fuentes.csv` quedan sin cambios. Véase [consolidado-100-rutas-77-admin385-20261226](replicacion/fase-1-roles/consolidado-100-rutas-77-admin385-20261226/README.md). Fase 1 abierta.

El paquete se publicó como [PR #351](https://github.com/xiidigital/PartyRole-Spec/pull/351) desde `codex/e05-access-100-77-403-20261226`, sobre la base `2b81d8842719b62a72e967951205c509f3e99f1d`. GitHub lo marcó mergeable al abrirlo; la consulta inicial no mostró reviews, hilos ni checks. Se añadió el enlace y resumen a #131 (comentario 8091529615) y #76 (comentario 8091528749). El PR queda abierto para revisión exacta antes de integrar; la fase 1 continúa abierta.

## 26 de diciembre de 2026 · corte integrado tras #351 y #352

Main `26ddc1c0994ca30b9bcaedaebbaf01202df45b04` (árbol `f715f8cbf1e1b0f8e7b163babc0deca2d15ad7a8`) integra #351 y #352. El piloto queda en 727 filas, 676/2.346 decisiones definitivas, 1.670 pendientes, 198 I y 11 A; el catálogo tiene 296 fuentes. W4405285128 pasa de P/A a P/I parcial en etapa 2 y mantiene P en etapa 1. Las otras once A siguen abiertas. #351 integra siete gestiones de ruta exacta, conserva P y deja ADMIN en 385. W2514588022 cuenta con respuesta terminal completa de 15/15 páginas y 1.440 IDs; ya estaba contabilizada, por lo que no se suma otra vez. Recibos propios terminales: 178/198, veinte sin recibo terminal registrado; no se infieren ceros ni se fuerza un mapeo individual. E-05 permite un saldo P residual documentado. Las 22 paradas locales no certifican saturación global; faltan rondas completas de referencias salientes y citas entrantes de las I hasta obtener una ronda sin obras nuevas elegibles. La fase 1 permanece abierta. Véase [estado integrado](replicacion/fase-1-roles/estado-integrado-main-352-20261226.md) y [conciliación #275](https://github.com/xiidigital/PartyRole-Spec/issues/275#issuecomment-8093100206).


## 26-12-2026 · Conciliación por fila de los recibos de 198 I

Después de integrar #355, main quedó en `67fed3b306ca11ddbe84ed9582d7c3c6101063db`. Verifiqué el ZIP del censo por su SHA de entrega y los cuatro hashes internos. Ejecuté íntegro `verificar.py --raiz` contra los blobs del commit congelado `3e471356f3840765fb40b3f8fbabc4f1097e3ae8`: 198 I; 178 W terminales únicos; 20 reservas (19 `SIN_RECIBO` y un `INTENTO_DESCONOCIDO`); 57 respuestas terminales nuevas, 414 pares citantes, 23 ceros explícitos y cero cambios de selección. Los cuatro negativos rechazaron duplicación de ID, cero en reserva, W duplicado y cambio de pares. Se reconciliaron 11 alias terminales y dos alias de reserva exactos en el catálogo: SRC-S-0262/W1615678625 (SRC-0283) y SRC-059/W1972567977 (SRC-0286). No se consultó ni descargó de nuevo ninguna fuente; las dos reservas no terminales permanecen pendientes.

Por falta de espacio temporal, los dos datos del paquete se suministraron en memoria a la ejecución del mismo script, que leyó los blobs base mediante `git show`; el checkout no se modificó. El PR #356 se integró en main `aadcb631775b8c3091480d59611680565d700d2e`. La [adenda posterior de aliases](replicacion/fase-1-roles/adenda-aliases-recibos-198-post356-20261226.md) conserva el corte histórico y registra el estado actual 9/11. Las dos correspondencias permanecen `SIN_RECIBO`; no hubo nuevas consultas ni cambios de selección. [La conciliación por fila de los 20 casos está documentada en #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8095125626). La fase 1 continúa abierta.

## 2026-12-26 · W3003391406, comparación parcial fuera de cohorte

Se cotejó la edición CEUR 2518 paper SOLEE6 de Toyoshima (2019) ya preservada en ref/pub como SRC-0012. La lectura de §§2.2–2.4, §3.5, §§3.14–3.15 y §4 sustenta una I parcial comparativa para RQ-03/RQ-04/RQ-06; no sustenta nombramiento, asignación, mandato, autoridad ni ejercicio real. Se mantiene P en etapa 1.

Las capturas E-05 archivadas contienen dos hits de título/autor/año; la fila W300 no aparece en el inventario ni en el piloto congelados de 2.346. Se añadió como comparación fuera del denominador, sin cambiar 676/2.346, 1.670 pendientes ni el corte de recibos 178/198. SRC-0012 ya existía en fuentes.csv. No hubo búsqueda ni descarga nueva, y no se tocó el original.

## 2026-12-26 · SRC-0179/Telang · comparación parcial fuera de cohorte

Se leyó de forma independiente el JATS exacto PMC4634947.1 ya versionado. En “Commitments”, el compromiso relaciona deudor y acreedor mediante antecedente y consecuente; la figura 1 describe estados de ciclo. Los pasos Comma 2–3 distinguen identificación de roles y tareas; las figuras 3–4 muestran el modelo. Esto aporta un comparador parcial para RQ-03/RQ-04/RQ-05, pero no modela identidad persistente de party, registro de asignación, nombramiento, autoridad o ejercicio real. P permanece en etapa 1 e I parcial se registra en etapa 2. El seguimiento de la pregunta y la fuente consta en [#153](https://github.com/xiidigital/PartyRole-Spec/issues/153).

La obra ya figuraba como SRC-0179 en fuentes.csv. Se añadió una sola fila de piloto con esa clave, sin inventar un OpenAlex ID ni volver a agregar la fuente. El DOI y título exactos no aparecen en el inventario ni en el piloto congelados de la cohorte fija; la métrica fija permanece 676/2.346 y 1.670 pendientes. El piloto global queda en 729 filas y 200 I de etapa 2; el corte de recibos queda 178/198. No se incorporó ni modificó binario.

## 2026-12-26 · SRC-0190/Merrell · contraste conceptual parcial

Se usa el cotejo del original CEUR ya documentado en #224; no se volvió a descargar ni modificar el PDF. En “Do these Structures bear Roles?” y “Results”, p. 4, Merrell et al. distinguen roles fundamentados externamente de capacidades fundamentadas internamente. El ejemplo del estudiante es conceptual y liga participación con reconocimiento institucional; no demuestra nombramiento o ejercicio real. La comparación parcial aporta a RQ-03/RQ-04/RQ-05. La fila del piloto conserva P en etapa 1 e incorpora I parcial en etapa 2, sin atribuir exclusivamente a Merrell la cita conjunta de la semilla con Miranda.

El original exacto ya estaba versionado en SRC-0190.md y ref/pub; la primera página declara CC BY 4.0. El título, autoría e ID exactos no aparecen en los dos blobs congelados del universo fijo; la ficha no identifica DOI ni W. Se documenta fuera de cohorte, sin cambiar 676/2.346 ni recibos 178/198. El piloto pasa a 730 registros y 201 I. Seguimiento en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y cotejo de original [#224](https://github.com/xiidigital/PartyRole-Spec/pull/224).

## 2026-12-26 · E-05 · conciliación de claves recuperadas con el universo congelado

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [matriz ampliada](replicacion/fase-1-roles/e05-conciliacion-1915-20261226/README.md) y [adenda AJENO](replicacion/fase-1-roles/e05-ajeno-840-20261226/README.md). Cruzadas 2.241 apariciones y 1.915 claves con el universo de 2.346 reconstruido por anclas documentales: 917 enlaces directos y tres alias explícitos, 920 en total, 995 sin enlace suficiente. Dos claves del bloque pertinente/dudoso se concilian con I existentes; no se transfieren las 71 apariciones de segunda lectura (39 claves) como decisiones. Las 840 claves exclusivamente AJENO sin enlace fijo se distinguen del conjunto alternativo de 840, con 836 comunes y cuatro diferencias por lado. Tres candidatos de tupla P/P y seis grupos de 13 claves con DOI divergentes se conservan separados; no se acredita identidad editorial. Dos regeneraciones y controles negativos documentados, sin consultas nuevas ni originales duplicados. Las matrices mantienen el corte de sus insumos; W300 fue integrado después en #358 fuera de cohorte. La base de publicación 05826e63a6933f36a71e823f97a530b94a19a95a (#360) mantiene 730 filas, 201 I globales, 676/2.346 decisiones de cohorte y 1.670 pendientes. No se alteran piloto, fuentes ni los 178/198 recibos del censo histórico. No se demuestra saturación.

## 2026-12-26 · E-05 · cuatro comparadores de identidad, portadores y papeles

[Expediente, reproducción y límites](replicacion/fase-1-roles/e05-cuatro-tipos-roles-20261226/README.md), seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). Cotejos independientes de tres copias aportadas: Steimann 2007 y Almeida et al. 2009, manuscrito diferenciado de edición editorial, Toyoshima 2018, distinto de 2019 y 2021. Los alias W2098162728, W2166117557 y W3003503245 se comprueban por cruce histórico 364 o pares R2; los tres quedan fuera del universo fijo. En la tesis de Guizzardi 2005, SRC-029/W2108234081, se verificó acceso institucional exacto y pasajes del capítulo 7 sobre rol común, sortales admitidos, tipos de portador y dependencia contextual. El PDF reservado no se conserva; se documenta tamaño, SHA-256 observada, URL, ISBN y localizadores en SRC-0314. No se hacen equivalencias de manifestación ni inferencias de autoridad o ejercicio. Se proponen cuatro P/I parciales, una dentro del universo histórico, tres externas; catálogo +1. El verificador comprueba prefijos, identidad, alias y pertenencia exacta, y opcionalmente las tres huellas privadas. Base #361 4a65d7619cdafb4ca9739a9203cbce5b034950cd, 201 I y 676/2.346; proyección tras integración 205 I globales y 677/2.346, 1.669 pendientes. Las dos rutas dirigidas de W2799899844 y W4292963424 no entregaron original, cierran la gestión sin reintento y conservan P. Censo de recibos 178/198 intacto; sin saturación.


## 2026-12-26 · E-05 · conciliación de salientes impresas e indexadas

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). [segunda adenda impresa](replicacion/fase-1-roles/e05-salientes-segunda-adenda-20261226/README.md) · [apéndice rodante](replicacion/fase-1-roles/e05-salientes-rodantes-20261226/README.md) · [tres comparadores post-#362](replicacion/fase-1-roles/e05-salientes-cuatro-comparadores-20261226/README.md) · [censo indexado](replicacion/fase-1-roles/e05-salientes-indexadas-198-20261226/README.md). En el corte histórico de 198 I se añaden 225 localizadores (214 en cinco bibliografías completas y 11 de un artefacto relacionado, parciales); acumulado 3.327, con 63 listas completas, 24 parciales, una solo notas y 110 sin evidencia enumerada. Por separado se documentan 104 entradas de tres I posteriores al corte y 101 localizadores de tres comparadores incorporados en #362, con nueve coincidencias exactas; la tesis de Guizzardi queda sin bibliografía enumerada, no con cero. Son 430 apariciones impresas/adendas, no nuevas obras únicas. La capa indexada del corte de 198 tiene 28 listas explícitas (26 no vacías, dos vacías), 170 sin campo localizado, 1.300 apariciones/1.241 W distintos: 30 W con enlace fijo (7 I, 23 P al corte; 47 apariciones), 1.211 sin enlace exacto. Se cotejan 14 abstracts archivados sin trasladar sus estados a la actualidad ni adjudicar por resumen. Las capas impresa e indexada no se suman entre sí. Se conservaron anclas y scripts; reproducibilidad comprobada sin publicar originales restringidos. Base exacta #362 824e17c273d4f46af911e11d7c2f78f6459c8319; 734 filas, 205 I globales, 297 fuentes, 677/2.346 definitivas y 1.669 pendientes. Recibos históricos 178/198, sin cambios. Fase 1 sigue abierta; no se afirma saturación.


## 2026-12-26 · E-05 · cobertura de siete I posteriores al corte y tres gestiones dirigidas

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). [Adenda de cobertura](replicacion/fase-1-roles/e05-recibos-delta7-20261226/README.md) y [tres gestiones](replicacion/fase-1-roles/e05-rutas-tres-20261226/README.md). Las 198 I históricas permanecen entre las 205 globales del corte #362. Se concilian otras siete claves: cinco W controlados, dos sin W inequívoco; 41 directorios/564 nombres inspeccionados y cotejo de contenido de 37 anclas, con dos citantes incidentales y una gestión offline histórica, no recibos propios terminales. Se mantienen 178 terminales del censo histórico 198 y 27 casos sin terminal acreditado en las anclas examinadas del corte ampliado (14 W controlados, 13 sin W exacto), sin inferir ceros ni ausencia universal. Tres rutas primarias únicas: SRC-007, W1579334756 y SRC-S-0685. La primera acredita resumen de página primaria y discrepancia DOI, requiere acceso al texto; las otras dos no dejaron respuesta auditable. Se cierran las gestiones concretas sin reintento, con P científica intacta. No se publican originales ni se hacen equivalencias editoriales. Base #363 `1bc0efa80c7d75725ad5e12da762ad0cfe541acf`; piloto 734 filas, 205 I globales, catálogo 297, 677/2.346 definitivas y 1.669 pendientes. Fase 1 abierta.


## 2026-12-26 · E-05 · cinco recibos dirigidos y veinte destinos salientes

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). [Cinco recibos dirigidos](replicacion/fase-1-roles/e05-entrantes-cinco-20261226/README.md) y [cotejo de veinte destinos](replicacion/fase-1-roles/e05-salientes-cruce20-20261226/README.md). Cinco páginas de OpenAlex con filtro por W exacto y fecha límite 12-XII-2026, HTTP 200: cuatro terminales respecto al total declarado (5/5, 39/39, 34/34 y 3/3), W2108234081 parcial 100/1.361; sin más páginas. Se conservan 181 pares dirigidos distintos, 173 W citantes y los cinco localizadores R2 de identidad. Las respuestas completas permanecen en custodia privada; se publica una proyección bibliográfica mínima sin afiliaciones ni datos de contacto, reproducible contra los originales autorizados. Al integrar este expediente, 182/205 I globales con recibo terminal del índice, 23 sin terminal acreditado (uno parcial), sin equiparar la manifestación editorial. Censo histórico 178/198 intacto. De nueve W P del corte #363, cinco tienen impedimento previo, dos localizadores archivados, uno sin DOI y uno que no acredita pertinencia suficiente para acceso; los once DOI bibliográficos de Telang no tienen enlace exacto con las anclas cotejadas. Seis gestiones DOI únicas: dos verificaciones antiautomatización y cuatro sin respuesta auditable; sin reintento, descarga, elegibilidad ni adjudicación. Se conserva el pilotaje de 734 filas, 205 I globales, 297 fuentes y saldo 677/2.346 definitivas, 1.669 pendientes. Base de apilamiento #364, cabeza ca077c5cb4fd6e64d0a230fbc4fd443ea935d893. Integración de esta adenda supeditada a integrar #364 y a revisión exacta; no se afirma saturación.


## 2026-12-26 · E-05 · dos comparadores de rol conceptual y entidad qua

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y controles](replicacion/fase-1-roles/e05-dos-comparadores-roles-20261226/README.md). Dos P/I parciales propuestas: W50216991/SRC-0145 (Vieu, Borgo y Masolo 2008) y W1866502857/SRC-0173 (Henriksson et al. 2008); las copias de autor íntegras y su custodia privada se verificaron, sin redistribución acreditada, y la segunda coincide con la huella histórica. Identidades explícitas por DOI y cruce-364; ambas ausentes de los objetos congelados 2.346, no se trasladan rótulos anteriores. Contrastes separados de definición del tipo de rol, entidad qua dependiente de portador y contraparte, axioma terminológico, aserción individual y compatibilidad de tipos; no demuestran autoridad, mandato, ejercicio ni equivalencia de modelos. Catálogo preexistente, sin filas duplicadas. Base #365 2b156a3fafd2396487a20b4119a97a8b38dad819; tras integración 736 filas de piloto, 207 I globales, 297 fuentes, saldo histórico intacto 677/2.346 definitivas y 1.669 pendientes. 182 recibos terminales del índice acreditados del corte global previo, cobertura ampliada 182/207, sin inferir terminal o cero de las dos nuevas I; censo histórico 178/198 intacto. Fase 1 y F-0001 abiertos.


### E-05 · dos I parciales, salientes impresas y cruce de 173 citantes · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente de dos comparadores](replicacion/fase-1-roles/e05-roles-mizoguchi-loopback-20261226/README.md) y [conciliación de entrantes](replicacion/fase-1-roles/e05-entrantes-cruce173-20261226/README.md). W2159513987/SRC-0315 (Mizoguchi et al., FedCSIS 2012) distingue asignación/realización, dependencia de contexto y temporalidad del rol; queda I parcial de etapa 2 fuera del corte fijo. W7213344942/SRC-0316 arXiv v2 7-X-2026 distingue roles de software y facultad técnica asignada frente a directiva y ejercicio observado; I parcial dentro del corte fijo, sin extrapolar a autoridad jurídica. Originales completos, custodia privada comprobada, sin redistribución acreditada. W7111187885 y W4391591831 (v3 posterior al corte) mantienen P. Las listas impresas documentan 106 apariciones: 9 actas, 47 artículo y 50 suplemento (45 coincidencias bibliográficas normalizadas entre las últimas dos). No se equiparan versiones ni se adjudican menciones. Se concilian 181 aristas ya obtenidas, 173 citantes; 17 W dentro del corte fijo con 10 I, 3 E1, 3 P, una A; 15 enlaces al piloto de base; 155 sin enlace exacto al corte ni al piloto. Los 5 P del inventario congelado son distintos del estado de piloto (dos ya decididos). No se suman decisiones por conciliar citas ni se amplían consultas. Base #366 `64395ffb7a1291e2acaed095b94ca2625d62e689`; al integrar las dos P/I: 738 filas piloto, 209 I globales, 299 fuentes, 678/2.346 definitivas (28,90 %) y 1.668 pendientes. 182 recibos terminales propios del índice acreditados, cobertura 182/209; los dos nuevos casos no son cero ni terminales. Censo histórico 178/198 intacto. Fase 1 y F-0001 permanecen abiertos.


### E-05 · dos P/I parciales de la cohorte histórica y 467 localizadores salientes · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-tecnicos-dos-historicas-20261226/README.md). W2461318465/SRC-0317, Guarnizo y Mellado 2016, pp. 370,372–375: separa portador y asignación contextual de rol de la posterior realización técnica en modelo deportivo. W3078252257/SRC-0318, Casadei 2020, cap. 10 pp. 278–279: coexistencia de varios roles técnicos en un dispositivo y diferencias de función/compromiso. Dos I parciales de etapa 2 con P en etapa 1, sin equiparar los dispositivos con parties jurídicas ni inferir autoridad, vigencia o mandato legales. Las dos copias íntegras coinciden con huella previa y se cotejaron por dos lecturas; custodia privada, sin redistribución. Las listas impresas se enumeran por metadatos y localizadores: 46 entradas del artículo + 421 apariciones de diez capítulos de tesis, 467 apariciones, no obras nuevas. Los 28 y 108 tokens DOI impresos respectivamente no se tratan como identificadores validados sin cotejo editorial; tres correspondencias por título de tesis se conservan P, sin equivalencia de edición. Base #367 `006f4c548e0a22f0232831e5d3b2b8c600045924`; tras integración propuesta 740 filas piloto, 211 I globales, 301 fuentes, 680/2.346 definitivas (28,99 %), 1.666 pendientes. 182/211 recibos terminales del índice; 29 sin terminal, sin imputar cero a nuevas I. Censo histórico 178/198 intacto. Fase 1 y F-0001 siguen abiertos.


### E-05 · dos adjudicaciones tras texto íntegro recuperado y 517 localizadores de salientes · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-dos-textos-efimeros-restaurados-20261226/README.md). W7204132066/SRC-0319, arXiv v2 26-VIII-2026, §§4.3.1–4.3.3 pp.17–19, §4.4.1 p.20 y §5.1 p.23: I parcial por contraste técnico explícito de capacidad/permiso, rol, asignación, delegación, interacción activada y registro de ejecución, sin personería, mandato ni autoridad legal. W7133196886/SRC-0320 NeurIPS 2022, DOI exacto, p. física 1, §3 p. 3 y §6 p. 10: E2 por objeto matemático-computacional de optimización/agrupamiento de agentes respecto a subtareas, sin mecanismo explícito transferible de parte, rol, portador o asignación contextual; no por carencia de acceso. Ambas claves en cohorte fija, etapa 1 P intacta; originales recuperados de rutas ya documentadas, huellas iguales a las lecturas #351, segunda lectura independiente; custodia privada sin redistribución acreditada. 517 localizadores numerados de lista impresa de la I, pp.35–62, no 517 obras únicas, 68 filas con tokens DOI y 227 con token arXiv; sin enlace literal en inventario/catálogo del corte base, sin inferir novedad. Base #368 `c3c7bcf50382962c428d66a8bbe087fd927f5d0e`; proyección tras integración 742 filas, 212 I globales, catálogo 303, 682/2.346 decisiones definitivas (29,07 %) y 1.664 pendientes. Recibos propios del índice 182/212, 30 sin terminal; censo histórico 178/198 intacto. Fase 1 abierta.


### E-05 · organización contextual y roles en sistemas empresariales · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-organizacion-riis-20261226/README.md). W7212292950/SRC-0321 arXiv v2 20-IX-2026, pp.2,4–5, I parcial histórica: contrasta capacidad del agente, organización situada, responsabilidades/autoridad técnica y realización; no autoridad ni mandato legal. W3089998448/SRC-0322 Riis 2012, tesis CBS, §§3.1.1–3.1.2 pp.88–94, §§3.2.1–3.2.2 pp.97–105 y §3.3.2 pp.109–111: distinción persona, posición, rol, tarea, expectativas y realización; modelos, ocupantes y permisos RBAC, roles reales frente a predefinidos. I parcial externa, sin equiparar con parties jurídicas ni inferir facultad legal. Dos copias íntegras verificadas y revisadas independientemente; custodia privada, no binarios redistribuidos. Cuatro gestiones dirigidas R2: W2134526032 HTTP503, W2249731628 ficha HTTP200 sin enlace explícito a texto; conservan P de cribado, sin reintento; W3089998448 ficha y PDF 200 exactos. Localizadores salientes 54 del preprint y 540 apariciones de siete listas de tesis; 594 apariciones, no obras únicas ni decisiones nuevas por mera cita. Base #369 96c7646fc5891fbbf980461a663ebf8ce42689c5; proyección al integrar 744 filas piloto, 214 I globales, 305 fuentes, 683/2.346 definitivas (29,11 %) y 1.663 pendientes. 182/214 recibos terminales de índice; 32 sin terminal, entre ellos uno parcial previo; censo histórico 178/198 intacto. Fase 1 y F-0001 permanecen abiertos.


### E-05 · metamodelo MaaS y 23 candidatas dirigidas · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-maas-cotejo23-20261226/README.md). W3048956412/SRC-0323, Ferreira 2020, tesis de Universidade do Porto, DOI de obra DataCite 10.34626/kn2d-4847 asociado al mismo handle institucional, sin DOI impreso en PDF. I parcial histórica por §2.1.6 y §3.2 pp.12–15,28–31 (figs.2.4–2.6/3.1, tablas3.1–3.2), mecanismos de roles funcionales y portadores distintos según escenarios, metamodelo explícito de participantes, responsabilidades, objetivos y relaciones en contexto MaaS; §3.3 distingue comportamiento simulado. No acredita personería, autoridad jurídica, vigencia, mandato ni acto real. Original íntegro 205 pp preservado privadamente, versión y DOI de obra cotejados; dos lecturas. De 23 P prioritarias examinadas: 18 sin ruta OA inequívoca de texto íntegro según el raw, una con versión no acreditada, una con intento previo HTTP202, dos nuevas gestiones sin PDF (UNU HTTP202 sin bytes y W2765905913 ficha 200/Zenodo 403), y una copia cotejada I propuesta. 22 P se mantienen; no inferir indisponibilidad universal/ADMIN ni excluir por falta de acceso. Seis respuestas registradas, 23 anclas exactas y 91 localizadores bibliográficos de la I, no obras únicas. Base #370 a2e44b4b56edadbcfa55bd323368cf2820e4ae13; proyección tras integrar 745 filas, 215 I globales, catálogo 306, 684/2.346 definitivas (29,16 %), 1.662 pendientes. Recibos terminales de índice 182/215, 33 sin terminal; censo178/198 intacto. Fase 1 y F-0001 siguen abiertos.


### E-05 · relaciones conceptuales de rol y responsabilidad TESA · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-tesa-cotejo-dirigido-20261226/README.md). W7202167234/SRC-0324, Atamaniuk/Sulema 2026, DOI 10.32620/reks.2026.2.05, artículo publicado íntegro, §2.2 pp.70–71 (PDF 6–7): I parcial histórica por relaciones semánticas role-of y responsible-for, portador/rol y entidad/responsabilidad contextual representadas mediante triples. No acredita instancia de rol persistente, vigencia, autoridad jurídica, mandato ni ejercicio. Original exacto verificado y custodia privada; redirección ordinaria 301→200 sin elusión. 34 localizadores impresos de referencias, no nuevas obras únicas. Tres gestiones R1/R2 dirigidas, 403/403/503 sin texto, conservan P y se registran en #275; no reintento ni exclusión por acceso. Recibo dirigido W50216991 respondió HTTP429 y se detuvo la tanda, otras ocho consultas no ejecutadas, sin contar cero ni nuevas aristas. Base #371 d645c3654b0e03f5889dd12f61d1ea3ae4f3ff79; proyección tras integración 746 filas, 216 I globales, catálogo 307, 685/2.346 definitivas (29,20 %) y 1.661 pendientes. 182/216 recibos terminales de índice, 34 sin terminal; censo 178/198 sin cambio. Fase 1 y F-0001 abiertos.


### E-05 · siete adjudicaciones históricas tras cotejo de texto íntegro · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-siete-relecturas-texto-integro-20261226/README.md). Siete claves fijas P en etapa 1: dos I parciales, W7157077791/SRC-0327 arXiv v1 25-IV-2026 (AgentRole como patrón reutilizado en plan de diseño, Listings5–7, no se acredita instancia/asignación realizada; CEUR SRC-0310 P independiente), W4315491621/SRC-0330 Long et al. 2023 introducción y §2.2 fig2: distinción conceptual de agentes, funciones y responsabilidades en organización técnica civil, sin autoridad jurídica ni análisis operativo. Cinco E2 por objeto y contenido íntegro: W2076116502 (razonamiento contextual y ponderación de perspectivas), SRC-S-0705/W3106558536 (identidad ontológica abstracta), W7135890419/SRC-0309 (metodología/red de ontologías de riesgo), SRC-S-0290/W2104797872 (cohesión y responsabilidad social empresarial), SRC-S-0280/W32769118 (función informativa de comunicadores en turismo), sin estructura de parte, portador, rol o asignación transferible acreditada. No por disciplina, tema o carencia de acceso. Dos fichas existentes preservadas con actualización de decisión/notas, seis altas de catálogo; originales cotejados, sin nuevas redistribuciones. No suman decisiones los 75 localizadores de las dos I ni las gestiones documentales: 26 disposiciones del lote ASIGNABLE (25 P, una I), ocho respuestas observadas de recuperación/identidad en otro bloque. W2605647547 conserva P por límite de cotejo conceptual, sin analizar operaciones. Base #372 1f8dd8cb799284fbf82ea62cf2678cfdec83537d; proyección 753 filas piloto, 218 I globales, catálogo 313, 692/2.346 definitivas (29,50 %), 1.654 pendientes. Recibos terminales de índice 182/218, 36 sin terminal; censo 178/198 intacto. Fase 1 y F-0001 abiertos.

### E-05 · dos manuscritos de autor NEMO · 26-12-2026

Candidato sobre `9f26993317d4c7d71968e7defd5502d92a05c786`: W2749216932/SRC-0331 (cohorte fija) y SRC-0332 (manifestación autorial de Guizzardi 2005, fuera de cohorte, edición editorial 2006 sigue P) son I parciales con doble lectura y originales privados verificados. 59 referencias localizadas sin resolver destinos. Si se integra, piloto 755 filas, 220 I globales, catálogo 315, **693/2.346 decisiones históricas definitivas (29,54%)**, 1.653 pendientes; recibos de índice 182/220, 38 sin terminal acreditado, censo histórico 178/198 intacto. No se afirma VOR, equivalencia editorial, ejercicio ni saturación; fase 1 y F-0001 abiertos. [Expediente](https://github.com/xiidigital/PartyRole-Spec/tree/e05-dos-manuscritos-nemo-20261226/registro-investigacion/replicacion/fase-1-roles/e05-dos-manuscritos-nemo-20261226). #131/#3/#275.

## 2026-12-26 · PR-10 · aprovisionamiento OFBiz C1/C2

Responsable: César Benjamín. Seguimiento [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29), [PR #377](https://github.com/xiidigital/PartyRole-Spec/pull/377). [Aprovisionamiento OFBiz · bloqueo y trazas](replicacion/29-ofbiz-c1c2-runtime-20261226/resultado-entorno.md): 26-XII-2026: checkout Apache OFBiz 24.09.09 exacto, JDK 17 y wrapper Gradle preparados; la inicialización se detuvo antes de ejecutar Gradle por `SocketException: Network is unreachable`, incluso con el proxy configurado. C1/C2 no ejecutados; 0/6 comportamiento acreditado; #29 abierto. Siguiente acción: disponer de conectividad Java/Gradle autorizada o distribución y caché legítimamente suministradas; después ejecutar la suite y verificar persistencia. Sin cambio E-05.

## 2026-12-26 · E-05 · conciliación íntegra del saldo histórico

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [PR #378](https://github.com/xiidigital/PartyRole-Spec/pull/378). [Expediente reproducible](replicacion/fase-1-roles/conciliacion-saldo1653-20261226/README.md). Corte de evidencia `5a6b06234ae5295d138d98449c507531161d44f2` (#376); integración documental posterior #377 no afecta las decisiones. Saldo fijo de 2.346: 693 definitivas (29,54%) y 1.653 pendientes, tras conciliar 96 claves de las 1.749 del corte anterior con decisiones ya registradas (90 literal, 4 W, 2 DOI exactos, sin duplicación). Distribución residual: 814 MATRIZ, 306 NO_ASIGNABLE, 322 ADMIN, 152 OTRAS, 48 ASIGNABLE_SIN_MATRIZ, 11 A. Disposición histórica 1.653/1.653, 1.407 antecedentes semánticos directos; 385 cierres de gestión permanecen pendientes científicamente. Nueve blobs fuente exactos y reconstrucción Python coincidente; segunda comprobación independiente. No se añaden decisiones ni recibos, no se cambia piloto, catálogo ni universo: 220 I globales, 182/220 recibos terminales de índice, censo 178/198. Siguiente acción: localizar actas y resúmenes preexistentes sin reconsultar rutas cerradas, resolver nuevas candidaturas solo con evidencia suficiente; pendientes la conciliación de citas y la ronda de saturación. Fase 1 y F-0001 abiertos.

## 2026-12-26 · E-05 · cotejo de referencias NEMO

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). [Expediente reproducible](replicacion/fase-1-roles/e05-cruce-59-nemo-20261226/README.md). Se conciliaron las 59 referencias bibliográficas (25 W2749216932 y 34 SRC-0332) con sus ordinales físicos de #376. Tres coincidencias a nivel de obra ya I, una asociación probable reservada por discrepancia de título/serie, 55 no resueltas a catálogo/cohorte; no se afirma identidad de manifestación, citas del cuerpo, elegibilidad nueva ni saturación. Cinco blobs de contraste exactos, tabla metadata-only, originales bajo custodia privada. 693/2.346 definitivas, 1.653 pendientes, 220 I globales, 182/220 terminales de índice y censo 178/198 intactos. Siguiente acción: resolver destinos únicamente mediante identidad exacta y evidencia autorizada nueva; mantener el saldo y la ronda de citas abiertos.

## 2026-12-26 · E-05 · censo de 220 recibos propios

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). [Expediente reproducible](replicacion/fase-1-roles/e05-censo-recibos-220-20261226/README.md). Censo actual de 220 I y 182 terminales de índice (W distintos), 38 sin terminal: 24 W controlados y 14 sin W propio inequívoco; 1 parcial (100/1.361), 1 intento de estado desconocido, 1 HTTP429, 8 no ejecutadas después de 429, 24 sin recibo acreditado, 3 sin W exacto del delta. No transferir W de 4 manifestaciones relacionadas ni contar consultas incidentales como recibos propios. Nueve blobs fuente íntegros y reproducción exacta de 220 filas por Python. Se conserva censo histórico 178/198. Sin cambios a piloto, catálogo, selección, ni nuevas consultas o recibos: 693/2.346 definitivas, 1.653 pendientes, fase 1 abierta. Siguiente acción: conservar límites y obtener evidencia propia de las W controladas solo cuando sea legítimamente posible; continuar revisión de salientes y ronda de nuevas elegibles sin inferir saturación.

## 2026-12-26 · E-05 · cotejo de 174 antecedentes

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). [Expediente reproducible](replicacion/fase-1-roles/e05-cotejo-174-antecedentes-20261226/README.md). Tres bloques disjuntos del saldo #378: 137 actas preexistentes P (123 P conservada, 14 retener a P; 149 apariciones de propuesta no final; nueve revisiones posteriores P), 24 campos de resumen archivados (23 sustantivos, uno descripción breve), 13 custodia histórica privada verificada en matriz171 pero ningún PDF actualmente corroborado. La evidencia de custodia histórica no se confunde con la disponibilidad actual; localización acotada en diez paquetes y dos índices no halló asociación exacta, entorno histórico sin espacio; no se declara pérdida. Nueve blobs fuente exactos y tres tablas reconstruidas dos veces, 137 ordinales corroborados independientemente. Ningún pasaje nuevo sustentó adjudicación; no se consultan proveedores ni se repiten rutas. Se mantienen 693/2.346 definitivas, 1.653 pendientes, 220 I, 182/220 terminales de índice y censo histórico 178/198. Próximo paso: buscar únicamente evidencia nueva legítima o copia preexistente accesible, mantener selección, citas y ronda de saturación abiertas.

## 2026-12-26 · E-05 · DOCK y alias OrgMAP

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-dock-i-20261226/README.md). Dos decisiones definitivas de cohorte fija: W4251558372/SRC-0333, I parcial DOCK (Girodon, Monticolo, Bonjour 2015), §§3.1–3.4 pp.115–117 y figs.1–2: rol definido por organización y asumido por actor, actividades, grado de responsabilidad y posterior asignación de funciones; sin identidad persistente, autoridad jurídica, mandato, vigencia ni ejercicio real. Original editorial exacto bajo custodia privada, discrepancia de metadato Title registrada; segunda lectura de la misma fuente coincide, sin verificación binaria independiente. W2341156570 D bibliográfica de W2402149256 por índice exacto, autores/actas y fuente oficial común, superviviente en P (se registra fila P; HTTP503 impide comprobar PDF). Otros dos grupos quedan P. 25 localizadores bibliográficos DOCK no equivalen a recibo propio. Cinco gestiones limitadas de recuperación cerradas, no exclusiones por acceso: tres 403, un 503 y redirección a página VPN, no reintentos. Si se integra: piloto 758 filas, catálogo 316, 221 I globales, 695/2.346 definitivas (29,62%), 1.651 pendientes; 182/221 recibos terminales del índice, 39 sin terminal, censo histórico 178/198 intacto. Fase 1 y F-0001 abiertos; siguiente acción: continuar las rondas dirigidas y conservar las copias autorizadas; no declarar saturación.

## 2026-12-26 · E-05 · Dos capítulos de State Capability

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-capitulos-state-capability-20261226/README.md). Dos propuestas I parciales de la cohorte fija: W2588328111/SRC-0334, cap. 4, DOI 10.1093/acprof:oso/9780198747482.003.0005, pp. 79–82 y tabla 4.1 (RQ04/05: separación de reglas, hechos administrativos, organización autorizada y resultado); W2588414102/SRC-0335, cap. 5, DOI 10.1093/acprof:oso/9780198747482.003.0006, pp. 99–103 y tabla 5.1 (RQ03/04/05: relaciones principal-agente, delegación, recursos, información y motivación, sin inferir ejercicio efectivo). Son identidades capitulares distintas de un libro ya incluido, no libros ni fuentes independientes. W2588815788 y W2588593506 permanecen P. Original editorial OUP de 276 páginas, SHA-256 719a0c75a8b7bd3139c71efcb16369665460fba02c4b9fe4eb902474370ced95, segundo cotejo directo de los mismos bytes y custodia privada verificada; no redistribución en el repositorio. Si se integra: 697/2.346 definitivas (29,71 %), 1.649 pendientes, 760 filas del piloto, 318 del catálogo, 223 I globales, 182/223 recibos terminales y 41 sin terminal; censo histórico 178/198 sin cambio. No se declara saturación ni cierre de fase, y los trabajos de selección, recuperación y citas continúan.

## 2026-12-26 · E-05 · Trece dictámenes dirigidos

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-trece-dictamenes-20261226/README.md). Trece decisiones históricas: 9 I parciales con doble cotejo textual de los mismos originales, 3 D bibliográficas con tres supervivientes P, 1 E1 por objeto inequívoco del resumen exacto. Dieciséis filas añadidas de piloto, nueve de catálogo; no equiparar versiones autoriales con VOR, ni contar los supervivientes P como definitivos. Dos PDF editoriales CC BY 4.0 conservados íntegros en ref/pub/pdf con atribución y huellas (SRC-0339, SRC-0344); siete originales restantes bajo custodia privada, no redistribuidos. W1480865297, W4391591831, SRC-S-0707, W4214893372 y SRC-S-1071 se conservan P por pertinencia, identidad, custodia o acceso según el caso. Proyección tras integración: 710/2.346 (30,26 %), 1.636 pendientes; 776 piloto, 327 catálogo, 232 I globales; 182/232 terminales, 50 sin terminal. Censo histórico 178/198 inalterado; los localizadores de bibliografía no son recibos nuevos, ni cierre de citas. Fase 1 y F-0001 abiertas y sin declarar saturación.

## 2026-12-26 · E-05 · Cinco I y 89 gestiones

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-cinco-I-gestiones89-20261226/README.md). Cinco I parciales de cohorte histórica por doble cotejo directo de originales: W4413442015 (actores, funciones, competencias, vínculos), W2328729312 (rol del agente contextual y temporal), SRC-022 (rol conceptual separado del conocimiento portador), SRC-S-0143 (separación formal de posición, rol, contexto y desempeño, no expectativas socioculturales por sí mismas), SRC-025 (kind, roleMixin y relator). No equiparar manuscritos a VOR, ni inferir identidad persistente, autoridad legal, mandato o ejercicio. Originales en custodia privada, no redistribución. Ledger de 89 gestiones disjuntas: 10 definitivas anteriores, cinco I propuestas, 74 P conservadas; una ruta fallida no es exclusión. Proyección tras integración: 715/2.346 (30,48 %), 1.631 pendientes, 781 piloto, 332 catálogo, 237 I globales, 182/237 recibos terminales y 55 sin terminal. Histórico 178/198 intacto. Citas, selección y saturación no cerradas.

## 2026-12-26 · E-05 · Cruce documental de 116 localizadores

Responsable: César Benjamín. [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). [Expediente reproducible](replicacion/fase-1-roles/e05-cruce-116-localizadores-20261226/README.md). Cotejo documental congelado al corte #384 (07758c3e0a2faa41903cbebbca98fdd24c1eb8db), cuatro manifestaciones I con 116 localizadores impresos: 67 RIT, 22 CEUR, 21 TR y 6 AAMAS. Tres enlaces a dos destinos I ya existentes, cuatro a P existentes, cuatro probables reservados, 102 sin identidad exacta acreditada y tres reservas de alcance. No se infiere coincidencia ausente fuera del conjunto revisado, ni se convierten referencias en consultas de índice, recibos o decisiones. No se publican originales; verificación offline con insumos exactos y PDF privados opcionales. Si se integra, selección y recepción al corte #385 sin cambio: 715/2.346 (30,48%), 1.631 pendientes, 182/237 terminales, 55 sin. Histórico 178/198 intacto; citas y saturación abiertas.

## 2026-12-26 · E-05 · Seis dictámenes y 36 gestiones

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-seis-dictamenes-20261226/README.md). Seis claves históricas nuevas: cuatro I parciales (MacDonald, Zaharia, Wallace, Dignum), una E2 textual de manifestación autorial (Ferro et al.) y una D bibliográfica (SRC-S-0856 → SRC-S-0859, superviviente P y dos DOI). Siete filas piloto; cinco textos íntegros preservados en privado y doble cotejo directo de mismos bytes. Dignum: 561 tokens normalizados de p1 CEUR/raw idénticos, discrepancia sede EUMAS/COIN explícita y equivalencia de edición/bytes no acreditada. E2 por objeto/texto y no por acceso; D no equivalencia binaria. Ledger J/K de 36 claves distintas (5 propuestas textuales y 31 P conservadas, D aparte). Proyección: 721/2.346 (30,73%), 1.625 pendientes; 788 piloto, 337 catálogo, 241 I globales, 182/241 terminales, 59 sin terminal. Censo histórico 178/198 intacto. No nueva consulta temática ni cierre de citas/fase/saturación.

## 2026-12-26 · E-05 · Dieciséis decisiones y 97 gestiones

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-dieciseis-gestiones97-20261226/README.md). Dieciséis claves históricas nuevas con segundo cotejo directo: 14 I parciales, 1 E2 del borrador autorial íntegro, 1 E1 del resumen ICTERI exacto, sin extender a manifestaciones no evaluadas. Doce I nuevas se agrupan con las cuatro disposiciones del frente inicial L/M/N; no implican 16 mecanismos independientes ni 97 decisiones. Ledger 97 identidades L/M/N/O/P/Q, 16 propuestas y 81 P; tres pares bibliográficos mantienen 6 P separados, no D. Una copia arXiv v1 licencia CC BY-SA 4.0 en ref/pub/pdf con atribución y SHA exacta; las demás originales en custodia privada, sin redistribución. Rescate adicional de 29 ZIP/53 PDF no acredita coincidencias con 13 originales de custodia histórica sin bytes comprobados; no afirmar pérdida ni reintentar proveedor. Proyección 737/2.346 (31,42%), 1.609 pendientes; 804 piloto, 352 catálogo, 255 I globales, 182/255 terminales, 73 sin. Censo histórico 178/198 intacto. Fase 1, citas y saturación abiertas.

## 2026-12-26 · E-05 · Once dictámenes dirigidos

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-once-gestiones56-20261226/README.md). Once claves históricas nuevas: nueve I parciales (relación rol/portador/meta/contexto, ingreso/salida, compromiso y estado, identificador técnico, membresía temporal y desempeño), una E1 por objeto del resumen íntegro QM4MAS y una E2 tras lectura de escenarios e-learning completos. Diez originales exactos en custodia privada con dos lecturas directas, sin redistribución ni equiparar manuscritos/preprints a VOR; alcance y atribución de antecedentes explícitos, no inferencia de mandato jurídico ni ejercicio. 56 gestiones R/S/T, diez propuestas y 46 P conservadas; W1496126757 viene de O ya registrado. Proyección: 748/2.346 (31,88%), 1.598 pendientes, 815 piloto, 362 catálogo, 264 I globales, 182/264 terminales, 82 sin. Censo histórico 178/198 intacto, no recibos nuevos por bibliografía ni cierre de selección o saturación.

## 2026-12-26 · E-05 · Once decisiones y 65 gestiones

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-once-gestiones65-20261226/README.md). Once claves históricas nuevas (7 I parciales,3 E2 por objeto de textos íntegros cotejados,1 D bibliográfica y 1 P superviviente), 12 filas piloto y 9 altas de catálogo. gUFO SRC-S-0213 enlaza fuente SRC-0007 exacta previamente documentada E01, sin nueva alta ni copia TTL ni fuente independiente. Pippi vinculado por location DOI arXiv y 152 tokens de resumen idénticos, sin equiparar acta/DOI retrospectivo. Aliases BRACIS bibliográficos preservados ambos sellos y fechas, no igualdad de archivos; W133077321 P por contradicción de DOI retrospectivo. Copias privadas, variante pública IOP CC BY3.0 solo ocho páginas de artículo sin cubierta de descarga, original privado y huella distinta declarada; no redistribuir otros textos. Ledger 65 identidades U/V/W/X después de deduplicar una observación repetida; 10 nuevas propuestas del ledger, 53 P conservadas y dos D históricas no formalizadas, Liang en S aparte. Proyección 759/2.346 (32,35%),1.587 pendientes,827 piloto,371 catálogo,271 I globales,182/271 terminales y 89 sin. Censo histórico 178/198 intacto. No atribuir a gestiones ni bibliografías nuevos recibos o cierre de saturación.

### 26-12-2026 · E-05 · Adenda de originales y resúmenes exactos

Dos inclusiones parciales SRC-0389 y SRC-0390 y 14 exclusiones E1 por objeto inequívoco de resumen íntegro asignable (sin lectura de texto completo). Dieciséis claves históricas nuevas; originales privados con huellas, sin redistribución acreditada. Reservas P por posible pertinencia o evidencia insuficiente. Proyección al integrar: 775/2.346 (33,03%), 1.571 pendientes, 843 piloto, 373 catálogo, 273 I globales, 182/273 recibos terminales (91 sin); censo histórico 178/198 inalterado. Fase 1 y saturación abiertas.

### 26-12-2026 · E-05 · Searle y cribado offline de 420 identidades

Una I parcial de Searle SRC-0391 (original editorial privado con huella, sin licencia de redistribución) y seis exclusiones E1 por objeto inequívoco del resumen íntegro asignable. Nueve bloques offline con 420 claves distintas; de 27 propuestas iniciales E1, 14 ratificadas (8 en #391 y 6 en esta adenda) y 406 P preservadas. Dos discrepancias de huella de segunda lectura en P. Proyección al integrar 782/2.346 (33,33%), 1.564 pendientes, 850 piloto, 374 catálogo, 274 I globales, 182/274 terminales (92 sin); histórico 178/198 intacto. No equivale a cierre de fase; gestión, citas y saturación separadas.

### 26-12-2026 · E-05 · Cuatro I parciales y una E1; censo de alias congelado #391

Cuatro inclusiones parciales de claves históricas: tesis FORT SRC-0392 (original nuevo privado, marco ya documentado SRC-0239), capítulo Witt enlazado a SRC-0293 y capítulos 9 y 10 OUP enlazados a SRC-0200 existente. Tres claves no añaden copia, catálogo ni mecanismo independiente; una E1 por objeto inequívoco del resumen exacto. Seguimiento adicional 73 identidades offline, 72 P preservadas; no se cuenta gestión como decisión. Censo alias exactos congelado #391: 1.571 pendientes, 3 pares, cero nuevas D; no prueba saturación. Proyección 787/2.346 (33,55%), 1.559 pendientes, 855 piloto, 375 catálogo, 278 I globales, 182/278 terminales (96 sin), histórico 178/198 intacto. Fase 1, citas y saturación abiertas.

### 26-12-2026 · PR-10 / #29 · SID v26: vigencia de roles frente a asociaciones entre roles

Contraste documental GB922-72 v26.0 (PartyRole, PartyRoleAssociation y PartyRoleSpecification) con Oracle Fusion y OFBiz ya versionados. Los atributos de estado/intervalo de asociación se distinguen de los de rol. Cuatro controles sintéticos con proyección idéntica de roles: vigencia diferente de asociación, cobertura distinta de estado y falta de constancia distinta de inexistencia. Seis blobs de fuente y anclas cotejados exactos, dos ejecuciones deterministas; no validación de productos, C1/C2, PK/multiplicidades ni mandato/ejercicio. #29 permanece abierta; 6/6 cobertura descriptiva, 0/6 persistencia, 0/3 episodio atribuible. E-05 no cambia: 787/2346 (33,55%),1559 pendientes. [Expediente reproducible](replicacion/29-sid-vigencias-asociacion/README.md).

### 26-12-2026 · E-05 · Tres E1 y conciliación administrativa completa del residual596

Tres exclusiones E1 por objeto inequívoco del resumen íntegro asignable, no acceso. 596 fichas de seguimiento disjuntas del conjunto previo 963 del saldo fijo #394: 150 AF (7 propuestas,3 E1 ratificadas), 91 AG y225 AH (metadatos/actas históricos, sin nuevos originales),39 D históricas de insuficiencia (no duplicados),91 AJ (trazas y reservas, 11 A conservadas). 582 P y 11 A permanecen en ese residual. Cobertura administrativa de los 1.559 del corte #394, no lectura integral, no saturación científica ni cierre de fase. Proyección al integrar 790/2.346 (33,67%),1556 pendientes,858 piloto,375 catálogo y278 I globales intactos,182/278 terminales y96 sin. Histórico178/198. [Expediente reproducible](replicacion/fase-1-roles/e05-tres-e1-cribado-af-20261226/README.md).

### 26-12-2026 · PR-11 / #119 · Trazabilidad documental de antecedentes

Expediente de calibración E-07, 14 archivos exactos versionados; nueve antecedentes de PR-10 (no nueve ensayos independientes) y seis comparadores CloudEvents, OpenFeature, OpenFGA, OPA, SPIFFE/SPIRE y Keycloak ND por falta de evidencia primaria versionada. Verificación documental offline, dos parejas de salidas históricas idénticas, sin nuevos escenarios H-11 ni ejecución de productos. H-11 indeterminada; puertas 1–3 abiertas o condicionadas. No se afirma necesidad de especificación, candidatura, cumplimiento de entregables ni implementación. #119 sigue abierta, independiente de #29; E-05 790/2346 (33,67%),1556 pendientes y Fase 1 abierta, sin cambios por este paquete. [Expediente reproducible](replicacion/119-trazabilidad-antecedentes/README.md).

### 26-12-2026 · E-05 · Censo de 278 I y cruce de citas congelado #394

182 terminales propios, 96 sin terminal (38 del corte anterior y 58 I posteriores); 71 W controlados en cola condicional, 25 reservas (14 sin W inequívoco, 8 no ejecutadas tras 429, 1 429, 1 parcial, 1 desconocida). Censo histórico 178/198 inalterado. Cruce de 1.241 salientes +173 entrantes =1.414 filas por capa, 1.398 W en la unión. 22 P (20 salientes,2 entrantes) cotejadas sin nueva evidencia material ni nueva inclusión elegible; no inferir cero elegibles en una ronda completa. Se preservan 170/198 sin lista saliente indexada localizada. No reconsulta ni nuevos recibos atribuidos por este paquete. No se acredita saturación ni parada, #3/#131 abiertas. E-05 actual 790/2346 (33,67%),1556 pendientes; sin cambios de piloto/catálogo. [Censo y cola](replicacion/fase-1-roles/e05-censo-recibos-278-20261226/README.md) · [Cruce y 22 P](replicacion/fase-1-roles/e05-cruce-citas-394-20261226/README.md).

### 26-12-2026 · E-05 · Ronda dirigida de citas entrantes: 71 W terminales

Evidencia de nueva ronda oficial OpenAlex limitada al corte de publicación 12-dic-2026: 80 páginas HTTP200, 71 semillas propias terminales, 14 ceros explícitos de ese filtro, 1.845 aristas únicas y 1.828 citantes distintos. Cuota diaria gratuita 0,0080 USD, sin cargos adicionales acreditados. 75 insumos Git exactos materializados y SHA, 10 controles negativos reproducidos, dos corridas con custodia privada coincidentes; conservar ZIP privado de cuerpos saneados separado. 70 citantes enlazan claves pendientes (68 P +2 A), ninguna nueva adjudicación por recibo, no nueva elegibilidad automática de las 1.664 sin enlace exacto. Proyección al integrar **253/278 recibos terminales**, 25 reservas intactas, histórico178/198 preservado; piloto y catálogo no modificados, 790/2346 (33,67%),1556 pendientes. Fase 1 y saturación abiertas. [Expediente reproducible](replicacion/fase-1-roles/e05-entrantes-71w-20261227/README.md).

### 26-12-2026 · E-05 índice RQ y PR-11 contraste primario con custodia

Índice RQ adenda de 60 I globales (2 de #376 y 58 posteriores a #380), 218 históricas contrastadas +60=278 I en #394. No se asignan retrospectivamente RQ individuales, no son 278 decisiones históricas ni transfieren recibos. 29 blobs verificados, fuentes y límites explícitos. [Adenda RQ](replicacion/fase-1-roles/e05-indice-rq-adenda60-20261226/README.md).

PR-11: 13 copias exactas de 8 fuentes, cuatro LICENSE Apache-2.0 y NOTICE, SRC-0393–0396 documentales complementarias fuera de E-05, en ref/pub con manifiesto, preservación de avisos y atribución. 3 comparadores reproducibles CE/OF/FGA (9 C acotados,7 ND,2 NA), los otros 3 OPA/SPIRE/Keycloak 18 ND: guías no inmovilizadas/no verificadas retiradas como evidencia; quedan como pistas, no deficiencia. H11 ND, cero escenarios, no implementación/candidatura. [Contraste primario corregido](replicacion/119-contraste-primario-seis-20261226/README.md). 379 fuentes de catálogo (375+4 fuera E-05), 278 I intactas, 253/278 recibos terminales,25 reservas, 790/2346=33,67%,1556 pendientes. #119 y Fase 1 abiertas.

### 27-12-2026 · E-05 · Ocho recibos antes no ejecutados, Tantra y auditoría saliente

Ronda condicionada de ocho W que nunca fueron ejecutadas tras el límite antiguo; prueba nueva de acceso legítimo, no reintenta 429/parcial/desconocido. Ocho HTTP200 en ocho páginas, 68 aristas/66 citantes, 0 ceros, cuota gratuita 0,0008 USD, 81 insumos exactos y 10 negativos reproducidos dos veces con custodia privada saneada. 261/278 recibos terminales proyectados, 17 reservas previas intactas (14 sin W, tres otros estados), histórico178/198 intacto. Un citante P adicional sin adjudicar. [Ocho recibos](replicacion/fase-1-roles/e05-entrantes-8w-20261227/README.md).

I parcial nueva W3135312249/SRC-0397, arXiv original íntegro privado, 226 tokens de resumen normalizados idénticos, Tantra relacionado SRC-0385, no aporte independiente. 70 citantes de #401 cotejados,67 P+2 A, una I por original, no por cita. Auditoría salientes: 170 históricas sin lista adicional acreditada (59/59 JSON), delta58 con 2 listas explícitas (1 vacía, 1 con4 destinos: 1 I/par existente y3 sin enlace exacto),55 sin campo y1 CSV. 14 reservas sin W propio revisadas sin nuevo W ni recibo. Proyección integrada de ambos bloques **791/2346 (33,72%),1555 pendientes,859 piloto,380 fuentes,279 I,261/279 recibos terminales (18 sin:17 reservas previas +1 I nueva)**. Censo histórico178/198 intacto, no prueba saturación/cero ni cierre Fase1. [Citantes70](replicacion/fase-1-roles/e05-tantra-citantes70-20261227/README.md) · [Salientes170](replicacion/fase-1-roles/e05-salientes-historicas170-20261227/README.md) · [Salientes58](replicacion/fase-1-roles/e05-salientes-indexadas-58-20261226/README.md) · [Reservas14](replicacion/fase-1-roles/e05-reservas-sin-w14-20261227/README.md).

### 27-12-2026 · E-05 · Registro administrativo de 1556 y cola saliente exacta

Registro congelado #401: 1.556 pendientes (1.545 P+11 A) conciliadas por identidad; 359 cierres de gestión de ruta por barrera acreditada sin nueva vía, 25 cierres históricos de otros límites, 1.161 sin cierre de acceso acreditado y 11 A preexistentes. Mantener estado P/A, no inferir inaccesibilidad universal, no E1/E2 por acceso. 20 insumos Git exactos, verificador reproducido byte a byte. Después #402 W3135312249 I (antes P por resumen insuficiente, no cierre acceso), 791/2346 y 1555 pendientes, sin reescribir foto #401. [Registro administrativo](replicacion/fase-1-roles/e05-registro-admin1556-401-20261227/README.md).

Censo salientes complementario: 22 I entre #363 y #380, dos listas explícitas con 251 pares (249 W), otros sin campo o sin W; 17 insumos exactos y 4 negativos. Unión exacta censo278: 32 listas propias explícitas (29 no vacías,3 vacías); 246 sin lista localizada,14 sin W propio inequívoco,232 W controladas de las cuales 2 reserva 429/desconocido y230 cola condicional disjunta. Delta #402 W3135312249 separado, sin lista en raw exacto. [Censo y cola de salientes](replicacion/fase-1-roles/e05-salientes22-cola230-20261227/README.md). Nueva ronda dirigida exclusiva a consultor Cloud; no resultados de proveedor atribuidos aún ni saturación. Conteo actual 791/2346 (33,72%),1555 P/A,279 I,261/279 terminales,18 sin; piloto/catálogo no se modifican.

### 27-12-2026 · E-05 · Referencias salientes y recibo de Tantra

Se cotejaron las 230 W de #403 en orden contra la transcripción del corte #402. W3029173285 y W1972567977 ya tenían listas explícitas en los objetos históricos. Se consultaron las 228 restantes y W3135312249, cuya única serie entrante terminó con un citante. Las 34 listas ya archivadas y las 229 consultas individuales suman 263 listas. La reproducción local comprobó 118 insumos históricos, el CSV de #403 y 14 controles negativos. Se conservan las reservas de edición, las decisiones del piloto y la custodia separada. [Expediente y comprobación de #403](replicacion/fase-1-roles/e05-salientes-231w-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).

### 27-12-2026 · Fuentes primarias de OPA, SPIFFE/SPIRE y Keycloak

Se conservaron 47 archivos originales con sus licencias Apache-2.0 y se cotejaron 50 rangos de evidencia. Para OPA solo se usaron el README y la licencia de raíz. El catálogo de #403, idéntico en #404, conserva sus 380 filas iniciales y añade SRC-0398 a SRC-0401 fuera de E-05. La auditoría técnica de Keycloak no acredita acto de negocio ni mandato. [Matriz y copias verificables](replicacion/119-contraste-pinned-delta-20261227/README.md) · [#119](https://github.com/xiidigital/PartyRole-Spec/issues/119).

## 2026-12-26 · E-05 · Originales de R6

César Benjamín · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Entre las 20:14 y las 20:15 de México (27 de diciembre UTC) se registraron los accesos a los tres [originales cotejados](replicacion/e05-tres-i-ccby-20261227/README.md). La doble lectura sostiene tres I parciales sobre asignación, alcance funcional y componentes de relaciones. Se conservan seis cierres administrativos y un antecedente sin reintento. La conciliación local con #405 mantiene aparte las cuatro altas complementarias. Pendientes el desacuerdo sobre W3155661433 y los recibos propios de las tres nuevas I.

### 27-12-2026 UTC · E-05 · Metadatos y cotejo de referencias salientes

Se cotejaron 9.481 destinos de #404 y se apartaron 22 con antecedentes adicionales. El lote 70 quedó sin validar por un control preventivo de privacidad. Se reservan sus 98 W y se distinguen de las 2.476 sin consultar en ese corte. El expediente independiente sobre #406 conserva dos propuestas externas, la recuperación de custodia de Genovese en P y siete reservas. Se verificaron las anclas documentales sin redistribuir los originales. [Metadatos de #404](replicacion/fase-1-roles/e05-metadatos-salientes-69-terminales-20261227/README.md) · [Tres fuentes externas en #406](replicacion/e05-salientes-3-fuera-cohorte-20261227/README.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Metadatos de destinos y citas propias de SRC-0402 a SRC-0404

Se cotejaron las 2.476 W de los lotes 71 a 95 con las consultas anteriores. De ellas, 2.206 devolvieron metadatos exactos y 270 quedaron sin devolución en core. El lote 70 permaneció reservado. Las tres semillas de #406 quedan fuera de la cola de 9.459 W. Sus listas aportan 152 referencias y sus series entrantes nueve citantes. De los 161 pares dirigidos, tres ya constaban en los conjuntos cotejados. La reproducción local de los dos expedientes incluyó sus huellas, controles negativos y contraste con las custodias separadas. [Metadatos de los lotes 71 a 95](replicacion/fase-1-roles/e05-metadatos-salientes-71-95-20261227/README.md) · [Citas propias de las tres inclusiones de #406](replicacion/fase-1-roles/e05-citas-propias-406-tres-20261227/README.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Criba de títulos y examen de índices de resumen

Se cotejaron los 8.094 candidatos externos con las proyecciones de #407 y #408. El examen de resúmenes conserva los antecedentes de #406 y reproduce en orden la cola R1/R2 de 223 W. Tras 13 reservas previas, tres lotes terminales documentan 210 resultados exactos. Se distinguen 16 prioridades de lectura, 44 comparadores, 43 indicios indirectos, seis reservas documentales, tres de alcance y 98 índices nulos. No se adjudicaron inclusiones ni exclusiones. Para reproducir la proyección pública de resúmenes, copiar su carpeta como `public` en un directorio temporal y ejecutar allí `python3 -B public/verificar.py`. [Criba de 8.094 títulos](replicacion/fase-1-roles/e05-cribado-salientes-8094-20261227/README.md) · [Primer bloque de 223 referencias](replicacion/fase-1-roles/e05-resumenes-salientes-223-20261227/README.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Referencias externas de las colas de 490 y 155

Sobre #409 se verificaron sin nuevas consultas las huellas y las proyecciones de tres expedientes. Las 190 W del complemento reproducen en orden las posiciones 301–490 de la primera cola. El cotejo individual confirma que las 490 y las 155 W son disjuntas. En la primera cola hubo 200 identidades verificadas, 199 W agrupadas en dos lotes retenidos, una reserva de identidad y 90 W sin consulta al corte documentado. En la segunda se apartaron cuatro antecedentes. Las 151 respuestas exactas aportaron 15 prioridades, 49 comparadores, 41 indicios indirectos, siete reservas documentales y 39 índices nulos. Para verificar el bloque de 155, copiar su directorio como `public` en un directorio temporal y ejecutar allí `python3 -B public/verificar.py`. No se adjudicaron decisiones E-05. [Cola R3/R4](replicacion/fase-1-roles/e05-resumenes-salientes-r3r4-490-20261227/README.md) · [Complemento de 190](replicacion/fase-1-roles/e05-resumenes-salientes-r4-301-490-20261227/README.md) · [Bloque de 155](replicacion/fase-1-roles/e05-resumenes-salientes-155-20261227/README.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Cotejo de R4 y ronda externa sobre #410

César Benjamín · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Las [posiciones 401–490](replicacion/fase-1-roles/e05-resumenes-salientes-r4-lote5-90-20261227/README.md) se cotejaron por separado de las colas de 223 y 155. Entre las 90 coincidencias hay 32 índices nulos, 20 reservas y 38 notas preliminares, nueve de prioridad A. Las identidades exactas de las cuatro entregas suman 210 + 200 + 151 + 90 = 651. Los lotes de 100 y 99 permanecen retenidos sin reconstrucción ni reintento. Las 13 y cuatro reservas previas de las colas de 223 y 155, junto con la variante de la posición 328, completan las 868 referencias.

La [ronda de seis textos editoriales](replicacion/fase-1-roles/e05-ronda-externa-6-20261227/README.md) procede de una cita entrante de R1 y cinco referencias salientes. La doble lectura respalda comparaciones acotadas sobre potestades, asignación de roles, contratos, organizaciones y rendición de cuentas. Las seis obras quedan fuera de las 2.346 identidades históricas. Se preservaron los registros anteriores del piloto y del catálogo. La custodia de los originales sigue siendo privada. El siguiente paso es comprobar las citas propias de las seis incorporaciones en ambas direcciones, sin transferir recibos de sus fuentes de origen.

### 27-12-2026 UTC · E-05 · Corte documental A58 y adenda de una referencia saliente

César Benjamín · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#275](https://github.com/xiidigital/PartyRole-Spec/issues/275#issuecomment-8110384578). El [censo A58](replicacion/fase-1-roles/e05-gestiones-58-externas-20261227/README.md) conserva la situación de #411. De sus seis inclusiones externas, cinco pertenecían a A58. La de Griffo y colaboradores procedía de una cita entrante ajena a ese conjunto. W326827024 figuraba entonces como candidata.

La [adenda posterior](replicacion/fase-1-roles/e05-ronda-externa-1-20261227/README.md) registra W326827024 como SRC-0411 tras el doble cotejo de la edición AAAI 2013, pp. 697–703. El artículo distingue el compromiso bilateral entre deudor y acreedor de la meta individual y diferencia variables e instancias. La comparación queda limitada a esas distinciones, sin inferir mandato ni ejercicio de facultades. El DOI procede de la ficha editorial. El original permanece en custodia privada. El alta añade una fila a cada maestro y conserva el saldo fijo. El rastreo propio en ambas direcciones queda pendiente.

### 27-12-2026 UTC · E-05 · Citas propias de SRC-0405 a SRC-0411

El cotejo de SRC-0405 a SRC-0410 sobre #411 produjo 108 referencias y 5.650 registros entrantes. El par SRC-0405 → SRC-0410 aparece por ambas vías y se cuenta una vez entre los 5.757 pares distintos. La adenda de SRC-0411 sobre #412 aporta 19 referencias y 33 citantes. W2296564582 → W326827024 ya constaba desde el citante. Los verificadores se ejecutan con los maestros de sus respectivos cortes. No se efectuaron adjudicaciones ni cambios de catálogo. [Seis fuentes de #411](replicacion/fase-1-roles/e05-citas-propias-405-410-20261227/README.md) · [Adenda de #412](replicacion/fase-1-roles/e05-citas-propias-411-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).

### 27-12-2026 UTC · E-05 · Dos decisiones del saldo fijo tras el cotejo documental

En el corte previo de 794 decisiones sobre 2.346 se localizaron 570 combinaciones de ruta, versión y licencia en 466 identidades del saldo. Las respuestas de las cuatro rutas seleccionadas fueron HTML (un 403 y tres 503). Se mantienen las cuatro P y se preservan sin consulta otras seis alternativas con antecedentes. Siete auditorías complementarias aportaron 545 observaciones de 544 identidades. La única superposición entre esas siete auditorías fue SRC-S-1035, en edición y custodia. Estos recuentos describen distintas revisiones del mismo saldo y no se suman.

En ese corte SRC-S-0234 figuraba como P con una propuesta condicionada. La doble lectura posterior del original (folios efectivos 45–61) sustenta E2 por falta de una estructura conceptual inspeccionable en el estudio empírico de participación política y electoral. El PDF permanece en custodia privada. Por otra parte, el cotejo de título normalizado, tres autores y año fundamenta D para W2408441917. Se conserva P en SRC-S-0910, también presente en la auditoría previa. El enlace por W2001082261 no acredita igualdad de ediciones ni permite transferir recibos.

Los expedientes individuales proyectan por separado 795 decisiones y 1.551 pendientes sobre los mismos maestros de #412, intactos en #413. Al combinar las adendas sobre #413 se conservan las 869 filas originales y se añaden en orden la E2, la P canónica y la D. El resultado es **796 decisiones y 1.550 pendientes**. Ambos verificadores se ejecutaron en modo individual y combinado. No hubo nuevas inclusiones ni cambios de catálogo.

[Rutas del saldo de 1.552](replicacion/fase-1-roles/e05-saldo1552-gestiones4-20261227/README.md) · [Auditorías de 544 identidades](replicacion/fase-1-roles/e05-auditorias-complementarias-544-20261227/README.md) · [E2 de SRC-S-0234](replicacion/fase-1-roles/e05-e2-src-s-0234-20261227/README.md) · [Duplicado de SRC-S-0910](replicacion/fase-1-roles/e05-alias-0910-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).

### 27-12-2026 UTC · E-05 · Reservas de citas y contraste de siete fuentes externas

Se reprodujeron el censo y su historial en el árbol de #413. Catorce inclusiones carecen de W propia inequívoca, dos conservan impedimentos previos y una tiene una página entrante parcial y lista saliente acreditada. La cola ejecutable está vacía. La adenda de F-0001 contrasta siete inclusiones externas sobre seis insumos de ese corte. No se realizaron consultas nuevas ni se modificó el hallazgo maestro.

[Censo de reservas](../registro-investigacion/replicacion/fase-1-roles/e05-censo-17-16-20261227/README.md) · [Contraste provisional de F-0001](../08-vacios-investigacion/f0001-contraste-411-412-20261227.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Cruce de citas y criba de contrapartes externas

Se reprodujeron 5.758 observaciones de seis inclusiones mediante 101 insumos de #412 y las proyecciones de #413. El par W4386508424 → W3040098638 aparece en las dos direcciones de captura. De los 5.757 pares distintos, 16 ya constaban y 5.741 son adicionales respecto de las fuentes contrastadas. En la adenda de SRC-0411 se identificó un par anterior entre 52, con 51 adicionales. Se conservaron por separado los indicios de edición y las identidades de las dos series.

La criba sobre las 5.548 W sin antecedente localizado en la primera serie reúne 98 directas condicionales, 2.282 posibles, 279 aparentemente ajenas, 2.825 reservas y 64 sin título. De las 98 directas, 88 cumplen el filtro inicial de DOI y año anterior a 2026 sin alerta de metadatos. Una de esas 88 conserva una coincidencia interna de título. Las categorías orientan el cotejo posterior, sin asignar D, E1, E2 ni I. Se ejecutaron los ocho controles negativos del cruce y cuatro de la adenda. Los recuentos históricos de 794 decisiones y 1.552 pendientes preceden a las dos decisiones de #414. El saldo actual se mantiene en 1.550 pendientes.

[Cruce de las seis inclusiones](replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/README.md) · [Adenda de SRC-0411](replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/adenda/README.md) · [Criba de 5.548 contrapartes](replicacion/fase-1-roles/e05-criba-citas-5548-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3).

### 27-12-2026 UTC · SESsION y reservas documentales de E-05

Sobre #416 se asignó SRC-0412 a la propuesta de SESsION. El README y el OWL conservan los bytes y la atribución CC BY 4.0 del commit `263f03fcbf27508b52798f0732d9d8a55415057d`. El examen estático no ejecutó la ontología. La implementación posterior no resuelve la P de W4285227395.

La verificación de W2522026380 usa el corte de #413. El texto de 2007 se conserva por separado de la edición de 2008. La auditoría histórica de 1.552 P/A distingue 288 ubicaciones de versiones enviadas y 20 de versiones aceptadas, correspondientes en conjunto a 264 identidades. Las filas 41 y 42 se vinculan por DOI a W1584612305 y mantienen la marca de coincidencia no estricta.

El apéndice reutiliza las 19 referencias y los 33 citantes de SRC-0411 sin volver a sumar los pares. Entre las 14 prioridades directas se separaron ocho candidatas y una reserva sin DOI tras revisar antecedentes. Para reproducir el control de solapamiento se usan la proyección de #413, las dos tablas de identidades de #416 y la cola histórica externa `queue63.csv` con SHA-256 `1cf32c66db4350d9e2a9f9d3aef845c1e332a646727aeff614d2bd34ef312dcd`. La cola y los originales privados no se duplican aquí.

[SESsION 1.0](../ref/pub/SRC-0412_SESsION-1.0-2024/ATRIBUCION.md) · [Reserva de versión](../registro-investigacion/replicacion/fase-1-roles/e05-reserva-version-W2522026380-20261227/README.md) · [Criba de SRC-0411](../registro-investigacion/replicacion/fase-1-roles/e05-criba-apendice-src0411-20261227/README.md) · [Ubicaciones de autor](../registro-investigacion/replicacion/fase-1-roles/e05-autor308-20261227/README.md)

### 27-12-2026 UTC · E-05 · Dos inclusiones parciales externas tras el cotejo de 96 claves

Las tres capturas reúnen 25, 8 y 63 claves disjuntas. De las 96, tres quedaron en reserva antes de consultar y 62 se detuvieron sin conservar los cuerpos. Las 31 identidades exactas dieron siete índices nulos, tres reservas de alcance y 21 notas. Doce notas recibieron prioridad de lectura. Se recuperaron cuatro originales editoriales, dos rutas terminaron sin original y otras seis gestiones carecieron de original. El doble cotejo ratificó dos inclusiones parciales y mantuvo diez P.

En SRC-0413 el índice del resumen difiere del texto impreso. La lectura se apoya en la versión editorial. En SRC-0414 el antecedente SMC de 2007 sigue sin recuperarse, por lo que no se presupone independencia conceptual. Los DOI proceden de las fichas editoriales. Los originales se conservan en custodia privada.

Los verificadores reproducen la propuesta sobre #415 y reconstruyen la criba histórica desde la versión enriquecida de #416. La asignación efectiva de SESsION como SRC-0412 en #417 permite incorporar las dos adendas a continuación. El catálogo pasa de 395 a 397 y el piloto de 872 a 874 filas, con 291 I globales. El corte fijo conserva 796 decisiones de 2.346 y 1.550 P/A. Las etiquetas condicionales de los expedientes describen el momento previo al alta.

[Síntesis de las 96 claves](../registro-investigacion/replicacion/fase-1-roles/e05-sintesis-capturas96-A12-20261227/README.md) · [Doce gestiones de lectura](../registro-investigacion/replicacion/fase-1-roles/e05-gestiones-A12-externas-20261227/README.md) · [Evidencia y adendas](../registro-investigacion/replicacion/fase-1-roles/e05-ronda-externa-2-20261227/README.md)

### 27-12-2026 UTC · E-05 · Inclusión parcial de la tesis OREA

Sobre #418 se añadió una sola fila al piloto y otra al catálogo. W3006834538 pertenece al conjunto fijo R6, mantiene P en la primera etapa y recibe I parcial en la segunda. El expediente de acceso OTRA conserva el corte previo de 1.552 pendientes y documenta 126 rutas de 122 claves. La recuperación de la tesis y su decisión científica corresponden a la misma obra. La decisión se contabiliza únicamente en la adenda OREA. No se redistribuyen los originales.

El control de OREA reproduce la nota definitiva de SRC-0412 en el catálogo de #417 y coteja las filas externas de #418. Los once insumos de la adenda de F-0001 se verificaron con el catálogo congelado de #415 y los registros de SRC-0413 a SRC-0415 en el candidato. El hallazgo maestro permanece intacto. Las nueve prioridades B conservan P, incluidas las dos con original recuperado.

[Tesis OREA](../registro-investigacion/replicacion/fase-1-roles/e05-orea-20261227/README.md) · [Auditoría de 126 rutas](../registro-investigacion/replicacion/fase-1-roles/e05-otra126-20261227/README.md) · [Nueve comparadores](../registro-investigacion/replicacion/fase-1-roles/e05-criba-b9-b2-20261227/README.md) · [Contraste provisional de F-0001](../08-vacios-investigacion/f0001-contraste-3-propuestas-20261227.md)

### 27-12-2026 UTC · E-05 · Citas propias de SRC-0413, SRC-0414 y SRC-0415

El control sobre #418 distinguió las dos menciones previas como citantes de SRC-0406 de las consultas propias de ambas obras. Ward y Henderson-Sellers aportan 33 referencias y ocho citantes. Zhang aporta 27 referencias y 17 citantes. Sobre #419, la tesis OREA se identificó por W, título, autor, año y versión institucional sin DOI. Su lista contiene 78 referencias, entre ellas W2039048406, que ya la registraba como citante. La consulta entrante de OREA devolvió cero resultados en OpenAlex hasta el 12 de diciembre de 2026. El capítulo relacionado W1666452064 permanece separado.

Las seis consultas bibliográficas devolvieron HTTP 200 al primer intento. Cada página entrante agotó el total declarado con cursor final nulo. El cotejo de las dos capturas evita sumar dos veces las 289 inclusiones de partida. Las proyecciones públicas y las respuestas saneadas en custodia separada reprodujeron los mismos pares. El piloto mantiene 875 filas, el catálogo 398 fuentes y el saldo fijo 1.538 P y 11 A.

[Ward y Henderson-Sellers y Zhang](../registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-413-414-20261227/README.md) · [Tesis OREA](../registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-415-20261227/README.md) · [Conciliación de ambos cortes](../registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-415-20261227/conciliar.py)

### 27-12-2026 UTC · #119 · Función de las fuentes documentales

El cotejo estático del cuarto entregable de #119 reprodujo las 60 rutas preservadas por #400 y #405 y los cinco documentos de control del corte #419. Las licencias de SPIFFE y SPIRE coinciden byte por byte, de modo que hay 59 contenidos distintos. Se verificaron cuatro vínculos documentales sin ejecutar las tecnologías.

CloudEvents, OpenFeature y OpenFGA conservan 9 C, 7 ND y 2 NA. OPA, SPIFFE/SPIRE y Keycloak conservan 8 C y 10 ND. El registro no modifica las matrices ni incorpora fuentes nuevas. Quedan pendientes la evaluación de conformidad y el contraste de H-11.

[Alcance](../registro-investigacion/replicacion/119-tipologia-60-20261227/README.md) · [Registro de 60 artefactos](../registro-investigacion/replicacion/119-tipologia-60-20261227/ledger-60.csv) · [Vínculos](../registro-investigacion/replicacion/119-tipologia-60-20261227/vinculos.csv)

### 27-12-2026 UTC · E-05 · Cobertura del índice por pregunta

El cotejo de 26 insumos de Git y de las adendas de #402, #406, #411, #412, #418 y #419 reprodujo las 14 fichas que distinguen los pilotos de #400 y #422. SRC-0398 a SRC-0401 y SRC-0412 son complementos documentales fuera de E-05. La adenda conserva los dictámenes anteriores y las 797 decisiones de la cohorte fija de 2.346 obras.

[Alcance](../registro-investigacion/replicacion/fase-1-roles/e05-indice-rq-delta14-422-20261227/README.md) · [Índice de las 14 inclusiones](../registro-investigacion/replicacion/fase-1-roles/e05-indice-rq-delta14-422-20261227/delta-14.csv)

### 27-12-2026 UTC · E-05 · Referencias de SRC-0413 a SRC-0415

Las 163 relaciones de #421 corresponden a 160 contrapartes distintas. El cotejo recuperó 25 títulos de citantes y 29 de metadatos previos. W2039048406 se apartó por antecedente. Las 105 claves del plan coinciden con las de los cinco recibos de metadatos. De las 103 fichas devueltas, 80 permiten situar la publicación dentro del corte y 23 carecen de precisión declarada.

La petición única de resúmenes de las 12 prioridades recibió HTTP 200 y se detuvo por un control de alcance del lote. No se conservó el cuerpo. Se desconoce qué activó el control, cuántas fichas se devolvieron y si contenían resúmenes. No se atribuye la alerta a ninguna obra ni se infiere saturación.

[Cotejo de 160 contrapartes](../registro-investigacion/replicacion/fase-1-roles/e05-citas3-novedad160-20261227/README.md) · [Metadatos de 105 referencias](../registro-investigacion/replicacion/fase-1-roles/e05-metadatos105-20261227/README.md) · [Reserva del lote de 12](../registro-investigacion/replicacion/fase-1-roles/e05-reserva12-20261227/README.md)

### 27-12-2026 UTC · E-05 · Balance parcial de la ronda

El cotejo sobre #424 mantuvo las 36 referencias posibles y las 44 aparentemente ajenas. Entre ellas hay 14 comparadores sin promoción. Las otras 66 se distribuyen en 22 posibles, 43 aparentemente ajenas y una posible con indicios de identidad pendientes. La revisión separada de 43 ubicaciones de OTRA126 conservó las 42 claves en P. No se incorporaron originales ni se emitieron dictámenes.

[Nota metodológica](../registro-investigacion/replicacion/fase-1-roles/ronda-cobertura-parcial-no-saturacion.md) · [Cotejo de 80 referencias](../registro-investigacion/replicacion/fase-1-roles/e05-segundo-cotejo80-20261227/README.md) · [Reservas de licencia](../registro-investigacion/replicacion/fase-1-roles/e05-reservas-licencia43-20261227/README.md)

### 27-12-2026 UTC · [#275](https://github.com/xiidigital/PartyRole-Spec/issues/275) · Cotejo de antecedentes de acceso

Se verificó el [expediente de ResearchGate](../registro-investigacion/replicacion/fase-1-roles/e05-275-dos-controles-20261227/README.md) contra #424 y se contrastaron [dos resultados de Bolonia](../registro-investigacion/replicacion/fase-1-roles/e05-275-cotejo-institucional-20261227.md) con DOC-02 y DOC-03 de A58. La dirección de las actas coincide con el intento institucional previo. La ficha CRIS difiere de la ruta de autor fallida y no acredita por sí sola un original. No se solicitaron PDF ni se emitieron dictámenes. Piloto y catálogo intactos.

### 27-12-2026 UTC · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · F-0001 provisional

César Benjamín · Abierta. [PRO y PSO](../08-vacios-investigacion/f0001-spar-20261227/README.md) aportan dos originales complementarios (SRC-0416 y SRC-0417, catálogo de 400 fuentes). El portador único por situación y el evento de adquisición de estado no determinan continuidad tras una baja. Queda contrastar rectificación y reingreso con evidencia de identidad. Sin cambios en E-05.

### 27-12-2026 UTC · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · F-0001 provisional

César Benjamín · Abierta. [TVC 1.1.1](../08-vacios-investigacion/f0001-tvc-20261227/README.md) aporta el dominio de la relación de valor y dos reglas temporales condicionadas. SRC-0418 eleva el catálogo a 401 sin alterar E-05. Las importaciones carecen de versión fijada. Queda por distinguir rectificación y nueva asignación tras una baja.

### 27-12-2026 UTC · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · Borrador pendiente de cobertura parcial

César Benjamín · [Propuesta de entrega parcial de roles](propuesta-corte-parcial-131.md) pendiente de admitir o diferir en la próxima revisión. Se conserva SRC-0419 como complemento de reporte, fuera de E-05. Se verificaron la licencia de las listas PRISMA 2020 y el ítem 16a del PDF. Sin nuevas adjudicaciones ni reaperturas.

### 27-12-2026 · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · Cobertura parcial v1

César Benjamín [aprobó](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8114557051) la entrega parcial y la continuación exploratoria a la 01:08 de Ciudad de México. [Inventario v1](corte-parcial-v1/README.md). La compilación sobre #429 concilia las 2346 claves, las razones de las 1549 pendientes y el cruce de las 292 I por sentido. Sin nuevas solicitudes bibliográficas ni adjudicaciones. Queda documentar por separado el contraste RQ-04 y su sensibilidad. Fase 1 en curso, sin saturación acreditada.

### 27-12-2026 · RQ-04 · Contraste exploratorio del [corte parcial v1](corte-parcial-v1/README.md)

Se aplicó el [diseño acotado](../registro-investigacion/replicacion/fase-1-roles/rq04-instancias-sensibilidad-20261227/diseno.md) a doce I existentes y tres complementos documentales. Los [nueve escenarios](../registro-investigacion/replicacion/fase-1-roles/rq04-instancias-sensibilidad-20261227/sensibilidad.csv) y las [retiradas por familia](../registro-investigacion/replicacion/fase-1-roles/rq04-instancias-sensibilidad-20261227/retiros.csv) distinguen el índice local de SRC-0413 del intervalo explícito de SRC-0297 y SRC-0416. El [análisis](../registro-investigacion/replicacion/fase-1-roles/rq04-instancias-sensibilidad-20261227/README.md) deja abiertos el caso de intervalo idéntico, la rectificación y el reingreso. Se conservan las decisiones de selección y F-0001. Continúa la Fase 1 en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), sin inferir saturación.

### 27-12-2026 · Adenda de trazabilidad del [corte parcial v1](corte-parcial-v1/README.md)

César Benjamín · Se reprodujo el [cruce de 218 inclusiones](../registro-investigacion/replicacion/fase-1-roles/e05-rq218-trazas-20261227/README.md) con los [84 insumos de #430](../registro-investigacion/replicacion/fase-1-roles/e05-rq218-trazas-20261227/manifest.json) sobre la base de #431. Se verificó la separación de las otras 60 y 14 inclusiones y se rechazaron 13 mutaciones. Las [60 referencias localizadas](../registro-investigacion/replicacion/fase-1-roles/e05-rq218-trazas-20261227/pasajes.md) corresponden a 54 pares de clave y pregunta en 41 inclusiones. Se preservan versiones y límites sin agregar dictámenes ni inferir saturación. Siguen abiertos [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3).

### 27-12-2026 · RQ-04 · Sensibilidad al contexto y a la unidad contada

César Benjamín · Sobre #432 se verificaron las [cuatro variantes históricas](../registro-investigacion/replicacion/fase-1-roles/rq04-peticiones-432-20261227/variacion.csv) y las retiradas del [panel reciente](../registro-investigacion/replicacion/fase-1-roles/rq04-controles74/contraste.csv), con seis y diez controles negativos respectivamente. El [resultado conjunto](../registro-investigacion/replicacion/fase-1-roles/rq04-contrastes-432-20261227.md) distingue función, asignación y vigencia sin agregar recuentos de familias ni modificar #431, E-05 o F-0001. Siguen abiertos [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3).

### 27-12-2026 · RQ-04 · Sensibilidad de la prueba de vigencia

César Benjamín · Se verificaron dos bloques disjuntos de 66 claves sobre #433, con una reserva por fuente compartida en A. Pasaron once controles negativos en A y diez en B. La [síntesis](../registro-investigacion/replicacion/fase-1-roles/rq04-vigencia-433-20261227.md) mantiene separadas las variantes de ejercicio y tenencia y la reserva de identidad de W7138911676. Continúan abiertos [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) sin modificar E-05 ni F-0001.


### 27-12-2026 UTC · E-05 · Cotejo textual de JaCaMo+ AAMAS 2015

La segunda lectura confirmó los bytes del PDF aportado (577.404 bytes; SHA-256 `7b096a3a77e1c5bfdc3187f97551a69d88493b37d64a0236f5a87214da17f6a5`). W2268617385 pasa a I parcial de etapa 2 y mantiene P en etapa 1. El texto relaciona la ejecución de un rol con poderes sociales y con compromisos dirigidos; no define identidad persistente de la asignación Party–Role, continuidad, autoridad jurídica, mandato o ejercicio real. W2250713304 conserva D; W7124158316 conserva P sin traslado de DOI ni dictamen; El original no se publica por falta de licencia de redistribución acreditada. El piloto queda en 875 filas y 293 I, la cohorte fija en 798/2.346 y 1.548 P/A, y el catálogo en 403 fuentes. No hay cambio de citas ni declaración de saturación. [Expediente y verificador](replicacion/fase-1-roles/e05-jacamo-plus-texto-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 28-12-2026 UTC · E-05 · Custodia de W3013986085

César Benjamín · Recuperé por Library el paquete ya conservado de arXiv 2003.13806v3 (ZIP 240.513 B; SHA-256 `8a2e089e67b5c26b2138f35c3f9c98ccfcee50100d05d81c2e736eba70fd11b2`); verifiqué PDF de 18 páginas (267.330 B; SHA-256 `296808c80e134149d73d36751fc162954ebf5cee9378f4aea643be800954ba70`) y el sidecar de atribución. La ficha versionada oficial enlaza CC BY 4.0 para v3. Se preserva el PDF sin cambios en `ref/pub/` con atribución; la licencia no se extiende al capítulo Springer ni afirma equivalencia editorial. El cotejo científico existente queda intacto: I parcial comparativa no independiente, sin identidad persistente, autoridad o ejecución acreditadas. [Expediente](replicacion/fase-1-roles/e05-w301-custodia-arxiv-v3-20261228/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


### 28-12-2026 UTC · PR-10 / #29 · Ensayo discriminante OFBiz C1/C2 · PR #462

César Benjamín · Se preserva el ensayo ya ejecutado, sin repetir llamadas ni modificar fixture o volúmenes. C1: una actualización ordinaria cambió `thruDate` manteniendo el `fromDate` original; el servicio específico posterior con `fromDate=2025-01-05` dejó dos filas con inicios `2025-01-05` y `2025-01-10`, ambas con fin `2025-02-15`. Las fechas eran históricas respecto del reloj del runtime y el resultado se limita a estas llamadas; no establece una regla general sobre claves primarias. C2: con los mismos P/O/R y tipo, dos intervalos disjuntos dieron 1/0/1 y uno continuo 1/1/1 en los mismos puntos; las lecturas después del reinicio coincidieron. Las identidades y relaciones son sintéticas, sin asignación real observada. El registro del 26-XII sobre aprovisionamiento bloqueado se conserva como antecedente histórico y no se reescribió. El expediente y sus trazas no se volvieron a ejecutar; la cobertura integrada permanece 0/6, sin cambio E-05 y con #29 abierto. [Expediente](replicacion/29-ofbiz-c1c2-discriminante-20261228/README.md) · [PR #462, pendiente de revisión exacta](https://github.com/xiidigital/PartyRole-Spec/pull/462) · [coordinación de #76, comentario 8147798927](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8147798927).

### 28-12-2026 UTC · [#119](https://github.com/xiidigital/PartyRole-Spec/issues/119) · Esquemas vLEI

Se contrastaron estáticamente tres JSON Schema v1.0.0 del commit fijado de GLEIF-IT/vLEI-schema y su LICENSE Apache-2.0. Coincidieron sus SHA de blob Git y SHA-256; el verificador Draft 7 aceptó cuatro instancias sintéticas y rechazó dos controles negativos. La autorización representada es para emitir ECR, no un mandato de acto; `dt` es emisión y no fecha efectiva de adscripción. No se validaron credenciales criptográficas ni se ejecutaron productos. El complemento no altera comparadores, E-05 o matrices H-11; revisión exacta pendiente. [Expediente](replicacion/119-contraste-vlei-schemas-20261228/README.md).

Al corregir el P1 de custodia de #463, se trasladaron sin cambios los tres esquemas originales a `ref/pub/SRC-0448`–`SRC-0450`; el expediente mantiene una sola copia de LICENSE. Se actualizan manifiesto, verificador y catálogo de fuentes (430→433), sin cambiar los seis comparadores base, las 36 celdas H-11 ni E-05. La nueva revisión exacta del head corregido queda pendiente.

### 30-12-2026 · E-05 · Lote dirigido sin nuevas consultas
Sobre el predecesor acumulado #469 se verificaron por clave literal las 39 identidades de #131, comentarios 8206666652 y 8207152245: las 39 identidades del lote siguen sin fila previa en el predecesor y no intersecan las 35 gestiones administrativas de #459. Las cinco claves ya dispuestas en #468/#469 se encuentran en el predecesor y se excluyen del delta de 39. Se preparan 23 disposiciones y se dejan 16 propuestas de I en P. No se consultaron fuentes externas ni se agregaron originales. El destino de W7124141022 es W2214661414 P; se agrega solo una fila retenida P para satisfacer el enlace directo de D. SRC-S-0358 se mantiene P porque la nueva lectura delimita estructura propia de identidad comunitaria y no satisface claramente E2. No se cambia catálogo, semántica ni saldo. [Expediente y verificador](replicacion/fase-1-roles/e05-lote-23-sin-catalogo-20261230/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-30 (CDMX) · E-05 · tres I parciales con fuentes abiertas exactas
[Expediente](replicacion/fase-1-roles/e05-i-parciales-licencia-20261230/README.md): sobre el predecesor acumulado #470, añadí tres propuestas I parciales de etapa 2 para W7150830168, W4380086090 y W4406802503; etapa 1 permanece P. La identidad y pertinencia se apoyan en dos cotejos concordantes informados en #131/8206666652. Verifiqué manifestación, DOI, licencia, bytes y SHA-256; el artículo de IEEE Access conserva solo pp. físicas 2–28 del VTT y excluye su cubierta. La discrepancia 2024/2025 en la cita OJS de Informatica queda explícita. Se reservaron SRC-0455–0457 en #76/8208680029. Trece propuestas del grupo original de 16 permanecen P por puertas no resueltas; SRC-S-0358, SRC-S-1103 y SRC-S-1108 tampoco cambian. Sin nuevas consultas de citas, sin modificación de recibos y sin decisión integrada. La propuesta requiere revisión exacta y conciliación después de #460–#470. Proyección acumulada: 846/2.346 decisiones, 1.500 P/A, 319 I globales, 930 filas piloto y 438 fuentes; no integrada. La fase 1 permanece abierta.

## E-05 · Conciliación administrativa del saldo 1.531 · 27-12-2026 CDMX

[Expediente](replicacion/fase-1-roles/e05-conciliacion-administrativa-saldo1531-20261228/README.md): Sobre #458 y la proyección #447 actualizada por tres I, concilié 35 claves únicas previamente sin cierre administrativo heredado: 10 rutas literales con impedimento/no reconsulta y 25 gestiones sin URL solicitada literalmente acreditada. De 1.135 NO_CIERRE_ACCESO, 142 reservas no exportadas, 351 de 993 restantes con antecedentes, 35 positivos; otras 958 no certifican cierre nuevo. Proyección administrativa aditiva: 360 heredados +35 (10 rutas/25 gestiones) =395, 1.100 sin esta conciliación, 25 otros límites y 11 A. No nuevas solicitudes ni resolución científica; 815/2.346 definitivas, 1.531 P/A, 314 I globales, 430 fuentes, 898 piloto, 297/314 recibos y 298/314 listas. Fase abierta.

## RM-ODP · Fundamentos y arquitectura · 27-12-2026 CDMX

[Expediente](replicacion/fase-1-roles/contraste-normativo-rm-odp-x902-x903-20261228/README.md): X.902 (10/2009, ISO/IEC 10746-2:2010) y X.903 (10/2009; fichas ISO :2009, encabezado PDF :2010) son antecedentes normativos de X.911/X.906: separan objeto persistente, rol, relación contextual, establecimiento/terminación y correspondencias de vistas. No resuelven por sí solos identidad de adscripción ni acreditan mandato, ejercicio o H-11. Catálogo +2 complementarias (430); 815/2.346 decisiones fijas, 1.531 P/A, 314 I globales, 898 piloto, 297/314 recibos y 298/314 listas, sin cambios de selección. Fase abierta.

## 2026-12-27 (CDMX) · Actualización del corte parcial

[Expediente](corte-parcial-v2/README.md): Actualización aditiva #430→#456: 24 dictámenes posteriores, 18 fijos (16 I y 2 E1), 6 I externas. 815/2.346 definitivas fijas (34,74 %), 1.531 P/A, 314 I globales, 428 fuentes, 898 filas piloto, 297/314 recibos y 298/314 listas. Matriz de 22 mecanismos, cuatro negativos y 2 normas complementarias separadas. Fase abierta; no saturación ni revisión exhaustiva. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Contraste UML y frontera de #455

[Norma](replicacion/fase-1-roles/contraste-normativo-itu-x906-20261228/README.md) · [Frontera](replicacion/fase-1-roles/e05-frontera-455-13-20261228/README.md): X.906 (10/2014) idéntica ISO/IEC 19793:2015, representación UML de X.911, referencia 5 SRC-0217, ejemplo informativo distingue pedido, delegación, entrega y confirmación; no H-11 ni identidad de episodio. Frontera #455: 21 contrapartes, 8 históricos, 13 títulos exactos, tres reservas, dos RFC, dos prioridades, seis otras; cuatro gestiones P, una copia autoral privada. Si se integra: catálogo 428, piloto898, 314 I globales, 297/314 recibos y 298/314 listas, 815/2.346 fijas y 1.531 P/A intactas, fase abierta. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Contraste normativo, citas y seis gestiones

[Norma](replicacion/fase-1-roles/contraste-normativo-itu-x911-20261228/README.md) · [Citas](replicacion/fase-1-roles/e05-citas-propias-w4407248674-20261228/README.md) · [Gestiones](replicacion/fase-1-roles/e05-gestiones-seis-454-20261228/README.md): Contraste primario ITU-T X.911 (09/2014) idéntica ISO/IEC 15414:2015, seis ejes conceptuales, antecedente de W440 y SRC-0217, fuente complementaria fuera E-05; citas propias W440 (17 salientes y cuatro citantes terminales, 21 pares, uno histórico, cero P/A en cruce); seis gestiones posteriores conservan P, diez prioridades secundarias sin gestión. Si se integra: catálogo 427, 297/314 recibos y 298/314 listas; 815/2.346 definitivas fijas, 1.531 P/A y 314 I globales intactas, Fase 1 abierta. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Segunda lectura titular de frontera #452

[Expediente](replicacion/fase-1-roles/e05-segunda-lectura-frontera-452-20261228/README.md): Segunda criba de 979 posibles; unión de 27 prioridades, 11 gestiones, una I parcial externa W4407248674 en manifestación de conferencia delimitada y diez P. Dos originales en privado, sin extrapolar VOR, ODP-EL atribuido al estándar. Si se integra: 314 I globales, 898 filas piloto, 426 fuentes, 815/2.346 definitivas fijas (34,74 %), 1.531 P/A, 296/314 recibos y 297/314 listas; fase abierta. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Citas propias de #452

[Expediente](replicacion/fase-1-roles/e05-citas-propias-dos-452-20261228/README.md): Dos listas, dos recibos entrantes terminales, 42 salientes, un citante, 43 pares; dos coincidencias exactas en subconjunto de 25.846 y un P fijo W2071644147 con cierre histórico, no reabrir. Si se integra: 296/313 recibos y 297/313 listas; sin cambio de 815/2.346 ni 1.531 P/A, Fase 1 abierta. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Frontera de citas de #451

[Expediente](replicacion/fase-1-roles/e05-frontera-451-1573-20261228/README.md): 1.573 contrapartes fuera del subconjunto histórico y exclusiones explícitas, 1.572 metadatos mínimos, cuatro prioridades titulares; dos I parciales externas con doble lectura y custodia privada y dos P. Sin reintento ni ampliación de cohorte. Si se integra: 313 I globales, 897 filas piloto, 425 fuentes; 815/2.346 definitivas (34,74 %), 1.531 P/A. Recibos/listas propias 294/313 y 295/313 hasta nuevas capturas; Fase 1 abierta, sin prueba de saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


## 2026-12-27 (CDMX) · Citas propias W2799899844

[Expediente](replicacion/fase-1-roles/e05-citas-propias-w2799899844-20261228/README.md): 17 solicitudes en cuota gratuita, 154 salientes, 1.478 citantes en 15 páginas, 1.632 pares, cinco coincidencias históricas. Cruce 25 P de 1.531 pendientes con restricciones históricas. Cobertura propuesta 294/311 y 295/311, sin cambio de 815 definitivas ni maestros. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · W2799899844, contraste de organización multiagente

[Expediente](replicacion/fase-1-roles/e05-w2799899844-20261228/README.md): cruce de #449 con saldo fijo, tres P, dos no reabiertas y una copia de autor por ruta distinta. Doble lectura §V-F pp.13–15, I parcial secundaria, original privado. 815/2.346 si se integra; sin saturación ni cambio de aristas. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Citas propias de #448

[Expediente](replicacion/fase-1-roles/e05-citas-propias-dos-448-20261228/README.md): cinco solicitudes cuota gratuita para dos IDs exactos, 59 salientes y 16 entrantes, 75 pares distintos y cuatro coincidencias. Cobertura propuesta 293/310 recibos y 294/310 listas; 17/16 reservas históricas sin reintento. 814 decisiones fijas, sin cambios de maestros. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Resultados textuales y administrativos de 17 gestiones

[Expediente](replicacion/fase-1-roles/e05-resultados-17-dos-fijas-20261228/README.md): dos I fijas por doble lectura, W4389000967 (custodia histórica, copia de taller) y W2282664606 (coautor, DOI impreso). 15 P, incluidas dos reservas de manifestación y vías terminales; no repetir. Se registra el antecedente omitido corregido en #447. Si se integra: 814 definitivas/1.532 pendientes, 310 I globales. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Conciliación de 1.534 pendientes y antecedentes

[Expediente](replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/README.md): 1.549 menos 15 dictámenes integrados (13 I, 2 E1) verificados en piloto #445. Cruce de 22 registros: 940 referencias, 785 claves; W2145548735 HTTP403/no reintento y W1512603003/W4389000967 custodia previa, entre otros. 17 claves iniciales no operativas; 1.523 P, 11 A. No nuevas consultas en este cruce ni cambio de decisiones. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Citas propias de #445

[Expediente](replicacion/fase-1-roles/e05-citas-propias-tres-445-20261228/README.md): 201 referencias, 56 citantes, 257 pares distintos y cinco coincidencias exactas en 23.896 pares históricos cotejados. Tres W nuevas, seis capturas documentales completas, cuota gratuita verificada; captura privada y proyección mínima sin credencial. Cobertura propuesta 291/308 y 292/308. 812 decisiones fijas; no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · Tres inclusiones parciales y una reserva E-05

[Expediente](replicacion/fase-1-roles/e05-compromisos-dos-fijos-20261228/README.md): W2908020756 (tesis, entidades y roles explícitos) y W3013986085 (agrupación y asignación contextual, no aporte independiente de W3138187926), ambas fijas; W2139056146 externa (compromiso, asignación/delegación), W2795096336 P externa. Cuatro originales cotejados, custodia con derechos delimitados. De integrarse: 812 definitivas, 1.534 pendientes; 308 I globales; no se alteran recibos, maestro de aristas ni protocolo. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · E-05 · Citas propias de #443

Consulta dirigida de dos W nuevas I externas con cuota gratuita, ambas listas y recibos terminales completos. [Expediente](replicacion/fase-1-roles/e05-citas-propias-dos-443-20261228/README.md) verifica 44 referencias, 78 citantes, 122 pares distintos y dos coincidencias históricas exactas; no sumar éstas de nuevo ni afirmar novedad global de las restantes. Cobertura propuesta 288/305 entradas, 289/305 listas; selección fija 810/2.346 y 1.536 P/A, 305 I globales. Sin maestro de aristas ni cierre de Fase 1. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## 2026-12-27 (CDMX) · E-05 · Dos contrapartes externas de #442

A partir de las 28 directas, recuperé copias completas autorales de Collins y Ye/Zhang/Sutanto por vías primarias, con doble lectura acotada. [Expediente](replicacion/fase-1-roles/e05-dos-contrapartes-externas-20261228/README.md): dos I parciales externas propuestas, dos fichas SRC-0433/0434, cinco negativos y manifiesto exacto. Preservo versiones, límites conceptuales y originales restringidos fuera de Git. No se añaden identidades al universo fijo; 810/2.346, 1.536 P/A. Si se integra, 305 I globales y citas aún 286/287. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Sin saturación ni cierre de fase.

## 2026-12-27 · E-05 · 1.190 contrapartes #439 y 28 prioridades

Del lote de citas propio de #439, 1.190 W no localizadas en el alcance histórico cotejado. Consulté 12 lotes exactos de metadatos: 1.176 devueltas, 14 ausentes del corpus core; cuatro bloques de 294 asignaron provisionalmente 28 directas, 645 posibles, 119 reservas y 384 ajenas (no E1). De las 28 directas, 16 resúmenes indexados y 12 nulos; cuatro cotejos acotados y huellas verificadas en [expediente](replicacion/fase-1-roles/e05-criba-contrapartes-439-1190-20261227/README.md). Sin resúmenes protegidos en Git, sin consulta temática o reintentos, sin crear nuevas decisiones en piloto. #441 conserva 810/2.346 y 1.536 P/A, 303 I. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). No saturación, Fase 1 abierta.

## 2026-12-27 · E-05 · W83426704 y citas propias OBAA++

Dos frentes independientes sobre #440: [copia autoral W83426704](replicacion/fase-1-roles/e05-w83426704-20261227/README.md) íntegra, doble lectura concordante y propuesta E1 por objeto temático (no falta de acceso); [citas propias W7124211771](replicacion/fase-1-roles/e05-citas-propias-obaapp-20261227/README.md) autenticadas dentro de cuota gratuita, 8 salientes y cero citantes terminales a fecha de corte, un par histórico exacto. Verificadores y siete controles negativos entre ambos expedientes. Proyección condicionada a revisión: 810/2.346 definitivas, 1.536 P/A, 303 I, 286 recibos y 287 listas; no maestro de aristas, sin PDF restringido ni ampliación de cohorte fija. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Fase 1 abierta.

## 2026-12-27 · E-05 · OBAA++ W7124211771

Sobre los datos de #438 preservados en #439, recuperé la copia autoral pública de Case y DeLoach mediante ruta KSU distinta de las actas fallidas; doble lectura concordante. El [expediente](replicacion/fase-1-roles/e05-obaapp-w7124211771-20261227/README.md) delimita la participación simultánea en grupos y la persona de software por contexto, sin inferencia jurídica, identidad persistente ni equivalencia editorial. Propone una I parcial de etapa 2, P etapa 1 y SRC-0431; prueba exacta de adiciones y cinco negativos, incluidos cambios de ambas tablas históricas del candidato, sin incorporar el original restringido. Si se integra, 809 definitivas de 2.346, 1.537 P/A; citas de #439 siguen 285 y 286. [#275](https://github.com/xiidigital/PartyRole-Spec/issues/275). Fase 1 abierta.

## 2026-12-27 · E-05 · Citas propias de diez I

Captura autenticada de OpenAlex, con cuota gratuita comprobada, para diez I de #435/#436 sobre corte #438. Verifiqué 27 respuestas (10 listas y 17 páginas entrantes con total y cursor terminal), 554 referencias, 863 citantes, 1.417 pares distintos. El [expediente](replicacion/fase-1-roles/e05-citas-propias-diez-nuevas-20261227/README.md) coteja 14 insumos Git exactos: 13 pares previos y 1.404 no localizados en ese subconjunto; no se suman éstos como novedad global. Segundo cotejo independiente de listas y terminalidad, tres controles negativos. Cobertura proyectada al corte 302 I: 285 recibos y 286 listas, sin confundir listas impresas. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8131236577). No nuevos dictámenes, sin cambios de catálogo o piloto, Fase 1 abierta.

## 2026-12-27 · E-05 · Diez listas impresas y contraste histórico

Sobre la base integrada #437 (`2679a9af8016ebfc7043cd96bec7af5c5638cd90`) cotejé 903 entradas de diez listas impresas (94 + 288 + 521, excluidos dos controles entrantes). El [expediente y verificador](replicacion/fase-1-roles/e05-referencias-impresas-diez-20261227/README.md) distinguen la posición local impresa de los ordinales del índice y verifican siete observaciones dirigidas históricas en R6/G3 que no se recuentan; cuatro destinos constan por W/DOI en el cruce R6, sin el par dirigido correspondiente en sus 1.497 filas. Las otras entradas no acreditan aristas nuevas. No hay nuevas altas de dictámenes, aristas o recibos; se conservan el piloto y el catálogo. [Resultado publicado en #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8129617555). Fase 1 abierta, sin saturación.

## 2026-12-27 · E-05 · diez cotejos textuales y límites de versión

Sobre la base integrada #435 se cotejaron diez identidades fijas del saldo con lecturas independientes concordantes (tres para SRC-007 y dos para las demás). Se proponen nueve I parciales y una E1 de etapa 2; las diez conservan P en etapa 1. La identidad SRC-007 de Seabright–Kurke se vincula a W1997077913 por ancla histórica y se distingue de SRC-0007. Tuomela conserva la clave SRC-S-1071, vinculada a W4213418540 por el registro existente. La propuesta proyecta 808 decisiones definitivas, 1.538 P/A, 885 filas de piloto, 302 I, 47 E1 y 413 fuentes, con el denominador fijo en 2.346. No se distribuyen PDF ni texto de abstract. La nota de Dranseika SRC-S-0707 conserva P/P y registra solo la huella del PDF, sin nueva fila ni adjudicación. No se añaden recibos ni se recalcula su cobertura; no hay cambio de criterio, E-06/E-08 o fase. [Expediente y verificador](replicacion/fase-1-roles/e05-diez-cotejos-textuales-20261227/README.md). La propuesta queda sujeta a revisión exacta.


## 2026-12-26 · F-0001 · contraste de las 139 I residuales

Sobre main `3e471356f3840765fb40b3f8fbabc4f1097e3ae8` cotejé las claves I posteriores a PR-04 que no estaban en la adenda #354. La partición es 198 I actuales = 7 del corte PR-04 + 52 de #354 + 139 residuales únicas, sin solapamientos. Verifiqué 139 anclas físicas hacia `piloto.csv` y 139 notas de etapa 2 presentes; las fechas de las filas son 1 (13-dic), 23 (20-dic), 45 (22-dic), 7 (23-dic) y 63 (24-dic). La síntesis agrupa mecanismos de unidad, asignación/norma, capacidad/participación y correspondencia/versiones, con contraejemplos y límites. Reutiliza los expedientes integrados; no incorpora nuevas lecturas o accesos, nuevas decisiones ni binarios. La adenda deja F-0001 provisional y no modifica piloto o catálogo.

## 2026-12-26 · E-05 · auditoría de las doce A activas

Sobre la base integrada f2e7396f408e0b21a9d317415b1c2c944e007bcf concilié las doce filas A del piloto contra el cierre histórico de fase 0, el expediente de ambigüedades, los pases y los registros existentes de #79 y #131. La segunda lectura de la copia privada exacta de Trubina confirma un contraste parcial entre contexto urbano, potencialidad y elección de roles en pp. 112–114; no documenta asignación ni ejercicio. Se propone corregir su fila P/A a P/I parcial. Las otras once permanecen A porque el cuerpo exacto o la edición objetivo no está cotejado. No se hicieron consultas ni descargas, no se publicó el original y no se atribuyeron licencias de redistribución. El candidato conserva 727 filas y proyecta 676/2.346 decisiones definitivas, 1.670 pendientes, 198 I y 11 A. La cobertura base de recibos 178/197 se mantiene como corte observado; la nueva I no tiene recibo terminal propio archivado. La [auditoría](replicacion/fase-1-roles/auditoria-12-a-activas-20261226/README.md) y el [verificador](replicacion/fase-1-roles/auditoria-12-a-activas-20261226/verificar.py) preservan la diferencia entre evidencia, decisión y gestión de acceso. La fase 1 sigue abierta.

## 2026-12-26 · PR-03 · conciliación acumulativa de salientes

Desde `main` `b2e7535e970692037967926ed1afe8dd5358e745` se añadió `02-bibliografia/conciliacion-salientes-pr03-20261226.md`, una conciliación documental de las 15 menciones y 14 obras delimitadas por el corte histórico de #207. La tabla conserva las claves M/O y separa ocho obras A, dos B, dos C y dos D; el control incluido devuelve 8/8, 2/2, 2/2, 2/3 y total 14/15. Se precisó que ONLY/PARTHOOD en Barton aplica a disposiciones de una sola vía, no a la identidad universal de parties, roles o asignaciones; los pasajes M03/M15 quedan exploratorios frente a una copia local reproducible y sus huellas posteriores no acreditan la primera lectura. No se amplió el rastreo ni se alteraron #207, E-05, el piloto, fuentes o decisiones. La revisión exacta inicial de #349 señaló que faltaban enlaces en `STATUS.md` y esta bitácora; se corrigieron ambos registros y el índice en el head `b38dc1de8c2fa45e7f4106adae7bb3d68c155cf9`. #349 pasó la revisión exacta limpia y se integró en `main` `5a12ad6571f9b8c6ed0ce805168c095a65fb5436`, árbol `b49c061cd53776f348d66faae7fc09b1b64ca61d`. #3 y F-0001 permanecen abiertos.

## 2026-12-26 · ADMIN · 56 gestiones de acceso integradas en #348

El PR #348 se integró en `main` `b2e7535e970692037967926ed1afe8dd5358e745` tras revisión exacta limpia. El paquete contiene 56 gestiones documentales terminales delimitadas (22 NO_ASIGNABLE y 34 OTRAS), todas con P científico; excluye SRC-S-0801 porque la ruta de 2012 no acredita la obra de 1978. La categoría ADMIN acumulada pasa de 322 a 378. No cambia la selección: 675/2.346 definitivas y 1.671 pendientes. El saldo de trabajo es 828 MATRIZ, 285 NO_ASIGNABLE, 378 ADMIN, 118 OTRAS, 50 ASIGNABLE_SIN_MATRIZ y 12 A. No se convierte la gestión de acceso en exclusión.

## 2026-12-26 · E-05 · dos recibos propios exactos y cruce saliente

Desde `main` `c41b0962f29e874e1c3c226b6d442ee4cdcca491` se preservaron, sin repetir llamadas, las dos respuestas terminales HTTP 200 de W4283322020 y W4414847913: siete y cuatro pares exactos, con cuerpos, filtros internos, manifiesto, tablas derivadas y SHA-256 reproducibles. La cobertura propia pasa de 176/195 a 178/197; quedan 19 identidades sin recibo terminal. El cruce de las referencias de SRC-0311 contra el inventario R6 conserva siete P/P sin añadir decisiones. W7166687330 permanece P contextual: el cotejo textual previo se documenta en #131, pero no hay segunda lectura independiente ni copia recuperada en el checkout actual; no se reintentó descarga. Piloto y fuentes siguen en 727 y 295 filas, respectivamente; selección 675/2.346 definitiva, 1.671 pendientes. [Paquete y verificador](replicacion/fase-1-roles/recibos-propios-w428332-w441484-20261226/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8089273015). La fase 1 continúa abierta.

## 2026-12-25 · E-05 · lote MATRIZ de 16 decisiones en preparación

Partiendo del `main` integrado `c50e5d4ef3aafe07570e967e844a1cc33e988a97` (#337), se preparó un paquete reproducible con 16 decisiones de etapa 2 sustentadas por segundas lecturas documentadas en #131: 15 I parciales y una E2; todas conservan P en etapa 1. W4381888725 cambia A→I en su fila existente; 15 claves nuevas se añaden una sola vez. El candidato queda en 723 filas, 289 fuentes, 193 I, 17 E2, 12 A y 671/2.346 decisiones históricas (1.675 pendientes). Dos PDFs CC BY 4.0 explícitos se incorporan sin modificar; otros originales permanecen privados. No se añadieron citas ni se emitió una conclusión de saturación. SRC-S-0234 continúa P fuera del delta; su edición digital y la diferencia de rango impreso requieren verificación de integridad ya identificada. Estado del paquete: local, pendiente de revisión remota exacta; la fase 1 continúa abierta.


## 2026-12-25 · E-05 · ocho cotejos y preflight de identidad/custodia

Sobre main 2589e10ac378928a3b7af46f0e400f1067624518 (#336 integrado), el piloto mantiene 701 filas, 266 fuentes y 172 I; la cohorte histórica contiene 648 decisiones definitivas de 2.346 y 1.698 pendientes. #336 solo incorporó tres artefactos del contraste S-0274; #151 sigue abierto porque faltan originales y no se demostró I01/I02.

Se cotejaron ocho ediciones completas ya conservadas en custodia privada. El paquete local propone seis I parciales y una E2 en etapa 2; siete filas permanecen P en etapa 1. SRC-S-0234 se retira de las decisiones del delta y permanece P por discrepancia de paginación no conciliada: 17 páginas físicas, encabezado 45–62 y última página visible 61. Las otras claves son W1120277747, SRC-S-0262/W1615678625, SRC-S-0107/W1780129034, SRC-059/W1972567977, W3111298435, SRC-S-0198 y SRC-S-0881/W1996579183. Los localizadores, versiones y límites constan por fila en el expediente. Tres ediciones CC BY-NC/ND están materializadas localmente en `ref/pub/`, excluidas de Git y sin redistribuir; un verificador local las coteja con la custodia privada sin imprimir huellas. Los originales privados restantes y sus huellas de custodia no se publican. Proyección del delta revisado: 708 filas de piloto, 273 fuentes, 178 I, 16 E2 y 655/2346 decisiones históricas (1691 pendientes).

El preflight exacto contra el piloto, el catálogo y el saldo distingue claves, alias W y DOI. W3111298435 y SRC-S-0198 no tienen fila ni DOI coincidente en la base y se proponen una sola vez; el manuscrito de SRC-S-0198 no se equipara al VOR ligado por DOI. W2040003745 no tiene copia exacta encontrada y sigue P. SRC-S-0196 continúa P por versión; SRC-S-0246/W4406978847, SRC-S-0879 y SRC-S-0799 no se incorporan sin custodia exacta materializada. W4381888725 sigue en su fila histórica P/A; no se crea un duplicado y cualquier transición futura deberá modificar esa misma fila con evidencia acreditada.

La primera proyección de ocho cotejos (709 filas, 274 fuentes, 178 I y 17 E2) se retiró al detectar la discrepancia de paginación de SRC-S-0234. La propuesta revisada conserva esa identidad P y proyecta 708 filas de piloto, 273 fuentes, 178 I, 16 E2 y 655/2.346 decisiones históricas (1.691 pendientes). La generación preserva los prefijos de piloto, fuentes y referencias; añade preflight, reserva, manifiesto y hashes, con 20 negativos offline. El paquete actualizado está publicado en [PR #337](https://github.com/xiidigital/PartyRole-Spec/pull/337), pendiente de revisión exacta del head corregido. La fase 1 permanece abierta.

## 2026-12-25 · E-05 · comparadores contextuales y participación

Verifiqué #333 en `main` `522bd9ef8f81c14e90af7e68a568ff76642e3ab2`: merge con padres `2344b27e` y `d37133a6`, revisión exacta limpia y árbol `92e27f480369361248dfe2ba4c3733d38f457440`. El corte integrado tiene 700 filas de piloto, 265 fuentes, 171 I, 647/2.346 decisiones definitivas, 1.699 pendientes y recibos 164/171. La primera versión de #334 propuso cinco I parciales y dos E2. La revisión encontró que tres textos públicos citados no estaban preservados en `ref/pub/`; una búsqueda exacta en Library tampoco encontró esas copias. Para cumplir AGENTS.md, SRC-S-0262, SRC-059 y SRC-035 se retienen como P de etapa 2 hasta preservar las ediciones exactas. Se mantienen cuatro decisiones formalizables: I para W2035527853, W1120277747 y SRC-S-0234; E2 para SRC-S-0107. SRC-S-0881 sigue P/A por versión no verificada. El hallazgo también detectó una coma sin entrecomillar en el título de SRC-S-0262; se corrigió y el lector/verificador ahora rechaza filas CSV con celdas sobrantes o faltantes. No se hicieron nuevas búsquedas ni descargas.

El candidato corregido agrega cuatro decisiones (tres I y una E2) y cuatro fichas fuente, preservando por bytes los 700 y 265 registros de la base: 704 filas, 269 fuentes, 174 I, 16 E2 y 651/2.346 decisiones definitivas (1.695 pendientes). El paquete no incorpora filas definitivas para las tres fuentes pendientes de preservación ni para SRC-S-0881. Se añadieron generador, manifest, hashes y once negativos offline; las pruebas cubren CSV con columnas sobrantes/faltantes. [PR #334](https://github.com/xiidigital/PartyRole-Spec/pull/334) está abierto para nueva revisión exacta. Fase 1 sigue abierta y no se declara saturación.

## 2026-12-18 · PR-12 · primera tanda de citas entrantes

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [PR #181](https://github.com/xiidigital/PartyRole-Spec/pull/181) · [paquete, método y límites](replicacion/fase-1-roles/citas-entrantes-r1-20261218/README.md). Se cribó la primera tanda `cites` ya recuperada para cuatro semillas P/I: 167 pares dirigidos corresponden a 163 obras únicas. Etapa 1: 4 D, 12 E1 y 147 P. La salida mantiene la procedencia por par; D conserva sus registros de origen, E1 tiene motivo a nivel de título/metadatos y P queda para seguimiento. Las consultas registradas son de una página por semilla (HTTP 200, corte `to_publication_date:2026-12-12`, `per_page=100`); no se repitieron. Dos corridas del verificador desde árboles limpios produjeron la misma salida byte a byte; `sha256sum -c` y `git diff --check` pasan sobre el contenido versionado. No se consultaron resúmenes ni textos completos, no hay inclusión final y esta tanda no constituye ronda completa, saturación ni decisión E-08. E-05 y sus lotes históricos permanecen intactos.


## 2026-12-18 · PR-12 · segunda tanda de citas entrantes (#184)

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7842355566) · [PR #184](https://github.com/xiidigital/PartyRole-Spec/pull/184) · [paquete R2](replicacion/fase-1-roles/citas-entrantes-r2-20261218/README.md). R2 contiene 467 pares dirigidos/467 IDs de obra; 43 obras coinciden con R1 (#181), 30 prioridades B1 se mantienen separadas y 394 ordinales B2–B8 quedan P=391, E1=3, A=0, D=0. Inclusión formal=0; R1+R2 conserva 634 pares y 587 IDs OpenAlex distintos de citantes; ese conteo no adjudica equivalencia bibliográfica ni de edición. El paquete y sus dos corridas están publicados en el PR, pendiente de revisión independiente. La tanda no acredita ronda completa, agotamiento ni saturación; no cambia E-05, E-06 o E-08.

La navegación se registra en la fila PR-12 de STATUS y del índice, y aquí en un ancla separada de la adenda EDGAR de #175. Una prueba aislada aplicó ambos bloques en los dos órdenes y produjo los mismos contenidos; el `merge-tree` completo de #175 contra main sigue señalando el conflicto preexistente de bitácora por su base antigua/apéndice, ajeno a esta ubicación. No se editó #175 ni se resolvió ese conflicto. Próximo paso: revisión del head de #184; mantener cualquier integración separada hasta reconciliar #175.

**Actualización de integración (2026-12-19).** La condición anterior se conserva como antecedente: se planteó para no pisar la bitácora de #175. El [cotejo contra `main` `11bfe92`](https://github.com/xiidigital/PartyRole-Spec/pull/184#issuecomment-7875127391) no detectó rutas solapadas; el conflicto de #175 corresponde a su propia rama. La [revisión independiente de R2](https://github.com/xiidigital/PartyRole-Spec/pull/184#issuecomment-7875461225) verificó las cuatro observaciones de contenido sin cerrar hilos ni aprobar formalmente el PR. Propongo tratar #175 por separado: cuando #184 salga de borrador y se verifiquen sus requisitos de integración, no usar el conflicto de #175 como condición para integrar R2. Después, verificar #215 desde `main`. No se cambia el estado de ningún PR ni se acredita inclusión, ronda completa o saturación.

## 2026-12-19 · PR-12 · conciliación de citas entrantes R1/R2

Integré [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184) en [`ae8c448`](https://github.com/xiidigital/PartyRole-Spec/commit/ae8c44824aafbe6e9e3bb2115f5ee18156ec0059) por separado de #175. Reproduje [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215) desde una copia que descargó solo `main`; conserva 634 pares dirigidos, 587 IDs OpenAlex distintos y 425 DOI normalizados distintos no vacíos. Dos corridas y tres controles negativos concordaron; [comandos y huellas](replicacion/fase-1-roles/conciliacion-r1-r2-20261219/README.md). Este ensayo no decide inclusión ni demuestra ronda completa o saturación.

## 2026-12-19 · PR-12 · evaluación textual de cinco fichas R2

[#217](https://github.com/xiidigital/PartyRole-Spec/pull/217) recoge la [matriz de calidad](replicacion/fase-1-roles/evaluacion-conjunta-etapa2-calidad-20261219.md) de cinco obras del R2 integrado: cuatro candidatas a contraste textual (Hulstijn, Weigand–Johannesson–Guizzardi, Oruç–Aßmann y Grote), y E-CARGO provisional por versión y cardinalidad. Se conservan los estados históricos de etapa 1 y las reservas de procedencia. No se decide inclusión consolidada ni se acredita ejercicio real, ronda completa o saturación.

## 2026-12-24 · PR-12 · conciliación de la ficha de E-CARGO (R2, ordinal 278)

[#213](https://github.com/xiidigital/PartyRole-Spec/pull/213) conserva el [cotejo](replicacion/fase-1-roles/seguimiento-etapa-2-W4213032647-278.md): confirmé W4213032647, DOI 10.1002/9781119693123.ch4 y P de origen en `screening-batch-06.csv`, blob `a07c2a66310d2dba6f81f5876febb99fd88b086f`, línea 39. La lectura previa de contenido atribuido al autor distingue cualificación, rol potencial/actual, despacho y servicio; versión exacta y discrepancia de cardinalidad siguen pendientes. La ecuación 4.36 no se usa ni se valida. No cambia P histórica ni A por versión del corte #240 ni piloto, no hay consulta adicional ni se conserva un PDF. La revisión identificó §4.1.3 (Agents and Groups), no §4.3.1, para la definición 4.8; se corrigen ambos localizadores en la ficha, sin nueva apertura del texto ni resolver la ecuación o versión.

## 2026-12-18 · PR-12 · corte finito evaluativo propuesto para E-08

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7827482005) · [PR #177](https://github.com/xiidigital/PartyRole-Spec/pull/177) · [paquete reproducible](replicacion/fase-1-roles/corte-propuesto/README.md). Se versionó una clasificación propuesta de las 300 filas ya recuperadas, sin consultas ni cambios en etiquetas/hashes E-05 o estados E-08. Se distinguen filas proveedor y obras; 5 filas/4 obras con lectura técnica previa, 4/3 de antecedentes parciales o dirigidos, 3 filas de dos antecedentes sin contenido cotejado en espera, tres seguimientos preexistentes, dos comparadores formales, un contexto, dos exclusiones con base de contenido y 280 filas ambiguas en el cruce. El mínimo de evaluación es 7 obras/8 filas, no una decisión de corpus. Dos corridas byte a byte idénticas; SHA256SUMS y `git diff --check` pasan. La parada descrita aplica al lote/cadena, no a las once cadenas del protocolo. E-08 sigue propuesta y #3/F-0001, #8 y #29 permanecen pendientes.


## 2026-12-17 · PR-04 · Síntesis RQ-03–RQ-06

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7825730807) · [comentario de alcance](https://github.com/xiidigital/PartyRole-Spec/issues/8#issuecomment-7825742553) · [síntesis](../08-vacios-investigacion/sintesis-pr04-rq03-rq06.md) · corte de evidencia PR-04 `main` `ec0f4defc5d4ab12bf832d63f8583000c099e40a`; árbol reconciliado sobre `main` `80abbc4a4416691a74aa2d94acda817f95d89b1d`.

Se explicita por RQ-03–RQ-06 el aporte y el límite de los artefactos integrados #156 y #167, con referencias a la matriz de semillas, BFO, gUFO y DnS. La decisión acotada es que el ID operativo y el contexto de un registro no deciden la identidad de un particular ontológico; la proyección de #156 muestra pérdida en su fixture, pero deja indeterminado si P2 en dos contextos es el mismo o dos roles BFO. #157 solo corrige trazabilidad. #167 trata ausencia acotada, vacancia declarada y falta de evidencia de ejercicio en un fixture sintético, sin inferir vacancia por ausencia ni conducta real.

No se añadieron fuentes ni se recontó literatura, no se repitieron pruebas y no se afirma una corrida nueva. F-0001 sigue provisional: #3 mantiene el pendiente de reproducibilidad del rastreo/conteos; las lecturas de Turner/Mizoguchi ya se enlazan desde #82/#83. No se cierran #3 ni #8.


### Adenda · corrección de correspondencia RQ/ejes (PR #178)

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7828954637) · [PR #178](https://github.com/xiidigital/PartyRole-Spec/pull/178). Se alinearon las filas de la síntesis con el texto oficial de RQ-03–RQ-06 y se aclaró en la matriz de semillas que identidad, dependencia, realización/participación y contexto/temporalidad son ejes analíticos, no nombres de preguntas. La corrección reorganiza la presentación de evidencia existente; no añade fuentes ni cambia su nivel. Distingue evidencia primaria localizada de fixtures sintéticos (#156/#167) y mantiene indeterminadas la equivalencia entre ontologías, la identidad de P2 y cualquier inferencia de ejercicio a partir de ausencia. #8 permanece abierto; F-0001 permanece provisional bajo #3.

### Adenda · cierre del alcance PR-04 (2026-12-17)

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) se cerró como completado tras integrar [PR #178](https://github.com/xiidigital/PartyRole-Spec/pull/178) en [main](https://github.com/xiidigital/PartyRole-Spec/commit/9aef69249623f756aa7ef22131394b7c43fc5f1e). El contraste localizado comprende BFO SRC-0006 E6.1–E6.4, gUFO SRC-0007 E7.1–E7.3 y DnS E8.1–E8.3; la síntesis distingue formulaciones oficiales RQ-03–RQ-06, ejes analíticos y resultados sintéticos #156/#167. No implica equivalencia global ni conclusión de ejercicio empírico. F-0001 y el rastreo/conteo permanecen provisionales y se continúan únicamente en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3); no se cierra la fase 1 ni se ratifica E-08.

## 2026-12-17 · PR-10: enlace estructural Claim–PractitionerRole

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7824355946) · [PR #174](https://github.com/xiidigital/PartyRole-Spec/pull/174) · [ficha FHIR](../02-bibliografia/fhir.md#claim-y-referencia-a-practitionerrole) · [paquete reproducible](replicacion/29-fhir-claim-practitionerrole/README.md). Cotejo acotado del paquete HL7 FHIR R5 Core 5.0.0, SRC-0119, licencia CC0-1.0. La extracción conserva los elementos pertinentes con huellas de los JSON originales: careTeamSequence → careTeam.sequence → careTeam.provider (targetProfile PractitionerRole) y campos opcionales de PractitionerRole; Claim.use admite claim, preauthorization y predetermination. Dos ejecuciones en copias limpias coincidieron byte a byte con SHA-256 `55429983beea15e07f53c2d2ccc4b135af78957b2967facddeb75771f7032f06`; mutaciones negativas quitando targetProfile y careTeamSequence fallan como se esperaba; SHA256SUMS pasa. El resultado es capacidad de representación, no instancia de Claim ni acto observado. Sin validación completa, integridad referencial o cruce temporal de Claim.item.serviced[x] con PractitionerRole.period. #29 sigue abierto.


## 2026-12-17 · PR-10: enlace entre asignación, autoridad y ejercicio

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7823191660) · [PR #173](https://github.com/xiidigital/PartyRole-Spec/pull/173) · [paquete reproducible](replicacion/29-enlace-asignacion-autoridad-ejercicio/README.md). El contraste reutiliza Open-edi (SRC-0040/SRC-0160/SRC-0168), UBL 2.1 y evidencia ya registrada en #160/#166 y #169. La observación visual de Raskin/Vote 001 remite al comentario #29 7821663387; no se guardan ni se cotejan de nuevo los PDF. Siete casos y trece mutaciones separan selección, rótulo/función declarada, participación, mandato y ejercicio enlazado. Dos corridas en copia limpia comparan byte a byte con run-1/2 y pasan SHA256SUMS. Una mutación negativa de procedencia con manifiesto recalculado falla `--check-references` como se espera. Las salidas sintéticas no verifican fuentes ni conformidad. El P1 de conservación/cotejo reproducible de #169 sigue abierto; #29 no se cierra.


## 2026-12-17 · S-0272 · Cotejo dirigido exploratorio

[#145](https://github.com/xiidigital/PartyRole-Spec/issues/145) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [PR #170](https://github.com/xiidigital/PartyRole-Spec/pull/170) · [registro S-0272](replicacion/fase-1-contrastes/S-0272/README.md) · [cotejo dirigido](replicacion/fase-1-contrastes/S-0272/cotejo-dirigido.md). El visor web público mostró seis páginas del PDF alojado en el directorio académico de un coautor. En las páginas 2–4 del visor se observaron selectivamente §3 tras Fig. 1 y §4/Fig. 2 con dos entradas KUOS en G4/G5 y fechas distintas. El texto diferencia especificación de rol, grupo/contexto, estado organizativo, uso, adquisición y permisos de acceso/compartición; no prueba una asignación empresarial continua, mandato jurídico o ejercicio por virtud del rol. El visor no permitió identificar la versión exacta; no se descargó ni archivó el PDF y no se acreditó permiso de conservación o redistribución. El resumen/metadatos siguen como evidencia confirmatoria; pasajes observados quedan exploratorios, sin SRC. No cambia el cribado, sus conteos ni la parada E-05.

## 2026-12-15 — PR-10: derivación reproducible del SHACL EPCIS

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29). [#116 cerró](https://github.com/xiidigital/PartyRole-Spec/issues/116#issuecomment-7757861900) con el XSD aportado como línea base; seis casos válidos y un rechazo esperado. En [#117](https://github.com/xiidigital/PartyRole-Spec/issues/117), el [derivado completo del SHACL](replicacion/29-epcis-shacl-derivado/README.md) cumplió MetaSHACL y evaluó trece casos sintéticos en dos corridas idénticas: siete conformes y seis no conformes. Las doce expectativas determinadas se cumplieron. El original se conserva intacto y su carga sigue fallando; el resultado no es una corrección de GS1.

## 2026-12-15 — PR-11: alcance separado para la evaluación de especificación abierta

[PR-11 · #119](https://github.com/xiidigital/PartyRole-Spec/issues/119) y [reclamo de coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7752125322). Se delimitó una hipótesis falsable y una secuencia con puertas de evidencia: primero contrastar si estándares existentes preservan las distinciones en escenarios federados; solo si persiste una brecha transversal, comparar vías institucionales mediante fuentes oficiales fechadas. Se registró un resultado negativo válido y se dejó explícito que aún no se ha realizado ninguno de esos contrastes. La enmienda E-07 mantiene esta línea separada de RQ-01–RQ-09, del piloto y de PR-10 · #29. El issue ya estaba en Track en Backlog, sin milestone ni iteración; no se añadieron fechas.

```mermaid
flowchart LR
  T[Contraste técnico separado] --> G{¿Brecha sustentada?}
  G -->|No| N[Sin especificación nueva en el alcance estudiado]
  G -->|Sí| I[Evaluar vía institucional después]
```

## 2026-12-12 — Recuperación documental de PR-01

- Se avanzó desde el `main` más reciente (`1484aac`, «Restaurar nombres canónicos de documentos») tras actualizar la referencia remota y hacer avance rápido de `work`.
- Se consolidó la secuencia histórica de marzo–mayo, julio y noviembre a partir de la nota retrospectiva de la sesión del 2026-12-12, y se separó de las decisiones metodológicas vigentes. Las propuestas anteriores de modelos, componentes, estándares y Arches permanecen como candidatos, no como requisitos.
- Se documentaron procedencia y límites: no están las transcripciones originales ni la especificación de Django de julio; las fuentes SRC-0001–SRC-0003 aún no se han leído críticamente y no verifican por sí mismas las conversaciones.
- Se actualizaron `00-proyecto/antecedentes.md`, `00-proyecto/discusiones-previas.md`, `incidencias/borradores/PR-01-antecedentes.md`, `incidencias/indice.md`, `STATUS.md` y `CHANGELOG.md`.
- **Identidad Git:** `git var` informó un nombre efectivo distinto del nombre del perfil GitHub; el correo efectivo sí coincide con el del perfil. La identidad remota se confirmó por separado. Al no coincidir el nombre de autoría, no se crearon commits ni se hizo push. Pendiente: confirmar que el nombre de Git corresponde al investigador o configurar el `user.name` efectivo con el nombre confirmado.
- **Pendiente de PR-01:** cotejar documentos originales si se recuperan y verificar fuentes primarias de cada estándar o sistema mencionado.

## 2026-12-12 — Inicio documental y búsqueda piloto

- **Trabajo realizado:** revisado repositorio inicial (solo archivo LEEME inicial); creado documento principal del proyecto, instrucciones, estado, hoja de ruta, preguntas RQ, protocolo borrador, registro semilla, BibTeX/CSV, plantilla de ficha, registro de hallazgos y bitácora de búsqueda.
- **Fuentes consultadas:** registros editoriales/institucionales y PDFs primarios localizados para Steimann (2000), Masolo et al. (2004), Toyoshima (2021), Petersen et al. (2008) y Petersen et al. (2015).
- **Hallazgos preliminares:** las fuentes apuntan a concepciones distintas de rol; el SMS y la SLR responden a objetivos diferentes.
- **Decisiones metodológicas:** propuesta secuencial SMS + análisis crítico focalizado + revisión multivocal diferenciada; DSR reservada para una fase posterior.
- **Limitaciones:** textos principales aún no leídos en profundidad; las búsquedas fueron exploratorias; no hubo cribado sistemático ni acceso declarado a bases cerradas.
- **Punto de continuación:** leer fuentes primarias y refinar/congelar protocolo antes del cribado formal; recuperar antecedentes previos de PartyRole.

## 2026-12-12 — Convenciones de idioma y atribución

- **Trabajo realizado:** se tradujeron al español los títulos y encabezados documentales; se documentó la convención lingüística vigente junto con la atribución de toda acción remota a la cuenta del usuario.
- **Decisión:** mantener en inglés solo nombres propios, títulos originales de publicaciones, términos técnicos necesarios, identificadores y nomenclatura de implementación internacional.
- **Pendiente:** revisar nombres de archivo/rutas solo si el usuario también desea traducirlos; por ahora se mantienen como identificadores de organización ya existentes.

## 2026-12-12 — Trazabilidad dinámica mediante issues

- **Trabajo realizado:** `STATUS.md` ahora organiza el trabajo por línea con estado, referencia trazable, fecha, siguiente paso y bloqueo. Se creó `incidencias/indice.md` como índice maestro y borradores locales PR-01–PR-03 para antecedentes, protocolo y teoría de roles.
- **Decisión:** ningún número de issue se inventa. Los borradores se quedan marcados como pendientes hasta confirmar que la publicación se hará bajo la cuenta del usuario.
- **Pendiente:** convertir PR-01–PR-03 en issues remotos y completar la columna de enlaces cuando se confirme su creación; mantener índice y estado sincronizados con comentarios y cambios de estado.

## 2026-12-12 — Consolidación de antecedentes y criterio editorial

- Se incorporaron el planteamiento del problema y un registro de antecedentes de discusión en `00-proyecto/`.
- La consolidación delimita la biblioteca Django como posible aplicación futura y mantiene abierta la necesidad de formular un modelo nuevo.
- Se estableció una voz documental académica y se reformularon la plantilla y los borradores de issues para presentar problemas, bases documentales y resultados esperados, sin listas de cumplimiento.
- PR-01 permanece en curso: el material disponible permitió redactar una primera síntesis, pero la recuperación de conversaciones y documentos anteriores aún no está completa.

La recuperación histórica incorporó conversaciones de marzo–mayo, julio y noviembre de 2026. En ellas aparecen propuestas provisionales de modelos Party, comparaciones de estándares empresariales y una especificación previa para Django. La consulta recuperó síntesis fechadas, no transcripciones completas; por ello, las atribuciones se resumen y las decisiones de diseño se conservan como antecedentes sujetos a cotejo.

## 2026-12-12 — Convención de nombres canónicos

- **Trabajo realizado:** se renombraron los documentos principales a `README.md`, `STATUS.md`, `ROADMAP.md` y `CHANGELOG.md`; se actualizaron sus referencias y se precisó la convención de nombres de archivo, separándola del idioma del contenido.
- **Decisión:** esos nombres se mantienen en inglés por convención del repositorio. La documentación continúa en español.
- **Seguimiento:** PR-09 quedó registrado en el índice; el issue remoto está pendiente de apertura.

## 2026-12-12 — Protocolo y piloto

[PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2). La versión 1.0 fija las reglas del piloto. En el [registro](piloto.csv) pasaron tres títulos distintos de tres, sin exclusiones. Los tres esperan lectura completa. S-0005 y S-0006 devolvieron HTTP 403. Falta la muestra externa de diez registros.

[PR-03](https://github.com/xiidigital/PartyRole-Spec/issues/3). El enlace institucional de Masolo y los DOI de Steimann y Toyoshima devolvieron 403 incluso al reintentar. Se desconoce el régimen de acceso de los textos. F-0001 sigue provisional.

[OPS-01](https://github.com/xiidigital/PartyRole-Spec/issues/5). Se verificaron cuenta, autor y confirmador. Las consultas GraphQL y REST del proyecto fallaron por permisos. Se asignaron cuatro incidencias a dos hitos y se definió el [calendario](../CALENDARIO.md).

[OPS-02](https://github.com/xiidigital/PartyRole-Spec/issues/7). GitHub atribuye el PR #6 al investigador, pero no enlazó d6ff3cf ni 103011b con su perfil. Se configuró la dirección privada derivada del identificador de GitHub para las publicaciones posteriores. Se conserva el historial original.

## 2026-12-12 — PR-04

[Incidencia #8](https://github.com/xiidigital/PartyRole-Spec/issues/8). La consulta dirigida S-0007 recuperó [SRC-0006](../02-bibliografia/SRC-0006.md). Se verificaron identidad del archivo y declaraciones OWL. Falta contrastar otra ontología. El PR #6 continúa abierto y el acceso a Projects sigue denegado.

## 2026-12-12 — Contraste de ontologías en PR-04

[Incidencia #8](https://github.com/xiidigital/PartyRole-Spec/issues/8). S-0008 incorporó [gUFO](../02-bibliografia/SRC-0007.md). Se comprobó la identidad del archivo y se verificaron con RDFLib siete triples en gUFO y tres en BFO sobre clasificación, disyunción y participación. La revisión de F-0001 sigue abierta a las fuentes de PR-03. No se realizó una prueba de consistencia global.

## 2026-12-12 — PR-05

[Incidencia #9](https://github.com/xiidigital/PartyRole-Spec/issues/9). Se verificó el archivo SRC-0008 contra el objeto Git 38a70b5c58c42a24ae609b92f0dcb82618f742bb. Tres variantes aceptadas y una rechazada en la [prueba de referencias](../02-bibliografia/SRC-0008.md). La continuidad de identidad entre publicaciones queda pendiente para PR-07.

## 2026-12-12 — PR-07

[Incidencia #10](https://github.com/xiidigital/PartyRole-Spec/issues/10). Cinco publicaciones sintéticas superaron la validación estructural de SRC-0008. Se verificaron diez referencias locales. Los casos r2 y r3 muestran por qué la coincidencia local y la registral deben evaluarse por separado. No se consultaron registros reales.

## 2026-12-12 — PR-06

[Incidencia #12](https://github.com/xiidigital/PartyRole-Spec/issues/12). Se verificaron dos copias de SRC-0009 contra sus identificadores Git y se evaluaron tres fechas en dos escenarios. La inferencia de vacante depende de la cobertura del registro. Pendiente la integración del caso en la validación posterior.

## 2026-12-12 — PR-08

[Incidencia #13](https://github.com/xiidigital/PartyRole-Spec/issues/13). Se cotejaron los tres archivos de SRC-0010 con sus identificadores Git. Se verificaron las claves del modelo y cinco variaciones respecto de un caso base. El ensayo no cubre reglas de servicios.

## 2026-12-12 — Control del piloto

[PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2). Se normalizaron las comillas CSV de S-0001 y S-0002 y se verificaron las consultas literales. Se corrigió la procedencia de SRC-0009 en E-04. El [balance](balance-piloto.md) concilia diez fuentes. S-0012 a S-0015 documentan el rechazo del proxy antes de alcanzar los índices.

## 2026-12-12 — PR-09

[Incidencia #14](https://github.com/xiidigital/PartyRole-Spec/issues/14). La revisión confirmó los nombres canónicos en Git, la distinción editorial vigente y los destinos locales de los enlaces Markdown. Las rutas existentes se conservaron.

## 2026-12-12 — Trazabilidad editorial

Se vincularon las once filas del [índice](../incidencias/indice.md#registro-maestro) con su estado y su evidencia. El [PR #11](https://github.com/xiidigital/PartyRole-Spec/pull/11) reúne los casos OCDS, Popolo y OFBiz, el balance del piloto y el control documental. Se conservaron los bloqueos y los criterios de avance de la [hoja de ruta](../ROADMAP.md).

## PR-02 — Ensayo offline de fase 0

El 2026-12-12 se conciliaron doce entradas ficticias. El [registro de relectura](ensayo-sintetico/README.md#relectura-y-límites) documenta la decisión sobre versiones y la propuesta de columnas. Continúan pendientes las comprobaciones externas de [#2](https://github.com/xiidigital/PartyRole-Spec/issues/2).

## PR-02 — Adopción del instrumento

2026-12-12. Se migraron las tres filas del piloto conservando sus siete valores históricos por fila y sus estados P/A. La [enmienda](../01-protocolo-investigacion/enmiendas.md#instrumento-de-selección) vincula la decisión al ensayo; la [lista de reanudación](balance-piloto.md#lista-de-reanudación) identifica las entradas externas pendientes.

## Cotejo parcial de julio

La especificación de implementación del 2026-07-12 permite precisar las distinciones entre parte y rol, la vigencia de las asignaciones y la prioridad histórica de los referentes. El [cotejo por afirmación](../00-proyecto/discusiones-previas.md#cotejo-julio) delimita los detalles pendientes de julio. Las conversaciones restantes de marzo–noviembre siguen pendientes en [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## Cotejo parcial de noviembre

El [registro por fecha y afirmación](../00-proyecto/discusiones-previas.md#cotejo-noviembre) distingue las hipótesis de la propuesta 0.5 del 11 de noviembre y el papel opcional de Arches discutido el día 14. [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4) mantiene pendientes las atribuciones restantes.

## Cotejo de marzo–mayo

La [cronología de marzo–mayo](../00-proyecto/discusiones-previas.md#cotejo-marzo-mayo) fecha las opciones de diseño y delimita qué atribuciones siguen pendientes. Se propone consolidar el registro de los pasajes disponibles. El cotejo de las discrepancias restantes continúa en [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## 2026-12-12 — Piloto literal de índices y enmienda E-05 (PR-02)

[PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2). A las 19:56, hora de México, OpenAlex y Crossref respondieron a la consulta literal tras los HTTP 403 de S-0005, S-0006 y S-0012 a S-0015. A las 20:34 se descargó la primera página completa de cada índice (S-0016: 100 de 31 552 declarados; S-0017: 100 de 3 501 970 declarados), con parámetro de selección de campos declarado como desviación instrumental. Precisión por título: OpenAlex 36 % (70 %, 55 % y 14 % por tramo); Crossref 0 %, sin solape de DOI entre ambas páginas. Decisiones de primera etapa de los diez primeros de OpenAlex en `piloto.csv`: 8 pases, 1 exclusión E1 y 1 duplicado de SRC-0002. Con esa evidencia se formuló la enmienda E-05 de recuperación para la fase 1 y la convención de registrar en hora de México. Pendiente: cotejo de guías SRC-0004 y SRC-0005, relectura de dudosos y de cada décimo ingreso, contraste de resúmenes de los pases. La fase 0 sigue abierta. [Véase el corte complementario posterior](#piloto-diez-registros-nuevos).

## 2026-12-12 — Resúmenes, relectura y cotejo de guías (PR-02)

[PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2). Hacia las 20:50, hora de México, se comprobó la disponibilidad de resumen para los 8 pases del piloto: 7 pasan a lectura completa y Fales (1977) queda en acceso pendiente sin resumen accesible. La relectura de dudosos y décimos (56 registros únicos, mismo responsable, sin estimación de acuerdo entre revisores) resolvió 7 discrepancias; la precisión por título de OpenAlex queda en 39 % tras la resolución. SRC-0004 se cotejó en texto completo; SRC-0005, en resumen y metadatos, con la referencia secundaria sin identificar y el texto completo pendiente de que Niji entregue el documento. Del cotejo resulta la enmienda E-06. La fase 0 sigue abierta. [Véase el corte complementario posterior](#piloto-diez-registros-nuevos).

## 2026-12-13 — PR-01 · Alcance del diseño de julio

Se precisó el [renglón pendiente de julio](../00-proyecto/discusiones-previas.md#detalle-julio) mediante el cotejo de §§ 3.4–3.7 y 6.3. El mecanismo de procedencia y el cronograma completo requieren evidencia adicional. [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## 2026-12-13 — Recuperación dirigida de PR-03

El [inventario](../02-bibliografia/registro-fuentes.md#recuperación-de-textos-sobre-roles) reúne seis candidatos de descarga y la obra de 2021 pendiente en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). Se conservaron SRC-0001–SRC-0003 y se añadieron SRC-0011–SRC-0014. La identificación en línea precede al control de integridad y a la lectura crítica.

## 2026-12-13 — Recepción de siete textos de PR-03

Se conservaron los originales y se verificó la extracción de 143 páginas. El [inventario](../02-bibliografia/registro-fuentes.md#recuperación-de-textos-sobre-roles) distingue la copia con permiso explícito. La lectura crítica sigue en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3).

## 2026-12-13 · Lectura dirigida de PR-03

[Incidencia #3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Fichas y matriz](../02-bibliografia/semillas.md#matriz-rq-03-rq-06). Cotejo visual de SRC-0001 (pp. 98–99), SRC-0002 (PDF 6–7) y SRC-0003 (pp. 166–167). F-0001 conserva carácter provisional. Pendientes el rastreo de citas y la comprobación de antecedentes. Sin búsquedas ni cambios en el piloto.

## 2026-12-13 · Rastreo retrospectivo de PR-03

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [14 obras identificadas](../02-bibliografia/rastreo-semillas.md#referencias) en los pasajes delimitados. Ninguna disponible para cotejo bilateral. Sin consulta externa ni altas en el piloto.

## 2026-12-13 · Contraste dirigido de PR-03

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [SRC-0011 a SRC-0014](../02-bibliografia/complementos.md). Se distinguieron capacidad y ejercicio, dependencia del portador y persistencia de posiciones. Sin altas en el piloto. Los 14 originales del rastreo siguen pendientes.

## 2026-12-13 · PR-10

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Mapa empresarial](../02-bibliografia/estandares.md). S-0024 a S-0052 registran las consultas con resultado retenido. Solo se registra la fecha local de consulta. El buscador no devolvió coincidencias útiles para DID, ODRL y vCard en el primer intento y se consultaron las páginas directamente. La consulta de UBL 2.5 quedó sin resolver. No se modifica el piloto.

## 2026-12-13 · PR-10 y la interrupción de una asignación

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · S-0053 a S-0059. [Contraste manual](../02-bibliografia/episodios.md). Dos actividades o notas admiten continuidad. Las membresías fechadas permiten explicitar la interrupción bajo cobertura completa. Multiplicidades del informe oficial, sin ejecutar esquemas.

## 2026-12-13 · PR-10 y renovación empresarial

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Contraste manual](../02-bibliografia/renovaciones.md). S-0060 a S-0069. Dos contratos OpenAPI y dos transacciones IBM complementan el mapa. La regla de TCA se limita a relaciones de la misma expresión y partes. No se ejecutaron operaciones de escritura en productos.

## 2026-12-13 · PR-10 y OMG Commons

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/commons.md#prueba-reproducible). S-0070 a S-0076. Cuatro módulos Turtle legibles mediante lector web. Dos periodos no fuerzan dos situaciones distintas. Pendiente el contraste de procesos y transacciones.

## 2026-12-13 · PR-10 y la representación en compras

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · S-0077 a S-0082. [Ensayo manual](../02-bibliografia/procesos.md#prueba-reproducible) con tres envíos y dos pedidos. BPMN 2.0.2 cotejado por sección. ISO/IEC 14662 y 15944-4 limitadas a fichas y resúmenes.

## 2026-12-13 · PR-10 e identificación de partes

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/identificacion.md#prueba-manual). S-0083 a S-0089. Se contrastó la mudanza con identificadores separados y combinados. Los campos de UNECE proceden de extractos oficiales indexados. Sin consulta de entidades reales.

## 2026-12-13 · PR-10 y pagos

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/pagos.md#prueba-manual). S-0090 a S-0093. CCTS 3.0 por extractos. V11 identificada en archivo. C34–C36 cotejadas en borrador, sin validar XSD.

## 2026-12-13 · PR-10 y temporalidad

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Cuatro grafos y dos formas](../02-bibliografia/tiempo.md#ensayo-ejecutado). S-0094 a S-0096. Cinco conformidades y tres violaciones previstas. Sin inferencia OWL.

## 2026-12-13 · PR-10 y autorización

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Cuatro variantes manuales](../02-bibliografia/autorizacion.md#prueba-manual). S-0097 a S-0103. Se aislaron la política y el alcance del mandato. RBAC por fuente explicativa de NIST. Sin pruebas en sistemas.

## 2026-12-13 · PR-10 y trámites

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Cuatro variantes manuales](../02-bibliografia/tramite.md#prueba-manual). S-0104 a S-0108. Se distinguieron pertenencia de la unidad, destinatario de lectura, uso por terceros y alcance del mandato.

## 2026-12-13 · PR-10 y perfiles

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/perfiles.md#prueba-manual). S-0109–S-0113. Dos páginas admiten tanto una asignación continua como dos separadas. Se comprobó la diferencia entre las cadenas exactMatch y closeMatch.

## 2026-12-13 · PR-10 y doble función comercial

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/empresa.md#prueba-manual). S-0114–0126. Se contrastaron dos historias con operaciones idénticas mediante lectura estática de Odoo y ERPNext.

## 2026-12-13 · PR-10 y responsabilidades

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/conceptos.md#prueba-manual). S-0127–0138. Dos entregas admiten uno o dos encargos. Se cotejaron SBVR y FIBO. UML, ArchiMate y REA conservan límites documentales.

## 2026-12-13 · PR-10 y facturación

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/facturas.md#prueba-manual). S-0139–0147. Lectura del subconjunto XSD CII, del diccionario UBL 2.4 CS01 y de reglas europeas para CII y UBL 2.1. No se comprobó equivalencia con CCL.

## 2026-12-13 · PR-10 y cobro por terceros

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Ensayo](../02-bibliografia/cobro.md#ensayo-reproducible). S-0148–0149. Las dos transformaciones detectaron la omisión de cuenta para 30 y 58 con diagnósticos distintos. Los fragmentos tienen errores de base.

## 2026-12-13 · PR-10 y facturas completas

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Validación](../02-bibliografia/instancias.md#resultados). S-0150–0152. Dos ejemplos CII superaron XSD y reglas europeas. El paquete XSD de UBL 2.1 quedó inaccesible.

## 2026-12-13 · PR-10 y ebXML

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Prueba manual](../02-bibliografia/ebxml.md#prueba-manual). S-0153–0155. Tres mensajes se agrupan en dos conversaciones bajo dos CPA. El número de pedidos depende de la correlación de negocio.

## 2026-12-13 · PR-10 y corrección de vigencia

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Ensayo](../02-bibliografia/asignaciones.md#ensayo-sin-conexión). S-0156–0159. ARTS separa clave y fecha. Dos comprobaciones parciales de TMF669 admitieron id duplicado. La recursión del validador impidió confirmar OpenAPI integralmente.

## 2026-12-13 · PR-10 y procedencia de UBL 2.1

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Control](../02-bibliografia/instancias.md#control-de-procedencia-ubl). S-0160–0163. El ZIP europeo no incluye el XSD. Su XSLT incorpora UBL-SR-59 frente al de Git. Sin validación integral de UBL.

**Adenda de 2026-12-16 · réplica local (#121).** La copia versionada de UBL 2.1 permitió compilar las 65 raíces y ejecutar 39 casos (36 ejemplos y 3 mutaciones sintéticas): 39/39 expectativas en cada una de dos corridas, con salidas normalizadas iguales. El grafo `schemaLocation` da 14 archivos en la clausura de Invoice: su raíz y 13 módulos comunes; los 65 conteos de la matriz excluyen su propia raíz. El HTTP 403 anterior se conserva como hecho histórico de acceso. La huella del XSD Invoice coincide con la registrada en #102, pero no se verificó el ZIP OASIS completo ni la procedencia byte a byte del árbol. Véase [PR #121](https://github.com/xiidigital/PartyRole-Spec/pull/121).

```mermaid
flowchart LR
  R[Raíz documental] --> C[13 módulos comunes]
  R --> T[Clausura: 14 archivos]
  T --> V[Conteo común excluye la raíz]
```

## 2026-12-13 · PR-10 y comparación transversal

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Matriz de extracción](../02-bibliografia/matriz-contrastes.md). Relectura local de los casos hasta #48. Se separaron claves, intervalos, referencias documentales y permisos. El [registro de dependencias](../02-bibliografia/matriz-contrastes.md#dependencias-de-prueba) recoge los dos 403 previos de ISO 20022. Sin consultas nuevas ni repetición de ensayos.

## 2026-12-13 · PR-10 e intercambio BIM

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Siete variantes IFC 4.3 ADD2](../02-bibliografia/ifc.md#ensayo-reproducible). S-0164–0169. Se distinguieron identidad de relación, agrupación de tareas y vigencia. Cuatro variantes sin diagnóstico y tres controles negativos.

## 2026-12-13 · PR-10 y administración de tierras

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [LADM](../02-bibliografia/ladm.md#dos-episodios). S-0170–0174. Dos modelos XMI cotejados. Se distinguieron pertenencia, ejercicio recurrente y versión sin validar instancias.

## 2026-12-13 · PR-10 y FHIR R5

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Periodos por ubicación](../02-bibliografia/fhir.md#dos-ubicaciones). S-0175–0188. Ocho entradas cotejadas estáticamente, dos con fechas invertidas. Pendiente el paquete terminológico del validador.

## 2026-12-13 · PR-10 y relevo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Relevo ORG y Popolo](../02-bibliografia/relevo.md#resultados). S-0189–0194. Se ejecutaron cuatro grafos y los esquemas de cargo y membresía. Se aisló la hipótesis local de cobertura.

## 2026-12-13 · PR-10 y entrega por partida

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Seis controles OCDS](../02-bibliografia/proveedor.md#seis-controles). S-0195–0200. Se distinguieron forma de la dirección y resolución del proveedor.

## 2026-12-13 · PR-10 y trazabilidad de transferencias

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [EPCIS y CBV](../02-bibliografia/epcis.md#contraste-sintético). S-0206–0213. Dos transferencias y dos controles locales. Pendiente validación estructural.

## 2026-12-13 · PR-10 y versiones de SID

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PartyRole por edición](../02-bibliografia/sid.md#evidencia-de-clase). S-0214–0219. Separación entre atributos de clase e informes de distribución. Sin repetir los ensayos de API.

## 2026-12-13 · PR-10 e intercambio educativo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [OneRoster](../02-bibliografia/oneroster.md#dos-episodios). S-0220 y S-0221. Dos historias organizativas con las mismas matrículas. Controles locales de fechas, referencias e identificadores.

## 2026-12-13 · PR-10 y tarjetas de grupo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [vCard y JSContact](../02-bibliografia/tarjetas.md#un-contacto-y-dos-historias). S-0222–0224. Proyecciones locales y referencia de organización sin inferir vigencia.

## 2026-12-13 · PR-10 y partes comerciales

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [BSP frente a CII](../02-bibliografia/bsp.md#extracción-local). S-0225–0230. Ocho identificadores del vocabulario. No se obtuvo UN/CCL 16B.

**Adenda de 2026-12-16 · cotejo CCL 16B (#122).** La extracción de solo lectura fijó Buyer y Payee en CCL 16B y sus asociaciones de Message-BIE para CII; la reproducción coincidió con los resultados guardados. CII D16B sitúa Buyer bajo acuerdo y Payee bajo liquidación, con `TradePartyType` compartido. Las referencias cruzadas de componente de CCL están vacías; el resultado es correspondencia contextual, no `exactMatch`, identidad de parte ni asignación persistente. El bloqueo histórico de acceso al libro se conserva como antecedente, no como estado actual. Véase [PR #122](https://github.com/xiidigital/PartyRole-Spec/pull/122).

```mermaid
flowchart LR
  A[CCL Buyer: Trade Agreement] --> B[CII BuyerTradeParty: acuerdo]
  C[CCL Payee: Trade Settlement] --> D[CII PayeeTradeParty: liquidación]
  B --> E[TradePartyType compartido]
  D --> E
  E -. no establece equivalencia exacta .-> F[sin UID de enlace explícito]
```

## 2026-12-13 · PR-10 y delegación de procedencia

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Tres grafos y dos alcances de un mandato supuesto](../02-bibliografia/delegacion.md#control-de-contexto). S-0231–0233. Se distinguieron cierre OWL RL y política local.

## 2026-12-13 · PR-10 y relaciones en Fusion

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Cinco controles locales](../02-bibliografia/fusion.md#cinco-controles). S-0234–0236. Se separaron identidad de fila, relación y validaciones de negocio no observadas.

## 2026-12-13 · Conciliación de OPS-01

La verificación del tablero y el cotejo independiente de la API del repositorio coinciden en las [asignaciones y eventos hasta el #62](../CALENDARIO.md#cronología-real). La segunda comprobación cubrió hitos y eventos de GitHub sin lectura directa de la vista. [Pauta visual](../README.md#diagramas-de-investigación).

```mermaid
flowchart LR
  Total[12 incidencias] --> Plan[11 con hito]
  Total --> Libre[PR-10 sin hito]
```

## 2026-12-13 · PR-10 y FIX

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [SRC-0135 y S-0237](../02-bibliografia/fix.md#control-local). Cuatro controles sobre ternas ficticias.

```mermaid
flowchart LR
  A[Dos entradas iguales en un grupo] --> B[Una repetición]
```

## 2026-12-13 · PR-10 y composición en TMF669

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [S-0238 y nueve controles](../02-bibliografia/asignaciones.md#control-de-herencia). El diagnóstico de definición no distingue obligación heredada y ausente.

```mermaid
flowchart LR
  P[Solo id] -->|Obligación heredada| F[Falla]
  P -->|Obligación eliminada| A[Pasa]
```

## 2026-12-13 · PR-10 y tipos de referencia

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [S-0239](../02-bibliografia/asignaciones.md#tipo-de-referencia-y-tipo-referido). Dos controles de documento y diez de cuerpos sintéticos.

```mermaid
flowchart LR
  A[Diez casos] --> B[Siete pasan estructura]
  B --> C[Cinco pasan también la regla local]
```

## 2026-12-13 · PR-10 y validación de EPCIS

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [SRC-0137 y S-0240](../02-bibliografia/epcis.md#validación-json). Huella del JSON normalizado. SHACL pendiente.

**Adenda de 2026-12-16 · reconstrucción EPCIS/CBV (#123).** En siete fixtures reconstruidos se observaron XSD 6/7 y JSON Schema 5/7. El SHACL original falló al cargar sus formas antes de evaluar datos; un fragmento derivado se probó solo como diagnóstico experimental y no sustituye el original. No es reproducción de #104 ni una declaración de conformidad. Las solicitudes #116 y #117 permanecen abiertas. Véase [PR #123](https://github.com/xiidigital/PartyRole-Spec/pull/123).

```mermaid
flowchart LR
  F[7 fixtures reconstruidos] --> X[XSD: 6/7]
  F --> J[JSON Schema: 5/7]
  S[SHACL original] --> E[error al cargar formas]
  D[fragmento diagnóstico derivado] -. experimental .-> S
  E --> N[sin evaluación SHACL ni conformidad]
```

```mermaid
flowchart LR
  A[Cuatro documentos] --> B[Tres aceptados]
  A --> C[Uno sin destination rechazado]
```

## 2026-12-13 · PR-10 y DDEX ERN

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [S-0241–0244 y cuatro controles locales](../02-bibliografia/ddex.md#cuatro-controles-locales). Pendientes XSD y AVS.

```mermaid
flowchart LR
  A[XML bien formado con P8] --> B[Cero coincidencias locales]
```

## 2026-12-13 · PR-02 y lectura de segunda etapa

[#2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Pases](../02-bibliografia/pases-piloto.md). Hora de México. Loebe, Boella y van der Torre, Calafiore et al. y Asuquo y Usip leídos e incluidos; Trubina, Natanson y Witt en acceso pendiente documentado; SRC-0001 a SRC-0003 incluidas con pasajes. Fales y SRC-0005 siguen pendientes de que Niji entregue los documentos. [Véase el corte complementario posterior](#piloto-diez-registros-nuevos).

## 2026-12-13 · PR-03 y originales del rastreo

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Originales](../02-bibliografia/originales-rastreo.md). Hora de México. Donnelly y Bird cotejados; Turner en acceso pendiente. F-0001 reforzado y matizado, sigue provisional.

## 2026-12-13 · PR-04 y DOLCE-Lite/DnS

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [SRC-0142, SRC-0143 y S-0245–0246](../02-bibliografia/dolce.md#seguimiento-pr-04). Los PR #71 y #72 se fusionaron durante el ciclo y este trabajo se reconcilió sobre el `main` resultante. El rol de DnS es un concepto definido por una descripción; tercera unidad de comparación para F-0001. Pendientes: vigencia del desempeño sin índice temporal en el artefacto y cotejo de F-0001 con PR-03.

## 2026-12-13 · PR-03 y salientes prioritarias

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [Salientes](../02-bibliografia/salientes-prioritarias.md). Hora de México; tras la pausa de trabajo registrada hasta las 00:40 del 2026-12-14. Vieu et al. (2008, SRC-0145) y Barton et al. (2018, SRC-0146) cotejados en texto completo; Mizoguchi et al. (2015, SRC-0144) en acceso pendiente con resumen y antecedente de 2012 corroborados. F-0001 reforzado y precisado, sigue provisional. Rama apilada sobre `pr-04-dolce` (PR #73); orden de fusión #73 → este PR.

## 2026-12-14 · PR-04 y archivos OWL en el repo

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [DOLCE-Lite/DnS](../02-bibliografia/dolce.md#seguimiento-pr-04). Hora de México. A petición expresa de César Benjamín, los artefactos SRC-0142 y SRC-0143 se copiaron a `ref/pub/` tras descargarlos de las URL citadas y verificar su SHA-256 contra el registrado el 2026-12-13. Sin licencia declarada en cabecera; se conservan URL y huella en la ficha y en `fuentes.csv`.

## 2026-12-14 · Cotejo cruzado F-0001

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [PR #73](https://github.com/xiidigital/PartyRole-Spec/pull/73) · [F-0001](../08-vacios-investigacion/registro-hallazgos.md#seguimiento-pr-03). Hora de México. Se verificaron las copias locales de SRC-0142 y SRC-0143 por SHA-256 y se integró en F-0001 la nota de que DnS representa el rol como concepto definido por una descripción. La representación puede conservar una posición sin desempeñante ni situación satisfaciente, pero `played-by` no aporta índice temporal propio. BFO, gUFO y DnS quedan como unidades no equivalentes; F-0001 conserva carácter provisional. Textos pendientes: Turner (2011), Mizoguchi et al. (2015) y rastreo reproducible con conteos.

## 2026-12-14 · PR-01 e inventario de atribuciones pendientes

[#4](https://github.com/xiidigital/PartyRole-Spec/issues/4) · [Inventario](../00-proyecto/discusiones-previas.md#inventario-pendientes). Hora de México; reclamo registrado en el issue de coordinación OPS-03 y en #4, sin tomar la línea PR-10 reclamada en #75. Ocho atribuciones de marzo–noviembre quedan inventariadas con el original que resolvería cada una; ninguna es discrepancia localizada, sino respaldo retrospectivo sin original disponible. Se corrigieron dos filas de procedencia que habían quedado desactualizadas: SRC-0001 a SRC-0003 ya están leídas e incluidas con pasajes, y la evaluación de estándares tempranos avanza en PR-10 sin acreditar su mención histórica. Cierre propuesto por dos vías: cotejo con originales o decisión explícita de consolidar con el alcance cotejado. Rama apilada sobre `pr-04-dolce` (que ya incorpora las salientes de PR-03 tras fusionarse el #74 en esa rama el 2026-12-14); orden de fusión #73 → este PR.

## 2026-12-14 · PR-10 y distinción entre posición, obligación y ejercicio

[#105](https://github.com/xiidigital/PartyRole-Spec/issues/105) · [Síntesis conceptual](../02-bibliografia/posicion-obligacion-ejercicio.md). Hora de México. El cotejo dirigido de Witt y Mizoguchi et al. permite distinguir ocupación, aplicabilidad normativa, expectativa de evento, participación y ejercicio documentado. La matriz separa además obligación, mandato legal y permiso técnico. Se enlazan los criterios de no completitud de #84 y de enlace explícito de #85 sin repetir sus casos. Este bloque no ejecutó pruebas ni modificó PR-03, F-0001 o los bloques UBL y EPCIS.

## 2026-12-15 · PR-10 y clasificación de errores EN 16931

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Réplica EN 16931](../registro-investigacion/replicacion/29-ubl/EN16931/README.md) · [PR #109](https://github.com/xiidigital/PartyRole-Spec/pull/109). Se abrió el ZIP desde los mismos bytes cuya huella se verificó; los errores de transformación se cuentan aparte de las aserciones y por separado para ejemplos y mutaciones. La réplica procesó 27 casos y produjo 26 SVRL; la mutación D conserva `XPTY0004` del diagnóstico nativo y la ruta sin código queda sin clasificar. No se ejecutó XSD: la descarga oficial de OASIS respondió HTTP 403.

```mermaid
flowchart LR
  P[Bytes del ZIP con SHA verificado] --> X[XSLT EN 16931]
  X --> R[27 casos; 26 SVRL]
  X -. HTTP 403 .-> N[XSD UBL 2.1 pendiente]
```


## 2026-12-16 · Conciliación de versiones SID e ISO 20022 (#124)

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [#124](https://github.com/xiidigital/PartyRole-Spec/pull/124) · [Resultado por solicitud y paquete reproducible](../registro-investigacion/replicacion/29-versiones-110-117/README.md#resultado-por-solicitud) · [Cotejo SID v26.0.0](../02-bibliografia/sid.md#sid-v26-0). GB922-72 v26.0.0 quedó leído y cotejado en #115; 25.5.0 se retiró en #114 sin lectura ni comparación longitudinal. En ISO 20022, el MDR aprobado y XSD .12 se refieren a `pain.001.001.12`; el XSD .11 de #112 permanece como evidencia estructural separada. En ese corte anterior aún no se habían verificado las cláusulas de Open-edi; véase la [actualización de la serie 15944](#open-edi-15944). En EPCIS, #116 conserva la discrepancia de huella y #117 el error de carga SHACL; no se informan conformidad ni cierre de esas solicitudes.

```mermaid
flowchart LR
  SID26["SID GB922-72 v26.0.0 leído: #115"] --> SID1["evidencia de una edición"]
  SID25["SID v25.5.0 retirada sin cotejo: #114"] --> NO["sin comparación longitudinal"]
  MDR["MDR aprobado + XSD pain.001.001.12"] --> V12["alcance .12"]
  X11["XSD pain.001.001.11"] --> V11["evidencia estructural separada"]
  O["Open-edi: corte anterior de #124"] --> P["#110 actualizado en el cotejo siguiente"]
  S["SHACL EPCIS original"] --> E["error de carga; sin evaluación"]
```

<a id="open-edi-15944"></a>

## Serie Open-edi 15944 · PR-10

15 de diciembre de 2026 (CDMX). [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [#110](https://github.com/xiidigital/PartyRole-Spec/issues/110#issuecomment-7760127341) · [Cotejo y localizadores](../02-bibliografia/open-edi.md#evidencia-por-parte). Se verificó la Parte 4:2015, SRC-0040; sus cláusulas sobre colaboraciones, estados y reglas respaldan el cierre documental. Se registraron doce referencias complementarias, SRC-0160–0171, con niveles por edición. La Parte 7 base y Amd 2 quedan en ficha; Amd 1 tiene lectura selectiva. No se redistribuyeron los PDF ni se declaró conformidad. El [contraste con BPMN, PROV, EPCIS y UBL](https://github.com/xiidigital/PartyRole-Spec/blob/45fa3d8f0f10bd3934e350bcc6260404808f2875/registro-investigacion/salida-fase-0.md#open-edi-frente-a-cuatro-casos-ya-documentados) está en #129; #29 sigue abierto.

```mermaid
flowchart LR
  C["Cotejo dirigido: Parte 4:2015"] --> D["#110 cerrado"]
  B["Doce referencias complementarias"] --> E["Nivel de lectura por edición"]
  D --> P["#29: contraste e integración"]
  E --> P
```

<a id="piloto-diez-registros-nuevos"></a>

## 2026-12-15 · PR-02: diez registros nuevos y cotejo posterior

[#2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Criterios de salida y reproducción](salida-fase-0.md#piloto-décimo-registro-nuevo). No se repitió la consulta. En la exportación archivada de OpenAlex, la posición 11 (W3012288473, Witt 2020) completa diez registros nuevos tras descontar el duplicado de SRC-0002: diez nuevos son un E1 y nueve pases. El capítulo de 2020 no se ha leído completo y no sustituye al libro de 2023. Se conservaron las 13 filas históricas y la procedencia separada de Crossref. La comprobación usa las exportaciones existentes.

El cotejo posterior confirma SRC-0005 ([#77](https://github.com/xiidigital/PartyRole-Spec/issues/77#issuecomment-7716470370)), Trubina ([#79](https://github.com/xiidigital/PartyRole-Spec/issues/79#issuecomment-7716474816)) y el libro de Witt ([#81](https://github.com/xiidigital/PartyRole-Spec/issues/81#issuecomment-7716478534)). Fales y Natanson no se leyeron por falta de acceso. Las entradas previas permanecen como cortes históricos. El piloto no ratifica E-06 ni cierra el mapa.


## 2026-12-16 · Cierre metodológico de fase 0

[Verificación final en main](salida-fase-0.md#verificación-final-y-relevo-a-fase-1) · [Conciliación del piloto](piloto-cierre-fase-0.csv) · [Hoja de ruta](../ROADMAP.md). Se verificó el piloto en el árbol integrado, se conservó el corte histórico y se documentaron las decisiones de la segunda etapa. Comienza fase 1 bajo E-05; E-06 no se ratifica y se mantienen explícitos los límites de cobertura y de acceso.

## 2026-12-16 · PR-12: primer lote E-05 de fase 1

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · S-0260–S-0262 · [Programa, exportaciones, decisiones y regla de parada](replicacion/fase-1-roles/README.md). Se cribaron 100 registros de OpenAlex y 100 de Crossref por separado. OpenAlex tuvo 22 pertinentes y devolvió HTTP 401 al seguir el cursor sin clave; Crossref tuvo 7 pertinentes, por lo que se detuvo conforme a E-05. Cuatro DOI compartidos; no se modificó el piloto ni se consultó Scopus. Dos reproducciones locales con las entradas archivadas coincidieron byte a byte.

## 2026-12-16 · Ruta independiente OpenAlex p. 2 y S-0268

[#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [PR-12/#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · revisión de [#141](https://github.com/xiidigital/PartyRole-Spec/pull/141), [#139](https://github.com/xiidigital/PartyRole-Spec/pull/139), [#138](https://github.com/xiidigital/PartyRole-Spec/pull/138) y [#140](https://github.com/xiidigital/PartyRole-Spec/pull/140). En una copia limpia del head `4b291cc2`, OpenAlex p. 2 se reprodujo con 100 títulos por ID estable y su CSV coincidió byte a byte; S-0268 reconstruyó sus 33 decisiones y pasó ocho verificaciones. Sus únicos insumos son la primera página ya integrada en #132 y las trazas por DOI; ambos bloques se reproducen sin archivos ignorados. No se reanudó E-05: hay 200/270 obras declaradas y se paró por 0/100 pertinentes. Crossref no se repitió y Scopus no se consultó.

El control limpio encontró que el manifiesto antiguo de PR-14 requería un PDF SRC-0175 ausente. No hay destino autorizado de conservación durable identificado; por ello #141 excluye el análisis SRC-0175, su ficha y sus derivados, además de PR-13 y SRC-0172/0173. Esos avances permanecen en la cadena original; no se elimina ni se reescribe allí trabajo. El P1 de recuentos de #140 sigue abierto.

```mermaid
flowchart LR
  M[main: #132] --> P2[#136 · OpenAlex p. 2]
  M --> D[#138 · S-0268, cruce DOI p. 1]
  P2 --> ALT[#141 · solo p. 2 + S-0268]
  D --> ALT
  R[#139 · cadena original] --> Q[#138]
  Q --> H[#140 · S-0269; P1 abierto]
```

#141 no debe integrarse junto con #138/#139 sin retirar duplicados. Si #141 se elige para `main`, no fusionar #138 (S-0268 ya incluido); cotejar #139 para conservar únicamente su contenido todavía ausente, tras resolver los P1 de archivo de PR-13 y de acceso/retención de SRC-0175. Mantener #140 fuera hasta revisar su P1 de recuentos; no se fusionó ningún PR.

## 2026-12-16 · S-0270 · 03:10 CDMX

Se leyó de forma dirigida la versión publicada de Friedrichs y Sommer (2025), DOI 10.1177/13540661241304533, depositada por LSE Research Online bajo CC BY 4.0. El PDF de repositorio se verificó como VoR, 27 páginas, SHA-256 `265d2b50da3675d6e30d43597f55db8effe6582f69a5837bbe8fe5bb34476994`; se archivó con atribución en `ref/pub/pdf/`. La ruta del PDF editorial devolvió un control anti-bot; se conserva la procedencia institucional real. S-0270 (#142) y SRC-0178 documentan que concepción/expectativas no equivalen por sí mismas a ejercicio del rol. No se replicó el análisis de 250 documentos ni el apéndice. E-05 y su parada no cambiaron; #29 conserva su alcance. La integración conserva por separado el cribado S-0268 publicado por #141 y el contraste de S-0270.

Extensiones de S-0270: [#149](https://github.com/xiidigital/PartyRole-Spec/pull/149) separa expectativa comunicada e interpretación recibida. [#150](https://github.com/xiidigital/PartyRole-Spec/pull/150) documenta una rectificación enlazada que conserva las lecturas previas y distingue episodios con mensajes idénticos. Son controles sintéticos reproducibles: no acreditan asignación ni ejercicio. Se conserva el registro S-0268 en la bitácora de búsquedas sin duplicarlo.

## 2026-12-16 · S-0272 · Cotejo acotado de KIMAS

[#145](https://github.com/xiidigital/PartyRole-Spec/issues/145) · [#146](https://github.com/xiidigital/PartyRole-Spec/pull/146) · [Registro y reproducción](replicacion/fase-1-contrastes/S-0272/README.md). Se cotejó la identidad bibliográfica del DOI `10.1109/KIMAS.2003.1245051` y su resumen. Su interés es la relación entre agentes, roles y contexto organizativo; lo disponible no verifica una asignación Party–Role ni evidencia de ejercicio. No se acreditaron la versión exacta de la copia localizada ni permisos de archivo/redistribución, por lo que no se incorporó PDF ni se asignó SRC. El límite de evidencia es metadatos y resumen. No se reanudó E-05, no se repitió la búsqueda Crossref por cadena y no se consultó Scopus.

## 2026-12-16 · S-0275 · compromisos en Comma

[#153](https://github.com/xiidigital/PartyRole-Spec/issues/153) · [PR #154](https://github.com/xiidigital/PartyRole-Spec/pull/154) · [SRC-0179](../02-bibliografia/SRC-0179.md) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Contraste complementario de #135; no sustituye el cotejo de Boella. Se añadieron el expediente, el diagrama, la prueba y el seguimiento, sin alterar PR-12, S-0268, S-0270 ni S-0272.

El archivo de referencia conserva el elemento JATS PMC4634947.1, 101128 bytes, SHA-256 `6d4610d2ab455029b92a12a1d13ca90afaa5a15a1cd326019826f361f5eb3928`, DOI `10.1371/journal.pone.0141202`, CC BY 4.0. No se conservan los gráficos, el suplemento, el PDF ni la captura HTML antigua en el árbol de integración. La historia previa de la rama del PR no forma parte del cambio que se integra por squash.

El fixture sintético se ejecutó dos veces con salidas idénticas a `resultado.json`: cuatro casos, 28 aserciones, SHA-256 `a43e4aef3626308eb58b7fa78653bb7f8e4f18033e208e6fa281b1e5132da25d`. No replica la evaluación empírica ni acredita nombramiento, autoridad, delegación o ejercicio. No se reanudaron búsquedas.

## 2026-12-16 · PR-04 · proyección de tipo, portador y contexto

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PR #156](https://github.com/xiidigital/PartyRole-Spec/pull/156) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7791727069) · [registro y reproducción](replicacion/08-unidades-partyrole-contexto/README.md). El fixture sintético separa una etiqueta/tipo común, dos pares portador–tipo y tres asignaciones representadas por separado. Al verificar la tabla primaria ARTS ODM 7.3 se confirmó que PartyRoleAssignment enumera PartyRoleAssignmentID, PartyID, PartyRoleTypeCode, estado y fechas, sin columna de contexto; context_id se declara solo en el fixture, no como campo nativo ARTS ni TMF669. La proyección contextual conserva ahora los IDs técnicos del recurso PartyRole TMF y de la fila PartyRoleAssignment ARTS. La agrupación por tipo o por par portador–tipo pierde IDs y distinciones de origen, por lo que conservar tres filas en una proyección no se presenta como transformación reversible. El diagrama deja como incógnita cuántos roles BFO, si alguno, corresponden a P2 entre C1/C2. Reproducción: dos ejecuciones temporales se cotejan con resultado.json y repeticion.json, entre sí, y con SHA256SUMS. No prueba equivalencia ontológica, ejecución de TMF/ARTS ni identidad ontológica de IDs técnicos. Próxima acción: en #8 decidir si la prueba añade cobertura frente a #29. PR #156 permanece abierto para revisión independiente.

## 2026-12-16 · PR-04 · conciliación editorial de #156

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [PR #156](https://github.com/xiidigital/PartyRole-Spec/pull/156) · [PR #158 integrado](https://github.com/xiidigital/PartyRole-Spec/pull/158) · [commit de integración de #156](https://github.com/xiidigital/PartyRole-Spec/commit/ca334796dcc969311c8692a03f1cfa138c5b67c2). La nota del 16 de diciembre se conserva como registro del estado observado entonces. PR #156 se fusionó en main en el commit indicado; #8 sigue abierto para decidir si el caso añade cobertura frente a #29. Esta conciliación actualiza la trazabilidad editorial, sin cambiar la evidencia ni esa decisión.

## 2026-12-17 · #29 · Correspondencia W3C ORG y TMF669

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Decisión provisional en el tesauro de perfiles](../02-bibliografia/perfiles.md#decision-org-role-tmf-partyrole) · SRC-0023 · SRC-0045. Se cotejaron W3C ORG REC 2014-01-16 (§§2.2, 5.3.4–5.3.5) y TMF669 Party Role Management v5.0.0 (`#/components/schemas/PartyRole`, revisión fijada en la ficha). La clase ORG Role se distingue de Membership; el esquema TMF define un recurso contextual de PartyRole con participante y rol. No se propone una relación SKOS entre esos elementos. El contraejemplo y diagrama son sintéticos; no prueban correspondencia entre Membership y PartyRole ni ejercicio observado. No se asignaron IDs nuevos ni se reanudaron búsquedas.

## 2026-12-16 · PR-10 · matriz direccional Party–Role

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PR #160](https://github.com/xiidigital/PartyRole-Spec/pull/160) · [reclamo aditivo en #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7795650731). Se añadió en STATUS y el índice un enlace a la matriz direccional y su reproducción; esta adenda enlaza la matriz comparativa con el paquete. En C1 se aclara que el contexto externo y el ID omitidos corresponden a una decisión sintética de proyección, no a una limitación general de TMF669, y que la función contable UBL no es equivalente al tipo ARTS VENDOR. Se verificaron las columnas y localizadores de W3C ORG, TMF632/669, ARTS ODM y UBL 2.1; la fila ARTS no incorpora un campo de contexto que la fuente no declara. El fixture continúa siendo sintético: no valida XSD completo, conformidad TMF, autoridad ni ejercicio.

## 2026-12-17 · PR-10 · Parte 7 y servicios PartyRelationship

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · coordinación [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [registro por fuente](../02-bibliografia/open-edi.md#evidencia-por-parte) · [cotejo estático OFBiz 24.09.09](replicacion/29-ofbiz-relaciones/README.md). La ficha oficial de ISO confirma la base 15944-7:2009, edición 1, publicada en 2009-12 y confirmada en 2025; la ficha de Amd 2 confirma edición 1, 2026-09, 93 páginas y aplicación a la base. No se verificaron entradas, cláusulas o páginas para Persona, función, participación, delegación o contexto; tampoco se decide si Amd 2 agrega, reemplaza o deja intacto un término. Amd 1 queda separado. El cotejo de OFBiz está fijado a código y rutas en una revisión oficial; no se instaló ni ejecutó el sistema y no se observó persistencia ni EntityAuditLog. No se cerró #29.


## 2026-12-17 · PR-10 · seguimiento de revisión de OFBiz

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PR integrado #163](https://github.com/xiidigital/PartyRole-Spec/pull/163) · [nota y reproducción](replicacion/29-ofbiz-relaciones/README.md) · [manifiesto SRC-0010](../ref/pub/SRC-0010_ofbiz-71067f24_manifest.json). Sobre main `4f3d5d97ab9f927dcd738c490157d463302a0c2f`, se verificó en un bare checkout limpio del tag oficial `release24.09.09` que `git rev-parse <commit>:<ruta>` y `git show <commit>:<ruta>` resuelven los blobs y localizadores documentados. Los rangos de alta/actualización/baja y auditoría se precisaron por símbolo; no se confió en el visor web. Se archivaron seis fuentes textuales con encabezados ASF y Apache-2.0; los blobs y SHA-256 del modelo, LICENSE y NOTICE ya existentes coinciden exactamente, por lo que no se duplicaron. Dos verificaciones desde copias limpias pasan byte a byte y por rango. Esto corrige la trazabilidad de fuentes; no ejecuta OFBiz ni demuestra persistencia o conducta. La observación sobre archivo de fuentes queda documentada con un candidato de seguimiento; la revisión automática de rangos se contrasta con los objetos exactos y permanece sujeta a revisión independiente. No se retomó ISO ni se incorporaron PDFs.

## 2026-12-17 · PR-04 · cobertura, vacancia y ejercicio

[#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [PR #167](https://github.com/xiidigital/PartyRole-Spec/pull/167) · coordinación en [#76, reclamo PR-04](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7800545007) y [registro del orden de archivos compartidos](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7800840506) · [paquete reproducible](replicacion/08-cobertura-vacancia-ejercicio/README.md)

La revisión automática del head inicial señaló dos P1. Se corrigió el criterio temporal de las filas de asignación: coincidencia exacta de posición, tipo y contexto más intersección no vacía entre intervalos ISO semiabiertos [inicio, fin); las declaraciones de vacancia mantienen alcance exacto y exigen el tipo explícito `explicit_vacancy_declaration`. Se añadieron los casos G (asignación del 10–20 de abril, solapamiento parcial) y H (inicio exactamente en el fin exclusivo, sin intersección); F permanece fuera del intervalo. Una declaración no tipada no cuenta. La evidencia contradictoria para el mismo alcance se rechaza como fuera del fixture.

Se tradujeron al español las explicaciones, resultados narrativos y límites; claves, IDs y códigos técnicos se conservaron. El paquete solo usa datos sintéticos y los artefactos ya integrados; no afirma una regla universal, una vacancia ontológica ni que no haya ocurrido ejercicio. Dos ejecuciones limpias coinciden entre sí, con el resultado esperado y las trazas; SHA256SUMS verifica seis archivos. STATUS actualiza únicamente la fila PR-04; no se modifican la fila PR-12, el índice ni el resto del seguimiento. #8 permanece abierto y queda pendiente la revisión independiente del nuevo head.

## 2026-12-17 · PR-03 · seguimiento del cotejo de Duncan (04:01 CDMX)

[#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [reclamo acotado #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7802281488) · [PR #168](https://github.com/xiidigital/PartyRole-Spec/pull/168) · [ficha del rastreo](../02-bibliografia/originales-rastreo.md#duncan-2017) · [tabla de llamadas](../02-bibliografia/rastreo-semillas.md).

Se actualizó solo la fila PR-03 de STATUS y se añadió esta adenda conforme a AGENTS.md. Duncan (2017), DOI 10.3233/AO-170175, §2.4, pp. impresas 16–17, coteja en una copia de autor visible el caso de un artefacto físico que no cumple la especificación; la ficha SAGE confirma los metadatos editoriales y declara derechos reservados. No se archivó el artículo. Duncan ya está incluido en las 14 obras distintas, de modo que el denominador no cambia; el cotejo no vuelve a inspeccionar visualmente la llamada en SRC-0003. F-0001 permanece provisional. La frase del registro de originales que presenta Turner (2011) como pendiente corresponde al corte histórico del 2026-12-13: el issue [#82](https://github.com/xiidigital/PartyRole-Spec/issues/82#issuecomment-7716477249) se cerró después tras cotejar las pp. 144 y 147 directamente, y STATUS ya lo enumera entre los cotejos (#82). Este PR no modifica ese archivo ni otros estados compartidos; queda como corrección editorial separada. No se modificaron otras filas ni el índice. No se cerraron #3 o #8.


### #169 · Alternativa al P1 de conservación · 2026-12-17

La página oficial del evento 115267 confirma metadatos y enlaces al roster y a Vote 001, pero el acceso de revisión a ambos PDF fue 403 y no hay aviso/licencia específica verificable para esos documentos. Los términos generales de House no establecen por sí solos derechos de cada archivo. No se archivan copias. Las transcripciones manuales previas de esas dos piezas quedan expresamente sin cotejo independiente; el join roster→voto y cualquier conclusión basada en ese join quedan exploratorios/no verificados. El acta GPO CHRG-118hhrg51118 se conserva descrita solo como fuente distinta de corroboración, no como sustituto. Se mantienen los controles P2 de campos, contexto, estado y mutaciones GPO. La fila y la adenda S-0272 de main se preservaron al reconciliar estos registros. El P1 continúa abierto.

## 2026-12-17 · E-08 · Auditoría retrospectiva del alcance de PR-12

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [enmienda E-08](../01-protocolo-investigacion/enmiendas.md#e08--alcance-tematico-de-la-recuperacion-de-roles) · [auditoría por fuente/derivado](replicacion/fase-1-roles/auditoria-alcance-E08.md). Se revisaron los lotes OpenAlex 1–2, Crossref 1, el cruce DOI S-0268 y los derivados #148/#155/#170/#149/#150. La coincidencia léxica no determina pertinencia. Solo SRC-0178 y S-0273/#148 se proponen fuera del corpus/síntesis activos tras lectura registrada; se preservan sus fichas y registros. OCS y KIMAS son candidatos formales acotados; Miyata es contextual; los demás no decididos quedan ambiguos y no activos. #149/#150 siguen sintéticos. Exportaciones, cursores, hashes, decisiones históricas y parada E-05 se conservan (OpenAlex 200/270; Crossref 7/100); no hubo consulta nueva. E-06 sigue propuesto. El verificador offline comprueba integridad/conteos/campos, no exhaustividad ni lectura integral.


## 2026-12-17 · Ampliación de E-08: cobertura de 300 filas recuperadas

[PR-12 / #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7815484404) · [PR #171](https://github.com/xiidigital/PartyRole-Spec/pull/171). Sobre las exportaciones originales (OpenAlex p. 1 y p. 2, Crossref p. 1) verifiqué 300 filas, 267 con DOI, 263 DOI distintos y cuatro coincidencias exactas entre índices; las cifras históricas por título siguen 22/33/45, 0/10/90 y 7/67/26. Separé las 33 filas S-0268 ya auditadas y enumeré las 267 restantes: 236 tienen DOI, 233 DOI distintos en la porción residual y 31 no tienen DOI. Las etiquetas E-05 y los archivos crudos/hash no cambiaron.

La nueva capa no convierte títulos en elegibilidad: 264 filas quedan ambiguas por metadata solamente; SRC-0172/0173 se conservan como candidatos de #139, 10.1007/s10670-025-01036-1 como lectura ya priorizada solo por título y 10.3233/apo-2007-043 se vincula al contraste previo #137 para evitar duplicación. Siete títulos con señales léxicas de género/cultura se marcan como alertas sin exclusión. #148 conserva su exclusión solo por lectura registrada; #155 queda desglosado por artefacto (OCS candidato, Miyata contextual). La [auditoría por fila](replicacion/fase-1-roles/auditoria-lotes-E08.md) distingue esos seguimientos, y propone seis expresiones OpenAlex con una sola primera página y sin cursor; no se ejecutó ninguna consulta.

Los verificadores E-08 existente y nuevo pasaron desde un árbol temporal limpio. Las dos salidas del inventario residual son idénticas, SHA-256 `a670dd8e62166e1c4b137f8966626b56db834de349c821101633ccd84a174f78`. La actualización propuesta del PR #171 conserva la misma rama; E-08 sigue pendiente de revisión. No se fusionó. El hallazgo P1 de revisión que exige reconciliar STATUS/índice/bitácora con #169 queda registrado en las filas PR-12; #169 no se modificó.

## 2026-12-17 · E-08 · Reemplazo limpio tras #169

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7817668866) · [PR #171 histórico](https://github.com/xiidigital/PartyRole-Spec/pull/171). Se abrió la ruta de reemplazo desde `main` `44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b`, preservando los lotes, hashes, S-0268 y el estado E-05; no se ejecutaron consultas y E-06 no se ratifica. De 267 filas residuales, 264 quedan ambiguas por metadatos y tres mantienen seguimiento previo: dos SRC-0172/0173 en #139 y una referencia ya cubierta por #137. #169 quedó integrado; sus P2 están atendidos, y la conservación/cotejo independiente (P1) sigue pendiente. S-0272/#170 y los avances de #169 se conservaron. El [PR #172 limpio](https://github.com/xiidigital/PartyRole-Spec/pull/172) queda sujeto a revisión independiente; #171 permanece abierto como historial. Texto nuevo referido a parties y roles.


## 2026-12-17 · E-08 · Corrección de cobertura de lecturas piloto PR-02

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación y plan](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7819702363) · [PR #172](https://github.com/xiidigital/PartyRole-Spec/pull/172) · [auditoría por fila](replicacion/fase-1-roles/auditoria-lotes-E08.md).

La revisión del P1 contrastó la matriz E-08 contra pases-piloto.md y piloto-cierre-fase-0.csv, sin repetir lecturas ni abrir fuentes. Por ID/DOI exacto se hallaron cinco filas de proveedor que representan cuatro obras: Loebe (W2121939662, DOI 10.3233/APO-2007-031; §§2.1–2.2, 3.1–3.7; RQ-03/06), Boella y van der Torre (W2099405401, DOI 10.1007/s10506-007-9030-8; manuscrito de autor de 2005, pp. 1–15, §§3–6; RQ-05), Calafiore et al. (W2760571717, DOI 10.4230/LIPIcs.COSIT.2017.6; §§3–5; RQ-03/04) y Asuquo y Usip (W2804814898, DOI 10.25046/aj030235; OpenAlex p. 1 y Crossref p. 1, misma obra por DOI; §3.1 y reglas 1–6; RQ-03/05/06). Los mecanismos y límites están enlazados desde cada fila a los pases existentes. Las cuatro tienen lectura completa registrada en el piloto; ninguna recibe inclusión/exclusión automática E-08. E-05, sus etiquetas y exportaciones permanecen sin cambios.

El recuento activo de las 267 filas residuales queda corregido: 259 ambiguas solo por metadatos, cinco filas/cuatro obras con lectura piloto previa pero sin adjudicación E-08, y tres seguimientos previos (#139 ×2; #137 ×1). Un control de mutación falla si un antecedente exacto vuelve a clasificarse como solo metadatos. Verificadores reproducidos dos veces; salida residual idéntica en ambas, SHA-256 db96235dbba3bfa53ad830a9d04c8b952313e245addb4885e4495956774acbb0. Manifiesto E-05: 26/26 entradas pasan. La revisión independiente de cobertura permanece pendiente.

## 2026-12-17 · E-08 · Enmienda del cruce exhaustivo con el piloto

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76, coordinación](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7820704837) · [PR #172](https://github.com/xiidigital/PartyRole-Spec/pull/172) · [cruce de 300 filas](replicacion/fase-1-roles/cruce-piloto-E08.csv) · [auditoría](replicacion/fase-1-roles/auditoria-lotes-E08.md).

La revisión independiente del segundo P1 motivó cotejar las 267 filas residuales y las 33 de S-0268 con IDs/DOI, `piloto.csv`, `piloto-cierre-fase-0.csv`, `semillas.md`, `pases-piloto.md`, bibliografía y notas de cierre ya versionadas. Sin consultas nuevas ni relectura de fuentes, el cruce reconoce 13 filas de proveedor/capa con identificador exacto o duplicado explícito, correspondientes a 10 obras: 12/9 en residuales y 1/1 en S-0268. Se preservan nivel y versión: cinco filas de lectura completa (cuatro obras), cinco de lectura dirigida/parcial (cuatro obras) y tres filas de metadatos/título sin contenido leído (dos obras). Masolo W7250647378 se une a SRC-0002 solo por el campo explícito `duplicado_de`, sin DOI propio. Trubina W4405285128 usa el cierre/#79 para pp. 112–114, no el pase inicial de resumen como si fuese su estado final. Witt 2023 W4381888725 queda lectura dirigida, no libro completo, y en espera S-0268; Witt 2020 W3012288473 es un capítulo distinto sin lectura completa. Una fila S-0268 comparte el título del libro Witt sin ID/DOI coincidente y permanece como ambigüedad separada.

Esta adenda corrige los conteos de la nota de seguimiento inmediatamente anterior, que reflejaba solo las cinco lecturas completas ya reconocidas. Recuento residual actualizado: 252 filas sin cruce piloto exacto y ambiguas solo por metadatos; 12 filas/9 obras con antecedente exacto; tres seguimientos previos (#139 ×2, #137 ×1). Del total de 300, 287 no tienen cruce exacto ID/DOI; dentro de ellas hay una coincidencia de título no resolutiva. La capa conserva las 33 decisiones S-0268, incluida su distribución histórica, y no toca las etiquetas/exportaciones E-05. Ninguna correspondencia resuelve inclusión o exclusión E-08 ni ratifica E-06. Dos corridas offline del verificador dieron el mismo SHA-256, `f6b2b1891e5b4081e29f7eaeb1c02cad0cc101d6fb0d7e2adf80864bf9c39914`; el manifiesto de 30 archivos y los tres hashes de exportación E-05 pasan. Los P1 quedan sin resolver hasta la revisión del head exacto y el cotejo independiente de Muse; no se fusiona.

## 2026-12-18 · PR-12 · Cobertura parcial de recuperación

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #180](https://github.com/xiidigital/PartyRole-Spec/pull/180) · [matriz de cobertura](replicacion/fase-1-roles/cobertura-plan-20261218.md).

La conciliación documental registra ejecución E-05 para 1 de las 11 cadenas y 2 de las 22 combinaciones cadena–proveedor: OpenAlex p. 1 y p. 2, y Crossref p. 1. Diez cadenas no tienen ejecución documentada en los registros revisados; esto no prueba que no se consultaran fuera de ellos. Las 300 filas recuperadas son registros de proveedor, no obras distintas. Las páginas completas activaron la parada E-05 por rendimiento, no por agotamiento de los totales declarados.

El intento OpenAlex p. 2 con HTTP 401 permanece como S-0262. La continuación HTTP 200 de 100/270 está documentada en consultas.json y en los artefactos de página, con sus huellas; la fila de éxito en la bitácora de búsquedas sigue pendiente de conciliación y no se modifica en esta adenda. No se documentó una consulta de citas entrantes ni una ronda saturada; no se concluye ausencia de citas.

Los 267 registros residuales y las 33 filas S-0268 conservan estados de la propuesta E-08: no constituyen una decisión de inclusión ni un corpus final. E-05 no cambia, E-06 no se ratifica, y esta conciliación no cierra #131 ni la fase 1. No hubo consultas nuevas.

## 2026-12-18 · PR-12 · dos variantes de modelado conceptual

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7836330594) · [PR #183](https://github.com/xiidigital/PartyRole-Spec/pull/183) · [paquete y método](replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/README.md). Se documentaron las consultas ya ejecutadas `"role" "conceptual modelling"` y `"role" "conceptual modeling"` en OpenAlex/Crossref; no se reejecutaron. El conjunto tiene 600 filas de proveedor y 37 apariciones etiquetadas `PERTINENTE_TITULO`: 16 para cada variante OpenAlex, 4 en Crossref `modeling` y 1 en Crossref `modelling`. El cruce de esas filas da 18 valores de clave de deduplicación, no un conteo verificado de obras únicas. OpenAlex paró en p. 2 con 4/100 por variante; Crossref paró en p. 1 con 1/100 y 4/100. Los totales declarados no prueban agotamiento. Sin lectura de texto completo, selección ni inclusión final; E-05 permanece igual, E-06/E-08 no se ratifican. La verificación desde el árbol versionado confirmó huellas, 600 filas, los 37 registros, las 18 claves y dos reproducciones limpias idénticas. STATUS e índice añaden adendas sin sustituir la fila histórica PR-12 ni los seguimientos de otros PR.


## 2026-12-19 · PR-12 · recuperación E-05 de las combinaciones pendientes

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete de evidencia y verificador](replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/README.md). El entorno nuevo tuvo 30 GB libres y el conector GitHub confirmó `cesarbenjamindotnet`. Se verificó presencia booleana de `OPENALEX_API_KEY`, sin leer ni guardar el valor. Crossref se consultó con las ocho cadenas literales, `query.title`, corte 2026-12-12, 100 filas y cursor inicial `*`. Tras revisar títulos y corregir falsos positivos, las paradas E-05 válidas quedaron en 100 filas para siete celdas y 200 para la consulta de agentes/ontología organizacional: 900 filas, 38 P por título y 100 claves de obra por celda, 900 sumadas entre celdas. Las filas P son candidatas de lectura, no inclusiones; no se consultaron resúmenes ni texto completo. Las páginas sobrantes ya recuperadas se conservan separadas y no se cuentan. La paginación automática quedó suspendida hasta que una revisión humana registrada de la página previa autorice continuar. OpenAlex devolvió HTTP 400 en las ocho consultas porque no admite `title_and_abstract.search`; los errores no se registran como cero y no se sustituyeron por búsqueda de texto completo. El verificador offline confirmó filas, recibos, recuentos de cribado y parada E-05. No se cambió el protocolo ni se cerró #131.


## 2026-12-19 · PR-12 · corrección de sintaxis OpenAlex y cierre de recuperación E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [datos, recibos y verificador](replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/README.md). Se cotejó el protocolo E-05 y las guías oficiales de OpenAlex: title_and_abstract.search debe ir integrado al parámetro filter como filter=to_publication_date:2026-12-12,title_and_abstract.search:<consulta>. Los ocho HTTP 400 anteriores se debieron a que el cliente los envió como parámetros separados; se conservaron en archivos *-http400.json. Con urlencode y la clave solo en Authorization: Bearer, las ocho consultas corregidas devolvieron HTTP 200. Se recuperó y revisó la primera página de cada consulta; hubo páginas completas bajo 10 % P o agotamiento real antes de 100 filas. OpenAlex suma 441 filas/20 P; Crossref, 900/38 P. El cero de OpenAlex para la cadena 4 se distingue de los errores históricos. Los P son candidatos de título, no inclusión; no se consultaron resúmenes ni texto completo. El verificador offline pasó en 16/16 celdas. No se modificó E-05 ni se cerró #131.

### 2026-12-22 · PR-03 · cotejo dirigido O12 Toyoshima (2020b)

Sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`, registré en STATUS y el índice la lectura contenida en [#228](https://github.com/xiidigital/PartyRole-Spec/pull/228), sin modificar su evidencia ni cambiar #207. Comprobé el localizador frente a la nota versionada: §2.2, definición y realización en p. 65 con continuación del ejemplo en p. 66; la distinción de disposiciones de individuo/tipo está en p. 66. El localizador corregido responde al hallazgo; no resolví su estado de hilo. La identidad editorial se asocia al DOI `10.3233/AO-190219`; el registro atribuye la carga pública a Toyoshima y conserva el aviso de copyright. No hay copia versionada ni igualdad de bytes con la edición editorial demostrada. Sigue separado #227 por las dos micro-ubicaciones de SRC-0003, que no se reabrió. Esta lectura de O12 no añade obra, mención ni inclusión. En el contraste con #241, los pares de su cohorte de 30 I no sustituyen el original ni las llamadas de O12. No consulté fuentes ni descargué archivos.

### 2026-12-20 · PR-12 · precisión del corte de cobertura E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete, datos y verificadores](replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/README.md) · [conciliación de alcance](https://github.com/xiidigital/PartyRole-Spec/commit/c44480f7660355fb1de65ad79c700da316812dc7). Se precisa el estado documental sin alterar la cronología previa: las 22 combinaciones están documentadas, con 16 en este branch de #240 y seis ya integradas. Las 26 páginas y 2.241 apariciones corresponden al corte operativo histórico. Crossref-03 p2 conserva 7/100 P en su traza; la relectura homogénea 11/100 no la reemplaza ni adjudica la discrepancia. Si se adoptara ese 11/100, las páginas 3–5 ya archivadas llevarían condicionalmente al tope de 500 filas, no al agotamiento del total declarado. Las sobrelecturas no se agregan al corte histórico. No se cierra la adjudicación, #131 ni la fase 1; no hubo consultas nuevas.

### 2026-12-20 · PR-12 · citas entrantes de cuatro candidatas con P de texto

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete, recibos y verificador](replicacion/fase-1-roles/citas-entrantes-r3-20261220/README.md). Tras cotejar título, DOI, autor inicial y año en los registros R2, se consultó OpenAlex una vez por cada candidata con P de etapa 2 usada para contraste: Hulstijn, Weigand et al., Oruç–Aßmann y Grote. Se usó `filter=cites:<ID>,to_publication_date:2026-12-12`, `per_page=100`, cursor inicial `*`, y solo ID/DOI/título/año/autorías. La clave viajó exclusivamente en el encabezado Bearer; se verificó presencia sin leer ni guardar su valor. HTTP 200 en las cuatro; tres ceros reales y dos pares para Weigand, todos en una página. El cribado por título dio una P y una E1. La P (COMPASS, W7166826703) se cotejó de manera dirigida en el resumen y §§3, 3.1 y 7 de la edición ACL 2026; se decidió E1 por alcance porque evalúa políticas organizacionales para chatbots y no representa parties ni asignaciones o ejercicio de rol. El otro título de Weigand fue E1 bibliométrico. No hay inclusión formal ni nuevas obras elegibles en esta tanda; no equivale a saturación global. El verificador offline confirmó cuatro recibos, dos pares únicos y las dos decisiones. La fase 1 y #131 siguen abiertos.

### 2026-12-20 · PR-12 · cinco candidatas de R1/B1 para comparación

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [matriz de cotejo](replicacion/fase-1-roles/evaluacion-r1-b1-candidatas-20261220/README.md). Se verificaron las cinco propuestas de etapa 2 de [#235](https://github.com/xiidigital/PartyRole-Spec/pull/235) contra sus localizadores fijados. Cuatro ya tenían P en título/metadatos; W3161906559 estaba como prioridad B1 pendiente de resumen. Su ficha editorial y repositorio institucional muestran en el resumen roles y role mixins, por lo que agregué P de etapa 1 en el registro nuevo sin cambiar el estado histórico B1. Las cinco obras pasan como P de etapa 2 a comparación; sus procedencias se concilian en 10 pares R1/R2. No se cambia `piloto.csv`, no se aprueba inclusión formal y se conserva el límite de que el mecanismo conceptual no acredita asignación o acto real. Verificador offline y huellas pasan. Siguiente paso: ronda `cites` por estos cinco IDs, una página revisada antes de continuar.

### 2026-12-20 · PR-12 · recuperación y cribado inicial de citas R4

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete, recibos y verificador](replicacion/fase-1-roles/citas-entrantes-r4-20261220/README.md). Se verificaron las cinco semillas del cotejo R1/B1 y se consultó `cites` una vez por ID con corte E-05, cursor inicial y 100 por página. OpenAlex respondió HTTP 200 en todas: 14, 86, 0, 53 y 1 filas. Cada respuesta quedó agotada en la página 1; la de 0 es cero real. El paquete conserva 154 aristas y cribó las 154: 111 P pendientes de resumen/texto, 23 E1 por título/metadatos y 20 D por ID ya presente; W3199651620 aparece en dos semillas y queda una sola obra con dos procedencias. No se infiere inclusión ni saturación. Verificador read-only confirmado. La siguiente tarea es revisar las P por resumen/texto y conciliar versiones antes de cualquier decisión final de inclusión.

### 2026-12-20 · PR-12 · adjudicación de la cola prioritaria de #131

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [adjudicación y reproducción](replicacion/fase-1-roles/adjudicacion-cohorte-15-20261220/README.md). Apliqué el instrumento vigente a la cola de 15 IDs que #131 identificó. Se registran nueve I en `piloto.csv`: cuatro textos ya evaluados, cuatro de las cinco candidatas R1/B1 y la lectura previa de Boella reutilizada sin repetirla. W2998269553 se conserva como comparador contextual. E-CARGO queda A por versión; Kozaki, Meertens, Guizzardi y Fukazawa quedan pendientes de texto/versión, sin inferir inclusión o exclusión desde el resumen. La R3 de las cuatro I textuales produjo cero nuevas elegibles. La R4 queda recuperada, aunque sus 111 apariciones P corresponden a 110 IDs únicos y requieren etapa 2. No se cambió E-05, no se ratificó E-08 y no se declara finalizada la fase 1.


### 2026-12-24 · PR-12 · conciliación del cotejo de procedencia Kühn 2014

[#231](https://github.com/xiidigital/PartyRole-Spec/pull/231) conserva la [adenda](replicacion/fase-1-roles/cotejo-procedencia-r1-kuhn-2014-qucosa.md). Verifiqué la fila R1 de W1895539387 y DOI 10.1007/978-3-319-11245-9_8 en `cribado-163-obras.csv`, blob `24dcbaa73dcc914e91d74dde736f712424c98393`, línea 13. Se distingue la coincidencia de fichas Qucosa/Springer del cotejo previo de pasajes (#131, comentario 7832400269). El PDF no fue legible en ese cotejo de metadatos, no se reintentó y no hay permiso de redistribución comprobado. Se conserva P de origen y no se añade una decisión formal. CROM 2015 (#188) sigue siendo otra obra.

### 2026-12-20 · PR-12 · relectura aditiva de citas entrantes R4

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240) · [paquete, recibos y verificador](replicacion/fase-1-roles/citas-entrantes-r4-20261220/README.md). Se enriquecieron por ID las 110 obras únicas que tenían P en el cribado histórico, con tres lotes OpenAlex HTTP 200 de 40, 40 y 30 IDs; se conservaron únicamente metadatos bibliográficos, presencia/longitud/huella de resumen y recibos saneados. No hubo nueva consulta de citas. Había resumen para 79 obras y faltaba para 31. El cribado aditivo por título/resumen dio 40 P que requieren texto completo, 47 D sin exclusión definitiva y 23 E1; las 111 apariciones R4 originales preservan sus procedencias y no se reetiquetan. El verificador confirma 110 IDs, 111 apariciones, 40/47/23, referencias a recibos y controles negativos. No hay inclusión formal de estas citas; 40 textos completos y 47 dudosas aún requieren revisión, así que la fase 1 permanece abierta.


### 2026-12-20 · PR-12 · localización de textos R4

Para los 40 IDs P se consultó OpenAlex por ID exacto y solo para campos `open_access`, ubicaciones y versión. El recibo [acceso-texto-completo-p.json](replicacion/fase-1-roles/citas-entrantes-r4-20261220/acceso-texto-completo-p.json) devuelve 40/40; 26 están marcados como Open Access con ubicación y 14 no tienen ubicación OA registrada. La clasificación no implica que el PDF se haya abierto o que su versión sea la pertinente; la revisión textual permanece pendiente.

### 2026-12-21 · PR-12 · reconciliación de la cohorte y bloqueos de revisión

En el head de revisión `ad44347` confirmé 30 I únicas en `piloto.csv`: siete I heredadas de `main`, sin cambios, y 23 altas, todas con motivo de etapa 2 y localizador. La cola inicial de 15 tiene 13 I, W2998269553 como comparador contextual fuera de inclusión directa y E-CARGO (W4213032647) en A por versión. Diez I adicionales corresponden a comparadores R4 posteriores. El verificador de selección se actualizó para validar ambas capas con controles negativos en memoria. La adjudicación de cobertura [a751aed](https://github.com/xiidigital/PartyRole-Spec/commit/a751aed194b8df0ca2160b0c538bfe45f63cd27f) mantiene 7/100 P como histórico, 11/100 solo como sensibilidad y 300 excedentes fuera. La fase 1 sigue abierta: faltan selección, cotejos salientes y una ronda de citas completa. Verificadores offline, huellas y `diff --check` se comprueban en este corte; no se afirma ejecución de CI.

### 2026-12-22 · PR-03 · límites de conservación de O03/O05/O14

Sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`, actualicé la ficha de [#225](https://github.com/xiidigital/PartyRole-Spec/pull/225) para responder al P1 de conservación: O03 (copyright reservado) y O14 (permiso no verificado) se mantienen exploratorios en lo tocante a reproducción local del texto. Las páginas/número de bytes/SHA-256 versionadas identifican las copias servidas el 19-dic, no prueban igualdad con el primer archivo leído y no conceden permiso. O05 queda limitado al resumen editorial en #225; la vista HTML de tercero descrita en #239 es otra manifestación y su procedencia/bytes siguen sin verificarse. Mantengo la diferencia sin resolver, no agrego fuentes y no convierto falta de acceso en exclusión. STATUS recoge los límites y este registro responde al P1 de seguimiento. No alteré el corte 15 menciones/14 obras de #207, la selección ni el protocolo; las 38 aristas de #241 pertenecen a la cohorte E-05 de 30 I y no reemplazan estos cotejos PR-03.

### 2026-12-22 · PR-12 · conciliación de D aditivos R4

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7904515727) · [matriz](replicacion/fase-1-roles/evaluacion-disposiciones-r4-d-20261222.csv) · [verificador](replicacion/fase-1-roles/reconciliar_d_r4.py). Concilié los 47 IDs D contra el cruce de `main` y los dictámenes ya versionados, sin relecturas ni consultas a índices. Resultado: 5 I formales ya reutilizables, 36 disposiciones aditivas preexistentes sustentadas en el expediente y 6 pendientes reales: cinco por texto/versión y W15871500 por falta del cuerpo de la edición exacta. La cifra anterior de 41 era el saldo sin decisión formal reutilizable en `main`, no el número actual sin evidencia. Verificador: 47 IDs únicos, disjunción con las 35 P, negativos de omisión/duplicación detectados; cero cambios a etiquetas históricas y cero inclusiones formales añadidas. No se modificó E-05, #207 ni `piloto.csv`; quedan selección textual formal, salientes y ronda completa de citas para cerrar fase 1.

### 2026-12-21 · PR-12 · pasada directa de textos pendientes R4

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7904707282) · [adenda/lista mínima](replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.md) · [matriz](replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.csv) · [reporte](replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.json) · [verificador](replicacion/fase-1-roles/verificar_pasada_textual_p_d_r4.py). Revisé una vez 24 P y seis D reales mediante textos completos y rutas directas ya constaban en el expediente. Cuatro P pasan a contraste técnico; W1529717444 es duplicado de W2399729479 y conserva su procedencia; quedan 19 P y seis D sin texto exacto suficiente. No se añadieron inclusiones ni se cambiaron etiquetas, selección o E-05. Los controles offline comprueban 30 IDs únicos, balance, cero I y negativos de omisión, duplicación y dictamen; el JSON fija huellas de insumos. En W1555191384, W2167427590, W1769989737 y W2057509737 la captura no conservó HTTP/cuerpo, por lo que no se asignó estado y no hubo reintento. Los nombres históricos `20261222` se preservan; esta entrada corresponde al 21 dic. Ciudad de México. Fase 1 sigue abierta; falta obtener los 25 textos/datos listados y después decidir formalmente, sin tratar un pase a contraste como inclusión.

### 2026-12-21 · PR-12 · contraste comparativo y orden de recuperación R4

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7905495933) · [adenda](replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.md). Crucé los cuatro textos ya leídos con los pasajes de las I de `piloto.csv`: Rumer aporta instancias de relación con participantes tipados e invariantes conjuntos, y Pradel/Scala colaboraciones entre objetos rol con binding dinámico; propongo ambos como comparadores técnicos, no I oficiales. Tinnemeier y Baldoni/JADE corroboran mecanismos organizacionales/operativos ya cubiertos. La matriz ordena los 25 expedientes por impacto técnico: 14 posibles solicitudes futuras, seis diferidos solo por prioridad y cinco con metadatos por confirmar. No se envió solicitud, no se reintentó acceso y no se tocó #207, E-05 o la selección. Los controles reproducen la partición exacta, las propuestas y el negativo de categoría; fase 1 continúa abierta. El manifiesto completo conserva una discordancia histórica no relacionada en `auditoria-alcance-E08.md`, idéntica al head previo; los ocho hashes de este corte sí pasan.

### 2026-12-21 · PR-12 · cotejo de issues para documentos R4 prioritarios

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · [resultado por ID](replicacion/fase-1-roles/solicitudes-documentales-prioridad-r4-20261221.md) · [CSV y generador](replicacion/fase-1-roles/solicitudes-documentales-prioridad-r4-20261221.csv) · [reporte reproducible](replicacion/fase-1-roles/solicitudes-documentales-prioridad-r4-20261221.json). Cotejé issues abiertos y cerrados por DOI/título y variantes ya registradas para los 14 IDs prioritarios; no apareció issue documental específico. La auto-review rechazó la primera creación intentada, para W2167427590, y su respuesta pidió no abrir issues públicos y dejar la referencia en #76/#131/#222 o en artefactos. No creé ningún issue, no reutilicé uno general como duplicado ni intenté los otros 11 casos precisos por otra vía. Dos expedientes se retuvieron antes de pedir documento: W1769989737 requiere fijar edición/páginas y W2012264922 resolver conflicto de paginación. El verificador confirma 14 IDs únicos, 0 issues creados/reutilizados y detecta negativos de omisión, duplicación y cambio de estado. No procesé los 11 casos de menor prioridad. Se puede avanzar aparte con el cotejo de referencias salientes de Tinnemeier, Balzer/Rumer, Baldoni/JADE y Pradel/Scala. No cambió la selección, E-05 ni la fase abierta.

### 2026-12-21 · PR-12 · cotejo de referencias salientes de cuatro comparadores

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7906163349) · [informe y matriz](replicacion/fase-1-roles/salientes-cuatro-comparadores-20261221.md) · [CSV/JSON](replicacion/fase-1-roles/salientes-cuatro-comparadores-20261221.csv) · [verificador](replicacion/fase-1-roles/verificar_salientes_cuatro_comparadores.py). Revisé el inventario local: existen notas de lectura con pasajes/cuerpo y mecanismos para Tinnemeier, Balzer/Rumer, Baldoni/JADE y Pradel/Scala, pero no sus copias completas ni bibliografías. No inferí destinos ni convertí la falta de bibliografía guardada en un cero de citas. La matriz deja 4 orígenes y 0 aristas verificadas; separa cita en cuerpo, bibliografía sola, coincidencia exacta y coincidencia de familia/tema como no cotejadas. Conserva W1529717444 como alias/procedencia de W2399729479, una obra y no una cita. El verificador offline reproduce CSV/JSON y detecta omisión, duplicación y destino inventado. No hubo red, nuevas obras, cambios a capturas, E-05, selección, #3 o #207. Con los PDF guardados SRC-0012 y SRC-0178 podría prepararse otra tanda de salientes tras fijar pertinencia; para terminar estos cuatro faltan las cuatro versiones con bibliografías/paginación.


### 2026-12-21 · PR-12 · cotejo saliente de seis fuentes contra inventario

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · [adenda](replicacion/fase-1-roles/salientes-inventario-20261221.md) · [matriz y manifiesto](replicacion/fase-1-roles/salientes-inventario-20261221.csv) · [verificador](replicacion/fase-1-roles/verificar_salientes_inventario.py). Verifiqué primero el historial de referencias salientes: no había aristas de estos seis orígenes/ediciones ya cotejadas; los seis registros estaban bloqueados o reservados como potenciales. Revisé las cuatro versiones directas públicas ya identificadas y los dos PDF archivados; registré 36 coincidencias exactas con el inventario y una relación de familia no exacta. SRC-0178 aporta cero títulos/DOI exactos al inventario fijado, no cero citas. Preservé alias/procedencias y distingo bibliografía de mención en cuerpo y tema de mecanismo formal. El verificador confirma integridad y negativos de omisión, duplicación y cambio de etiqueta. Eliminé los PDF temporales y no los incorporé. No usé índices ni nuevos textos y no cambié E-05, selección, #3 o #207. Este cotejo no es una ronda E-05 ni cierre de fase.


### 2026-12-21 · PR-12 · revisión preintegración E-05

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · [matriz de puertas y prueba aislada](replicacion/fase-1-roles/revision-preintegracion-20261221.md). Comparé `main` `b5f3f04` con `fd4e3d5` y reproduje la rama en un worktree temporal. Pasan los verificadores de cobertura 22, sensibilidad, lectura, selección 30 I, R4, salientes y solicitudes; `diff --check` pasa. El único error de hash es `auditoria-alcance-E08.md`, también presente en main: `a9cdf333` añadió ocho líneas sin actualizar `SHA256SUMS`; no alteré ese historial. Reutilicé el balance de recibos 15/30 porque no hay recibos entrantes nuevos posteriores; enumeré las otras 15 semillas. Aclaré en el artefacto qué puertas de E-05 están cubiertas, cuáles permanecen abiertas y por qué R1–R4 no son una ronda completa. No consulté índices, no repetí cotejos de seis bibliografías, no toqué selección/protocolo/#3/#207 y no fusioné. La ronda de citas requiere autorización concreta para 15 consultas exactas; revisión, integración parcial y cierre de fase son distintos.


### 2026-12-21 · PR-12 · procedencia de huella E-08 y control negativo

En el reclamo [#76, comentario 7907105207](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7907105207) verifiqué `a9cdf333` contra su padre y el `main` vigente. El SHA anterior `241c1c75…` coincide con el archivo del padre; `a9cdf333` añade ocho líneas, produce blob `3cc0ca0a…` y SHA vigente `25bdd5ce…`, idénticos a `main`, sin cambios posteriores del archivo. Actualicé la entrada de `SHA256SUMS`, no el artefacto E-08. Agregué al test E-08 un control negativo que altera bytes en temporal y confirma rechazo por hash sin mutación adicional. Se reprodujo el conjunto aislado, sin red.

### 2026-12-21 · PR-12 · revisión titular integral R5

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76, comentario 7914295798](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7914295798) · [matriz por obra](replicacion/fase-1-roles/citas-entrantes-r5-20261221/evaluacion-titular-integral-r5.csv) · [método y verificadores](replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md). Crucé los 373 IDs pendientes con los artefactos versionados de main y #222 mediante ID, DOI normalizado y título+autor inicial+año exactos, sin fusionar por semejanza. Encontré 16 coincidencias exactas; una E1 previa de R4 se reutiliza, y dos filas conservan propuestas históricas no finales. La lectura titular aditiva da 66 propuestas E1 individualizadas, 29 pases a resumen por mecanismos plausibles y 277 casos ambiguos. La capa no es selección oficial. Dos generaciones dieron SHA-256 idéntico; verificadores existentes y nuevos pasan, con negativos de omisión, duplicidad y cambio de decisión. No hubo consultas, descargas, cambios a R5 original, protocolo o selección; siguen faltando resúmenes/textos y una ronda completa de citas entrantes.

### 2026-12-21 · PR-12 · cruce corregido de citantes R5 contra R1–R4

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76, comentario 7915679939](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7915679939) · [método, matriz e inventario](replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md#cruce-corregido-de-citantes-contra-r1r4--2026-12-21). Detecté que el cruce anterior elegía el primer encabezado que contenía `id` y, en R2, agregaba también el objeto semilla como citante. Dejé intactos ese CSV, los recibos y las etiquetas y añadí un cruce con esquemas canónicos fijados por ronda. R1 (pares CSV), R2 (`seed_id` + `citing_work.openalex_id`) y R3/R4 (recibos de página) suman 790 aristas y 698 IDs citantes. Frente a las 464 apariciones/445 IDs R5: 70/65 son matches exactos por ID; 57/53 comparten DOI y todas también coinciden en ID; alias a otro ID=0; coincidencias solo por semilla=0. R4 confirma 29 apariciones/25 IDs, con P18/D4/E1=3 por identidad; las 21 P, 5 D y 3 E1 por apariciones incluyen repeticiones de procedencia. W7155166244, W7138059259 y W7130622159 son los tres exactos E1 históricos, el último sin DOI. El cruce incorpora separadamente 387 apariciones/373 IDs de la matriz titular y 397/383 de la disposición editorial. Dos reconstrucciones dieron bytes idénticos; el verificador nuevo detecta omisión, duplicidad y etiqueta, y pasan los verificadores R5 y titular existentes. El resultado reduce revisión de identidad pero no cambia decisión, elegibilidad ni selección: 380 IDs siguen sin citante-ID exacto previo y requieren el tratamiento editorial ya registrado. No hice consultas, descargas ni cambios a E-05; no se concluye saturación o cierre de fase 1.


### 2026-12-21 · PR-12 · inventario offline de disponibilidad textual R5

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamo [#76, comentario 7916193176](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7916193176) · [adenda, CSV y reproducción](replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md#disponibilidad-de-resúmenes-y-textos-archivados--2026-12-21). Cotejé por ID y DOI corroborado los recibos, decisiones, metadatos y fuentes textuales ya versionados, sin búsquedas ni descargas. En los 383 IDs editoriales no encontré resumen textual ni texto completo candidato identificable. Tres E1 exactos de R4 se reutilizan; el saldo único es 380 (29 P, 8 mecanismos, 277 ambiguos, 66 E1 propuestas). Separé 62 IDs/67 apariciones ya D por título fuera de esa matriz; junto con 397 apariciones editoriales reconcilian 464 apariciones/445 IDs sin reclasificar ni borrar procedencia. Ocho registros exactos aportan solo metadatos y una mención bibliográfica no aporta texto. El verificador confirma locators/etiquetas/hashes y negativos de omisión, duplicidad y evidencia alterada; dos generaciones dieron los mismos bytes. La discrepancia SHA del README R2 se reporta aparte y no se alteró. Falta material textual por versión, adjudicación de E1 conforme al protocolo y completar la ronda de citas; no se declara saturación ni cierre de fase.


### 2026-12-21 · PR-12 · adjudicación titular E-05 y saldo de citas

[#222](https://github.com/xiidigital/PartyRole-Spec/pull/222) · reclamos [#76/7917124702](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7917124702) y [#131/7917121960](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7917121960) · [matriz E1, prioridad 37 y ruta de cierre](replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md#adjudicación-e1-de-etapa-1-y-priorización-de-mecanismos--2026-12-21). Apliqué E-05 por título/metadatos: 60 de las 66 propuestas E1 se adjudican como E1 de etapa 1; seis pasan a P porque el título deja duda sobre party, colectivo, trabajo en plataforma o relación social. No asigné E2 ni I, no reescribí `cribado-r5.csv` ni la selección oficial. Ordené 37 mecanismos potenciales (29 P y ocho registros técnicos) según impacto, con 18 directos y 19 contextuales/posibles solapamientos; para cada uno indiqué evidencia mínima y resultado que podría cambiar. Los 15 recibos R5 HTTP 200 coinciden exactamente con las 15 I sin recibo del balance previo: 30/30 I tienen recibo de semilla. La ronda de citas sigue abierta porque los resultados deben resolverse y repetirse sobre nuevas incorporaciones hasta completar una ronda sin nuevas elegibles, con salientes revisadas para cada texto elegible. La cobertura permanece en 22/22 celdas. No se consultaron proveedores ni se descargó o solicitó texto. Verificadores nuevos y existentes pasan; dos generaciones idénticas.

### 2026-12-22 · PR-12 · adjudicación R4 y cotejo saliente integrado

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241) · [#242](https://github.com/xiidigital/PartyRole-Spec/pull/242) · [#243](https://github.com/xiidigital/PartyRole-Spec/pull/243) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7940205877). Fecha y hora de cierre documental: 22-12-2026, CDMX. En el corte saliente fijado de 30 I concilié 38 aristas distintas y 16/16 orígenes previamente sin traza, sin convertir bibliografías parciales en exhaustivas. Dos ejecuciones del verificador Python, cinco huellas y dos ejecuciones del verificador aditivo en Node 24.24.0 confirmaron el saldo y el negativo de duplicación, desde head `6093728` limpio; #241 integrado en `c54dce4`. [Artefactos salientes](replicacion/fase-1-roles/salientes-30i-20261221/README.md) y [veredicto](https://github.com/xiidigital/PartyRole-Spec/pull/241#issuecomment-7939465448).

Consolidé las 47 D de R4: 5 I reutilizables de main, 6 A y 36 propuestas (29 E1, 1 E2, 1 D, 5 I propuestas), con [matriz](replicacion/fase-1-roles/adjudicacion-r4-d-20261222.csv) y [verificador](replicacion/fase-1-roles/verificar-adjudicacion-r4-d-20261222.mjs). Desde copia limpia, head `3009d5d`, dos ejecuciones de Node v24.24.0 (la segunda sin lazy-fetch) reprodujeron el mismo saldo; la sustitución de ID manteniendo cardinalidad se rechazó. #242 fusionado `58776a1`. Para las 35 P restantes, [matriz](replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv) y [verificador](replicacion/fase-1-roles/verificar-adjudicacion-r4-p-20261222.mjs) en #243, head comprobado `a2016017`, Node v24.24.0: dos corridas reproducen 21 I propuestas, 5 E1, 1 D y 8 A; 15 familias descriptivas y sustitución de ID rechazada. Estado git limpio en ambas copias. El balance vigente de los 110 IDs de R4 distingue 10 I previas, 23 E1 etapa 1, 63 propuestas y 14 A. Las 26 I propuestas no tienen todavía recibo propio de semilla entre R1–R5; no equivalen a altas formales ni mecanismos independientes. No se consultaron índices, no se cambió `piloto.csv` ni se declaró clausurada la fase. Se documentan ahora las observaciones de seguimiento de #242 y #243 en estos dos archivos, sin alterar sus evidencias. Siguiente: revisión de pertinencia por mecanismo y genealogía, integración formal y completar el rastreo saliente y la comprobación de parada conforme E-05.


### 2026-12-22 · PR-03 · seguimiento de O05 y cotejo de #241

Sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`, incorporo seguimiento aditivo para el P1 de #239 en `STATUS.md`, este registro y el índice; no cambio el paquete de lectura ni sus cifras. El corte histórico de [#207](https://github.com/xiidigital/PartyRole-Spec/pull/207) sigue siendo 15 menciones/14 obras, ocho con cotejo directo y seis sin cotejo directo en ese corte; la revisión exacta de su head `9552d9f97ca8dcfdf3f504e91d0909af504948e2` tuvo resultado limpio. La adenda [#239, O05](replicacion/pr03-adenda-o05-turner-2005-20261219.md) identifica editorialmente el artículo de Turner (2005), DOI `10.1093/logcom/exi052`, pp. 623–662; preserva la discrepancia de pp. 623–663 en la referencia citante. La adenda informa pasajes de una vista HTML pública de tercero, pero no acredita identidad del cargador, procedencia, licencia ni bytes. La ficha conjunta [#225](https://github.com/xiidigital/PartyRole-Spec/pull/225) refiere resumen/ficha editorial y declara no haber localizado pasajes del artículo. Mantengo esa diferencia entre manifestaciones como pendiente de reconciliación; no promuevo la lectura del cuerpo a evidencia reproducible, no excluyo por acceso y no transfiero contenido del informe de 2004. El bloqueo de procedencia de [#226](https://github.com/xiidigital/PartyRole-Spec/issues/226) sigue abierto.

Concilié las 38 aristas salientes ya integradas por [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241) contra el corte PR-03: son una cohorte distinta, de citas dirigidas desde las 30 I de fase 1. En su CSV base aparece `W3135634956 → W7250647378` como referencia bibliográfica sola; no es una de las 15 menciones O01–O14 de #207 y no sustituye el cotejo O05. No hay identidad de origen/destino que convierta esos datos en la misma evidencia de pasaje, versión o licencia. No se hicieron búsquedas, no se descargaron fuentes, no se cambió selección ni protocolo.

### 2026-12-22 · PR-12 · Selección R4-P, CDMX

Sobre `972e4dc`, y sin consultar índices, contrasté las 21 propuestas con las 30 I vigentes por mecanismo y familia ([#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7941039101)). Apliqué los criterios de elegibilidad vigentes al [conjunto de 35 P](replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv) preservando cada fila previa de [piloto.csv](piloto.csv), las procedencias y la evidencia localizada. La selección propuesta en esta rama suma 21 I de contraste, cinco E1, ocho A y un D con destino W2399729479; 72 filas totales y 51 I si se integra. No se cuentan como 21 mecanismos independientes. Los casos de acceso y reservas de edición se mantienen explícitos, sin equiparar manifestaciones. Control de conjunto exacto, conservación de filas, enlace de duplicado y pruebas negativas en [verificador](replicacion/fase-1-roles/verificar-seleccion-formal-r4-p-20261222.mjs). R4-D sigue bajo revisión separada; no se alteró el protocolo, las capturas o los recibos históricos. Siguiente: verificar el expediente e integrar tras revisión; cotejar salientes y recibos propios de las nuevas I y completar parada E-05. No se ejecutaron nuevas consultas.


### 2026-12-22 · PR-12 · conciliación finita E1 R4/R5 (#245)

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [artefacto reproducible](replicacion/fase-1-roles/conciliacion-e1-r4-r5-20261222/README.md). Concilié las 23 E1 históricas de R4 con las 60 E1 propuestas de etapa 1 R5 usando los IDs exactos y razones/localizadores ya registrados. No hay IDs repetidos entre conjuntos, en `piloto.csv` de `main` `972e4dc55ff833672e90890c32ce9b83bddc5788` ni en las 35 disposiciones R4-P de #244; tampoco DOI duplicado o clave título/autor/año repetida cuando no hay DOI. W7130622159 es una E1 R4 reutilizada en R5 pero queda fuera de las 60 propuestas; no se fusionaron familias ni títulos ambiguos. Las razones de E1 etapa 1 están respaldadas por metadatos y la regla de E-05 §§89–100; esto no formaliza altas en `piloto.csv`, no resuelve los demás estados R5 y no acredita una ronda completa sin nuevas obras.

El verificador independiente reconstruye de forma inmutable los cuatro CSV de entrada con `git show <SHA-base>:<ruta>`, para que cambios posteriores del checkout no cambien el cotejo. Dos corridas en copias limpias reprodujeron 83 filas y pasaron negativos de ID, razón y omisión; `sha256sum -c` también pasó. En el relevo se recuperó la lista de 17 IDs, cruzada en [#131/7943073177](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7943073177): cero están en `piloto.csv` base; W4250862576 aparece en #244; la matriz E1 de #245 no los contiene; no coinciden con los destinos versionados de #241. El original privado y su SHA no están disponibles/verificados, y la cohorte de 21 localizadores sigue incompleta: el relevo comunica tres de W2108234081 y dos apariciones de W4296437970, pero los archivos actuales solo corroboran una de W429. Los localizadores R2/R4/R5 citados en el comentario son otros registros de llegada y no se suman como localizadores de ese corte. El cotejo #241 tiene 38 pares/12 destinos y 16/16 orígenes con alguna arista, no bibliografías completas; #207 conserva otro corte de 15 menciones/14 obras. En #240 ya están cubiertos 1.131 registros D/cada décimo (1012 + 223 − 104 solapados), en 20 celdas con casos y dos vacías; todas las segundas lecturas siguen como `PROPUESTA_NO_FINAL`. Próximo paso: cotejar las P ya registradas por ID/DOI y resolver propuestas no finales según E-05, sin repetir la cobertura ni inventar bibliografías exhaustivas. No se editó `piloto.csv` ni el PR #244.

### 2026-12-22 · PR-12 · adjudicación R4 y cotejo saliente integrado

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241) · [#242](https://github.com/xiidigital/PartyRole-Spec/pull/242) · [#243](https://github.com/xiidigital/PartyRole-Spec/pull/243) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7940205877). Fecha y hora de cierre documental: 22-12-2026, CDMX. En el corte saliente fijado de 30 I concilié 38 aristas distintas y 16/16 orígenes previamente sin traza, sin convertir bibliografías parciales en exhaustivas. Dos ejecuciones del verificador Python, cinco huellas y dos ejecuciones del verificador aditivo en Node 24.24.0 confirmaron el saldo y el negativo de duplicación, desde head `6093728` limpio; #241 integrado en `c54dce4`. [Artefactos salientes](replicacion/fase-1-roles/salientes-30i-20261221/README.md) y [veredicto](https://github.com/xiidigital/PartyRole-Spec/pull/241#issuecomment-7939465448).

Consolidé las 47 D de R4: 5 I reutilizables de main, 6 A y 36 propuestas (29 E1, 1 E2, 1 D, 5 I propuestas), con [matriz](replicacion/fase-1-roles/adjudicacion-r4-d-20261222.csv) y [verificador](replicacion/fase-1-roles/verificar-adjudicacion-r4-d-20261222.mjs). Desde copia limpia, head `3009d5d`, dos ejecuciones de Node v24.24.0 (la segunda sin lazy-fetch) reprodujeron el mismo saldo; la sustitución de ID manteniendo cardinalidad se rechazó. #242 fusionado `58776a1`. Para las 35 P restantes, [matriz](replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv) y [verificador](replicacion/fase-1-roles/verificar-adjudicacion-r4-p-20261222.mjs) en #243, head comprobado `a2016017`, Node v24.24.0: dos corridas reproducen 21 I propuestas, 5 E1, 1 D y 8 A; 15 familias descriptivas y sustitución de ID rechazada. Estado git limpio en ambas copias. El balance vigente de los 110 IDs de R4 distingue 10 I previas, 23 E1 etapa 1, 63 propuestas y 14 A. Las 26 I propuestas no tienen todavía recibo propio de semilla entre R1–R5; no equivalen a altas formales ni mecanismos independientes. No se consultaron índices, no se cambió `piloto.csv` ni se declaró clausurada la fase. Se documentan ahora las observaciones de seguimiento de #242 y #243 en estos dos archivos, sin alterar sus evidencias. Siguiente: revisión de pertinencia por mecanismo y genealogía, integración formal y completar el rastreo saliente y la comprobación de parada conforme E-05.
### 2026-12-22 · PR-12 · adjudicación conservadora de 1.131 filas E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [matriz completa, conteo por celda y verificador](replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/README.md). Tras la revisión limpia del head `026decc497`, construí una disposición aditiva del CSV de #240 desde el blob fijado `972e4dc55ff833672e90890c32ce9b83bddc5788`. Validé por el título completo y documenté individualmente 36 apariciones como E1 por procesos biológicos, médicos, ecológicos, hidrológicos, climáticos o mecánicos sin party ni asignación; las 36 son 18 IDs que aparecen en variantes `modeling`/`modelling`, conservadas como procedencias. Preservé las 1.131 claves y la matriz original (1.012 D, 223 décimos y 104 intersecciones). El saldo queda 560 D dudosas, 501 propuestas `AJENO_TITULO` sin ratificar y 34 P sin promoción. Cruces fijados a base `972e4dc`, #244 `a08523be` y #245 `026decc4`: tres matches de identidad con el piloto (I previa W2121939662; P W4381888725 y W4405285128), cero con las 35 disposiciones R4-P y cero con las 83 E1 del PR. Se preservan todos los estados previos. El cruce offline adicional de las 13 aristas salientes y 12 referencias delimitadas de #210/#211 arroja cero ID/DOI exactos contra las E1 nuevas. No repetí los tres DOI que el cotejo previo ya declaró ausentes, no consulté índices ni textos y no inferí cobertura bibliográfica de una arista. El generador reproduce desde blobs Git y comprueba motivos, cardinalidad, conteos, colisiones y negativos de omisión/ID/título/razón/promoción. La selección del piloto y #244 siguen intactos; E-05 no cambia, no hay ronda completa sin nuevas obras y la fase 1 sigue abierta. Próxima acción: revisar el saldo 501 solo en los casos donde títulos y metadatos existentes permitan una razón final exacta; reservar lectura textual para los 560 D que no se resuelvan con evidencia ya disponible.

### 2026-12-22 · PR-12 · segunda lectura E-05 completa: 501 AJENO + 560 D

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [matriz y reproducción](replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/README.md). Tras comprobar que terminó la revisión del head anterior `026decc497`, completé la pasada finita sin consultas ni nuevos textos. En las 501 filas AJENO restantes adjudico 12 E1 por objeto titular explícito, 405 P para nivel textual, 83 D por insuficiencia/ambigüedad del título y una coincidencia exacta con W4405285128, ya P/A en piloto. Conservé la fila de origen, localizador e identidad exacta; 67 componentes internos cubren 135 apariciones y 68 excedentes. En las 560 D, 526 pasan a revisión textual por mecanismo/objeto explícito, 33 continúan D pendientes de texto y una coincide con W4381888725, ya P/A. Son 50 componentes exactos, 100 filas y 50 excedentes; no se encuentran coincidencias con R4-P ni con las E1 revisadas. No asumí acceso ni convertí proveedor-fil a documento requerido. El corte integrado conserva las 1.131 claves, las 36 E1 anteriores byte por byte, la matriz original de 1.012 D/223 décimos/104 compartidas y las 34 P. Suma 48 E1, 931 P revisadas, 2 duplicados P/A, 34 P originales y 116 D; no hay inclusión nueva ni cierre de fase. `verificar_lote_completo.py` escribe matriz íntegra, recuento por celda, resultados JSON y huellas; los negativos comprueban omisión, duplicación y promoción prohibida. Los próximos pasos son resolver las 116 D con evidencia textual admitida y procesar las unidades P en el nivel correspondiente, manteniendo #244/piloto/protocolo intactos. No se repitieron ni ampliaron búsquedas de índices.

### 2026-12-22 · PR-12 · cola exacta y referencias locales E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [cola y verificador](replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/README.md). Tras revisar el resultado automatizado del head `3bef819b`, confirmé dos hallazgos sustantivos nuevos. La revisión siguiente del head `0c52230e` encontró que los localizadores CSV no contaban la cabecera y apuntaban una fila antes; cambié la numeración a línea física, verifiqué la fila física 9 y el puntero `fuentes_s0268/10` de W4405824083, y añadí el control de cabecera. Dos worktrees limpios reproducen el head final, la segunda pasada con `GIT_NO_LAZY_FETCH=1`. Fijé R4-P al blob del commit `972e4dc55ff833672e90890c32ce9b83bddc5788`, disponible en el historial local; el validador ahora compara las 12 claves y motivos E1 nuevos, por lo que no acepta permutar una E1/P con igual recuento. No cambié estados de hilos ni los dictámenes de las 36 E1 anteriores. El cruce offline de 1.083 apariciones produjo 965 identidades exactas y 3.573 localizadores de evidencia ya versionada. Reutilicé la evidencia exacta para dos E1 aditivas: W4405883415 (SRC-0178, texto completo, pp. 6–10 y 16–20) y W4405824083 (registro de revisión de texto completo de `fuentes-corte.csv`, fila física 9; sin copia local del original). En ambos casos la exclusión se basa en el objeto y la ausencia de mecanismo técnico, no en género aislado; no se ratifica E-08 ni se altera la matriz original. El saldo por identidad es 872 P (961 apariciones), 87 D (116 apariciones), dos I preexistentes y dos P/A. La expansión por alias exacto reconcilia W1577370705 y W2121939662 con sus I en `piloto.csv`; W4381888725 y W4405285128 siguen A. El cruce de las 38 aristas dirigidas de #241 encuentra cuatro aristas a W2121939662 ya I. El inventario de referencias de SRC-0012 conserva tres destinos exactos: W1577370705 y W2121939662 ya I, y W2768146385 P, citado en p. 10 ref. [43]; esa referencia sola no adjudica mecanismo ni promueve el caso. El cruce de los 18 resúmenes R5 no identifica casos de esta cola. No hubo consultas ni documentos nuevos; no se alteró piloto, #244, main ni protocolo. Siguiente paso: conservar el resultado y atender hallazgos sustantivos de la revisión del head corregido; no cambiar el estado de los hilos existentes. La fase 1 y la ronda E-05 siguen abiertas.

### 2026-12-22 · PR-12 · abstracts versionados por identidad exacta

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245) · [matriz y reproducción](replicacion/fase-1-roles/resumenes-json-exactos-e05-20261222/README.md). Después de la revisión limpia del head `a0778e00` (comentario 7947321774), examiné offline los 213 JSON/JSONL/JSON-LD versionados y uní por ID OpenAlex/DOI exactos con las 965 identidades de la cola; no volví a consultar índices ni fuentes. Encontré 156 ubicaciones de campo resumen para 80 identidades; 79 contienen abstract sustantivo y W2536062772 solo tiene una descripción breve de sesión. En 54 identidades (104 apariciones) el resumen describe un objeto/relación fuera de PartyRole, por lo que E1 queda sustentada por contenido y alcance, no por una palabra o disciplina; 26 (52 apariciones) permanecen P, incluido W3185748721 por su mención de stakeholders y participación, y W2536062772 mantiene su P histórico por insuficiencia del campo descriptivo. Ninguna se incluye formalmente. La cola resultante queda en 840 P (901 apariciones) y 65 D (72); conserva además dos E1 textuales anteriores, dos I y dos P/A. Los resúmenes R5 separados no coinciden exactamente. La inspección de los 20 PDF locales solo repitió el texto ya usado de SRC-0178 y los destinos del inventario SRC-0012; las 84 entradas descritas como bibliografías completas no están preservadas como inventario íntegro local nuevo, así que no hay una tarea bibliográfica offline distinta de la ronda ya registrada. La matriz, el generador y SHA-256 conservan localizadores, campos y texto; controles negativos rechazan título-solo y joins ambiguos. Próxima acción: seguir con las 840 P/65 D restantes solo cuando exista evidencia autorizada, completando lo que los registros locales permitan sin declarar saturación. No se cambió `piloto.csv`, #244, `main` ni el protocolo.

**Corrección de revisión de abstracts JSON · 2026-12-22.** La revisión del head exacto `4a019ae169c88670479b65eb88886391beb96662` señaló dos exclusiones E1 no sustentadas por los resúmenes y un motivo genérico que no correspondía al contenido. W/SRC-S-0640 (*Conceptual Modelling and Ontology*, DOI `10.4018/jdm.2003070101`) describe el uso de teorías ontológicas para orientar investigación/práctica de modelado; W/SRC-S-0643 (*Pattern-Based Conceptual Data Modelling*, DOI `10.3233/978-1-61499-472-5-1`) describe soluciones de estructura de base de datos que se repiten entre aplicaciones. No resuelvo su elegibilidad por ausencia de palabras ni del texto completo: quedan P para cotejo. El generador fija ahora el conjunto exacto de 52 decisiones E1, asigna razones con título y pasaje del resumen y rechaza IDs no adjudicados; ambos negativos de identidad siguen activos. Resultado reproducido: 80 identidades/156 apariciones de resumen, 52 E1 (102 apariciones), 28 P (54), saldo 842 P (903), 65 D (72); ningún alta I. Se actualizaron matriz, JSON, README, STATUS y huellas. Las decisiones históricas previas siguen en la bitácora; este saldo las corrige explícitamente. La fase 1 sigue abierta.

### 2026-12-22 · PR-12 · corregir insumos circulares en conciliación CSV E-05

La revisión del head exacto `ebe57121522e6494488b2c44318e8cbbab0b67a0` señaló que `conciliar_identidad_evidencia.py` incorporaba `resumenes-json-exactos-e05-20261222/resumenes-json-exactos.csv`, producto derivado del mismo corte, y que al reconstruir cambiaban de 3.573 a 3.653 las filas de evidencia. Excluí todo ese subdirectorio derivado del indexado CSV y lo declaré como capa separada en el README. La reconstrucción mantiene 3.573 registros, 965 identidades y 1.083 apariciones; el verificador conserva 872 P/87 D, sin omisiones ni promoción formal. Actualicé `SHA256SUMS`. Dos generaciones idénticas en copia limpia de `20d2121c`, la segunda con `GIT_NO_LAZY_FETCH=1`, reprodujeron bytes iguales; el verificador integrado dio `OK` y todas las huellas pasaron. #245 permanece abierto y no fusionado, sin cambios a piloto, #244 ni protocolo; se solicitó revisión del head nuevo. No cambié estados de conversaciones de revisión.


### 2026-12-22 · Integración formal R4-P y nueva base de #245

[#244](https://github.com/xiidigital/PartyRole-Spec/pull/244) se integró en `3e1fbc91048a1f6a9b46e561f8b97c43aa4fff80` después de la revisión limpia del head `a08523be8bcb391db372c4a42a1079d923d974b9`. El piloto conserva sus 37 filas anteriores y suma 35 expedientes; el verificador de conjunto exacto y sus controles negativos quedan incorporados. Al actualizar #245 sobre el main resultante, los únicos conflictos fueron adiciones concurrentes en STATUS y bitácora; se conservaron ambas trazas y se actualizó el estado de R4-P. El E-05 continúa con 842 P/65 D y sin una ronda completa demostrada; no se cambió protocolo ni se adjudicaron altas adicionales. El head actualizado de #245 deberá recibir revisión exacta antes de integrarse.

### 2026-12-22 · PR-12 · corregir reproducibilidad de manifiesto en E-05

La revisión del contenido de #245 en el head `1c4a4b3dcc7208fc362ace479da36391c07b3de0` pidió dos correcciones P3. En `e05-segunda-lectura-adjudicada-20261222/conciliar_identidad_evidencia.py` reemplacé el nombre incorrecto `apariciones_con_evidencia_csv_exacta` por `identidades_con_evidencia_csv_exacta`: son 965 identidades. El JSON informa por separado que esas identidades reúnen 1.083 apariciones. Se regeneraron resultados y `SHA256SUMS`, sin modificar disposiciones.

`verificar_lote_completo.py --check-manifest` ahora compara el manifiesto versionado sin escribirlo, exige exactamente los 18 archivos declarados, y detecta entradas ausentes, sobrantes, duplicadas, archivos no disponibles o hashes distintos. Dos copias limpias fijadas al nuevo contenido regeneraron todos los resultados, verificaron el manifiesto y las 18 huellas, y terminaron con `git diff --exit-code` limpio; la segunda usó `GIT_NO_LAZY_FETCH=1`. Los negativos rechazaron tanto una línea README omitida del manifiesto como el README ausente aunque siga listado; ambos worktrees se restauraron y volvieron a pasar el control positivo. El saldo científico permanece 842 P y 65 D (sin altas nuevas); no se fusionó #245. Siguiente: revisar el nuevo head exacto y atender solo hallazgos materiales.


### 2026-12-22 · PR-12 · P2 de líneas físicas en localizadores CSV

Corregí `enumerate(rows, 2)` en `conciliar_identidad_evidencia.py`: el contador confundía ordinales de registros con líneas físicas en CSV multilínea. El lector usa el límite de `DictReader.line_num` entre registros. Comprobé que no hay líneas físicas vacías en los CSV de `registro-investigacion/` y `02-bibliografia/` que alimentan el cruce; si aparece una en una reconstrucción futura, el proceso falla para exigir ajuste explícito. El negativo sintético contiene un campo entrecomillado de dos líneas y demuestra inicios físicos `[2,4]` contra ordinales `[2,3]`.

El ID exacto SRC-001 “Farewell to the Party Model?” queda en líneas físicas 865 y 1069 del cruce de 22 archivos válidos (antes 863 y 1067). Se regeneraron cola, evidencia CSV, resultados JSON y manifiesto. Conteos de dictamen sin cambio: 842 P y 65 D; conciliación: 965 identidades, 1.083 apariciones. Pendiente reproducir dos copias limpias con `--check-manifest` y solicitar revisión de este head exacto.


### 2026-12-22 · Integración secuencial #185 / #245 y actualización #206

Tras revisar los heads exactos y comprobar que la integración no pierde cambios, integré #185 (`7b1bc3b4516a14a41a9a0bc23600ec685182ae03`) en `0eab2d664b0b7129bf1abefe2a8364dcf5ab6356` y #245 (`5eeba6df2af81611807ba1ca5f97efe17abcbb73`) en `3bd3c1db9d0e8aa0b1db272117dc304ae91cdecd`. La conciliación de #245 conserva 842 P/65 D; la ronda completa sin nuevas obras elegibles sigue sin demostrarse.

Conservo el seguimiento de #204–#205: los materiales de #204 permanecen bloqueados para redistribución sin permiso versionado; #205 distingue 263 y 349 DOI, cero comunes y unión de 612, con 101 filas sin DOI fuera del cálculo. El lanzador #205 corrió dos veces en una copia limpia con los cuatro blobs fijados (Node v24.24.0), salida igual a traza y SHA-256 `c778284425cc87414c6d5b36d6329af55e54f37412bb71c958d59f80e63bccb3`; constan los negativos de ID compartido y bytes alterados. #201/#202 siguen como contrastes propuestos, no actos reales.

Actualicé aditivamente STATUS y bitácora sobre el main que ya incluye #185/#245, preservando ambos aportes y los históricos. #206 tiene ahora un candidato de integración actualizado; se verificará su contenido y se solicitará revisión del head exacto antes de integrarlo. No alteré el protocolo ni `piloto.csv`.

### 2026-12-22 · Sincronización de #233 tras integrar #206 y #205

Actualicé la rama existente de #233 sobre el `main` que ya incluye #206 y #205. El paquete R1/R2 conserva 43 IDs, 46 aristas R1, 43 aristas R2, sus identidades por DOI/OpenAlex y la conciliación de tres seguimientos textuales; no se deduce elegibilidad de una arista ni se cambia `piloto.csv`. Los conflictos quedaron limitados a las adendas finales de STATUS y bitácora y se resolvieron conservando el main y reanexando el resultado de #233. Esta integración documental crea un head nuevo y requiere revisión exacta; no alteré hilos de revisión.

### 2026-12-22 · Sincronización final de #234 después de nuevas integraciones

Actualicé la rama existente de #234 sobre `main` `3fab650a55bddf725ff4db7a5cf835f003a919ad`, preservando sus cinco rutas materiales. Confirmé de nuevo la huella SHA-256 del PDF editorial W3204449497 (`fed44c8c45c7ff435bd5c4ce10bec8b2a3eb850dd85626ac9595f0fde2c88eed`) y el límite de los pasajes sobre axiomas 21/23: distinguen asociación y existencia de evento, pero no identifican por sí solos acto observado ni autoridad. No cambia la decisión de comparador de etapa 2, la selección formal o el protocolo. Solicitar revisión sobre el nuevo head antes de integrar.

### 2026-12-22 · Resincronización final de #237 tras #234

Actualicé #237 sobre `main` `0cf9925e6dbc5f4417b1ee090ba73da559849ea6`, preservando las seis rutas del PR. El verificador mantiene 120 ordinales/1.680 comparaciones y su salida coincide con la traza SHA-256 `84beaa8052a3ac1d07abec72ae817ce3e01b2ee7c03e1808220ddcefce97c3b9`. No aporta decisiones de selección, textos, inclusión formal ni saturación. El nuevo head debe revisarse antes de integrar.

### 2026-12-22 · Dictámenes completos por cohorte y conciliación con #245

La rama de #247 incorpora las diez tablas recibidas sin regenerarlas: P001–P842 y D065, 907 claves únicas y 975 apariciones. Se verifican 238 E1, ocho E2, 20 I, 604 P y 37 D. El control une únicamente por grupo exacto, compara ID, DOI, apariciones y estado base con `cola-identidades-exactas.csv` de #245 (SHA-256 `97bfe03525a02d176d1c25fba0e57d3937bb58e4c2d5b43d7e188dfd3750b80f`), y valida cada saldo de cohorte y la capa 842 P/65 D. Las veinte I se enlazan 1:1 con sus filas fuente, incluidas SRC-S-1017 y SRC-S-1119. `i-propuestas-localizadas.csv` separa las seis huellas de PDF consignadas de una huella UTF-8 de resumen; no hay hashes de resumen consignados en estas filas. Para SRC-S-0704 se conserva el GET binario 403 sin hash. Los controles negativos prueban sustitución de ID/DOI, duplicación, omisión, categoría y apariciones; se comparan salidas de dos copias limpias. Las propuestas no alteran `piloto.csv`, no convierten I/E1/E2 en altas formales ni declaran cierre o saturación. #247 sigue abierto y requiere nueva revisión del head; no se fusiona sin autorización específica.

Secuencia de integraciones autorizadas verificada en GitHub: #185 → `0eab2d664b0b7129bf1abefe2a8364dcf5ab6356`; #245 → `3bd3c1db9d0e8aa0b1db272117dc304ae91cdecd`; #206 → `7a0adbcd26555284390a61ca9f9491b1d30a6a14`; #205 → `60d0b61e592bb533295435cf6a336e60d60dd046`; #233 → `3fab650a55bddf725ff4db7a5cf835f003a919ad`; #234 → `0cf9925e6dbc5f4417b1ee090ba73da559849ea6`; #237 → `d1907becd9824ca6f91c1921f2dc1718014fee60`; #207 → `e9c4c538c67379905de6a39568e5e1746ea3163f`.


### 2026-12-22 · Adjudicación trazable de propuestas E-05 en #247

Se conservaron sin modificación las 907 filas propuestas y sus 975 apariciones (238 E1, 8 E2, 20 I, 604 P, 37 D). La revisión fila por fila confirma 188 E1 y 6 E2; 52 propuestas se retienen y retornan a P/D según estado base (48 P y 4 D). Entre 20 I propuestas, seis se confirman con huellas previamente consignadas. SRC-S-0217 pasa a I tras cotejar copia editorial exacta, identidad/DOI/edición y licencia CC-BY; su PDF atribuido queda preservado. Las otras nueve elegibles por texto, y las cuatro en rectificación, permanecen P. SRC-S-0909 queda P: la copia de autor exacta pesa 800229 bytes, SHA-256 `3e2f9f1b2bf84ef7a6abcc710178e56703c1e203f82f85175fb09ae1a790c587`, data de Crossref 2020-05-05 y fechas AAMAS 9–13 de mayo de 2020, pero el PDF prohíbe redistribución; no se conserva. No se adjudica I por analogía ni se reintenta ninguna denegación.

`adjudicacion-final.csv` deja el saldo 188 E1, 6 E2, 7 I, 665 P y 41 D. `verificaciones-fuentes.csv` documenta diez descargas directas desde enlaces ya identificados, con bytes, SHA, edición y derechos; solo se incorpora el PDF CC-BY de SRC-S-0217. El cotejo por ID/DOI exactos de las siete I finales con el piloto no halla duplicados. El verificador conserva las 907 claves frente a #245, revisiones/localizadores y los diez saldos. Se corrigió el hallazgo P1 sobre el README: encabezado, diez cohortes y total tienen diez celdas, con E1 etapa 2 cero salvo P643–742=2; cada valor compara con `cohortes.csv`. Dos worktrees limpios regeneraron idéntico CSV de adjudicación (SHA-256 `29f3034d205021202c9ef31d272152defb1b58a1cb627fbbfe5c0d88cf6ae4fd`) y verificaron manifiesto y diez controles negativos. #247 permanece sin fusionar y sujeto a revisión del head exacto.


### 2026-12-22 · Separación de elegibilidad científica y derechos en #247

Cotejé el protocolo vigente, §§ “Criterios de elegibilidad” y “Selección y calidad”, y `AGENTS.md` §5. El protocolo exige estructura conceptual inspeccionable y evaluación separada de procedencia, evidencia, versión y limitaciones de acceso; no condiciona elegibilidad a permiso de redistribución. `AGENTS.md` §5 regula conservación de copias y la ubicación privada de fuentes restringidas, pero no formula exclusión científica por derechos. En consecuencia, apliqué las diez filas `I_ELEGIBLE_DOCUMENTO_PEND` (SRC-S-0023, 0200, 0217, 0219, 0223, 0305, 0887, 0909, 1017 y 1119) como I científicas; las seis `I_CONFIRMABLE` permanecen I y los cuatro `P_RECTIFICAR_EVIDENCIA` (0704, 0774, 0779, 0894) permanecen P. El saldo derivado es 188 E1, 6 E2, 16 I, 656 P y 41 D; las 907 propuestas originales no se alteran.

Amplié `verificaciones-fuentes.csv` en español con diez URLs/versiones/fechas/pasajes/bytes/SHA, decisión científica, copia publicada y límites de derechos independientes. Solo SRC-S-0217 se publica bajo CC BY con atribución. Se conservan localmente en `ref/priv/` (ruta `.gitignore`) las copias de SRC-S-0305 —permiso de autor para investigación/educación no comercial— y SRC-S-0909 —uso personal, sin redistribución—; el resto queda representado por evidencia/hash sin PDF versionado. No se realizaron consultas nuevas ni se reintentaron denegaciones. En dos snapshots limpios del commit `1a5acc9a74e752a9ef1f68fdcc5fd21eecebad51`, `adjudicacion-final.csv` fue idéntico (SHA-256 `1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70`); pasaron diez controles negativos y el manifiesto. El primer intento de dos worktrees completos se detuvo en el segundo por falta de espacio; se eliminaron esos worktrees y la repetición en snapshots mínimos del commit superó ambos controles. Debe actualizarse la revisión de #247 al nuevo head; sigue sin autorización de fusión.

### 2026-12-22 · PR-12 · Selección R4-D en CDMX

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [resultado](replicacion/fase-1-roles/seleccion-formal-r4-d-20261222.md). Revisé los 36 dictámenes de #242 utilizando el expediente archivado, sin consultas externas, y conservé las cinco I reutilizables y seis A. Propongo 5 I, 28 E1, 1 E2, 1 D y 1 P sin cerrar; 72 filas preservadas, 108 totales y 56 I si se integra. Dos reproducciones del núcleo JS con negativos de identidad, localizador, decisión, pérdida e historial; queda comprobar wrapper Node/Git en copia de la rama. Siguiente: revisión exacta del head, vincular las cinco I nuevas al rastreo y adjudicar W2740307432. No se modifica E-05 ni se declara cierre.

### 2026-12-22 · PR-12 · Dictamen complementario WOA, CDMX

[Dictamen #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7956948925) · [#246](https://github.com/xiidigital/PartyRole-Spec/pull/246). Resuelvo la P anterior W2740307432 como I técnica con evidencia archivada de precondiciones posteriores; distingo vinculación, traza compatible derivada, ejercicio y autoridad. El [control sintético](replicacion/fase-1-roles/resultado-woa-compatibilidad-contextual-20261222.json) no reproduce literalmente WOA. Se mantienen las 72 filas anteriores; 36 nuevas, 6 I/28 E1/1 E2/1 D, 108 filas/57 I propuestas. Nueve negativos del núcleo JS y dos ejecuciones idénticas. Sin consultas nuevas, sin cambiar el protocolo; rastreo de seis I y ronda E-05 pendientes.

### 2026-12-22 · S-0269 · delta de #155 sobre main vigente

Reconcilié el reemplazo limpio de #140 sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`, conservando solamente sus dos fichas, tres artefactos con licencia CC BY 4.0, comparación y controles de versión. Los hashes publicados se mantienen: PDF OCS v1-001 `4d1042b97c381ac7711bc0fb39279dc1993f7294425594576b2d3086d6dff2ff`; OWL v1-002 `9a648bdcfea281349b3d0dcd75920ecac25f88c356e6afbb016b2ab93f056f4c`; preprint Miyata `231a81dae5751aed7f908a2e1e4e3a48174b7db517d491d378e5b94143ec9153`; script `7332e0d2815907d4d134e0e74d2e0cff92619fe7a65bea3f3e4897d5d19f3f07`; resultado `316d9c65626eebd1e2ef2e271b463367f6f4079c231f4d07b6dc8a94ddd2cfba`. No se armonizaron v1-001/v1-002, no se expandió BFO y no se reclasificó contenido por etiqueta. La revisión de Muse en el head histórico `d60d622` permanece como antecedente, no como revisión de este head. La prueba debe reproducir huellas y conteo antes de pedir revisión exacta.

### 2026-12-22 · Formalización de 210 dictámenes adjudicados de #247

Desde el `main` fijado `bc05cc6923ed158e99926b29ee9fcccab87487d9` formalicé en una rama limpia las 210 decisiones ya adjudicadas en #247: 188 E1 de etapa 1, seis E2 y 16 I de etapa 2. El registro preserva por identidad exacta ID/DOI, apariciones, fuente, localizador, motivo, versión, huella de archivo y huella de resumen en campos separados, así como límites de derechos; no se publican archivos protegidos. El piloto añade esas filas a un prefijo histórico de 108 entradas conservado byte por byte (SHA-256 `fb942b2d36b1a078a9d2ba85a10047f328525f99ff97789bfe2ae1b5ae10099f`): resultado 318. Conciliación: cero IDs/DOI duplicados internos o con el piloto previo; 221 apariciones. El verificador offline pasa los controles positivos y seis negativos (inclusión/categoría injustificada, ID sustituido, duplicación, omisión, DOI sustituido y apariciones alteradas). Las 656 P y 41 D permanecen pendientes, sin alta formal. Las I no equivalen a mecanismos independientes ni las apariciones a citas. Véase el [expediente reproducible](replicacion/fase-1-roles/formalizacion-e05-247-20261222/README.md). No se declara cierre ni saturación de fase 1 y no se fusiona el PR sin autorización específica.

### 2026-12-22 · Consolidación E-05 de recibos, #246/#248 y cruce 364

Reutilicé `27ed3efc06e51a06726cc9e882ba6aeababb1c45` sobre el `main` fijado `8143925a40c3157b96a46313f1eb6dd7de0d78a2`, conservando `dd482dd49bd0cccf537418b80891956ba22f4c37`. A partir del comentario exacto de [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7968034817) y de recibos R1–R5 versionados corregí la matriz: las seis altas efectivas #246 son W2272042402, W2740307432, W4405775388, W4390048845, W4415421906 y W4405931524; cinco obras atribuidas antes eran parte de las 30 históricas. Concilié 73 I = 30 con recibo propio íntegro + 43 sin recibo propio; las 21 I de #244 tienen 35 apariciones incidentales exactas (R4 21, R2 11, R5 3), y la matriz correcta de 22 registra nueve apariciones incidentales. Se excluye W2998269553 de las I. La lista residual conserva 32 IDs OpenAlex y 11 claves DOI sin ID OpenAlex verificado; el mínimo por fila serían 54 solicitudes, pero no se consultó ningún proveedor.

Se incorporó el expediente de 19 con ocho E1 de etapa 2 formalizadas por localizador, siete P conservadas y cuatro I retenidas como propuestas. SRC-029 sigue P; Trubina y Witt se mantienen como procedencia anterior. El cruce 364 conserva 30 coincidencias exactas por ID con el piloto y cero adicionales por DOI; frente a #247 solo coincide SRC-029/W2108234081, P. El piloto de 318 filas no se alteró. Los verificadores offline pasan: conciliación 318/73, 30/43, 35 pares, matriz de 22, expediente 8/7/4 y seis negativos; SHA256SUMS de ambos paquetes validan. No implica saturación o cierre de fase 1.
### 2026-12-22 · Corrección de revisión #250 y conciliación de las 1.467 citas

La revisión exacta del head #250 `8de2460ff57c58ff3d12427852d6b0331aa12bde` encontró dos defectos reproducibles. Para P2, sustituir el destino W1515209525 por W0000000000 dejaba pasar el validador. `verificar_post249.py` ahora reconstruye cada par desde sus localizadores: comprueba las 44 aristas de recibo contra el objeto JSONL/JSON y la combinación exacta citante→semilla, comprueba 22 aristas bibliográficas contra su fila de DOI/título/IDs y localizador, y valida la unión de 58 con solo tres alias explícitos de #241. Se añadieron negativos para destino, origen/semilla, identidad, duplicación y omisión. `verificar_post249.py` pasó al correr localmente.

También se actualiza `STATUS.md` y esta bitácora con piloto 318→326, 73 I conservadas, ocho E1 de etapa 2, 43 terminales/53 páginas/1.497 pares y ausencia de saturación. El cruce offline ampliado de las 1.467 identidades contra el corte piloto, 907, histórico 364, E-05 y R1–R5 encontró 136 coincidencias exactas y 1.331 sin coincidencia en ese corte; entre las 136: 14 I, 19 E1 de etapa 1, 19 E1 de etapa 2, 1 E2, 1 D y 82 P/históricos. Las fuentes se solapan; no se suman. El nuevo expediente reproducible es un checkpoint local aparte `036e55dad39c5370912df7b406820b949c4509ae`, no incluido en #250. Las páginas archivadas verifican 43/43 terminales, seis ceros y 53 páginas, pero diez enlaces de cursor opaco no son verificables porque no se conservaron el cursor/hash de continuidad. No se adjudicó ninguna cita entrante ni se hizo consulta nueva. Próximo paso: actualizar hashes, reproducir verificadores y negativos en checkout sparse limpio, comentar la corrección en cada hilo y solicitar revisión del head nuevo. La fase y E-05 siguen abiertas.

### 2026-12-22 · Corrección P2 de DOI destino e histórico en #250

Reproduje el par señalado por review, W4200230695 → W2130485792: el recibo conserva el DOI del citante (`10.3233/ao-210256`), mientras el ID citado es un destino histórico. El constructor ya no copia el DOI del recibo a `destination_doi`; lo obtiene solo del registro exacto por ID o de una entrada bibliográfica exacta, y lo deja vacío si ninguna lo acredita. Para W2130485792 conserva `10.1007/978-3-540-25975-6_10` del registro exacto del piloto. El verificador enlaza cada DOI publicado con esos datos exactos, coteja todos los IDs/pares y rechaza el DOI del citante sustituido como destino. El mismo verificador exige exactamente 30 claves únicas de `historicos-30.csv` bajo la columna real `openalex_id` y confirma seis destinos históricos (31 aristas); se añadieron negativos para columna ausente y etiqueta histórica equivocada. Se mantuvieron 58 pares nuevos, intersección cero y unión 96 frente a #241; las decisiones y capturas R6 no cambiaron. La reproducción, todos los verificadores y `sha256sum -c SHA256SUMS` pasaron en checkout sparse limpio, también `git diff --check`. Se responderán los dos hilos y se pedirá revisión del head exacto; no hubo consultas nuevas y #250 no se fusiona sin autorización específica.


### 2026-12-22 · Revisión manual de las 76 E1 iniciales R6 · P2 #251

Atendí el P2 de review exacta de #251 (W7204453864), que mostró que una regex podía excluir por error un título con `Knowledge-Graph`, `SHACL` y `Metamodell`. Conservé en `propuestas-iniciales-145.csv` el conjunto y los 76 dictámenes/motivos originales; `revision-titular-76.csv` registra la revisión individual con ID, DOI, línea física, decisión y motivo basado en el objeto de título. Se dejan 51 E1 propuestas solo cuando el título identifica un objeto fuera de alcance; 25 de las 76 iniciales vuelven a P porque el objeto, modelo o mecanismo no queda inequívoco por el título. W7204453864 queda P por el metamodelo de grafo formal no resuelto. Saldo: 136 históricas, 51 E1 propuestas, 1.280 P en 1.467 identidades; 1.331 nuevas = 51 E1 + 1.280 P. El conjunto de 145 originales se mantiene como historial.

El generador aplica la tabla de dictámenes explícitos; no usa expresiones regulares para decidir elegibilidad. Los 76 motivos y descripciones de objetos de revisión están redactados en español, salvo títulos originales y nombres técnicos. El verificador conserva el conjunto fijo de 145 IDs y rechaza la sustitución de W1491346139 por W100123578. El saldo separa 25 retornos a P dentro de las 76 revisiones de 94 P entre las 145 candidatas (69 P iniciales + 25 revisadas). Catorce controles negativos cubren identidad, omisión/duplicación, categoría, títulos estructurales, promoción injustificada y este saldo. No hay resumen ni texto en R6; no cambia `piloto.csv`, no se repiten consultas, y diez discontinuidades de cursor opaco continúan sin verificar. #251 queda pendiente de nueva revisión; no se afirma cierre ni saturación.

### 2026-12-23 · Preparación local de 51 E1 R6

Desde el head revisado de #251 preparé en rama aislada una formalización local de 51 E1 de etapa 1. Cotejé cada fila con la revisión titular versionada, el ID/DOI y título de R6 y la línea física de la captura de entradas; ninguna coincide con el piloto histórico por ID o DOI. El piloto conserva byte por byte sus 326 registros anteriores y recibe 51 filas E1; las 73 I permanecen iguales. La conciliación conserva 1.280 P R6, 689 P/D residuales de #247 (tras ocho E1 etapa 2 ya formalizadas) y cero intersección activa. Se trasladan las 20 prioridades: cinco comparadores siguen P contextual, dos impedimentos no se reintentan y trece IDs quedan enumerados sin consulta. Construcción y verificación son offline; no se abrió PR ni se consultó proveedor. El checkout fue sparse por falta de espacio, sin borrar material existente. El siguiente paso es integrar #251 y entonces conciliar esta preparación con el main vigente; no se afirma cierre ni saturación. [Expediente y controles](replicacion/fase-1-roles/formalizacion-r6-51-e1-etapa1-20261223/README.md).

### 2026-12-23 · Integración #251 y cotejo dirigido de trece registros

Por autorización expresa se revalidó #251: head `08abd98cb35a2bc616f5fa450a6a6b39419fbeb5`, base `79225f367e13b6de215f9510474075b0278d8ab4`, revisión limpia exacta `7973912915`, mergeable; GitHub confirmó la integración squash `7fc5126b2cb8f7c900c5b690cd2dafafbf678a50`. Después se ejecutó exactamente un GET por cada uno de los trece IDs autorizados; no hubo reintentos ni otros IDs. El ledger conserva endpoint con clave redactada, ID y DOI de respuesta, fecha/hora America/Mexico_City, HTTP y SHA-256 de respuesta. Hay 13 HTTP 200, siete resúmenes con SHA-256 del texto UTF-8 reconstruido y seis respuestas sin resumen. Las 13 decisiones E-05 quedan P: los resúmenes pertinentes justifican lectura del texto exacto, no formalización por sí solos, y la ausencia de resumen deja evidencia insuficiente. No cambia el saldo de las 1.280 P R6, 689 P/D de #247, 51 E1 locales ni las 13 A fuera de esas colas. El paquete conserva 326 filas previas del piloto byte por byte y 73 I. Próximo paso: sincronizar la rama local con el main posterior a #251, verificar limpio y abrir un solo PR de avance para revisión. No fusionarlo sin autorización; fase 1 no se declara cerrada ni saturada. [Expediente reproducible](replicacion/fase-1-roles/formalizacion-r6-51-e1-etapa1-20261223/README.md).

### 2026-12-23 · Corrección de P1 de revisión en #252

El P1 `discussion_r5026850333` reproducía una sobrescritura: `formalizar.py` de #247 dejaba `piloto.csv` en 326 filas y su verificador exigía ese total. Cambié la reproducción histórica para escribir `formalizacion-e05-247-20261222/piloto-propuesto-326.csv`, derivado por bytes de la salida versionada de #250, y para verificar ese snapshot en su propio paquete. No escribe el instrumento compartido. #252 valida el prefijo byte por byte de 326 y el conjunto exacto de 51 IDs E1 de etapa 1, con etapa y localizador; `verificar-secuencia.py` ejecuta dos ciclos #247→#252 y dos #252→#247 y confirma que el piloto vigente no cambia. Los negativos cubren pérdida del prefijo, truncado de 51, sustitución de ID, categoría/etapa indebida, fila formal #247 omitida, sufijo #250 truncado o sustituido y mutaciones históricas previas. Se regeneraron los dos manifiestos y la prueba se repetirá en worktree sparse limpio; no hay consultas nuevas ni cambios de decisión. #252 permanece abierto y requiere revisión del head corregido.


### 2026-12-22 · Adjudicación textual de dos tesis R6

Tras integrar #252, se cotejaron únicamente las dos obras autorizadas mediante acceso institucional exacto. Lekeas, W1485087672, *Regulating competence-based access to agent societies* (2011), City Research Online: lectura dirigida de §§1.2, 1.2.2, 3.9, 3.10 y 5.4, pp. 3–5, 50, 55 y 89. El texto distingue rol solicitado, evaluación de competencias/protocolo, decisión de admisión y provisión de protocolo; reconoce la asignación posterior, que §5.4 no desarrolla como regla contextual general porque trata descomposición del protocolo en roles. No afirma mandato jurídico general. El repositorio marca la copia como versión no especificada. García Marqués, W1677686081, DOI 10.4995/thesis/10251/28588 (2013), UPV: §§3.3.3 pp. 84–85, figura 3.27 p. 89 y §5.2.2 pp. 134–137. Se verificaron contratos por rol y entre roles, derechos/deberes, y autoridad Government/Basin basada en legislación dentro del caso mWater. No se confunde con el artículo homónimo de 2014 ni con otra paginación. Los PDFs temporales fueron 1,788,517 bytes / SHA-256 `a802f7cb2157d1d0964e6e26d9c62f05ac4f023c6d7bea9b45b856870bb0bfea` y 2,147,540 bytes / SHA-256 `8aa0051d9943536433a98f7b782d0df8edf1e3bdc128dba659d9e312c5901a03`; no se guardaron en Git. Se proponen dos I de etapa 2, no se modifica E-05 ni se infiere autoridad jurídica universal. El piloto queda en 379 filas / 75 I, con las 377 filas anteriores preservadas. El verificador valida identidad, localizador físico de captura, prefijo, dos filas y siete negativos. Véanse [SRC-0180](../02-bibliografia/SRC-0180.md), [SRC-0181](../02-bibliografia/SRC-0181.md) y [paquete reproducible](replicacion/fase-1-roles/adjudicacion-textual-dos-tesis-20261222/README.md). No se declara cierre ni saturación.

### 2026-12-23 · Corrección P1/P2 de #253 y snapshot no destructivo #252

En el mismo PR #253 registré que la copia local de investigación de Lekeas está en `ref/pub/SRC-0180_lekeas-2011.pdf` (1,788,517 bytes; SHA-256 `a802f7cb2157d1d0964e6e26d9c62f05ac4f023c6d7bea9b45b856870bb0bfea`), excluida por una regla específica de `.gitignore` y sin redistribuirse en Git. El registro bibliográfico y el README documentan ubicación, atribución y límite de derechos; los manifiestos de los dos paquetes se actualizaron.

Para el P2, #252 ahora reconstruye su snapshot propio `piloto-propuesto-377.csv` desde las 326 filas históricas y 51 E1, con huella local; ya no escribe `registro-investigacion/piloto.csv` ni exige que el archivo compartido termine en 377 filas. El verificador coteja el snapshot exacto y exige que el piloto compartido lo conserve como prefijo. La suite de #252 pasó 22 negativos. `verificar-secuencia.py` repitió dos ciclos #247→#252 y dos #252→#247, ejecutando los verificadores respectivos; los bytes del piloto compartido permanecieron idénticos en los cuatro ciclos. La suite #253 conserva el prefijo histórico de 377 filas, verifica 379 totales y dos propuestas textuales; sus siete negativos y SHA256SUMS pasan. No hubo nuevas consultas ni cambios de dictamen. Las cinco prioridades nuevas se revisaron únicamente contra inventario local: hay copias temporales de texto de Lekeas y García Marqués, y solo resúmenes/metadatos guardados para SRC-029, SRC-097, SRC-S-0103, SRC-S-0144 y SRC-122; siguen sin adjudicación nueva.

### 2026-12-23 · Integración de #253 y campaña de metadata E-05

Se revalidó #253 en head `544a891e6702726a0216e1f5cabb4cb9ca933fb5`, con revisión limpia exacta `7978921705`, base `327c63a1a8ecc6770999e7e86bd3e5b3dd223086` y mergeabilidad positiva. GitHub confirmó el squash `fff85a8886dbe901a2ab1aa21cbb3bd490c19180`. El piloto posterior tiene 379 filas y 75 I; sus primeras 377 filas son idénticas a las de la base. Las 366 decisiones formales y las 13 A separadas se conservan en sus denominadores correspondientes.

Por “Síguele pues”, autorización del dueño del 2026-12-23 03:53 CDMX, ejecuté solo las 19 llamadas agrupadas previstas en el hash de plan `f07163675065ed156cec92182a430252011db5acb56d7fbd2c655af2a578a603`: 1.407 IDs OpenAlex y 301 DOI, sin reintentos. Resultado: 19 HTTP 200; `response-ledger.csv` contiene 1.708 filas, `attempts.jsonl` 19 inicios y 19 terminaciones y se conservan 19 JSON raw con SHA-256. La reconstrucción por identidad exacta arroja 1.170 abstracts asignables a edición, 522 sin abstract, 13 DOI que solo aparecen en `locations[]` y 3 registros no devueltos. Una coincidencia secundaria de DOI no hereda el contenido de otra edición.

La lectura de los 18 lotes lógicos dejó 18 E1 propuestas y 1.690 P. Cada E1 se liga a resumen asignable, hash, DOI/ID y razón en español; el caso SRC-S-0173 se mantiene P porque solo trae una cita bibliográfica y W3136796399 porque la composición de módulos de software conserva un comparador potencial. No se adjudican I/E2 ni se altera el piloto. `adjudicar_respuestas.py --verify` y una regeneración en directorio limpio coinciden en el SHA-256 `46df15227ef532e473f4d20929a2d88089c3dc447ee80bd5a548f78e9b82cb4c`; negativos para sustitución de ID/DOI, duplicación, omisión, categoría y E1 sin evidencia asignable son rechazados. Fixtures de transporte reportan `network_calls: 0`; la reconstrucción coteja hashes de las 19 capturas.

El paquete reproducible está en [campana-metadata-e05-pd-1969-local-20261223](replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/README.md). El corte fijo sigue siendo 2.346; las 1.969 pendientes del inventario y las 1.708 consultas ejecutadas no se suman a las 366 decisiones. La campaña no cierra fase 1 ni demuestra saturación. Próximo paso: revisión exacta de un solo PR de avance, sin fusionarlo hasta recibir autorización específica.

### 2026-12-23 · Correcciones P1/P2 de revisión en #254

La revisión automática exacta de #254 (`879dff88d20afc3c5b1f175e9eaa9bcd4f8c153a`) señaló P1 `discussion_r5031152351`: `construir.py` calculaba el raíz del repo con `PKG.parents[4]`, haciendo que `source_hashes` dependiera del nombre del checkout. Se corrigió a `PKG.parents[3]` y se reconstruyó el manifest congelado con las mismas fuentes/hash, rutas relativas a raíz. Un checkout temporal renombrado ejecutó `verify → build → verify`; los artefactos de salida coincidieron byte por byte.

También se corrigió P2 `discussion_r5031152364`: el comando del README ahora ejecuta `sha256sum -c SHA256SUMS` desde la carpeta del paquete, donde resuelven las rutas registradas. Se renovó el manifest de 56 archivos. Pasaron la suite completa, las verificaciones del inventario/transporte, fixtures sin red, hashes de las 19 respuestas, adjudicación en copia temporal limpia, reproducción de inventario en checkout renombrado y `sha256sum -c`. No hubo consultas nuevas ni cambios de decisión; se solicitará nueva revisión exacta del mismo PR y no se fusiona.


### 2026-12-23 · Adjudicación semántica ampliada de la campaña E-05 · #254

Sobre `adjudicacion-propuesta-1708.csv` se completó lectura semántica offline por los 18 lotes disjuntos. Se preservó el snapshot de 18 E1/1.690 P. Las cuatro tablas nuevas conservan identidad, título, DOI, asignabilidad y localizador/hashes, y añaden el objeto descrito por cada resumen, su mecanismo o tarea y el motivo concreto frente a E-05; los casos sin abstract se evalúan solo por los metadatos capturados. El verificador une exactamente 1.708 claves y rechaza sustitución de ID/DOI, duplicación, omisión, pérdida de E1 original y motivo vacío.

El saldo propuesto de la capa semántica es 66 E1/1.642 P. El snapshot histórico de 18 E1 se conserva; una fila, W4411095839, vuelve a P por un resumen exacto que menciona asignación de expertos a revisión. Se añaden 49 E1 nuevas en los subconjuntos cotejados; entre 1.170 abstracts asignables hay 53 E1/1.117 P y entre 538 sin abstract hay 13 E1/525 P. No se propone I/E2, no se modifica el piloto ni se cuenta una propuesta como decisión formal. Los P incluyen modelos y organizaciones de agentes/roles, aplicaciones técnicas sin asignación explícita, dudas de identidad/relación y títulos o respuestas insuficientes. Los candidatos de texto de mayor prioridad incluyen W45942704, W49619584, W2056265290, SRC-S-1035 y W7155966901; son prioridades derivadas de los resúmenes guardados, no inclusiones ni nuevas búsquedas.

La revisión de #254 en `e9327430984d1ec3f45a51b50bd06771aeb93e78` detectó P2 `discussion_r5031275114`: el modo `verify` de reconstrucción reemplazaba artefactos. Se implementó comparación en memoria; el verificador limpio acepta los bytes vigentes y rechaza CSV y manifest corruptos sin modificarlos (`network_calls: 0`). Las dos observaciones anteriores del mismo PR se conservan respondidas. El bloque semántico ya está consolidado en la rama del PR, sin modificar las decisiones formales ni el piloto. Después de incorporar los cuatro suplementos, regenerar `SHA256SUMS` y verificar de nuevo desde una copia limpia, se responderá el P2 y se solicitará revisión exacta del head actualizado. #254 sigue abierto y sin fusionar.


### 2026-12-23 · Cotejo de propuestas adicionales de exclusión E1 · #254

Sin consultas externas se cotejaron por identidad exacta 88 propuestas de exclusión recuperables en el bloque de propuestas disponible: 51 quedaron E1 y 37 P. Se retuvieron W2647408970 (agentes que representan instalaciones en plantas virtuales dinámicas), W4411095839 (asignación de expertos a revisión), W2912402120 (modelo parte-todo), W1480865297 (coaliciones/asignación) y W1506480526 (roles en equipos robóticos). El verificador aplica una excepción explícita y hash-ligada para volver W4411095839 de E1 histórico a P; la decisión anterior permanece en el snapshot de fuente. El informe de los seis procesos enumera 320 propuestas adicionales; 232 aún requieren cotejo individual. No se integra el subconjunto como si cubriera las 320 ni se toca el piloto. El P2 de W2647408970 (`discussion_r5031683366`) está corregido localmente: se volvió a P por agentes que representan instalaciones en una organización dinámica y se añadió un negativo que rechaza E1. Los verificadores aceptan regeneración limpia y rechazan cambio de decisión en el crosswalk. Se ordenaron 20 prioridades técnicas entre las 274 reportadas; todas siguen P. La publicación/revisión del nuevo head queda después del cotejo del resto de propuestas.


### 2026-12-23 · cotejo de 259 propuestas E1 y auditoría de prioridades · #254

Se comprobaron las 259 claves restantes entregadas contra el snapshot de 1.708 identidades de la campaña. Todas coinciden una vez por identidad y lote. Se proponen 59 E1 y se conservan 200 P; 55 exclusiones tienen abstract exacto asignable, SHA y puntero, y 4 se fundan en títulos inequívocos. El CSV de revisión conserva los campos de identidad, edición, resumen, motivo y localizador. La capa semántica propuesta queda en 125 E1/1.583 P; el snapshot anterior de 1.708 filas conserva SHA-256 `2ce58045f59b3f75e5ebdbf25fd5ed5cb4d1e4badb7388aea2b464a20e7196de`. Un piloto separado de 438 filas añade solo las 59 nuevas y deja byte idénticas las 379 filas actuales; no se modifica el piloto compartido.

En la auditoría de 274 prioridades exactas, 14 repiten el top20 previo, se eligen 20 lecturas nuevas por mecanismos técnicos concretos y 240 quedan fuera de prioridad inmediata, manteniéndose P. No se cuentan los seis elementos del top20 previo que quedan fuera de las 274 claves.

El dueño corrigió el cruce anterior: 61 de 88 filas validadas pertenecen al bloque de 320 y 27 están fuera; las 259 nuevas completan el total informado de 320. Aunque el CSV de 88 tiene 51 E1/37 P, el checkout no guarda la lista original de 320 ni la marca de membresía que identifica las 61. No se adivinaron claves ni se formalizaron las 51 anteriores en este lote. El artefacto y verificador declaran el límite.

Reproducción offline dos veces, byte idéntica, y nueve negativos rechazados (sustitución, duplicación, omisión, categoría, hash, prefijo, sufijo y prioridades). Sin consultas nuevas. #254 sigue bajo revisión, sin fusionar; el próximo insumo requerido para completar conciliación del bloque histórico es la lista exacta de 61 claves.


### 2026-12-23 · conciliación 61+259 y piloto local propuesto de 504 filas · #254

Se recibió la lista exacta de las 61 claves históricas y se cruzó con las 88 filas revisadas: 61 en el bloque (30 E1/31 P), 27 fuera (21 E1/6 P). Con las 259 filas nuevas se obtiene unión de 320 claves por lote/identidad, 89 E1/231 P. Las 30 E1 de las 61 ya son parte del snapshot semántico de 66 E1, de modo que no se contaron dos veces. Se conservan las 66 E1 previas y se añaden las 59 nuevas, total semántico 125 E1/1.583 P en 1.708 filas.

La propuesta local completa añade las 125 E1 vigentes a las 379 filas históricas del piloto, para 504 filas; 36 de las E1 semánticas pertenecen a otras entradas fuera de las 320, pero cuentan como válidas en la misma capa semántica. Se verificaron cero colisiones de ID contra el piloto, cero DOI esperado duplicado entre las 125 y cero alias OpenAlex sin resolver. No hay unión por título. El piloto compartido y las 366 decisiones formales permanecen intactos; 13 A y el denominador fijo 2.346 permanecen separados. Diez controles negativos pasaron. Se preparó commit local, sin subirlo ni publicar comentario/revisión/fusión mientras se resuelve la autorización explícita para publicar a GitHub.

### 2026-12-23 · formalización de las 125 E1 en #254

Tras confirmación directa del dueño, la rama existente de #254 incorpora las 125 E1 de la capa semántica vigente en `piloto.csv`. Se conserva el prefijo de las 379 filas históricas con SHA-256 `4a145c3fb0b5ac1f2c62968d3ea8748e3e196cd32e3adaa5fac5a85e6f968fdf`; el instrumento de la rama contiene 504 filas y SHA-256 `bc29f7d63580aa1fb4ad4814b2b765827ccac29b1651837af053c4b5ccf89e37`. El conteo por categorías es 75 I, 406 E1, 7 E2, 3 D y 13 A. Las primeras cuatro suman 491 decisiones definitivas propuestas; quedan 1.855 pendientes del universo fijo de 2.346. Las A no son decisiones y se conservan aparte. `main` sigue en 379/366 hasta la fusión.

El verificador específico pasó 12 negativos, incluida sustitución del instrumento, cambio de categoría y pérdida del prefijo. El verificador semántico general regeneró 1.708 identidades byte por byte y rechazó sustituciones, omisiones, duplicados, overrides inválidos y cambio de prioridad, sin llamadas de red. Para esa única prueba se usó un temporal propio de 12 MiB en `/dev/shm` y se retiró al terminar. No se borraron worktrees ajenos ni se amplió el universo.


### 2026-12-23 · cotejo textual de W2130863642 · #258

Se cotejó la versión editorial Springer de Grossi, Royakkers y Dignum (2007), DOI 10.1007/s10506-007-9054-0, recuperada desde la página exacta del editor y registrada como SRC-0182. El PDF tiene 377445 bytes y SHA-256 `84b1252fe177842f04ec3e02da1d2f96f5abf76f1499e5881281fb637c0e4ff7`; la ficha registra CC BY-NC 2.0. §§2.1, 3.1–3.2 y 5.3 distinguen relaciones entre roles, agentes, enactment, asignación de tareas y deberes ligados a responsabilidad. Se añadió una fila al piloto: etapa 1 P y propuesta etapa 2 I. El piloto queda en 505 filas; 76 I, 406 E1, 7 E2, 3 D y 13 A. Hay 492 decisiones definitivas más 13 A, con 1.854 pendientes sobre 2.346. Sin extrapolar a mandato jurídico general. #258 aún abierto hasta integrar el registro; los otros siete textos no se aportaron y quedan pendientes sin nueva consulta.


### 2026-12-23 · cotejo de cuatro obras prioritarias (#256, #257, #259, #260)

Se documentaron cuatro textos completos; tras la revisión de conservación se guardaron las cuatro copias localmente con huellas, 14 anclas y localizadores de página. Para #259 se conservó la versión aceptada de arXiv, distinta del DOI editorial, con cotejo coincidente de constructos. Se reevaluó #260: sus Defs. 1–3 y cláusulas por parte constituyen un modelo de participantes y relaciones contractuales dentro de E-05; no se exige asignación dinámica de roles en todos los comparadores. El [paquete reproducible](replicacion/fase-1-roles/cotejo-cuatro-textos-20261223/README.md) verifica cuatro I y prefijo de 505 filas, 509 proyectadas en el PR #264. No se redistribuyen los textos; no se alteran las decisiones precedentes ni el protocolo.

### 2026-12-23 · tres comparadores técnicos y corrección de DOI · #131

Se cotejaron las copias editoriales conservadas de W7155966901 y W2056265290. Se confirma huella previa del capítulo Baldoni y se registra DOI impreso de Wang distinto del DOI archivado (se preservan ambos y las fechas de índice y de edición). Se verificaron nueve anclas de página. W49619584 presenta un mecanismo de coaliciones pertinente, pero no pudo conservarse copia de autor: queda P, sin atribuirle equivalencia con asignación de rol. El paquete de cotejos reconstruye dos I de etapa 2 en una adenda sobre el prefijo de 509 filas: 511 propuestas en la rama. Tres negativos rechazados, no se modifica main hasta revisión e integración. W2519125769 ya es I de etapa 2 por #264, no se volvió a incluir. No nuevas campañas ni ampliación de semillas.

### 2026-12-24 · R2 B2, ordinales 1–30 · PR #193

Sincronicé la rama existente con `main` `85da858aa6b230a8967a14ed66f3b49d49360d0b`. Actualicé el verificador para leer la exportación fijada de #184 desde el árbol del repositorio, comprobar su hash Git y cotejar los seis campos de procedencia fila por fila. Dos ejecuciones fueron idénticas; `sha256sum -c SHA256SUMS`, 7/7, y `git diff --check` pasaron. En copias temporales, el verificador rechazó mutaciones de posición y de OpenAlex ID. El README ya describe las pruebas reales y elimina la nota de falta de espacio que quedó obsoleta. La selección se conserva: 21 P, 6 A, 3 E1; cero I formal. Se solicitó revisión del head nuevo; no se fusionó.


### 2026-12-24 · Adenda E-05

Sobre main 85da858, se reconstruyó el paquete de seis dictámenes a partir de 192 resúmenes ya versionados y los comentarios #131. Cinco E1 de alcance, 187 P preservadas y una I de texto previamente cotejado (SRC-0189). 511 filas intactas, 517 propuestas, 504/2346 definitivas, 73/83 recibos propios; diez aristas incidentales sin recibo propio. No nuevas consultas, no reintentos ni binarios. La copia temporal se perdió al reiniciar; se documenta reconstrucción y no identidad binaria del paquete anterior. [Paquete reproducible](replicacion/fase-1-roles/adenda-seleccion-y-recibos-20261224/README.md).


### 24 de diciembre de 2026 — Revalidación de #201

[Contraste sintético de elegibilidad, asignación, facultad y acto](replicacion/fase-1-roles/contraste-elegibilidad-facultad-acto-20261218/README.md), asociado a #29. Ejecuté dos veces el lanzador Node v24.24.0 sobre los cinco archivos fijados en 0c5d1fbb: 16/16 aciertos, ambas trazas idénticas a las históricas (SHA-256 f54b338fee13a5017a7064efa1c6b34d3d53a24067a50d718976615833f3ef8a). No se prueba un acto real, competencia, firma ni conformidad. Se mantiene el paquete propuesto hasta su revisión.

### 2026-12-24 · revalidación de #224 sobre main vigente

Sincronicé la rama existente con `main` `e3414b37a9171c74069407a39328d5fcdcd23162`, preservando los cambios ya integrados de #201 y #213. Resolví la concurrencia de bitácora conservando las entradas de `main` y esta adenda de Merrell. SRC-0190 continúa separado de AMOD SRC-0189; la copia CEUR y su huella permanecen intactas. El verificador de adenda E-05 y 11/11 huellas pasan. Se requiere revisión exacta del head nuevo; no fusioné el PR.


### 24 de diciembre de 2026 — Revalidación de #199

[R2 B6 181–210: 30 P históricas, 3 cotejos acotados, 27 títulos/metadatos; 210 claves previas, cero coincidencias de ID/DOI; 4 vínculos de controles, 3 negativos históricos rechazados y cero inclusiones.](replicacion/fase-1-roles/resumenes-r2-b6-181-210-20261218/README.md) Se verificó el blob fuente #184 y 9 campos de 30 registros (270 comparaciones); una mutación de ID en memoria fue rechazada. Se reprodujeron las dos trazas y sus huellas archivadas. Próximo paso: revisión exacta de esta propuesta; el control no reproduce contenido ni permisos de las fuentes leídas. No modifica E-05 ni el instrumento de selección.


### 2026-12-24 · PR-03 · Revalidación y custodia privada de Miranda (#223)

[#223](https://github.com/xiidigital/PartyRole-Spec/pull/223) · [ficha](replicacion/pr03-cotejo-miranda-2016-20261219.md). Recuperación autorizada de la copia oficial exacta del Vol. 1862, paper-01: HTTP 200, 659088 bytes, 12:22:10 CDMX, SHA-256 `3f0fcb048332bf10ddce408dcac7f36395759d67236bc7a7dcafd0807fe2cc57`. Una segunda lectura local confirma la huella, 12 páginas, título y cuatro autores. Se corrigieron §§3.1 (impresas 14–15, físico 4–5) y 4.3 (impresas 18–19, físico 8–9); §2 impresa 12–13, física 2–3. Se conserva de forma privada bajo la política CEUR de uso académico de volúmenes antiguos; no se presume CC BY 4.0 ni redistribución. No se publica el PDF ni se reintenta el HTML del volumen. Se conserva el alcance conceptual y no cambia #207 ni la selección.


### 24 dic. 2026 · PR #197 · recuperación de custodia

[Paquete](replicacion/fase-1-roles/resumenes-r2-b4-121-150/README.md). R2 B4 ordinales 121–150: 30 P históricas, 23 resúmenes/textos cotejados y siete pendientes; no se fusionan 150/178, sin inclusión decidida. Fuente #184, blob fijado, 270 comparaciones de nueve campos, negativo ID rechazado; ambas trazas reproducidas byte a byte. Se recuperaron en custodia privada autorizada las dos copias exactas de los ordinales 142 y 143 (AAAI/CEUR), verificadas portada, edición, 8 pp. cada una, localizadores, bytes y SHA-256; no se redistribuyen. Manifestación histórica no igualada byte a byte. Dos recuperaciones dirigidas, cero búsquedas nuevas; no cambia E-05 ni piloto. Revisión exacta del paquete y verificador privado.


### 2026-12-24 · Conciliación de #139, PR-13/PR-14

[Saldo documentado](https://github.com/xiidigital/PartyRole-Spec/pull/139#issuecomment-8041968985). Se preserva main 5d325c11004564dd212fe7bc9d4d7d930cee6f46 y las ocho rutas exactas de OpenAlex p. 2 ya integradas por #141, sin duplicar selección ni exportaciones. Se trasladan artefactos textuales PR-13/14. SRC-0172/0173 custodia privada exacta, [registro](replicacion/fase-1-roles-contexto/custodia-privada-2026-12-24.json), no redistribución. SRC-0174 solo resumen/notas. SRC-0175 se preservó a partir del blob histórico exacto ya poseído y autorizado, 374385 bytes/43 páginas, SHA-256 coincidente y 13 anclas verificadas; [custodia y procedencia](replicacion/pr-14-compromisos/S-0267.json). No se reincorpora el PDF reservado, no se acredita redistribución ni versión editorial final. El manifiesto público valida artefactos textuales presentes y el README permite comprobar separadamente el ejemplar privado facilitado por el titular; no se reintenta el editor 403. No cambia piloto, E-05 ni parada.

### 2026-12-24 · Verificación reproducible de custodia local de #202

Se preservaron los dos PDF ya cotejados mediante enlaces físicos privados bajo `ref/pub/`, fuera de Git y sin duplicar bytes. El verificador `verificar_custodia_privada.py`, parametrizable por raíz privada y respaldado por `custodia-privada.csv` y `SHA256SUMS`, comprueba identidad documental, tamaño, SHA-256, número de hojas y encabezados en los localizadores. Pasó dos corridas; una copia temporal con un byte alterado fue rechazada por la huella. El verificador no imprime contenido ni ruta privada. Esta custodia local satisface la regla de conservación de AGENTS.md; no se publica el PDF ni se afirma permiso de redistribución o identidad binaria con el texto indexado del 18/12. Se corrigieron los localizadores sustantivos de L-SIG-GGD-04 §§5.1.2, 5.3 y 5.7. No se observaron actos reales ni se valida el sistema.


### 24 de diciembre de 2026 · Segunda lectura focalizada E-05 (#131)

[Expediente reproducible](replicacion/fase-1-roles/segunda-lectura-focalizada-20261224/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8043462777) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8043742014). Responsable: César Benjamín; autorización explícita de publicación e integración condicionada a revisión. El corte 176 de los 359 P fuera de evaluaciones dedicadas conserva 172 P y formaliza cuatro E1 de etapa 1 en la rama candidata: W7120497295, W3122888072, W4404816453, W4404938648. Se preservan las 517 filas históricas a nivel de bytes; candidato 521 filas (83 I, 415 E1, 7 E2, 3 D, 13 A), 508 definitivas/2346 identidades trazadas, 1838 pendientes. No es porcentaje de cierre de fase 1; E-05 no se modifica, sin nuevas consultas ni nuevas decisiones fuera del corte. Siguiente: revisión independiente y conciliación serial de integración.

### 24/12/2026 — Cotejo dirigido de doce textos (#131)

La segunda revisión del lote autorizado de doce identidades exactas propone cuatro I de etapa 2 (W4410404941, W2497874741, W1911903701, W201563358, fichas SRC-0192–0195) y conserva ocho P sin filas nuevas. Se preservan las 521 filas del piloto base byte por byte; candidato 525 filas (87 I, 415 E1, 7 E2, 3 D, 13 A), 512 decisiones definitivas de 2346 identidades trazadas y 1834 pendientes. Matriz y verificación: [registro-investigacion/replicacion/fase-1-roles/cotejo-dirigido-12-textos-20261224](/registro-investigacion/replicacion/fase-1-roles/cotejo-dirigido-12-textos-20261224/README.md). No se publica PDF restringido, ni se afirma equivalencia ontológica, mandato, cierre de fase o recibos propios nuevos de citas. Revisión y fusión condicionadas al control exacto.

### 24/12/2026 — Cuatro inclusiones de la campaña 171 (olas 01–05, #131)

Tras integrar #268 sobre `2bf9661979b79dfdfdbb36d2205638010dd94c34`, el [#269](https://github.com/xiidigital/PartyRole-Spec/pull/269) añade cuatro I de etapa 2, W7161224003, W2952245401, W2400648181 y W2131590212 (SRC-0196–0199), con revisión independiente de las manifestaciones exactas. El candidato conserva las 525 filas de la base byte por byte y las SRC-0192–0195: 529 filas únicas (91 I, 415 E1, 7 E2, 3 D, 13 A), 516 decisiones definitivas de 2.346 identidades trazadas y 1.830 pendientes del universo. Ningún otro estado P/E2 se ratifica ni cambia. El cotejo identifica mecanismos y pasajes; no acredita una ontología universal de rol, mandato jurídico, nuevas aristas de citas ni recibos propios de bibliografías completas. No se publican PDF restringidos ni rutas privadas. La fase 1 sigue abierta: este saldo no es su porcentaje de avance; integración condicionada a la revisión exacta y preservación del corte. [Expediente y verificación](replicacion/fase-1-roles/adenda-171-olas01-05-20261224/README.md). Dos corridas de la propuesta coincidieron; ocho pruebas negativas rechazaron alteraciones de los prefijos, identidades y apéndices. Próximo paso: revisión del nuevo head exacto y, si es limpia, integración serial; continuar el saldo de la campaña sin ampliar consultas ni declarar saturación.

### 24/12/2026 — Saldo de la campaña de 171 identidades (#131)

Tras la integración de #269, el corte base `803f003e2614f62f3362adae5c8de7ebcc5a6ef8` contiene 529 filas y 91 I. La matriz completa de la campaña de 171 conserva las cuatro I ya integradas de #269 y 155 P sin promoción, y propone ocho I de etapa 2 (SRC-0200–0207) y cuatro E2. El candidato asciende a 541 filas únicas (99 I, 415 E1, 11 E2, 3 D, 13 A), 528 decisiones definitivas de 2.346 identidades trazadas y 1.818 pendientes del universo. Preserva byte por byte las 529 filas y las fuentes previas; no excluye por dominio ni por falta de texto completo. Se verificaron los 171 registros históricos y las 30 constancias privadas de PDF; los pasajes y límites constan individualmente en la matriz. Se conservan dos versiones editoriales CC BY 4.0 exactas de SRC-0202 y SRC-0203 en ref/pub, con atribución y huellas públicas verificadas; no se publican binarios restringidos, huellas de PDF privados ni rutas privadas. Sin nuevas consultas, sin nuevas aristas/recibos propios de bibliografías completas, sin inferir mandato jurídico ni cierre de fase 1. La revisión exacta y la integración serial siguen pendientes. [Paquete](replicacion/fase-1-roles/adenda-171-saldo-12-20261224/README.md). [Reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8046114765) y [referencia #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8046117571). Dos corridas de verificación pública y dos de custodia privada fueron idénticas; diez negativos públicos se rechazaron. Próxima acción: revisar head exacto y, si procede, integrar serialmente; las 155 P se mantienen sin ampliar ni reintentar accesos denegados.

### 24/12/2026 — Cola dirigida de 45 identidades (#131)

Tras #270 integrado, el corte de 45 identidades exactas propone diez I de etapa 2 (SRC-0208–0217), mantiene 35 P con motivos individualizados y ninguna E2 nueva. Candidato 551 filas únicas (109 I, 415 E1, 11 E2, 3 D, 13 A), 538 decisiones definitivas de 2.346 identidades trazadas y 1.808 pendientes. Se preservan las 541 filas y fuentes anteriores byte por byte; las 45 identidades se contrastaron con sus metadatos P, 45 resúmenes y 11 JSON archivados. Once copias exactas cotejadas; dos CC BY 4.0 inequívocas (SRC-0216/0217) se conservan en ref/pub, las demás siguen privadas o P. No hay nuevas consultas ni publicación de binarios restringidos, huellas privadas o rutas privadas. No se acreditan mandatos legales, nuevas aristas/recibos propios de bibliografías completas ni cierre de fase 1. Revisión exacta e integración serial pendientes. [Expediente](replicacion/fase-1-roles/cotejo-45-diez-i-20261224/README.md). Reclamos #76 comentario 8046403381 y #131 comentario 8046406584. Dos corridas públicas iguales, diez negativos rechazados. Próximo paso: revisión del head exacto e integración serial si procede; las 35 P no se reabren sin evidencia/permiso.


### 24/12/2026 — Conciliación offline de 251 identidades (#131)

Tras #271 integrado en `4bb370ffece134e3f41a2782be86ae29fcbb1829`, se concilian dos bloques independientes de resúmenes archivados asignables (120 y 131). Revisión independiente de 14 E1 propuestas: cuatro ratificadas (2+2) y diez retenidas P; 247 registros continúan P sin nuevas filas. El candidato añade sólo cuatro E1 de etapa 1: 555 filas únicas (109 I, 419 E1, 11 E2, 3 D, 13 A), 542 decisiones definitivas de 2.346 identidades trazadas y 1.804 pendientes. Preserva byte por byte las 551 filas previas y fuentes existentes; no añade fuente, PDF, citas ni acceso nuevo. SRC-S-0254 = W3169639103 = DOI 10.14483/23448350.17644 se representa mediante una sola fila canónica. Cotejo exacto de 251 registros y resúmenes SHA-256; E1 por delimitación positiva del objeto, nunca por ausencia terminológica, dominio o acceso fallido. Sin cierre de fase 1. Revisión exacta e integración serial pendientes. [Expediente](replicacion/fase-1-roles/conciliacion-e05-251-diez-e1-20261224/README.md). Reclamos #76 comentario 8046552927 y #131 comentario 8046556677. Dos pases concordantes y quince negativos rechazados. Próxima acción: revisión exacta e integración serial si procede. Rectificación #272: W2071647554 permanece P por modelado del entorno basado en agentes; no se agrega su fila. Segunda revisión #272 (5050302030): cinco identidades adicionales conservan P por posible modelado/implementación conceptual de agentes (W2234660643, W2299131875, W2325860717, W2338242991, W4411143959); únicamente cuatro E1 de objeto inequívocamente delimitado permanecen.


### 24/12/2026 — Conciliación offline de 345 identidades (#131)

Tras #272 integrado en `ab3714c879910771be4d94ebf095bf575b6555ca`, se concilian dos bloques disjuntos de 218 y 127 P históricos con resúmenes archivados asignables. Revisión conservadora E-05: dos E1 de objeto delimitado, W2997863742 (prototipo GUI de síntesis/evaluación de decisiones de software) y W4288716088 (investigación conceptual/metodológica del desarrollo cognitivo y paradigmas de aprendizaje). 343 registros permanecen P sin nuevas filas; no se confunde duda con exclusión. Candidato de dos E1 etapa1: 557 filas (109 I, 421 E1, 11 E2, 3 D, 13 A), 544 decisiones definitivas de 2.346 identidades y 1.802 pendientes. Preserva las 555 filas anteriores byte por byte y fuentes existentes, incluidas las cuatro E1 y 247 P de #272. Cotejo archivado de 345 resúmenes con identidad, localizadores y SHA exactos; tres variantes de título ancladas en P, sin inferir identidad por título. No se añaden fuentes, citas, PDF ni nuevas consultas; no se excluye por dominio, ausencia de vocabulario o acceso fallido, ni se declara cierre de fase 1. Revisión exacta e integración serial pendientes. [Expediente](replicacion/fase-1-roles/conciliacion-e05-345-dos-e1-20261224/README.md). Reclamos #76 comentario 8046952801 y #131 comentario 8046955079. Dos pases concordantes y trece negativos rechazados. Próxima acción: revisión exacta e integración serial si procede.


## E-05 · #131 / #76 · 24 de diciembre de 2026

Responsable: César Benjamín. 225 cotejos dirigidos; cinco I, dos E2 y 218 P conservadas. Los 61 pasajes son subconjunto de los 205 históricos, sin doble conteo. Base #273: 557 filas, 544 definitivas. Resultado: 564 filas, 551 definitivas de 2346, 114 I, 421 E1, 13 E2, 3 D, 13 A y 1795 pendientes. Fase 1 abierta. Sin nuevas consultas ni recibos de citas.

[Expediente y fichas](replicacion/fase-1-roles/adenda-e05-225-siete-dictamenes-20261224/README.md). Próxima acción: continuar cotejos exactos pendientes; acceso, versión, permiso o mecanismo insuficientes conservan P.

## 2026-12-24 · PR-12 · cuatro I candidatas

**PR-12 · cuatro I de texto completo (candidato):** desde main 27b37ab32d26, tras integrar #274, se proponen cuatro I etapa2 (SRC-0223, SRC-0224, SRC-0225, SRC-0226); 568 filas (118 I, 421 E1, 13 E2, 3 D, 13 A), 555 decisiones definitivas de 2346 identidades trazadas, 1791 pendientes. Preserva prefijos históricos de piloto y fuentes, cuatro nuevas fuentes CC BY con custodia privada; 4 copias CC BY aprobadas para candidato, no agrega citas nuevas. W7134024130 se acota a preservación semántica de colectivo/relación. No cierre de fase, no ratificación E-06/E-08; sujeto a revisión e integración serial. [Expediente](replicacion/fase-1-roles/adenda-residual175-cuatro-i-20261224/README.md).


## 24 de diciembre de 2026 · Recepción dirigida E-05 #131 / #76

Responsable: César Benjamín. Ronda dirigida E-05 #131/#76 (corte 2026-12-12, autorización expresa 24-XII-2026): de 40 W, 39 recibos terminales (7 ceros reales), 1 parcial W2514588022 con 100/1440 y 1340 no recuperadas. Resolución ECGI SRC-003 discordante: capítulo Cambridge 2019 como DOI primario; cero recibos exactos de esa edición, no cero citas. 560 pares, 538 W, 470 DOI únicos, 68 sin DOI; 39 coincidencias exactas y 499 sin coincidencia exacta provisional tras cruce archivado, no nuevos globales definitivos. 43 solicitudes físicas, incluidas dos recapturas exactas por fallo de custodia local y una resolución DOI; no duplicar pares. De 118 I históricas: 73 recibos previos + 39 terminales por W = 112; 111 inequívocos por edición (W2056265290 discrepante), 6 sin recibo propio terminal W (4 altas posteriores sin consultar, 1 parcial, 1 ECGI) y 7 sin propio inequívoco por edición. 555 decisiones definitivas/2346, 1791 pendientes, 118 I; sin cambio de piloto, fuentes o denominador. No adjudicar candidatos, no cerrar Fase 1 ni iniciar ampliación. La continuación de cursor requiere autorización y acceso legítimo.

[Expediente de recibos](replicacion/fase-1-roles/ronda-entrantes-dirigida-40W-20261224/README.md). Próximo paso: completar sólo con autorización y credencial legítima, y después conciliar las obras resultantes sin alterar selección.


## 24 de diciembre de 2026 · Cotejo preliminar de 25 prioridades E-05 #131/#76

Responsable: César Benjamín. Cotejo de 25 prioridades exactas de la ronda archivada: 24 respuestas HTTP 200 concordantes, 17 índices presentes, 7 nulos y 1 intento sin respuesta verificable W7119525918, sin reintento. 25 P preliminares no adjudicadas, ninguna I/E1/E2; 474 prioridades diferidas del conjunto provisional de 499 sin coincidencia exacta, no ampliación del universo. Seis gestiones de texto exacto cerradas administrativamente según #131, comentario 8048815516, sin exclusión científica y sin texto íntegro recuperado; total de 112 cierres administrativos separados. Selección, piloto y fuentes intactos, 118 I, 555 decisiones definitivas de 2346 y 1791 pendientes. Fase 1 abierta.

[Expediente y verificación](replicacion/fase-1-roles/cotejo-prioridades25-20261224/README.md). Próxima acción: cotejos legítimos autorizados de evidencia exacta, sin reintentos de rutas fallidas.

## 2026-12-24 · PR-12 · adenda de recibos R7

**PR-12 · recibos entrantes R7 (adenda candidata):** se completa W2514588022 (1440 citantes, 100 ya capturados en #277 exactamente coincidentes) y los recibos propios de cuatro I de #276 (20 pares). Delta 1360; R7 1920 pares, 1897 W, 1685 DOI presentes y 212 sin DOI: 39 coincidencias previas y 1858 provisionales sin coincidencia exacta, no novedad definitiva. 117/118 recibos propios terminales por W, 116 inequívocos por edición; ECGI edición discordante y W2056265290 conserva DOI discrepante. Se preservan piloto y fuentes: 118 I, 555 decisiones definitivas de 2346, 1791 pendientes. No se adjudican candidatos ni se declara cierre de fase. Revisión independiente pendiente. [Expediente](replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/README.md). [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8049005406) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8049003835).


## 24 de diciembre de 2026 · E-05 #131/#76, cotejo 32 y alta R7

Responsable: César Benjamín. Cotejo de 32 prioridades R7: 32 respuestas HTTP 200, 29 índices presentes y 3 nulos; las 32 P históricas quedan registradas sin reescribir su cotejo. Una nueva I parcial comparativa W4415532933/SRC-0227, ajena al universo original de 2346 (sin coincidencia W/DOI/título en 1969+377 históricas ni piloto/fuentes anteriores). 31 P restantes, propuesta E1 W7210725957 no ratificada. Tres gestiones administrativas cerradas por ruta no verificable, total 115, sin exclusión científica. 555 decisiones históricas/118 I/1791 pendientes de 2346 permanecen; 556 definitivas y 119 I en total al incluir la nueva R7 fuera del denominador histórico, 569 filas/214 fuentes. Fase 1 abierta. No ampliar retrospectivamente denominador ni contabilizar 1327 diferidas como adjudicadas.

[Expediente](replicacion/fase-1-roles/cotejo-delta32-20261224/README.md). Siguiente acción: revisión e integración serial, continuar P mediante evidencia autorizada sin reintentar rutas fallidas.


## 24 de diciembre de 2026 · R7, cuarenta prioridades E-05 #131/#76

Responsable: César Benjamín. Cotejo bibliográfico: 40 HTTP 200, 23 índices presentes y 17 nulos; 40 P sin adjudicación, cuatro DOI ausentes, 41 aristas en 13 páginas. W7152552949 se conserva P documental: lectura comparativa plausible, pero copia pública reproducible no acreditada; ninguna nueva I/E, ficha de fuente ni copia. Diecinueve gestiones de ficha impedidas/restringidas/antibot, sin nuevos cierres de texto; acumulado 117 por dos gestiones históricas separadas. No cambia piloto, fuentes, universo ni denominador. Base main posterior a #280 `9a96882f4da3861f0ea50de3ae032fd1d8a87129`; anclas de selección y 41 orígenes comprobados. El expediente contiene el comando de verificación reproducible.

[Expediente](replicacion/fase-1-roles/cotejo-R7-40-20261224/README.md).


## 24 de diciembre de 2026 · E-05 R7: 50 cotejos y una I comparativa propuesta #131/#76

Responsable: César Benjamín. Base `f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b`. Se conserva el corte histórico de 50 P (32 previas y 18 delta), 40 índices presentes/10 nulos, 52 aristas/21 páginas. Dos cierres administrativos de intentos de texto (#131 comentario 8051678819) elevan a 119 sin excluir obras; gestiones de ficha aparte. Única I parcial propuesta W3154360074/SRC-0228, fuera de universo histórico; W4309402490 P documental, W7167026317 P contextual y otras P conservadas. Proyección si se integra: 570 filas, 215 fuentes, 557 definitivas y 120 I; histórico 555 definitivas/118 I/1791 pendientes de 2346 intacto. Nueva fuente con edición académica derivada CC BY 4.0, no PDF original ni datos privados. [Expediente](replicacion/fase-1-roles/cotejo-R7-50-20261224/README.md). Sin nueva búsqueda ni cita, revisión exacta antes de integrar.


## 24 de diciembre de 2026 · PR-12 · conservación documental R2 (ordinales 105 y 374)

Responsable: César Benjamín. Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Se rescataron exclusivamente los bytes de dos ediciones licenciadas previamente versionadas en las ramas de [#196](https://github.com/xiidigital/PartyRole-Spec/pull/196) y [#200](https://github.com/xiidigital/PartyRole-Spec/pull/200). Se conservaron derivados académicos atribuidos CC BY, con contactos y pictogramas depurados, y en Hulstijn se omitió únicamente la imagen acreditada de figura 8.1, sin reconstruirla y manteniendo su leyenda/crédito. Los originales no se incorporan a main. Identidades: 105/W2277366276, conserva P; 374/W7138911676, ya I formal. **0 decisiones nuevas y 0 nuevos cierres administrativos de texto.** No modifica piloto, fuentes ni denominadores, no abre una adjudicación ni una ronda de citas. Los demás impedimentos de #196 y el ordinal 383 de #200 permanecen abiertos; no se afirma resolución general de sus P1 ni cierre de PR.

Base fijada tras integrar #282: `45848885118c9fdc60ef25aca403d022a635e02e`. Recuperación por identidad y blob de las ramas ya conocidas, sin consultar los editores. Dos ejecuciones concordantes de cada transformación y verificación espacial: texto académico intacto; cambios de píxel limitados a las zonas reveladas. [Expediente, hashes, receta y pruebas](replicacion/fase-1-roles/rescate-r2-105-374-20261224/README.md).


## 24 de diciembre de 2026 · E-05 R7: dos recibos propios de inclusiones nuevas

Responsable: César Benjamín. Base de integración `9b5690265da1c0f001230ed5a358155469ad30e5`; anclas del corte de preparación tras #282 intactas. Series propias exactas por W de SRC-0227/W4415532933 y SRC-0228/W3154360074, corte 2026-12-12: dos peticiones públicas sin clave, HTTP 200 terminales 2/2 y 20/20, 22 pares y 22 W, 20 DOI y dos ausentes; 0 coincidencias identificadoras W/DOI con cruce R7 anterior e instrumentos históricos/vigentes, 22 P provisionales sin adjudicación. Unión R7 proyectada 1942 pares/1919 W frente a 1920/1897; no amplía denominador histórico ni afirma novedad absoluta o saturación. Cobertura congelada #279 117/118 W y 116/118 edición; tras altas #280/#282 117/120 y 116/120; estas dos series exactas elevan a 119/120 y 118/120. Salvedades ECGI edición exacta sin recibo y W2056265290 edición/DOI ambigua permanecen. Coste proveedor USD 0.0002 del presupuesto gratuito, sin prepago ni credencial. Piloto, fuentes, 555/118/1791 históricos de 2346 y 557/120 globales intactos. [Expediente reproducible](replicacion/fase-1-roles/adenda-recibos-r7-dos-I-20261224/README.md). Sin nueva adjudicación ni consulta adicional.


## 24 de diciembre de 2026 · E-05 R7/R8: dos I parciales comparativas propuestas

Responsable: César Benjamín. Base exacta `21436fa3d0fd04476c355462960cebe47a78a111` (#284). Cotejo R8 de tres citantes P: uno con texto y dos fichas HTTP403 sin intento de texto, permanecen dos P; W7225742120/SRC-0230 propone I parcial por compatibilidad conceptual de roles simultáneos, §§2–3 y Tabla 1 textual propia, perspectiva sin datos empíricos nuevos. W7152552949/SRC-0229, candidata P documental del cotejo #281, propone I parcial únicamente a partir de la prosa §2.5 pp11–12, figura omitida; licencia v1 oficial reacreditada. Ambas CC BY4, edición académica derivada exacta y revisión independiente, no originales privados. No inferir identidad persistente, autoridad, mandato, acto real ni implementación. Preservados los cortes históricos de 40 P y 22 P. Se anexan sólo dos filas I y dos fuentes; proyección 572/217, 559 definitivas/122 I, histórico 2346/555/118/1791 intacto. Cobertura congelada #284 119/120 W y 118/120 edición, tras dos altas 119/122 y 118/122 hasta nuevas series; no se ejecutó consulta. Cero nuevos cierres de texto. [Expediente y pruebas](replicacion/fase-1-roles/adenda-R7-R8-dos-I-20261224/README.md). Revisión exacta antes de integrar.


## 24 de diciembre de 2026 · PR-12 · conservación de expedientes históricos de once PR

Responsable: César Benjamín. Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Se preservan 61 rutas históricas y 57 blobs de once PR mediante 50 objetos de conservación, referencias inmutables y derivados que no sustituyen las fuentes originales. Las cuatro referencias a los dos rescates previamente publicados en #283 se mantienen sin duplicar sus PDF ni fichas. Se conserva el marco de contraste y un microanexo de once P pertenecientes a la unión histórica; no hay nuevas adjudicaciones, nuevas fuentes de catálogo ni cierres administrativos. Los once P1 siguen abiertos; las evidencias no recuperadas y los verificadores históricos sin dependencias reproducibles permanecen explícitos. El expediente no modifica los CSV ni el universo de la revisión. Próxima acción: examinar los impedimentos documentales residuales de cada P1 sin reconstruir fuentes ausentes o repetir denegaciones.

Se comprobaron recuentos, hashes de los objetos preservados y 21 controles negativos entre la verificación principal e independiente. [Expediente y reproducción sin red](replicacion/fase-1-roles/conservacion-11pr-61-20261224/README.md).


## 24 de diciembre de 2026 · E-05 R8: recibos propios de las dos inclusiones de #285

Responsable: César Benjamín. Corte de preparación `b85e3464dcf8b084d1c6816d213c6329a5c0f578` (#285). Series entrantes propias por W exacto de SRC-0229/W7152552949 y SRC-0230/W7225742120, corte 2026-12-12: dos peticiones públicas sin clave, HTTP 200 terminales 1/1 y 0/0 respectivamente. Un nuevo par dirigido y W citante, con DOI, sin coincidencia identificadora exacta con R7 anterior, #284, inventario histórico, piloto ni fuentes; P provisional, sin lectura ni estudio operativo, no implica elegibilidad ni novedad absoluta. Unión 1943 pares/1920 W frente a 1942/1919. El cero es un dato del índice con ese corte, no ausencia absoluta de citas. Corte congelado #284: 119/120 W terminales y 118/120 ediciones inequívocas; tras #285 antes de estos recibos: 119/122 W y 118/122 ediciones; tras los recibos: 121/122 W terminales y 119/122 ediciones conservadoras. La ficha oficial acredita v1 única de SRC-0229 y correspondencia documental con DOI arXiv base, pero la consulta al índice por W no acredita precisión por versión: 120/122 sólo si la revisión acepta esa correspondencia explícitamente. Persisten la edición ECGI exacta sin recibo y la ambigüedad DOI/edición de W2056265290. Coste reportado USD 0.0002 del presupuesto gratuito, saldo USD 0.0996, prepago cero; sin credencial ni consulta adicional. Sin cambios de piloto/fuentes, 555 decisiones definitivas, 118 I y 1791 P históricas de 2346 y 559 definitivas/122 I globales al corte #285. Dos ejecuciones offline idénticas, nueve anclas comprobadas y doce mutaciones negativas rechazadas. [Expediente reproducible](replicacion/fase-1-roles/adenda-recibos-r8-dos-I-20261224/README.md). No ampliar denominadores ni declarar saturación.


## 24 de diciembre de 2026 · E-05 R7/R8: cotejo documental de salientes de cuatro I

Responsable: César Benjamín. Corte congelado posterior a #285, `b85e3464dcf8b084d1c6816d213c6329a5c0f578`. Cotejo offline y acotado a pasajes pertinentes de SRC-0227, SRC-0228, SRC-0229 y SRC-0230: 32 registros documentales (31 entradas bibliográficas y una mención no resuelta), 18 aristas con DOI impreso y 17 DOI distintos. Dos DOI exactos conocidos, correspondientes a tres aristas: Abbott 2017 conserva P histórica y Valenzuela 2025 conserva I efectiva SRC-0227; 15 DOI distintos sin coincidencia identificadora exacta al corte. Trece referencias sin DOI/W se conservan literalmente y con procedencia, sin deducción, fusión ni alta de identidad; la mención no resuelta permanece separada. No contar la atribución propia de una tabla como arista externa. Se preserva la diferencia entre cita documental saliente y serie entrante de índice: estos resultados no se suman a los 1943 pares/1920 W de la unión R7/R8 de citantes. Cero peticiones externas, cero nuevas semillas, cero decisiones, sin cambio de piloto/fuentes ni universo histórico. Dos pruebas CLI offline idénticas con once anclas exactas y diez mutaciones rechazadas en función Python; verificación adicional JavaScript separada. [Expediente de cotejo saliente](replicacion/fase-1-roles/cotejo-salientes-4I-20261224/README.md). El alcance no es bibliografía exhaustiva ni prueba de elegibilidad o saturación.


## 24 de diciembre de 2026 · E-05: adenda OA11 y relectura focalizada

Responsable: César Benjamín. Base exacta 439471fc7d18948c01f004eefa222f3550482d67 (#287). E-05 #76/#131: 11 primeras aperturas OA11 (tres 403, cinco 503, una ficha sin intento PDF, dos PDF CC BY4), 8 gestiones textuales nuevas terminadas sin exclusión por falta de acceso (119 previas + 8 = 127), 10 P y E1 etapa 2 W4411095839 con revisión independiente (aporte propio de plataforma/recomendación, representación ajena). W4309569911 conserva P por edición no certificada. En grupo disjunto de 661 P se preseleccionaron títulos/categorías y releyeron sólo 40 resúmenes exactos; E1 etapa 1 W4389238056 por alcance afirmativo, 39 P conservadas (incluida W4410159612), 621 P no releídas íntegramente. Cero nuevas I o fuentes. #145 KIMAS: un cierre administrativo de issue separado, no gestión OA11 ni exclusión; once PR conservados en #287 no son cierres de texto. Proyección conjunta 574 filas, 561 decisiones globales definitivas (423 E1, 122 I, 13 E2, 3 D; 13 A aparte), 557 históricas y 1.789 pendientes de 2.346; fuentes217 intactas. No modifica el denominador ni declara fase completa. Revisión exacta e integración pendientes. [Expediente](replicacion/fase-1-roles/adenda-historicas-oa11-20261224/README.md).


## 24 de diciembre de 2026 · E-05: disposición documental del saldo histórico completo

Responsable: César Benjamín. Seguimiento [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8053113090) y [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8053111691). Se conserva el corte congelado #287 `439471fc7d18948c01f004eefa222f3550482d67`: 1791 claves históricas exactas (1659 de la unión, 132 complemento disjunto, 13 A preexistentes, 1778 sin fila formal: 1737 P y 41 D de inventario no formales). El delta real #288, main `8f7533695ba4153bc2c09ba1d6326479e134d4a6`, acredita dos E1 de ese PR: W4411095839 etapa 2 y W4389238056 etapa 1, 574 filas de piloto con 572 anteriores intactas, 557 decisiones históricas y 1789 pendientes de 2346. Global: 561 definitivas y 122 I, cuatro I externas fuera del universo histórico. El mapa congelado permanece intacto; la disposición documental no equivale a adjudicación ni modifica piloto/fuentes. OA4: dos gestiones exactas terminadas sin PDF (HTML 200 y 403, sin licencia ni texto conceptual verificados), dos diferidas sin apertura por 503 previo de otro artículo del host. Cuatro P, cero efecto en saldo, no reintentar negativas; las diferidas no son cierres. En la conciliación administrativa separada, 129 gestiones previas (122 referencias y siete issues) más dos rutas OA4 sin coincidencia previa exacta en los registros auditados totalizan 131 gestiones (124 referencias y siete issues); no son decisiones científicas. Esta documentación no certifica acceso actual ni recuperación de fuentes, no declara completa la fase. Próxima acción: priorizar evidencia conceptual legítima y conciliaciones, sin extrapolar plazos ni forzar dictámenes.

[Expediente reproducible](replicacion/fase-1-roles/disposicion-saldo-historico-1791-20261224/README.md).


## 24 de diciembre de 2026 · E-05: cobertura de citas de 122 I

Responsable: César Benjamín. Base a036045cab1782ec3911da692e2622310029a046 (#289), seguimiento #76/#131. 122 I exactas conciliadas: 121 series propias terminales por W, 119 ediciones inequívocas conservadoras; ECGI no tiene W exacto, W2056265290 DOI discordante, W7152552949 recibo por W/DOI base no por arXiv v1. Tres gestiones de cobertura cerradas administrativamente con límite, no intentos textuales adicionales, exclusiones ni cero citas. Se conserva corte109 y delta13. Clases salientes mutuamente exclusivas: 50 B documentales acotadas, 54 A incidentales de índice (no bibliografía), 14 Ø, 2 negativas acotadas, 2 ambigüedades. Diez ediciones con 478 posiciones impresas enumeradas (incluidas 47 sensibles sólo ordinal, 58 reservas técnicas, 19 insuficientes y una abreviada irresuelta); dos cotejos acotados con 40 referencias pertinentes aparte. Metadatos variables, no inventar DOI/W ni afirmar novedad ni adjudicación exhaustiva; 0/122 bibliografías íntegramente adjudicadas. F-0001/Muse sigue separado. 53 vínculos exactos de inclusión al maestro, 69 sin vínculo exacto. No cambian piloto, fuentes, 122 I ni 2.346 históricas; no nueva consulta ni nueva fuente. Revisión exacta antes de integrar, sin cierre de Fase 1. [Expediente](replicacion/fase-1-roles/adenda-cobertura-citas-122-20261224/README.md).

### E-05 · Conciliación documental de 69 inclusiones sin vínculo maestro (#131)

Sobre `70e2433fe151035ccb880a4fec028c3eb882cd8d` (#290), el [registro individual de 69 I](replicacion/fase-1-roles/adenda-vinculos-documentales-69I-20261224/README.md) conserva 53 vínculos maestro exactos existentes de las 122 I y documenta los 69 casos restantes: 51 actas históricas, 16 grupos instrumentales SRC-S exactos y 2 fichas públicas que no son altas en el maestro. Tres copias/derivados públicos versionados, cuatro custodias privadas históricas y otras reservas diferenciadas; no se afirma custodia actual de las copias históricas. Cero enlaces maestro nuevos, altas, consultas o decisiones. 561 definitivas/122 I; 557 definitivas históricas/1789 pendientes. Sin cierre de fase ni cambio de piloto/fuentes.


### E-05 · Resolución bibliográfica dirigida de diez DOI salientes (#131)

Responsable: César Benjamín. Sobre el [inventario publicado en #290](replicacion/fase-1-roles/adenda-cobertura-citas-122-20261224/README.md), base exacta `70e2433fe151035ccb880a4fec028c3eb882cd8d`, la ronda resolvió diez DOI impresos: diez GET exactos Crossref sin clave, nueve HTTP 200 con identidad bibliográfica congruente y un HTTP 429 (Calhau et al., sin reintento ni alternativa). Los diez permanecen P sin adjudicación; no son altas del piloto. La fecha publicada de Ferber/Gutknecht no está declarada por Crossref y la forma corta del título Chopra/Singh omite el subtítulo impreso. Los metadatos no acreditan texto íntegro ni elegibilidad. Posteriormente se realizó una sola primera apertura editorial exacta de Shoham/Tennenholtz (rank 10, CC BY-NC-ND VOR declarada por Crossref, no verificada en manifestación): HTTP 403, HTML sin PDF obtenido, cierre administrativo de la ruta exacta sin reintento. Grosz/Kraus (rank 8) se difirió sin apertura por 403 de otra obra del mismo proveedor; no constituye denegación propia ni cierre. Una gestión administrativa de texto adicional, distinta del 429 de metadatos, sin exclusión científica. El [expediente de resolución](replicacion/fase-1-roles/adenda-resolucion-salientes-10doi-20261224/README.md) conserva diez recibos derivados con huellas, anclas verificadas y 18 mutaciones negativas rechazadas; sin originales, nuevas W, SRC, semillas, decisiones ni ampliación del universo. Se conservan 561 decisiones definitivas globales/122 I y 557 históricas/1789 pendientes de 2346. Sin cierre de fase.


### E-05 · Relectura dirigida de 387 claves del saldo histórico (#76/#131)

Responsable: César Benjamín. Corte de incorporación `37c9d0a95c22cd087fa56863e5180444337857ea` (#292), cohorte congelada `70e2433fe151035ccb880a4fec028c3eb882cd8d`. Tres grupos disjuntos de 129 identidades exactas, 387 conciliadas: 365 relecturas sustantivas (112 + 124 + 129), 22 reservas/retiradas o fichas sin contenido suficiente (17 + 5 + 0). Una propuesta E1 etapa 1 con ratificación independiente: SRC-S-1129, W2610312603, DOI 10.4018/ijirr.2017070104, objeto afirmativo de extracción de roles lingüísticos y construcción automática de ontologías documentales, no estructura de ParteRole. Se preservan 386 P, incluidas las ratificaciones previas, sin excluir por dominio, idioma o ausencia de léxico. Las 130 claves del cuarto grupo asignado a Muse no se cuentan como examinadas por este expediente. Sin nuevas consultas a proveedores, originales reproducidos, nuevas I, W incorporadas, SRC, semillas ni cambio de universo. Proyección condicionada a integración: piloto 575 filas, con prefijo exacto de 574 anteriores, 562 decisiones definitivas globales/122 I, 558 decisiones históricas y 1788 pendientes de 2346; 217 fuentes intactas. [Expediente reproducible](replicacion/fase-1-roles/adenda-relectura-387-20261224/README.md). No equivale al cierre de Fase 1 ni a 387 decisiones científicas.


### E-05 · Doce P históricas: cuatro I parciales y dos E1 etapa 2 (#76/#131)

Responsable: César Benjamín. Base integrada #293 `4e5ad17b32e18704b79ed9bc780e0ec600858d70`. Doce identidades históricas disjuntas, P de primera etapa preservada en nuevas decisiones. Epstein SRC-S-1070/SRC-0231, Ferraris/Torrengo SRC-S-1032/SRC-0232, NCI SRC-S-0001/SRC-0233 y Román W4380486257/SRC-0234: cuatro I parciales ratificadas independientemente. BCIO SRC-S-0011 y SRC-S-0043: dos E1 etapa 2 por objetos estadísticos poblacionales positivos; ambas exclusiones revisadas concordantemente, código E2 sugerido por revisores y E1 ratificado por raíz por precedencia D→E1→E2. Sánchez Ávila/Ormeño/Dietrich: tres gestiones PDF concluidas (403/403/503) sin PDF; Aarhus ficha institucional 403, sin intento textual ni cierre de texto; Maestro/Ross lectura resuelta P comparadora. No exclusión científica por acceso, reintentos, altas de W, originales, derivados, huellas privadas ni nueva búsqueda. D41 cero nuevas D, separado. Proyección 581 filas de piloto, 221 fuentes, 568 definitivas globales, 126 I, 426 E1, 564 definitivas históricas y 1.782 P de 2.346; 13 A intactas. Cobertura 122 I congelada. Sin cierre de fase.
[Expediente](replicacion/fase-1-roles/adenda-historicas-oanc-epstein-20261224/README.md).


### E-05 · Cuatro recibos propios de nuevas inclusiones · 24-12-2026

Sobre main `e2488f231684bb8bbc4ce7ab6462a7df6027b635`, [recibos de SRC-0231–0234](replicacion/fase-1-roles/citas-propias-4i-20261224/README.md): cuatro series terminales al corte 12-12-2026, 23/32/0/0 pares, 55 W citantes distintas y 296 referencias salientes de índice separadas de referencias impresas. Cruce de 55 con anclas de inventario, disposición, piloto y fuentes, sin coincidencia directa ni alta automática. 125/126 W con recibos propios al sumar las cuatro al corte anterior; no saturación. El piloto y las fuentes no cambian: 564 históricas y 1.782 pendientes. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8055511420), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8055512242).


### E-05 · Frontera 55 citantes, 16 decisiones externas · 24-12-2026

Sobre main `7d36ebdf945667239028c11c432f36c5033db273`, [adenda de frontera](replicacion/fase-1-roles/adenda-frontera-55-20261224/README.md): 55 W exactas, 15 E1 y 1 I parcial con revisión independiente, 39 P. No altero 564/2.346 decisiones históricas ni las 1.782 pendientes; 584 definitivas globales/127 I y 222 fuentes proyectadas, 20 decisiones externas acumuladas. Se preserva corte de recibos anteriores, nueva I requiere su propio recibo y nueva ronda, no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056031796) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056030560).


### E-05 · Reasignación histórica 130 · 24-12-2026

[Cuatro tramos independientes](replicacion/fase-1-roles/adenda-reasignacion-130-20261224/README.md) completados: 122 exámenes sustantivos, cinco reservas y tres retiradas; 13 propuestas E1, diez ratificadas tras cotejo de antecedentes, 120 P conservadas. Histórico 574/2.346 y 1.772 pendientes tras integrar la propuesta. Adenda de frontera simultánea 16 decisiones externas, no resta saldo histórico; totales combinados 594 globales, 127 I, 222 fuentes. El recibo de la nueva I externa sigue pendiente. [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056039535) · #131.


### E-05 · Dos I fundacionales históricas y un recibo de frontera · 24-12-2026

[Adenda](replicacion/fase-1-roles/adenda-dos-I-fundamentales-y-recibo-0235-20261224/README.md): dos I parciales históricas SRC-0236/0237 con textos editoriales CC BY 4.0, cotejo independiente; W7169571064 P por gestión 503 sin texto. Proyección histórica 576/2.346 y 1.770 pendientes; global 596 definitivas/129 I,224 fuentes. Recibo propio terminal SRC-0235 66 pares al corte, 33 referencias de índice separadas. Las dos nuevas I requieren recibos propios; cobertura proyectada 126/129 W, no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056481517) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056482382).

### 24-dic-2026 · Dos recibos propios terminales SRC-0236/0237

[Expediente reproducible](replicacion/fase-1-roles/citas-propias-2i-0236-0237-20261224/README.md): dos respuestas terminales explícitas con cero citas entrantes al corte; 42 pares de referencias salientes de índice (41 W), separados. Cobertura actual 128/129 W propias; permanece una limitación previa y no se declara saturación. Las dos consultas por sí mismas no alteran el piloto ni las fuentes: en la base, 576/2.346 históricas definitivas, 1.770 pendientes, 596 definitivas globales y 129 I. La adenda siguiente se cuenta separadamente. Base integrada #297, `ddd940c`.

### E-05 · Cuatro I históricas y dos recibos · 24-12-2026

[Adenda](replicacion/fase-1-roles/adenda-cuatro-I-y-dos-recibos-20261224/README.md): SRC-0238 (Apodaka), SRC-0239 (FORT), SRC-0240 (BEAR), SRC-0241 (TOOI), I parciales con texto editorial y cotejo independiente. W1491753525 conserva P por impedimento de acceso. Proyección histórica 580/2.346, 1.766 pendientes; 600 definitivas globales/133 I, 228 fuentes. Recibos SRC-0236/0237 terminales; cobertura proyectada 128/133 W, cinco sin recibo propio terminal; no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056716704), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056717484).

### E-05 · Siete I históricas y cuatro recibos de #298 · 24-12-2026

[Adenda](replicacion/fase-1-roles/adenda-siete-I-y-recibos-298-20261224/README.md): siete inclusiones parciales con cotejo editorial e independiente, SRC-0243/0245–0250; doce identidades conservan P, incluidas dos propuestas retiradas por falta de custodia (SRC-0242/0244 reservadas sin alta). Proyección 587/2.346 históricas, 1.759 pendientes; 607 definitivas globales/140 I, 235 fuentes. Cuatro recibos propios terminales de #298 (4+0+0+0 entrantes al corte), 106 pares salientes de índice separados; 132 de 140 inclusiones proyectadas con serie terminal por W, no saturación. SRC-003/SRC-0222 permanece sin W exacta independiente, no cero. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056899927), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056899190).

### E-05 · Cuatro I, dos E1 y siete recibos de #299 · 24-12-2026

[Adenda](replicacion/fase-1-roles/adenda-cuatro-I-dos-E1-recibos-299-20261224/README.md): cuatro I parciales SRC-0251–0254 y dos E1 positivas por objeto (SRC-033, W7239632339) con evidencia y cotejo independiente; 74 identidades conservan P documentadas, tres I anteriores no se cuentan de nuevo. Proyección 593/2.346 históricas, 1.753 pendientes; 613 definitivas globales/144 I, 239 fuentes. Siete recibos propios terminales de #299, 32 entrantes al corte (3 coincidencias históricas y 29 frontera sin adjudicar), 535 pares salientes de índice separados; 139/144 inclusiones proyectadas con serie terminal por W, no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8057274549), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8057282519).

### E-05 · Balance de pendientes y gestiones de acceso · 24-12-2026

[Expediente](replicacion/fase-1-roles/balance-admin-179-y-recibos-300-20261225/README.md): 179 cierres administrativos con motivo y localizador (128 antecedentes y 51 designaciones adicionales), sin convertirse en exclusiones; partición disjunta proyectada 1.752 pendientes: 13 A,179 ADMIN,986 MATRIZ,348 NO_ASIGNABLE,57 ASIGNABLE_SIN_MATRIZ,169 OTRAS. Una I histórica con PDF CC BY y cotejo independiente SRC-0255; proyección 594/2.346 definitivas históricas,614 globales/145 I,240 fuentes. Cuatro recibos #300 terminales,26 pares entrantes/116 salientes de índice; 143/145 inclusiones proyectadas con serie por W, no saturación. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8057537152), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8057535904).

### E-05 · Recibo SRC-0255 y frontera consolidada 61 · 24-12-2026

[Expediente](replicacion/fase-1-roles/recibo-0255-frontera61-20261225/README.md): recibo propio terminal SRC-0255, ocho citantes al corte sin coincidencia de anclas, 23 referencias salientes de índice separadas. 144 de 145 inclusiones con serie terminal por W; única ECGI sin W exacta, total nulo, no reintentar. Frontera disjunta 61 de los tres últimos cruces, diez gestiones externas sin texto/edición y 51 sin adjudicar, fuera del universo; sin decisiones nuevas. Saldo histórico intacto 594/2.346,1.752 pendientes,179 ADMIN. No saturación.

### E-05 · Crossref24 y delta administrativo 23 · 25-12-2026

[Expediente](replicacion/fase-1-roles/conciliacion-crossref24-admin202-20261225/README.md): 24 DOI históricos exactos consultados en dos lotes sin credenciales (24 HTTP200,2 resúmenes exactos preprint,22 sin resumen); 23 gestiones textuales cerradas con límite, una sin resultado verificable no cerrada. Todos P, sin nuevas decisiones. Registro acumulado proyectado 202 ADMIN, balance 13 A/202 ADMIN/986 MATRIZ/325 NO_ASIGNABLE/57 ASIGNABLE_SIN_MATRIZ/169 OTRAS. Saldo científico intacto 594/2.346,1.752 pendientes; piloto/fuentes y 144/145 recibos propios terminales intactos. No saturación.

### E-05 · DataCite exacto y conciliación D41 · 25-12-2026

[Adenda](replicacion/fase-1-roles/datacite-cam-y-d41-20261225/README.md): un resumen DataCite exacto y una gestión de acceso terminal P; ADMIN proyectado203, NO_ASIGNABLE324, saldo científico intacto 594/2.346,1.752 pendientes. Cotejo 41 D históricas de insuficiencia (37 preservadas/4 restauradas), cero duplicados protocolarios formalizables, no se restan. Piloto/fuentes y144/145 recibos propios intactos. No saturación.

### E-05 · Frontera12: ocho E1 externas y ADMIN205 · 25-12-2026

[Adenda](replicacion/fase-1-roles/frontera12-ocho-e1-admin205-20261225/README.md): 12 W de frontera exactas, 8 E1 de resumen y 4 P con revisión independiente; cola61 queda ocho E1/53 P, fuera del histórico. Dos gestiones textuales históricas P adicionales, ADMIN205 proyectado, MATRIZ984. Saldo histórico intacto594/2.346,1.752 pendientes; global proyectado622 definitivas/145 I/461 E1,635 piloto/240 fuentes;144/145 recibos por W. No saturación.

### E-05 · I histórica BFO, frontera12b y ADMIN206 · 25-12-2026

[Adenda](replicacion/fase-1-roles/bfo-historica-frontera12b-admin206-20261225/README.md): SRC-0256 histórica I con PDF CC BY4 y dos cotejos; segunda frontera12 exacta, cinco E1 externas/siete P, cola61 13 E1/48 P. Otra gestión textual histórica P (W4392988614), ADMIN206. Proyección 595/2.346 históricas,1.751 pendientes;628 definitivas globales/146 I/466 E1,641 piloto/241 fuentes. 144/146 inclusiones con recibo W terminal, una nueva y ECGI previa pendientes. No saturación.

### E-05 · Recibo SRC-0256 y frontera8c · 25-12-2026

[Adenda](replicacion/fase-1-roles/recibo-0256-frontera8c-20261225/README.md): recibo terminal propio W7239627625, dos entrantes/20 salientes índice, una entrante nueva P. Ocho externas exactas, dos E1/seis P. Histórico 595/2.346, 1.751 pendientes, ADMIN206; proyección 630 definitivas globales/146 I/468 E1, 643 piloto/241 fuentes. Frontera62:15 E1/47 P;145/146 recibos W terminales, ECGI sin W exacta. No saturación.

### E-05 · Frontera5d y tres gestiones textuales · 25-12-2026

[Adenda](replicacion/fase-1-roles/frontera5d-tres-gestiones-20261225/README.md): cinco externas exactas, cuatro E1/una P; tres gestiones textuales P terminales externas. Frontera62 19 E1/43 P. Histórico595/2.346,1.751 pendientes y ADMIN206; proyección634 definitivas globales/146 I/472 E1,647 piloto/241 fuentes,145/146 recibos W. No saturación.

### E-05 · Dos I históricas Zenodo y ADMIN210 · 25-12-2026

[Adenda](replicacion/fase-1-roles/zenodo-dos-I-admin210-20261225/README.md): SRC-S-1015 y SRC-S-1037 I parciales desde versiones exactas ya custodiadas (IsVersionOf declarado); se reutilizan SRC-0176/0177. Cuatro gestiones históricas terminales P, ADMIN210. Proyección 597/2.346, 1.749 pendientes,636 definitivas globales/148 I/472 E1,649 piloto/241 fuentes. Frontera62 intacta;145/148 recibos W, dos nuevas I y ECGI pendientes. No saturación.

### E-05 · Dos recibos propios de DOI concepto y ADMIN211 · 25-12-2026

[Adenda](replicacion/fase-1-roles/recibos-concepto-0176-0177-admin211-20261225/README.md): dos W exactas,0 entrantes filtradas cada una,15 salientes de índice totales, un cruce histórico P. Cobertura por W 147/148, ECGI sin W exacta. SRC-S-0704 gestión GET403 previa conciliada, ADMIN211. Histórico597/2.346,1.749 pendientes,636 definitivas globales/148 I/472 E1,649 piloto/241 fuentes intactos. Frontera62 intacta. No saturación.

### E-05 · Frontera4e y ADMIN213 · 25-12-2026

[Adenda](replicacion/fase-1-roles/frontera4e-admin213-20261225/README.md): cuatro W externas exactas,1 E1/3 P; dos gestiones históricas terminales antiguas conciliadas sin cambio científico. Histórico597/2.346,1.749 pendientes,ADMIN213,637 definitivas globales/148 I/473 E1,650 piloto/241 fuentes. Frontera62 20 E1/42 P,147/148 recibos W. No saturación.

### PR-03 · F-0001: homonimia, definición frente a reutilización · 25-12-2026

[Expediente](replicacion/fase-1-roles/f0001-homonimia-definicion-reutilizacion-20261225/README.md): prueba sintética H1/H2/HN, proyección idéntica con 2 vs 1 conceptos definidos y 2 referencias contextuales en ambos; enlace ausente ND. 10/10 controles en dos ejecuciones reproducibles, salidas esperada previa y observadas idénticas. No prueba identidad ontológica global ni equivalencia entre marcos. F-0001 sigue provisional; piloto y fuentes E-05 intactos.

### E-05 · Conciliación de antecedentes estructurados, ADMIN302 · 25-12-2026

[Adenda](replicacion/fase-1-roles/admin302-antecedentes-estructurados-20261225/README.md): 88 gestiones terminales previas y una nueva WU403 reconciliadas, sin nuevas decisiones científicas ni reintentos. Histórico597/2.346,1.749 pendientes; ADMIN302 y MATRIZ886. Global637 definitivas/148 I/473 E1,650 piloto/241 fuentes, frontera62 y147/148 recibos W intactos. No saturación.

### E-05 · Frontera7f y ADMIN304 · 25-12-2026

[Adenda](replicacion/fase-1-roles/frontera7f-admin304-20261225/README.md): 7 externas exactas P, cinco sin resumen y dos sin segunda lectura independiente; dos gestiones históricas conciliadas. Histórico597/2.346,1.749 pendientes y ADMIN304; global637/148 I/473 E1,650 piloto/241 fuentes intactos. Frontera62 20 E1/42 P,147/148 recibos W. No saturación.


## 25 diciembre 2026 · E-05 #131 · Cotejo editorial histórico

Cinco gestiones documentales terminales adicionales (ADMIN309), una copia preprint exacta CC BY cotejada P pendiente de segunda lectura y una discordancia de resumen P. Histórico 597/2346 definitivas y 1749 pendientes científicas; no se alteran piloto ni fuentes, 147/148 recibos W, frontera62 intacta. [Expediente](replicacion/fase-1-roles/saldo309-cotejo-editorial-20261225/README.md).


## 25 diciembre 2026 · E-05 #131 · Recepción limitada y trece gestiones adicionales

ADMIN322 propuesto: trece rutas exactas NO_ASIGNABLE agotadas sin HTTP editorial acreditado, se conserva P. Crossref: 2 de 32 DOI, HTTP200 sin abstract y HTTP429 sin cuerpo, 30 no consultados. Histórico 597/2346 definitivas, 1749 pendientes científicas; piloto y fuentes intactos. [Expediente](replicacion/fase-1-roles/saldo322-recepcion-limitada-20261225/README.md).


## 25 diciembre 2026 · E-05 #131 · Custodia de candidatos históricos

Dos PDF originales públicos CC BY 4.0, W4400932824 y W7235365858, versionados bajo `ref/pub/pdf/` con atribución, versión y huellas verificables. Ambos P hasta segunda lectura, piloto y catálogo de fuentes intactos. [Expediente](replicacion/fase-1-roles/custodia-w4400932824-w7235365858-20261225/README.md).


## 25 diciembre 2026 · E-05 #131 · Rescate de original CC BY W4411095839

La copia editorial exacta W4411095839, E1 de etapa 2 ya integrada en #288, queda versionada íntegra en `ref/pub/pdf/` sin nueva descarga y con atribución, licencia y huellas. Inventario acotado de 41 copias: 31 coinciden con ref/pub, una ya está en otro expediente, una se incorpora y ocho no se publican por custodia privada, derechos limitados o licencia de derivados. Piloto/fuentes intactos. [Expediente](replicacion/fase-1-roles/custodia-w4411095839-20261225/README.md).


## 25 diciembre 2026 · PR-03 #3 · Delta OCS/Miyata

[Contraste](../08-vacios-investigacion/f0001-delta-ocs-miyata-20261225.md): cinco precisiones de reinscripción, rectificación, vacancia, homonimia y participación, sin equivalencia entre marcos ni nuevo axioma. [Evidencia #3](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-8062348876); cotejo de declaraciones OWL v1-002 y ficha de preprint. F-0001 provisional, #3 abierta, próximos pasos: resolver límites fundacionales de identidad y custodia; piloto/fuentes intactos.


## 25 diciembre 2026 · E-05 MATRIZ · textos exactos y selección conservadora

Sobre `main` `a1e7ae4f94fc139b605d1b86a6ec943f500ceb05`, en la rama `codex/e05-matriz-textos-20261225` publicada en [#320](https://github.com/xiidigital/PartyRole-Spec/pull/320), sin modificar las siete identidades reservadas a #315, se cotejaron ocho registros de la cohorte MATRIZ. Cuatro propuestas I con segunda lectura independiente: W4386998813 (SRC-0257, GoOrg y vínculo agente–posición), W4360845889 (SRC-0258, trazas de interacción), W4285794235 (SRC-0259, versión de congreso anterior del mismo linaje) y W2737869184 (SRC-0260, normas de grupo, representante y responsibleAgent). Una propuesta E2 por texto completo: W2891869745; el artículo compara enfoques industriales y holónicos, menciona roles dinámicos, pero declara que no propone solución ni método propio. W2884545890 y W2896838659 quedan P por HTTP 503 sin reintento; W4391591831 permanece P sin cambiar su registro.

El delta propuesto añade 5 filas al piloto y 4 registros de fuente, conserva los 650 registros y 241 fuentes anteriores como prefijos byte por byte, y publica cuatro PDF con licencia CC BY explícita, incluido W2891869745 como evidencia de la propuesta E2. La tesis de W2737869184 queda fuera del repositorio por licencia de redistribución no localizada. Proyección tras integrar: 655 filas, 245 fuentes, 642 decisiones globales (152 I, 473 E1, 14 E2, 3 D), 13 A separadas; histórico 602/2.346 y 1.744 pendientes. La categoría MATRIZ queda en 878 pendientes: 883 antes del delta según el saldo exacto `saldo322-recepcion-limitada-20261225/saldo-historico-1749.csv`; el corte anterior de 886 quedó sustituido. No saturación ni cierre de fase. Verificador offline y negativos en `registro-investigacion/replicacion/fase-1-roles/matriz-e05-textos-selectos-20261225/`.

### E-05 · lote MATRIZ de seis identidades y recibos propios · 25-12-2026

Sobre `main` `34d274100923a55c950d495798acbdd084a29103` (#320 integrado), se cotejaron seis filas MATRIZ disjuntas por ID OpenAlex y DOI normalizado. W111219300 y W1594773397 reciben propuesta I de etapa 2 con localizadores concretos y segunda lectura independiente; W1496126757, W1502679004, W1564001577 y W1597487941 permanecen P por falta de texto/versiones verificables o por impedimentos terminales de acceso. No se publica ninguna copia restringida. Se agregan cuatro recibos públicos no autenticados de las I integradas por #320: HTTP 200, cuatro páginas terminales, 35 pares y 35 IDs citantes distintos; W4360845889→W4285794235 se anota como vínculo entre versiones relacionadas. Para las 152 I post-#320, cobertura 151/152; al integrar las dos propuestas de este PR sería 151/154, con ECGI, W111219300 y W1594773397 aún sin recibo terminal. El piloto candidato conserva 655 filas y fuentes 245 como prefijos byte por byte, añade dos filas y dos fuentes (657/247); proyección histórica 604/2346 definitivas, 1742 pendientes, MATRIZ 876 pendientes. El cruce de recibos y la selección se reportan por separado. Evidencia, huellas, límites y verificador: [expediente](replicacion/fase-1-roles/matriz-e05-lote6-textos-recibos-20261225/README.md) · [PR #321](https://github.com/xiidigital/PartyRole-Spec/pull/321). Revisión exacta solicitada; fase 1 permanece abierta.

### E-05 · recibos propios de W111219300 y W1594773397 · 25-12-2026

Después de integrar #321 (`33ea1a9534f08bba2f3ba694bbb3b1e5b408f34c`), se consultaron solo los dos IDs autorizados con el mismo corte público, sin clave ni autenticación. W111219300 produjo tres referencias terminales (5.431 bytes; SHA-256 `0253a0e83a6c59ad3c446413aad7e187ee4c0ee32c9a687acc7ade6a20c73df4`) y W1594773397 trece (35.626 bytes; SHA-256 `c4591cfb263117cb264d62675369dbb68c8b3d04d2e6df154e339a82c584363d`). El conjunto contiene 16 pares dirigidos y 16 citantes únicos, sin solapamiento. Cobertura proyectada: 153/154; solo ECGI sigue pendiente. El índice de citas no acredita aparición impresa en bibliografía ni elegibilidad de citantes; no cambia selección ni piloto. [Expediente reproducible](replicacion/fase-1-roles/recibos-111219300-1594773397-20261225/README.md).

### E-05 · lote MATRIZ/OTRAS de cinco decisiones propuestas · 25-12-2026

Desde `main` `3bb9d68d783fef19d49efbafe37e6e4ae46a9d0f`, se cotejaron siete registros exactos con texto completo ya disponible: W7235365858, W4400932824, SRC-097/W3029173285, SRC-S-0285, SRC-S-1022/W4413477833, SRC-S-0246/W4406978847 y SRC-S-0283. Se proponen cuatro I parciales de etapa 2 (W723, W440, SRC-097 y SRC-S-0285) y una E1 de etapa 2 (SRC-S-1022); SRC-S-0246 y SRC-S-0283 permanecen P por incertidumbre concreta de transferibilidad. Dos cotejos usan PDF públicos CC BY 4.0 ya versionados; las copias privadas no se publican ni se exponen sus huellas. El candidato conserva los 657 registros de piloto y 247 fuentes previos byte por byte y agrega cinco filas de piloto/cuatro fuentes (662/251). La intersección exacta del saldo congelado (1.749 identidades) con el piloto base confirma siete decisiones históricas; el candidato las conserva y añade cinco, para 12. El balance vigente de 604 definitivas de 2.346 y 1.742 pendientes pasaría condicionalmente a 609 (25,96 %) y 1.737; categorías posteriores: A 13, ADMIN 322, MATRIZ 875, NO_ASIGNABLE 310, ASIGNABLE_SIN_MATRIZ 52 y OTRAS 165. No se verificaron recibos propios nuevos al cerrar este expediente: el corte previo 153/154 no incorporaba las cuatro I propuestas. El verificador reconstruye el cruce exacto de 826 P MATRIZ, deja 825 después de W723 y ejecuta 14 controles negativos, incluidos siete que simulan la pérdida individual de cada decisión formal ya presente en la intersección base/saldo. No hubo consultas ni descargas nuevas. #323 se integró después; véase el apartado siguiente para el estado del merge y los recibos posteriores. Fase 1 sigue abierta.

### E-05 · recibos propios post-#323 · 25-12-2026

#323 se integró en `main` `d35184fde97598ca0259fa60a6277dba67576df3`; piloto 662 filas, fuentes 251, 158 I. El paquete [recibos-e05-i-323-20261225](replicacion/fase-1-roles/recibos-e05-i-323-20261225/README.md) conserva tres capturas terminales no autenticadas y nueve pares dirigidos para W7235365858 (cero), W4400932824 (siete) y W3029173285 (dos). Cobertura post-#323: 156/158; ECGI y SRC-S-0285 sin W exacto siguen pendientes. Verificador: siete controles negativos; hashes del paquete pasan. No se modifica selección, piloto ni fuentes. El paquete se publicó para revisión en [#324](https://github.com/xiidigital/PartyRole-Spec/pull/324).

En el mismo corte se revisaron los comentarios #131/8067279117, #8067868571 y #8068496899. El archivo privado de Library materializado y el inventario `private-evidence/partyrole` no contienen copias exactas verificables para sus quince obras. No se hizo segunda lectura de esos textos, no hubo descarga nueva y no se cambió ninguna propuesta I/E2 ni P. El mínimo para resolver las siete propuestas es disponer de las ediciones exactas W137437123, W1498444112, W1711794216, SRC-S-0196, SRC-S-0316, SRC-S-0332 y SRC-S-0920; las otras ocho conservan P sin nueva gestión.


## Segunda lectura de OTRAS tras #324 · 26-12-2026

Desde main 0ef76c5233a7e7d3b3fe6632fb0e36ac4e111744 se cotejaron en texto completo cuatro copias privadas ya materializadas por la vía autorizada de Library. No hubo consulta, descarga ni búsqueda nueva. Segunda lectura independiente concordó en tres comparadores parciales: W137437123, Udupi y Singh, AAAI-06 2006, PDF pp. 2–4/impresas 722–724 (agente, contrato, compromiso, delegación y cambio del sujeto); SRC-S-0316, Díaz Legaspe, DOI 10.22201/iifs.18704905e.2009.919, Crítica 41(123), pp. 65–93, §§1 y 5, PDF pp. 3–4, 10–12 y 25–28 (criterios sortales, persistencia, discriminación y reidentificación); SRC-S-0332, Galguera Rosales y Hickman Rodríguez, DOI 10.55555/IS.32.714, Intersticios Sociales 32, pp. 49–68, PDF pp. 3, 5, 8, 12 y 18–20 (continuidad individual/colectiva, relaciones, contexto y reconocimiento). Son I parciales, con límites explícitos; no prueban identidad universal, asignación genérica de rol, mandato ni autoridad jurídica.

SRC-S-0196 queda P: la copia de autor (12 páginas) contiene un comparador de equivalencia/subsunción entre conceptos de rol y participación, pero no acredita que sea la versión editorial ligada al DOI 10.1007/978-3-319-13704-9_18. No se transfieren sus pasajes al DOI. Se revisaron también, sin cambio formal, las nueve identidades de #131/8069083242 y #8069094660. W2615603399 sigue P: la nota previa describe el mecanismo en §§3–4, pero no hay copia local para segunda lectura; no se repitió el HTTP 403. Las otras ocho P mantienen sus impedimentos de edición, identidad o acceso ya descritos en esos comentarios.

El candidato anexa tres filas al piloto y tres fuentes, con prefijos byte por byte preservados (662→665 filas; 251→254 fuentes). La proyección pasa de 609 a 612 decisiones definitivas de 2.346 y de 1.737 a 1.734 pendientes; I 158→161 y OTRAS 165→162. No se añaden aristas ni recibos. Los PDF privados, identificadores de Library, huellas y rutas locales no se publican. El expediente y verificador son registro-investigacion/replicacion/fase-1-roles/segunda-lectura-otras-20261226/; sus pruebas validan prefijos/identidades y rechazan ocho alteraciones negativas. En W137437123 se corrige el rango de artículo a pp. 721–726; los localizadores relevantes son pp. 722–724 (PDF físico 2–4), no pp. 722–727 como se anotó antes en #131/8067279117. Fase 1 sigue abierta.
Se conservaron además seis propuestas anteriores sin cambio en pendientes-previas.csv: W1498444112, W1711794216, SRC-S-0920, SRC-S-0638, SRC-S-0921 y SRC-S-0657. No se reabrieron URLs bloqueadas ni se añadió evidencia para ellas.

El expediente se publicó como [PR #325](https://github.com/xiidigital/PartyRole-Spec/pull/325) sobre el head 3520e1ff563ea506ac8133642ecfa86d9f324e0d. La solicitud de revisión exacta quedó en el PR y el avance en #131/#76; al cierre de la sesión no se reportaban revisiones ni checks de GitHub. Se conserva el estado como candidato, sin fusión.

Después, la revisión exacta del head 04cf2f860c2682b68e039bdbd9c2560fe2aac9d8 terminó sin hallazgos y #325 se integró por squash en main 842a25b70535a1c26166b24139049c36532753c3. El árbol remoto coincide con el candidato probado; main queda en 665 filas de piloto, 254 fuentes, 161 I, 612/2.346 definitivas y 1.734 pendientes. En este seguimiento se cambiaron únicamente los estados de SRC-0267, SRC-0268 y SRC-0269 a «Incluida etapa 2»; el verificador exige los tres estados y rechaza la regresión a propuesta. Se conserva la nota de que #325 no revisó recibos nuevos.

### E-05 · recibo propio W137 y segunda lectura SRC-S-0095 · 25-12-2026

Sobre la base verificada tras #326, `ca7e683c80b1c7d4352dbe78e5a241c2b175b676`, se hizo una sola consulta pública, no autenticada, dirigida a la I integrada W137437123: una página terminal, HTTP 200, 24 resultados y 24 pares dirigidos con 24 IDs citantes distintos. La respuesta bruta y el ledger de esa única consulta se conservan en el expediente; no se afirma que el índice de citas equivalga a bibliografía impresa ni que determine elegibilidad. Los otros dos registros nuevos de #325 carecen de W exacto y siguen sin recibo resoluble; no se contaron como cero.

En el mismo expediente se documenta una segunda lectura focalizada de la copia pública expurgada de la tesis de Napleton-King, SRC-S-0095/W2903799494. La p. física 15 (impresa 13), §1.2.2 (pp. físicas 16–18/impresas 14–16) y §2.4.2.3 (p. física 31/impresa 29) distinguen actores y relaciones y describen posiciones de red; la figura 5 y las conclusiones se señalan como localizadores de contexto. Se propone I parcial, con etapa 1 P, porque aporta un comparador de participación y posición contextual derivada de relaciones, no una asignación formal Party–Role, identidad persistente, mandato o autoridad. La copia declara versión `UNSPECIFIED`, el DOI corresponde al registro y no acredita identidad binaria; su licencia es CC BY-NC-ND. No se publica la copia ni su huella privada. La segunda lectura es del mismo responsable y no estima acuerdo interrevisor.

El candidato mantiene byte por byte los 665 registros del piloto y 254 fuentes de base, agrega una fila y una fuente (666/255), y proyecta 162 I, 613 decisiones definitivas de 2.346 y 1.733 pendientes; son cifras condicionadas a revisión e integración. Con el recibo W137, la cobertura terminal se reporta aparte: 157/161 en base y 157/162 si se incluye el candidato; el nuevo W290 aún no tiene recibo consultado. Paquete, constructor, verificador y negativos: [e05-post325-recibo-y-segunda-lectura-20261225](replicacion/fase-1-roles/e05-post325-recibo-y-segunda-lectura-20261225/README.md) · [PR #327](https://github.com/xiidigital/PartyRole-Spec/pull/327) · [#131/8071931946](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8071931946) · [#76/8071930640](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8071930640). No se declara cierre ni saturación.

### 2026-12-25 · E-05 · tres textos OTRAS y dos recibos exactos

Sobre main `fa054ca68d03c2df479cb238df96377775482e9a` (#328 integrado), cotejé los textos completos exactos de SRC-S-0762/W7225023156, SRC-S-0658 y SRC-S-0124/W7222928755 que ya estaban conservados en Library privada. Propongo I parcial de etapa 2 para Zanchin como comparador de identidad diacrónica y para Bachu como caso de asignación contextual de responsabilidad por fase. Propongo E2 de etapa 2 para Stark y Esswein porque las tablas y síntesis del texto tratan hipótesis cognitivas de modelado, sin estructura inspectable de parte, actor, rol, identidad o asignación pertinente a E-05. En los tres registros se mantiene P en etapa 1. La decisión de Bachu corrige la propuesta E2 anterior: la tabla 12 asigna un “Primary Owner” por fase y relaciona al responsable con actividades y duración; el límite es el caso de due diligence de proveedores de IA generativa, sin generalización a una ontología de Party/Role ni a autoridad jurídica. La lectura fue del responsable, sin segunda revisión independiente.

Consulté únicamente los dos W exactos de las I propuestas, mediante una petición pública no autenticada por ID y fecha de corte; ambas respuestas terminaron HTTP 200, una página y cero resultados. Los JSON y ledger conservan cursor, hora CDMX, tamaño, SHA público y respuesta; no se consultó SRC-S-0658 porque no tenía W exacto en la captura. Cobertura: 158/164 en main; 160/166 con las dos I propuestas, seis pendientes. Los archivos de selección conservan los prefijos: piloto 668→671 y fuentes 257→260. Proyección global: 615→618 definitivas de 2.346; pendientes 1.731→1.728. No sumé filas del piloto directamente al denominador global. Los originales de Library, hashes privados y rutas de custodia no se incorporan al repo. [Expediente y negativos](replicacion/fase-1-roles/e05-otras-0762-0658-0124-20261225/README.md) · [ledger](replicacion/fase-1-roles/recibos-entrantes-0762-0124-20261225/ledger.json) · [PR #329](https://github.com/xiidigital/PartyRole-Spec/pull/329) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). La revisión exacta del head posterior a esta actualización se solicita al publicar el commit documental; fase 1 continúa abierta.

La revisión automatizada del head `333e16bb34ab28d36437e2a87d4ee95360f8e626` señaló un P2 en [dos enlaces de la nota histórica de #328](https://github.com/xiidigital/PartyRole-Spec/pull/329#discussion_r5056654071): faltaba `registro-investigacion/` porque `STATUS.md` está en la raíz. Se restauró el prefijo en ambos destinos, se comprobó que los archivos existen y se actualizó la entrada correspondiente de `SHA256SUMS`; no cambiaron las decisiones ni el piloto. El verificador semántico, sus negativos, los 16 checksums y `git diff --check` pasan. Se solicitará nueva revisión del head corregido.
# 2026-12-25 · E-05: relectura de dos identidades OTRAS

Sobre main `fa3af6b6784b4400e88f478ec1bcb4588be0ccc1`, se revisaron dos textos completos exactos ya disponibles en custodia privada; no hubo búsqueda, proveedor ni descarga nueva. SRC-S-0193/DOI 10.11591/telkomnika.v12i4.4887 aporta un comparador técnico de tres posiciones de servicio, estados de comunicación y conmutación condicionada (páginas físicas 2–5, impresas 3248–3251). SRC-S-0963/DOI 10.3156/jsoft.16.160 aporta un comparador de agente, entrada humana, acción y contexto (páginas físicas 2–9, impresas 51–58). Ambos conservan P en etapa 1 y se proponen I parciales de etapa 2; no se afirma que constituyan una ontología general de PartyRole ni que demuestren identidad persistente, mandato o autoridad jurídica. Las copias no se redistribuyen; no se incorporan archivos binarios, hashes privados ni rutas de custodia. El piloto candidato conserva sus 666 filas originales y añade dos: 668 filas, 257 fuentes, 164 I, 615/2346 definitivas, 1731 pendientes; recibos 157/164, siete pendientes. La ausencia de W exacto en las capturas locales no se trata como cero y no se consultó. [Expediente y controles](replicacion/fase-1-roles/e05-otras-0193-0963-20261225/README.md). Revisión exacta pendiente; no cierre de fase 1.


### E-05 · recibo propio W2903799494 · 25-12-2026, 11:59 CDMX

Se usó una sola consulta dirigida al ID exacto W2903799494, con corte `to_publication_date:2026-12-12`, página 1, 100 resultados y cursor inicial `*`. OpenAlex devolvió HTTP 200, una fila y ninguna página siguiente. El registro W7220791789 (tesis de 2024, DOI no informado) contiene W2903799494 literalmente en `referenced_works`; se conserva una arista dirigida. La respuesta cruda mide 8.839 bytes, SHA-256 `582b3762018b628760569fd88dc1520cc715a74757d736280c47af660a26d300`; el ledger registra la URL sin credenciales y omite el valor de `OPENALEX_API_KEY`. No se guardaron encabezados. El recibo actualiza la cobertura de 157/164 a 158/164, seis pendientes; no modifica `piloto.csv`, las decisiones ni la elegibilidad del trabajo citante. No se consultaron otros IDs ni se trata como cero ninguna P sin W exacto. El verificador offline rechazó siete controles negativos y pasaron los SHA-256 y `git diff --check`. [Expediente](replicacion/fase-1-roles/recibo-w2903799494-20261225/README.md) · [PR #328](https://github.com/xiidigital/PartyRole-Spec/pull/328).

### E-05 · comparadores de identidad y rol contextual · 25-12-2026

Sobre `main` `0610fe5ca7f977aaea6efc901eb3217c30bc019d`, revisé en bloque tres obras históricas P con texto exacto. Propongo I parciales de etapa 2 para Müller (predicados de identidad por dominio; pp. 189–196), Naimo (relaciones de enlace, individuación y persistencia; pp. 262–270) y van Capelleveen et al. (actores y rol/interés por dominio; §3.2.1 p. 101 y Fig. 3 p. 111). En las tres se conserva P en etapa 1 y se limita el resultado: comparadores parciales, sin inferir una ontología general de PartyRole, asignación jurídica, mandato o autoridad. Las lecturas adicionales de Müller y Naimo son del responsable; no se atribuye independencia. Van Capelleveen se leyó como versión final en UvA-DARE; el aviso Taverne limita la redistribución. No se guardaron originales ni hashes privados.

Revisé también las notas existentes de SRC-S-0246/W4406978847 y el caso W2912402120: el primero permanece P por transferencia no resuelta, el segundo por texto completo no disponible tras el 403 previo; no se repitió esa ruta. El candidato añade tres filas de piloto y tres fuentes (671→674 y 260→263), proyecta 621/2.346 definitivas y 1.725 pendientes. Recibos propios: el corte base era 160/166; el denominador candidato asciende a 169, con 160 terminales y nueve sin resolver, incluido Müller sin W exacto. No hubo nuevas consultas; la ausencia de W no se trata como cero. La lectura web del texto exacto de W2927031970 verificó el DOI, la versión final y el contenido de §3.2.1/Fig. 3 sin guardar el PDF. Expediente y diez controles negativos: [e05-otras-identidad-contextual-20261225](replicacion/fase-1-roles/e05-otras-identidad-contextual-20261225/README.md). [PR #330](https://github.com/xiidigital/PartyRole-Spec/pull/330). Se usa el issue existente [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131); fase 1 sigue abierta.

### Rectificación documental de recibos del candidato #330 · 25-12-2026

El candidato añade tres I a un corte base con 166 I y 160 recibos propios terminales. Por tanto, el denominador candidato es 169 y el saldo es 160/169, con nueve sin resolver; Müller no tiene W exacto y no se infiere cero. No hubo nuevas consultas de recibos. Se corrigieron el balance en STATUS, el README y el manifest, y se añadió al verificador un control de denominador más un negativo de sustitución. La referencia de #131/8075064392 se precisó como Brodaric et al. y van Capelleveen et al. El head corregido queda sujeto a revisión exacta.

### Merge #330 y recibos propios de dos W · 25-12-2026

Verifiqué que #330 se integró en `main` con merge SHA `6be4bffb1749156d9ad641a1cd0a48e172cc0e7a`, árbol `a8656f1de048f32688ab0cc54af13656c9ea672b`, igual al árbol del head revisado `ed711f3dbecec91f58b38484de7a3e70ecff56c7`. Los prefijos de `piloto.csv` y `fuentes.csv` son idénticos a la base del PR; el piloto queda en 674 filas, 169 I, y el saldo de selección es 621/2.346, con 1.725 pendientes.

Después del merge hice dos consultas dirigidas de recibo, solo para W1551910683 y W2927031970, con filtro `cites:WID,to_publication_date:2026-12-12`, `per-page=100`, cursor inicial `*` y una página terminal por ID. W1551910683 devolvió HTTP 200 y cero filas; W2927031970 devolvió HTTP 200 y 49 filas, cada una con el W objetivo literal en `referenced_works`; son 49 IDs citantes distintos. Los cuerpos JSON miden 655 y 376.346 bytes, con SHA-256 `c78e81d7906705d059d000b54e67afcdeab1866e514e9cfa7b19eccc469c5e53` y `dd29d9781c0d5a6f6078b9184b517cc4aa3949e312250c6f1455c550b44d5bba`. Horas CDMX: 14:31:39–14:31:40. No se guardaron encabezados ni el valor de autenticación. El cero es terminal solo para el filtro/corte consultado, no ausencia universal. No se leyó ni adjudicó obra citante, no se añadió fuente ni decisión. El denominador de recibos pasa de 160/169 a 162/169; siete siguen sin resolver, incluido Müller sin W exacto.

La revisión de #331 reprodujo un P2: el verificador no comprobaba la identidad y fecha dentro de `meta.x_query.oqo.filter_rows` para la respuesta vacía. Se añadió esa comparación exacta para ambas respuestas y un control negativo que sustituye W1551910683 en el JSON y recalcula tamaño/hash de ledger y manifest; la mutación debe fallar por filtro incorrecto. El control total pasa de 10 a 11. Müller permanece en el denominador de 169, sin W exacto y sin recibo terminal en el numerador. Se actualizó el texto de STATUS y README para evitar describirlo como fuera del recuento.
La corrección quedó en el commit `b65389c2e938490856646e0e45f99882fa7975ad`, sobre la base `6be4bffb1749156d9ad641a1cd0a48e172cc0e7a`. El hilo P2 se respondió y resolvió. #331 permanece abierto y mergeable; no hay estados CI configurados. Se solicitó revisión exacta del head más reciente de la rama. No se fusiona hasta recibirla limpia.

El paquete `recibos-propios-w155-w292-20261225` guarda JSON, ledger, dos resúmenes de semilla, 49 aristas, manifest y verificador offline. El PR candidato #331 se prepara sobre el main posterior a #330; no cambia `piloto.csv` ni las decisiones.


### E-05 · identidad individual y ocupación contextual de rol · 25-12-2026

Desde `main` `fa0da1a35fbdca0e257a3721204ff9ef36d0ee55` preparé un cotejo agrupado con el arXiv v1 exacto de Long, Elliott y Kirschen (W3205241569) y el PDF editorial exacto de Tiryaki (SRC-S-0772/W7115949444). El primero describe coaliciones orientadas a metas y posiciones contextuales de líder/seguidor; se propone como comparador parcial de pertenencia y ocupación contextual, sin atribuir autoridad jurídica ni una ontología universal. El segundo distingue identidad y propiedades diferenciadoras; se propone como comparador conceptual limitado, sin extrapolar su ontología filosófica a partes organizativas o asignación de roles. Ambos permanecen P en etapa 1. SRC-137 queda P porque el extracto no acredita objeto ajeno al alcance; no se afirma lectura completa. SRC-097/W3029173285 ya está incluido en main y solo se registra para evitar duplicación.

El candidato añade dos filas I de etapa 2 y dos fichas de fuente: 674→676 filas de piloto, 263→265 fuentes, 169→171 I y 621→623 decisiones definitivas de 2.346 (1.725→1.723 pendientes). Los prefijos históricos de `piloto.csv`, `fuentes.csv` y `referencias.bib` se verifican byte por byte. W320 se cita como arXiv 2110.15390v1, no como la edición final. W711 tiene licencia CC BY-NC-ND 4.0 según la política editorial; no se incorpora binario porque la copia preservada no se materializó en este entorno y no se repite su descarga. No se hicieron nuevas consultas de citas. El saldo anterior de recibos es 162/169; el candidato implicaría 162/171 y nueve casos sin recibo terminal conocido, sin inferir ceros. Los verificadores y quince controles negativos cubren pérdida, sustitución, duplicación, categorías, DOI, localizadores, manifest, hashes y promociones improcedentes. La fase 1 continúa abierta. Expediente: `replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/README.md`; seguimiento en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).


### Conciliación adicional de gUFO y SRC-S-0198 · 25-12-2026

Verifiqué que el blob gUFO `a1e4bece9ac9e61c5fd7aa5fe4a8db38f810c1ac` y `ref/pub/SRC-0007_gufo.ttl` son idénticos byte por byte (101.109 bytes). El `SRC-0007` está en `fuentes.csv`, pero no como fila de `piloto.csv`. La regla de `01-protocolo-investigacion/protocolo-investigacion.md`, «Decisiones y control» → «Registro de decisiones», exige que `duplicado_de` identifique otra fila retenida del mismo registro. Por tanto, el cruce W7242598674/SRC-S-0213 se documenta, pero no se registra como D ni se cuenta como decisión. Se distingue del artículo DOI 10.4230/TGDK.4.3.5.

Para SRC-S-0198/DOI 10.4018/jismd.2010040101, la nota del titular en #131/8077209551 aporta identidad, versión AAM y localizadores, pero no pude abrir el PDF desde este entorno y no hay copia materializada disponible. No repetí el acceso; la fila continúa P y no se formaliza I por una nota no inspeccionada. No cambia el saldo del candidato. El bloque se publicó en [PR #332](https://github.com/xiidigital/PartyRole-Spec/pull/332), head `edbf49da3bbc2e07be28d7824051423fbda8cfff`; se solicitó revisión exacta. GitHub confirma mergeable y no reporta estados de CI configurados; el PR sigue abierto, sin revisión todavía.


### Corrección del P2 de fixtures de #332 · 25-12-2026

La revisión automatizada de #332 encontró que los negativos serializaban filas históricas y podían pasar por el rechazo del prefijo, sin alcanzar la condición que debían probar. Reproduje el primer cambio en el byte 706. La prueba ahora preserva los bytes base y modifica solo las filas añadidas; cada uno de los 15 negativos exige el motivo de rechazo esperado. Tras la corrección se ejecutaron de nuevo el verificador, la suite, SHA256SUMS y git diff --check; antes de solicitar revisión exacta del head corregido se repetirá la suite desde una copia limpia.


### Merge #332 y recibos propios de W320/W711 · 25-12-2026

#332 se integró tras revisión limpia exacta del head `d6cb57f10ddbc5cd95bcf39861206328d3268154`. El merge SHA es `2344b27ecc1fef6fa880806d3d183e95458b6aa2`; sus padres son `fa0da1a35fbdca0e257a3721204ff9ef36d0ee55` y el head revisado, y el árbol de `main` es `b65d98254fa59f4a049f518bd03d65463a760c10`. `piloto.csv` queda en 676 filas, `fuentes.csv` en 265 y 171 I; el saldo es 623/2.346 decisiones definitivas y 1.723 pendientes.

Después del merge consulté solo los IDs exactos W3205241569 y W7115949444, con `cites:WID,to_publication_date:2026-12-12`, `per-page=100`, cursor inicial `*` y los mismos campos de identidad, fecha, referencias, ubicaciones y tipo usados en el paquete precedente. Ambas respuestas fueron HTTP 200 y terminales en una página. W320 devolvió 48 resultados y W711 uno; todos contienen su destino literal en `referenced_works`. Los 49 IDs citantes son distintos. No se leyó ni adjudicó ninguna obra citante. Los JSON miden 376.612 y 4.245 bytes; SHA-256 `2811f4d780e6679fd4c8e267bdd025de703be1d0b6fc0158b99fd689cb986473` y `368292a1010501824b09f826624050559ba187dae27ac7c88958b48812ead6e6`. La cobertura anterior de 162/169 pasó a 162/171 al integrar las dos I y a 164/171 tras las consultas; siete siguen sin recibo terminal. No se interpretan como ausencia universal ni se infiere cero para identidades sin W exacto.

El paquete y su verificador comprueban los filtros exactos en el ledger y `meta.x_query.oqo.filter_rows`, referencias dirigidas, mapeo de identidad/DOI/edición, corte, terminalidad, conteos y hashes; sus diez controles negativos son offline. No se guardaron encabezados de respuesta ni credenciales. No se alteraron las decisiones de selección ni el piloto. La fase 1 continúa abierta.


### E-05 · 24 exclusiones E1 de etapa 1 por resumen raw · 25-12-2026

Desde main `2344b27ecc1fef6fa880806d3d183e95458b6aa2` cotejé 24 identidades MATRIZ/P sin fila definitiva con sus resúmenes exactos ya versionados. Las 21 claves W coinciden con su identidad OpenAlex y DOI en el índice raw citado; tres claves históricas SRC-S se preservan como ID de `piloto.csv` y se ligan a W solo como ficha raw: SRC-S-0897/W1974322510, SRC-S-0898/W2537218439 y SRC-S-1055/W4406077121. Una segunda revisión independiente ratificó las 21 W en [#131/8077959048](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077959048) y las tres SRC-S en [#131/8077972035](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077972035). Las razones individualizadas y los localizadores `$.results[index].abstract_inverted_index` están en `e05-e1-raw-24-20261225/decisiones.csv`.

El candidato `piloto.csv` conserva por bytes las 676 filas del corte y añade exactamente 24 registros E1 de etapa 1: 700 filas, 452 E1 de etapa 1 y 171 I conservadas. La cohorte permanece en 2.346; el saldo pasa de 623 a 647 decisiones definitivas y de 1.723 a 1.699 pendientes. No se agregaron filas a `02-bibliografia/fuentes.csv`, ni se declaró lectura de texto completo. W4387007153, W4387776124, W7239510002, W2303689427 y W2939138998 permanecen P tras la revisión independiente. Los 49 pares entrantes del paquete W320/W711 y la cobertura 164/171 no cambian. El generador coteja JSON, DOI, clave del saldo, estados P, raw/index, prefijo histórico y conteos; 11 negativos cubren omisión, duplicación, alta extra, sustitución de SRC por W, DOI/índice erróneos y promociones improcedentes. El bloque está local y aún no publicado ni integrado; siguiente paso: ejecutar suite y hashes desde copia limpia, publicar un solo PR agrupado de las 24 E1 y los recibos, y solicitar revisión exacta. No se declara saturación ni cierre de fase 1.

## 2026-12-25 · Corrección de preservación en PR #334

La revisión P1 `5057922068` pidió que SRC-0282/W1120277747, SRC-0284/SRC-S-0107 y SRC-0285/SRC-S-0234 también cumplieran la regla 5 de AGENTS.md. Se verificaron las fichas bibliográficas disponibles: SRC-S-0234 declara CC BY-NC 4.0; SRC-S-0107 tiene política actual CC BY-NC-SA 4.0, que no prueba la licencia histórica del artículo de 2010; la portada de W1120277747 declara copyright Springer. Ninguna de las tres copias exactas está presente en la custodia local/repositorio disponible. Se regresaron a P sin convertir la falta de copia en exclusión científica. El paquete propone únicamente I parcial para W2035527853, conserva los prefijos 700/265 por bytes y proyecta 701/266, 172 I, 15 E2 y 648/2.346 definitivas (1.698 pendientes). Se agregaron negativos contra promoción de las tres P, se regeneran manifiestos y se solicita revisión del nuevo head. No se publican originales. [PR #334](https://github.com/xiidigital/PartyRole-Spec/pull/334) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).


### E-05 · segunda lectura de tres copias preservadas · 25-12-2026

Sobre `main` `675b15040ac3d20056cca1e4db619644895a3e0c`, verifiqué en custodia local las manifestaciones exactas de SRC-S-0879, SRC-S-0799 y SRC-S-0858. Los dos primeros pasan a I parcial de etapa 2 en propuesta, con P en etapa 1: la encuesta de agentes distingue capacidades/roles y su descubrimiento (SRC-S-0879); arXiv v1 distingue individuación por vehículo y régimen (SRC-S-0799). SRC-S-0858 conserva P porque el texto de autor no resuelve si corresponde a AAM o versión editorial. No se publicaron los originales. El corte base de recibos al integrar #338 era 164/193, 29 pendientes. Se consultaron solo los W exactos documentados para las nuevas I: 11 respuestas quedaron terminales con 26 pares exactos. El primer intento para W4381888725 no pudo archivarse por una ruta local ausente y no se repitió; cobertura candidata 175/193, con 18 pendientes. No se adjudicaron citantes. Proyección condicionada: 673/2.346 decisiones definitivas, 1.673 pendientes. Expediente: `e05-relectura-0879-0799-0858-20261225`.

### 25 de diciembre de 2026 · #340 integrado; recibo y cruce exactos (#131)

La base integrada es `47a46112fb83a69926b4ab4a33c37c4164ad053c`, con 725 filas de piloto, 291 fuentes, 195 I, 17 E2, 673/2.346 decisiones definitivas y 1.673 pendientes. El saldo post #340 es 830 MATRIZ, 307 NO_ASIGNABLE, 322 ADMIN, 152 OTRAS, 50 ASIGNABLE y 12 A; el corte de 1.675 previo al PR era 832 MATRIZ y dos decisiones nuevas de #340 pertenecían a esa categoría.

Realicé una única consulta terminal exacta a W7167065144 con corte 2026-12-12: HTTP 200, un citante W7233603299 y una arista exacta. Al cruzar esta arista con las 26 aristas archivadas de #340, el cotejo W/DOI encuentra cinco identidades: W7166551830, ya E1; W2592577169, W41333509 y W7147015376, P en MATRIZ; W4403793624, P en NO_ASIGNABLE. Las otras 22 obras no encuentran clave exacta en los índices de piloto, saldo, fuentes e inventario de metadata. Tres matches pendientes ya tenían resúmenes en la campaña 1708 y decisión semántica P; W4403793624 no tenía resumen asignable. Ninguna cita cambia una decisión ni se asigna identidad por título. El conteo de recibos pasa de 175/193 a 176/195, con 19 sin recibo terminal; SRC-S-0879 carece de W exacto y W4381888725 permanece desconocido, sin reintento. Evidencia, cruce y verificador: [expediente](replicacion/fase-1-roles/cruce-recibos-26-y-w7167065144-20261226/README.md). La fase 1 permanece abierta.

### E-05 · dos textos CEUR con CC BY 4.0 y retención P · 26-12-2026

Sobre main 3216065e3304241f4d1c43ae3d82985fe0a4ccc7, preservé en ref/pub/ las ediciones CEUR exactas de W7135890419 y W7157077791 después de verificar título, páginas y declaración CC BY 4.0 literal en primera página. La segunda lectura ya archivada en #131 conserva ambas identidades en P: el texto de riesgo no acredita mecanismo de parte/rol transferible y la edición CEUR de generación de ontologías no se equipara con el DOI arXiv del registro. No se modifica piloto.csv, no hay decisiones definitivas nuevas y la cobertura sigue en 176/195 recibos propios. El catálogo gana dos registros propuestos (291→293) si se integra. La reproducción y control de alteración están en e05-preservacion-ceur-20261226; la fase 1 sigue abierta.

### E-05 · dos textos R6; versión W439 no fijada · 26-12-2026

Desde la base `9f586410061c27a727b1a25dc70cf8eea3509f52` concilié tres identidades R6 que seguían P/P_PENDIENTE y no tenían fila definitiva ni DOI en los maestros. W4283322020 aporta una relación temporal de promesa entre agentes (§5, PDF pp. 6–7); W4414847913 define dominio/identidad de procesos colectivos y membresía dinámica de equipos (§4.3, PDF pp. 18–19; §6.2.1, pp. 30–31). Esas dos tienen I parcial propuesta de etapa 2 y P en etapa 1, con límites sobre identidad, mandato y autoridad. W4398796342 permanece P/P: la copia inspeccionada no indica `vN` y no hay huella previa comprobable para fijar la manifestación exacta; no se infiere versión por fecha o extensión ni se repite descarga. La edición publicada de W441 declara CC BY 4.0 en el PDF y se preserva sin modificación en `ref/pub`; W428 no se incorpora. No se ejecutaron nuevas consultas. El candidato proyecta 727 filas de piloto, 295 fuentes, 197 I, 675/2.346 definitivas y 1.671 pendientes; el corte base de recibos permanece 176/195. Reproducción, localizadores, procedencia y controles negativos: [expediente E-05](replicacion/fase-1-roles/e05-textos-r6-participacion-20261226/README.md). La fase 1 sigue abierta.

## 26 de diciembre de 2026 · recibos exactos integrados y gestiones de acceso delimitadas

PR #347 quedó integrado en main `c981448348e3d256c01a824023b4f692d6b456c8` después de revisión limpia de la cabeza exacta. El paquete preserva dos respuestas OpenAlex ya obtenidas para W4283322020 y W4414847913: 11 aristas exactas; cobertura de recibos propios 178/197. La selección permanece en 675/2.346 decisiones definitivas y 1.671 pendientes. W7166687330 sigue P contextual, sin una segunda lectura independiente comprobable.

En la rama `codex/cierres-gestiones-acceso-56-20261226` preparé un delta aditivo de 56 gestiones cotejadas en 24 comentarios públicos de #131. Son 22 NO_ASIGNABLE y 34 OTRAS; las 56 conservan P y no se convierten en decisiones de selección. Se retiró SRC-S-0801 por falta de equivalencia de edición. Se mantienen separados el cierre administrativo de una ruta concreta y el estado científico; no se afirma inaccesibilidad universal. El saldo proyectado de trabajo suma 378 ADMIN y conserva 1.671 pendientes de selección. El piloto, las fuentes y el registro histórico ADMIN322 permanecen byte por byte sin cambios. La fase 1 continúa abierta.

### 26 de diciembre de 2026 · conciliación de 100 candidatas, 77 rutas y siete observaciones HTTP 403

Sobre `main` `2b81d8842719b62a72e967951205c509f3e99f1d` preparé una adenda que reconcilia dos lotes existentes de 50 identidades y 77 respuestas de ruta, sin repetir solicitudes. El cruce exacto reproduce siete coincidencias de la cohorte con ADMIN322 y ninguna con ADMIN56; solo W4407139466 tiene una decisión definitiva vigente (E1), mientras 99 candidatas permanecen sin decisión definitiva. De 12 HTTP 403, siete rutas exactas se proponen para cerrar únicamente el intento concreto; cuatro DOI 10.65109 terminaron en DOI 10.5555 no equivalentes y W4391682072 tiene antecedente, por lo que se excluyen de nuevas gestiones. Las siete propuestas son históricamente MATRIZ/P_PENDIENTE: cuatro con `resumen_asignable_mecanismo_plausible` y tres con `resumen_asignable_otra_categoria`; no son dictámenes, no cambian P ni el saldo científico. Si el delta se integra, ADMIN pasaría 378→385 y MATRIZ 828→821. El corte vigente hasta entonces sigue en 675/2.346 decisiones definitivas y 1.671 pendientes.

El agregado publicado de recibos propios continúa en 178/197. El cotejo local no identifica por fila los 19 casos: hay 20 registros potenciales (18 sin destino exacto mapeado, un intento de resultado desconocido y una respuesta parcial W2514588022 de 100/1.440). No se equipara esa lista local con los 19 pendientes oficiales. Los tres recibos terminales existentes se verifican desde blobs de `HEAD`, sin sumar nuevos recibos. El verificador y SHA256SUMS pasan; los maestros `piloto.csv` y `02-bibliografia/fuentes.csv` quedan sin cambios. Véase [consolidado-100-rutas-77-admin385-20261226](replicacion/fase-1-roles/consolidado-100-rutas-77-admin385-20261226/README.md). Fase 1 abierta.

El paquete se publicó como [PR #351](https://github.com/xiidigital/PartyRole-Spec/pull/351) desde `codex/e05-access-100-77-403-20261226`, sobre la base `2b81d8842719b62a72e967951205c509f3e99f1d`. GitHub lo marcó mergeable al abrirlo; la consulta inicial no mostró reviews, hilos ni checks. Se añadió el enlace y resumen a #131 (comentario 8091529615) y #76 (comentario 8091528749). El PR queda abierto para revisión exacta antes de integrar; la fase 1 continúa abierta.

## 26 de diciembre de 2026 · corte integrado tras #351 y #352

Main `26ddc1c0994ca30b9bcaedaebbaf01202df45b04` (árbol `f715f8cbf1e1b0f8e7b163babc0deca2d15ad7a8`) integra #351 y #352. El piloto queda en 727 filas, 676/2.346 decisiones definitivas, 1.670 pendientes, 198 I y 11 A; el catálogo tiene 296 fuentes. W4405285128 pasa de P/A a P/I parcial en etapa 2 y mantiene P en etapa 1. Las otras once A siguen abiertas. #351 integra siete gestiones de ruta exacta, conserva P y deja ADMIN en 385. W2514588022 cuenta con respuesta terminal completa de 15/15 páginas y 1.440 IDs; ya estaba contabilizada, por lo que no se suma otra vez. Recibos propios terminales: 178/198, veinte sin recibo terminal registrado; no se infieren ceros ni se fuerza un mapeo individual. E-05 permite un saldo P residual documentado. Las 22 paradas locales no certifican saturación global; faltan rondas completas de referencias salientes y citas entrantes de las I hasta obtener una ronda sin obras nuevas elegibles. La fase 1 permanece abierta. Véase [estado integrado](replicacion/fase-1-roles/estado-integrado-main-352-20261226.md) y [conciliación #275](https://github.com/xiidigital/PartyRole-Spec/issues/275#issuecomment-8093100206).


## 26-12-2026 · Conciliación por fila de los recibos de 198 I

Después de integrar #355, main quedó en `67fed3b306ca11ddbe84ed9582d7c3c6101063db`. Verifiqué el ZIP del censo por su SHA de entrega y los cuatro hashes internos. Ejecuté íntegro `verificar.py --raiz` contra los blobs del commit congelado `3e471356f3840765fb40b3f8fbabc4f1097e3ae8`: 198 I; 178 W terminales únicos; 20 reservas (19 `SIN_RECIBO` y un `INTENTO_DESCONOCIDO`); 57 respuestas terminales nuevas, 414 pares citantes, 23 ceros explícitos y cero cambios de selección. Los cuatro negativos rechazaron duplicación de ID, cero en reserva, W duplicado y cambio de pares. Se reconciliaron 11 alias terminales y dos alias de reserva exactos en el catálogo: SRC-S-0262/W1615678625 (SRC-0283) y SRC-059/W1972567977 (SRC-0286). No se consultó ni descargó de nuevo ninguna fuente; las dos reservas no terminales permanecen pendientes.

Por falta de espacio temporal, los dos datos del paquete se suministraron en memoria a la ejecución del mismo script, que leyó los blobs base mediante `git show`; el checkout no se modificó. El PR #356 se integró en main `aadcb631775b8c3091480d59611680565d700d2e`. La [adenda posterior de aliases](replicacion/fase-1-roles/adenda-aliases-recibos-198-post356-20261226.md) conserva el corte histórico y registra el estado actual 9/11. Las dos correspondencias permanecen `SIN_RECIBO`; no hubo nuevas consultas ni cambios de selección. [La conciliación por fila de los 20 casos está documentada en #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8095125626). La fase 1 continúa abierta.

## 2026-12-26 · W3003391406, comparación parcial fuera de cohorte

Se cotejó la edición CEUR 2518 paper SOLEE6 de Toyoshima (2019) ya preservada en ref/pub como SRC-0012. La lectura de §§2.2–2.4, §3.5, §§3.14–3.15 y §4 sustenta una I parcial comparativa para RQ-03/RQ-04/RQ-06; no sustenta nombramiento, asignación, mandato, autoridad ni ejercicio real. Se mantiene P en etapa 1.

Las capturas E-05 archivadas contienen dos hits de título/autor/año; la fila W300 no aparece en el inventario ni en el piloto congelados de 2.346. Se añadió como comparación fuera del denominador, sin cambiar 676/2.346, 1.670 pendientes ni el corte de recibos 178/198. SRC-0012 ya existía en fuentes.csv. No hubo búsqueda ni descarga nueva, y no se tocó el original.

## 2026-12-26 · SRC-0179/Telang · comparación parcial fuera de cohorte

Se leyó de forma independiente el JATS exacto PMC4634947.1 ya versionado. En “Commitments”, el compromiso relaciona deudor y acreedor mediante antecedente y consecuente; la figura 1 describe estados de ciclo. Los pasos Comma 2–3 distinguen identificación de roles y tareas; las figuras 3–4 muestran el modelo. Esto aporta un comparador parcial para RQ-03/RQ-04/RQ-05, pero no modela identidad persistente de party, registro de asignación, nombramiento, autoridad o ejercicio real. P permanece en etapa 1 e I parcial se registra en etapa 2. El seguimiento de la pregunta y la fuente consta en [#153](https://github.com/xiidigital/PartyRole-Spec/issues/153).

La obra ya figuraba como SRC-0179 en fuentes.csv. Se añadió una sola fila de piloto con esa clave, sin inventar un OpenAlex ID ni volver a agregar la fuente. El DOI y título exactos no aparecen en el inventario ni en el piloto congelados de la cohorte fija; la métrica fija permanece 676/2.346 y 1.670 pendientes. El piloto global queda en 729 filas y 200 I de etapa 2; el corte de recibos queda 178/198. No se incorporó ni modificó binario.

## 2026-12-26 · SRC-0190/Merrell · contraste conceptual parcial

Se usa el cotejo del original CEUR ya documentado en #224; no se volvió a descargar ni modificar el PDF. En “Do these Structures bear Roles?” y “Results”, p. 4, Merrell et al. distinguen roles fundamentados externamente de capacidades fundamentadas internamente. El ejemplo del estudiante es conceptual y liga participación con reconocimiento institucional; no demuestra nombramiento o ejercicio real. La comparación parcial aporta a RQ-03/RQ-04/RQ-05. La fila del piloto conserva P en etapa 1 e incorpora I parcial en etapa 2, sin atribuir exclusivamente a Merrell la cita conjunta de la semilla con Miranda.

El original exacto ya estaba versionado en SRC-0190.md y ref/pub; la primera página declara CC BY 4.0. El título, autoría e ID exactos no aparecen en los dos blobs congelados del universo fijo; la ficha no identifica DOI ni W. Se documenta fuera de cohorte, sin cambiar 676/2.346 ni recibos 178/198. El piloto pasa a 730 registros y 201 I. Seguimiento en [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y cotejo de original [#224](https://github.com/xiidigital/PartyRole-Spec/pull/224).

## 2026-12-26 · E-05 · conciliación de claves recuperadas con el universo congelado

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [matriz ampliada](replicacion/fase-1-roles/e05-conciliacion-1915-20261226/README.md) y [adenda AJENO](replicacion/fase-1-roles/e05-ajeno-840-20261226/README.md). Cruzadas 2.241 apariciones y 1.915 claves con el universo de 2.346 reconstruido por anclas documentales: 917 enlaces directos y tres alias explícitos, 920 en total, 995 sin enlace suficiente. Dos claves del bloque pertinente/dudoso se concilian con I existentes; no se transfieren las 71 apariciones de segunda lectura (39 claves) como decisiones. Las 840 claves exclusivamente AJENO sin enlace fijo se distinguen del conjunto alternativo de 840, con 836 comunes y cuatro diferencias por lado. Tres candidatos de tupla P/P y seis grupos de 13 claves con DOI divergentes se conservan separados; no se acredita identidad editorial. Dos regeneraciones y controles negativos documentados, sin consultas nuevas ni originales duplicados. Las matrices mantienen el corte de sus insumos; W300 fue integrado después en #358 fuera de cohorte. La base de publicación 05826e63a6933f36a71e823f97a530b94a19a95a (#360) mantiene 730 filas, 201 I globales, 676/2.346 decisiones de cohorte y 1.670 pendientes. No se alteran piloto, fuentes ni los 178/198 recibos del censo histórico. No se demuestra saturación.

## 2026-12-26 · E-05 · cuatro comparadores de identidad, portadores y papeles

[Expediente, reproducción y límites](replicacion/fase-1-roles/e05-cuatro-tipos-roles-20261226/README.md), seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). Cotejos independientes de tres copias aportadas: Steimann 2007 y Almeida et al. 2009, manuscrito diferenciado de edición editorial, Toyoshima 2018, distinto de 2019 y 2021. Los alias W2098162728, W2166117557 y W3003503245 se comprueban por cruce histórico 364 o pares R2; los tres quedan fuera del universo fijo. En la tesis de Guizzardi 2005, SRC-029/W2108234081, se verificó acceso institucional exacto y pasajes del capítulo 7 sobre rol común, sortales admitidos, tipos de portador y dependencia contextual. El PDF reservado no se conserva; se documenta tamaño, SHA-256 observada, URL, ISBN y localizadores en SRC-0314. No se hacen equivalencias de manifestación ni inferencias de autoridad o ejercicio. Se proponen cuatro P/I parciales, una dentro del universo histórico, tres externas; catálogo +1. El verificador comprueba prefijos, identidad, alias y pertenencia exacta, y opcionalmente las tres huellas privadas. Base #361 4a65d7619cdafb4ca9739a9203cbce5b034950cd, 201 I y 676/2.346; proyección tras integración 205 I globales y 677/2.346, 1.669 pendientes. Las dos rutas dirigidas de W2799899844 y W4292963424 no entregaron original, cierran la gestión sin reintento y conservan P. Censo de recibos 178/198 intacto; sin saturación.


## 2026-12-26 · E-05 · conciliación de salientes impresas e indexadas

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). [segunda adenda impresa](replicacion/fase-1-roles/e05-salientes-segunda-adenda-20261226/README.md) · [apéndice rodante](replicacion/fase-1-roles/e05-salientes-rodantes-20261226/README.md) · [tres comparadores post-#362](replicacion/fase-1-roles/e05-salientes-cuatro-comparadores-20261226/README.md) · [censo indexado](replicacion/fase-1-roles/e05-salientes-indexadas-198-20261226/README.md). En el corte histórico de 198 I se añaden 225 localizadores (214 en cinco bibliografías completas y 11 de un artefacto relacionado, parciales); acumulado 3.327, con 63 listas completas, 24 parciales, una solo notas y 110 sin evidencia enumerada. Por separado se documentan 104 entradas de tres I posteriores al corte y 101 localizadores de tres comparadores incorporados en #362, con nueve coincidencias exactas; la tesis de Guizzardi queda sin bibliografía enumerada, no con cero. Son 430 apariciones impresas/adendas, no nuevas obras únicas. La capa indexada del corte de 198 tiene 28 listas explícitas (26 no vacías, dos vacías), 170 sin campo localizado, 1.300 apariciones/1.241 W distintos: 30 W con enlace fijo (7 I, 23 P al corte; 47 apariciones), 1.211 sin enlace exacto. Se cotejan 14 abstracts archivados sin trasladar sus estados a la actualidad ni adjudicar por resumen. Las capas impresa e indexada no se suman entre sí. Se conservaron anclas y scripts; reproducibilidad comprobada sin publicar originales restringidos. Base exacta #362 824e17c273d4f46af911e11d7c2f78f6459c8319; 734 filas, 205 I globales, 297 fuentes, 677/2.346 definitivas y 1.669 pendientes. Recibos históricos 178/198, sin cambios. Fase 1 sigue abierta; no se afirma saturación.


## 2026-12-26 · E-05 · cobertura de siete I posteriores al corte y tres gestiones dirigidas

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). [Adenda de cobertura](replicacion/fase-1-roles/e05-recibos-delta7-20261226/README.md) y [tres gestiones](replicacion/fase-1-roles/e05-rutas-tres-20261226/README.md). Las 198 I históricas permanecen entre las 205 globales del corte #362. Se concilian otras siete claves: cinco W controlados, dos sin W inequívoco; 41 directorios/564 nombres inspeccionados y cotejo de contenido de 37 anclas, con dos citantes incidentales y una gestión offline histórica, no recibos propios terminales. Se mantienen 178 terminales del censo histórico 198 y 27 casos sin terminal acreditado en las anclas examinadas del corte ampliado (14 W controlados, 13 sin W exacto), sin inferir ceros ni ausencia universal. Tres rutas primarias únicas: SRC-007, W1579334756 y SRC-S-0685. La primera acredita resumen de página primaria y discrepancia DOI, requiere acceso al texto; las otras dos no dejaron respuesta auditable. Se cierran las gestiones concretas sin reintento, con P científica intacta. No se publican originales ni se hacen equivalencias editoriales. Base #363 `1bc0efa80c7d75725ad5e12da762ad0cfe541acf`; piloto 734 filas, 205 I globales, catálogo 297, 677/2.346 definitivas y 1.669 pendientes. Fase 1 abierta.


## 2026-12-26 · E-05 · cinco recibos dirigidos y veinte destinos salientes

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). [Cinco recibos dirigidos](replicacion/fase-1-roles/e05-entrantes-cinco-20261226/README.md) y [cotejo de veinte destinos](replicacion/fase-1-roles/e05-salientes-cruce20-20261226/README.md). Cinco páginas de OpenAlex con filtro por W exacto y fecha límite 12-XII-2026, HTTP 200: cuatro terminales respecto al total declarado (5/5, 39/39, 34/34 y 3/3), W2108234081 parcial 100/1.361; sin más páginas. Se conservan 181 pares dirigidos distintos, 173 W citantes y los cinco localizadores R2 de identidad. Las respuestas completas permanecen en custodia privada; se publica una proyección bibliográfica mínima sin afiliaciones ni datos de contacto, reproducible contra los originales autorizados. Al integrar este expediente, 182/205 I globales con recibo terminal del índice, 23 sin terminal acreditado (uno parcial), sin equiparar la manifestación editorial. Censo histórico 178/198 intacto. De nueve W P del corte #363, cinco tienen impedimento previo, dos localizadores archivados, uno sin DOI y uno que no acredita pertinencia suficiente para acceso; los once DOI bibliográficos de Telang no tienen enlace exacto con las anclas cotejadas. Seis gestiones DOI únicas: dos verificaciones antiautomatización y cuatro sin respuesta auditable; sin reintento, descarga, elegibilidad ni adjudicación. Se conserva el pilotaje de 734 filas, 205 I globales, 297 fuentes y saldo 677/2.346 definitivas, 1.669 pendientes. Base de apilamiento #364, cabeza ca077c5cb4fd6e64d0a230fbc4fd443ea935d893. Integración de esta adenda supeditada a integrar #364 y a revisión exacta; no se afirma saturación.


## 2026-12-26 · E-05 · dos comparadores de rol conceptual y entidad qua

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y controles](replicacion/fase-1-roles/e05-dos-comparadores-roles-20261226/README.md). Dos P/I parciales propuestas: W50216991/SRC-0145 (Vieu, Borgo y Masolo 2008) y W1866502857/SRC-0173 (Henriksson et al. 2008); las copias de autor íntegras y su custodia privada se verificaron, sin redistribución acreditada, y la segunda coincide con la huella histórica. Identidades explícitas por DOI y cruce-364; ambas ausentes de los objetos congelados 2.346, no se trasladan rótulos anteriores. Contrastes separados de definición del tipo de rol, entidad qua dependiente de portador y contraparte, axioma terminológico, aserción individual y compatibilidad de tipos; no demuestran autoridad, mandato, ejercicio ni equivalencia de modelos. Catálogo preexistente, sin filas duplicadas. Base #365 2b156a3fafd2396487a20b4119a97a8b38dad819; tras integración 736 filas de piloto, 207 I globales, 297 fuentes, saldo histórico intacto 677/2.346 definitivas y 1.669 pendientes. 182 recibos terminales del índice acreditados del corte global previo, cobertura ampliada 182/207, sin inferir terminal o cero de las dos nuevas I; censo histórico 178/198 intacto. Fase 1 y F-0001 abiertos.


### E-05 · dos I parciales, salientes impresas y cruce de 173 citantes · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente de dos comparadores](replicacion/fase-1-roles/e05-roles-mizoguchi-loopback-20261226/README.md) y [conciliación de entrantes](replicacion/fase-1-roles/e05-entrantes-cruce173-20261226/README.md). W2159513987/SRC-0315 (Mizoguchi et al., FedCSIS 2012) distingue asignación/realización, dependencia de contexto y temporalidad del rol; queda I parcial de etapa 2 fuera del corte fijo. W7213344942/SRC-0316 arXiv v2 7-X-2026 distingue roles de software y facultad técnica asignada frente a directiva y ejercicio observado; I parcial dentro del corte fijo, sin extrapolar a autoridad jurídica. Originales completos, custodia privada comprobada, sin redistribución acreditada. W7111187885 y W4391591831 (v3 posterior al corte) mantienen P. Las listas impresas documentan 106 apariciones: 9 actas, 47 artículo y 50 suplemento (45 coincidencias bibliográficas normalizadas entre las últimas dos). No se equiparan versiones ni se adjudican menciones. Se concilian 181 aristas ya obtenidas, 173 citantes; 17 W dentro del corte fijo con 10 I, 3 E1, 3 P, una A; 15 enlaces al piloto de base; 155 sin enlace exacto al corte ni al piloto. Los 5 P del inventario congelado son distintos del estado de piloto (dos ya decididos). No se suman decisiones por conciliar citas ni se amplían consultas. Base #366 `64395ffb7a1291e2acaed095b94ca2625d62e689`; al integrar las dos P/I: 738 filas piloto, 209 I globales, 299 fuentes, 678/2.346 definitivas (28,90 %) y 1.668 pendientes. 182 recibos terminales propios del índice acreditados, cobertura 182/209; los dos nuevos casos no son cero ni terminales. Censo histórico 178/198 intacto. Fase 1 y F-0001 permanecen abiertos.


### E-05 · dos P/I parciales de la cohorte histórica y 467 localizadores salientes · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-tecnicos-dos-historicas-20261226/README.md). W2461318465/SRC-0317, Guarnizo y Mellado 2016, pp. 370,372–375: separa portador y asignación contextual de rol de la posterior realización técnica en modelo deportivo. W3078252257/SRC-0318, Casadei 2020, cap. 10 pp. 278–279: coexistencia de varios roles técnicos en un dispositivo y diferencias de función/compromiso. Dos I parciales de etapa 2 con P en etapa 1, sin equiparar los dispositivos con parties jurídicas ni inferir autoridad, vigencia o mandato legales. Las dos copias íntegras coinciden con huella previa y se cotejaron por dos lecturas; custodia privada, sin redistribución. Las listas impresas se enumeran por metadatos y localizadores: 46 entradas del artículo + 421 apariciones de diez capítulos de tesis, 467 apariciones, no obras nuevas. Los 28 y 108 tokens DOI impresos respectivamente no se tratan como identificadores validados sin cotejo editorial; tres correspondencias por título de tesis se conservan P, sin equivalencia de edición. Base #367 `006f4c548e0a22f0232831e5d3b2b8c600045924`; tras integración propuesta 740 filas piloto, 211 I globales, 301 fuentes, 680/2.346 definitivas (28,99 %), 1.666 pendientes. 182/211 recibos terminales del índice; 29 sin terminal, sin imputar cero a nuevas I. Censo histórico 178/198 intacto. Fase 1 y F-0001 siguen abiertos.


### E-05 · dos adjudicaciones tras texto íntegro recuperado y 517 localizadores de salientes · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-dos-textos-efimeros-restaurados-20261226/README.md). W7204132066/SRC-0319, arXiv v2 26-VIII-2026, §§4.3.1–4.3.3 pp.17–19, §4.4.1 p.20 y §5.1 p.23: I parcial por contraste técnico explícito de capacidad/permiso, rol, asignación, delegación, interacción activada y registro de ejecución, sin personería, mandato ni autoridad legal. W7133196886/SRC-0320 NeurIPS 2022, DOI exacto, p. física 1, §3 p. 3 y §6 p. 10: E2 por objeto matemático-computacional de optimización/agrupamiento de agentes respecto a subtareas, sin mecanismo explícito transferible de parte, rol, portador o asignación contextual; no por carencia de acceso. Ambas claves en cohorte fija, etapa 1 P intacta; originales recuperados de rutas ya documentadas, huellas iguales a las lecturas #351, segunda lectura independiente; custodia privada sin redistribución acreditada. 517 localizadores numerados de lista impresa de la I, pp.35–62, no 517 obras únicas, 68 filas con tokens DOI y 227 con token arXiv; sin enlace literal en inventario/catálogo del corte base, sin inferir novedad. Base #368 `c3c7bcf50382962c428d66a8bbe087fd927f5d0e`; proyección tras integración 742 filas, 212 I globales, catálogo 303, 682/2.346 decisiones definitivas (29,07 %) y 1.664 pendientes. Recibos propios del índice 182/212, 30 sin terminal; censo histórico 178/198 intacto. Fase 1 abierta.


### E-05 · organización contextual y roles en sistemas empresariales · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-organizacion-riis-20261226/README.md). W7212292950/SRC-0321 arXiv v2 20-IX-2026, pp.2,4–5, I parcial histórica: contrasta capacidad del agente, organización situada, responsabilidades/autoridad técnica y realización; no autoridad ni mandato legal. W3089998448/SRC-0322 Riis 2012, tesis CBS, §§3.1.1–3.1.2 pp.88–94, §§3.2.1–3.2.2 pp.97–105 y §3.3.2 pp.109–111: distinción persona, posición, rol, tarea, expectativas y realización; modelos, ocupantes y permisos RBAC, roles reales frente a predefinidos. I parcial externa, sin equiparar con parties jurídicas ni inferir facultad legal. Dos copias íntegras verificadas y revisadas independientemente; custodia privada, no binarios redistribuidos. Cuatro gestiones dirigidas R2: W2134526032 HTTP503, W2249731628 ficha HTTP200 sin enlace explícito a texto; conservan P de cribado, sin reintento; W3089998448 ficha y PDF 200 exactos. Localizadores salientes 54 del preprint y 540 apariciones de siete listas de tesis; 594 apariciones, no obras únicas ni decisiones nuevas por mera cita. Base #369 96c7646fc5891fbbf980461a663ebf8ce42689c5; proyección al integrar 744 filas piloto, 214 I globales, 305 fuentes, 683/2.346 definitivas (29,11 %) y 1.663 pendientes. 182/214 recibos terminales de índice; 32 sin terminal, entre ellos uno parcial previo; censo histórico 178/198 intacto. Fase 1 y F-0001 permanecen abiertos.


### E-05 · metamodelo MaaS y 23 candidatas dirigidas · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-maas-cotejo23-20261226/README.md). W3048956412/SRC-0323, Ferreira 2020, tesis de Universidade do Porto, DOI de obra DataCite 10.34626/kn2d-4847 asociado al mismo handle institucional, sin DOI impreso en PDF. I parcial histórica por §2.1.6 y §3.2 pp.12–15,28–31 (figs.2.4–2.6/3.1, tablas3.1–3.2), mecanismos de roles funcionales y portadores distintos según escenarios, metamodelo explícito de participantes, responsabilidades, objetivos y relaciones en contexto MaaS; §3.3 distingue comportamiento simulado. No acredita personería, autoridad jurídica, vigencia, mandato ni acto real. Original íntegro 205 pp preservado privadamente, versión y DOI de obra cotejados; dos lecturas. De 23 P prioritarias examinadas: 18 sin ruta OA inequívoca de texto íntegro según el raw, una con versión no acreditada, una con intento previo HTTP202, dos nuevas gestiones sin PDF (UNU HTTP202 sin bytes y W2765905913 ficha 200/Zenodo 403), y una copia cotejada I propuesta. 22 P se mantienen; no inferir indisponibilidad universal/ADMIN ni excluir por falta de acceso. Seis respuestas registradas, 23 anclas exactas y 91 localizadores bibliográficos de la I, no obras únicas. Base #370 a2e44b4b56edadbcfa55bd323368cf2820e4ae13; proyección tras integrar 745 filas, 215 I globales, catálogo 306, 684/2.346 definitivas (29,16 %), 1.662 pendientes. Recibos terminales de índice 182/215, 33 sin terminal; censo178/198 intacto. Fase 1 y F-0001 siguen abiertos.


### E-05 · relaciones conceptuales de rol y responsabilidad TESA · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-roles-tesa-cotejo-dirigido-20261226/README.md). W7202167234/SRC-0324, Atamaniuk/Sulema 2026, DOI 10.32620/reks.2026.2.05, artículo publicado íntegro, §2.2 pp.70–71 (PDF 6–7): I parcial histórica por relaciones semánticas role-of y responsible-for, portador/rol y entidad/responsabilidad contextual representadas mediante triples. No acredita instancia de rol persistente, vigencia, autoridad jurídica, mandato ni ejercicio. Original exacto verificado y custodia privada; redirección ordinaria 301→200 sin elusión. 34 localizadores impresos de referencias, no nuevas obras únicas. Tres gestiones R1/R2 dirigidas, 403/403/503 sin texto, conservan P y se registran en #275; no reintento ni exclusión por acceso. Recibo dirigido W50216991 respondió HTTP429 y se detuvo la tanda, otras ocho consultas no ejecutadas, sin contar cero ni nuevas aristas. Base #371 d645c3654b0e03f5889dd12f61d1ea3ae4f3ff79; proyección tras integración 746 filas, 216 I globales, catálogo 307, 685/2.346 definitivas (29,20 %) y 1.661 pendientes. 182/216 recibos terminales de índice, 34 sin terminal; censo 178/198 sin cambio. Fase 1 y F-0001 abiertos.


### E-05 · siete adjudicaciones históricas tras cotejo de texto íntegro · 26-12-2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente y verificador](replicacion/fase-1-roles/e05-siete-relecturas-texto-integro-20261226/README.md). Siete claves fijas P en etapa 1: dos I parciales, W7157077791/SRC-0327 arXiv v1 25-IV-2026 (AgentRole como patrón reutilizado en plan de diseño, Listings5–7, no se acredita instancia/asignación realizada; CEUR SRC-0310 P independiente), W4315491621/SRC-0330 Long et al. 2023 introducción y §2.2 fig2: distinción conceptual de agentes, funciones y responsabilidades en organización técnica civil, sin autoridad jurídica ni análisis operativo. Cinco E2 por objeto y contenido íntegro: W2076116502 (razonamiento contextual y ponderación de perspectivas), SRC-S-0705/W3106558536 (identidad ontológica abstracta), W7135890419/SRC-0309 (metodología/red de ontologías de riesgo), SRC-S-0290/W2104797872 (cohesión y responsabilidad social empresarial), SRC-S-0280/W32769118 (función informativa de comunicadores en turismo), sin estructura de parte, portador, rol o asignación transferible acreditada. No por disciplina, tema o carencia de acceso. Dos fichas existentes preservadas con actualización de decisión/notas, seis altas de catálogo; originales cotejados, sin nuevas redistribuciones. No suman decisiones los 75 localizadores de las dos I ni las gestiones documentales: 26 disposiciones del lote ASIGNABLE (25 P, una I), ocho respuestas observadas de recuperación/identidad en otro bloque. W2605647547 conserva P por límite de cotejo conceptual, sin analizar operaciones. Base #372 1f8dd8cb799284fbf82ea62cf2678cfdec83537d; proyección 753 filas piloto, 218 I globales, catálogo 313, 692/2.346 definitivas (29,50 %), 1.654 pendientes. Recibos terminales de índice 182/218, 36 sin terminal; censo 178/198 intacto. Fase 1 y F-0001 abiertos.

### E-05 · dos manuscritos de autor NEMO · 26-12-2026

Candidato sobre `9f26993317d4c7d71968e7defd5502d92a05c786`: W2749216932/SRC-0331 (cohorte fija) y SRC-0332 (manifestación autorial de Guizzardi 2005, fuera de cohorte, edición editorial 2006 sigue P) son I parciales con doble lectura y originales privados verificados. 59 referencias localizadas sin resolver destinos. Si se integra, piloto 755 filas, 220 I globales, catálogo 315, **693/2.346 decisiones históricas definitivas (29,54%)**, 1.653 pendientes; recibos de índice 182/220, 38 sin terminal acreditado, censo histórico 178/198 intacto. No se afirma VOR, equivalencia editorial, ejercicio ni saturación; fase 1 y F-0001 abiertos. [Expediente](https://github.com/xiidigital/PartyRole-Spec/tree/e05-dos-manuscritos-nemo-20261226/registro-investigacion/replicacion/fase-1-roles/e05-dos-manuscritos-nemo-20261226). #131/#3/#275.

## 2026-12-26 · PR-10 · aprovisionamiento OFBiz C1/C2

Responsable: César Benjamín. Seguimiento [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29), [PR #377](https://github.com/xiidigital/PartyRole-Spec/pull/377). [Aprovisionamiento OFBiz · bloqueo y trazas](replicacion/29-ofbiz-c1c2-runtime-20261226/resultado-entorno.md): 26-XII-2026: checkout Apache OFBiz 24.09.09 exacto, JDK 17 y wrapper Gradle preparados; la inicialización se detuvo antes de ejecutar Gradle por `SocketException: Network is unreachable`, incluso con el proxy configurado. C1/C2 no ejecutados; 0/6 comportamiento acreditado; #29 abierto. Siguiente acción: disponer de conectividad Java/Gradle autorizada o distribución y caché legítimamente suministradas; después ejecutar la suite y verificar persistencia. Sin cambio E-05.

## 2026-12-26 · E-05 · conciliación íntegra del saldo histórico

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [PR #378](https://github.com/xiidigital/PartyRole-Spec/pull/378). [Expediente reproducible](replicacion/fase-1-roles/conciliacion-saldo1653-20261226/README.md). Corte de evidencia `5a6b06234ae5295d138d98449c507531161d44f2` (#376); integración documental posterior #377 no afecta las decisiones. Saldo fijo de 2.346: 693 definitivas (29,54%) y 1.653 pendientes, tras conciliar 96 claves de las 1.749 del corte anterior con decisiones ya registradas (90 literal, 4 W, 2 DOI exactos, sin duplicación). Distribución residual: 814 MATRIZ, 306 NO_ASIGNABLE, 322 ADMIN, 152 OTRAS, 48 ASIGNABLE_SIN_MATRIZ, 11 A. Disposición histórica 1.653/1.653, 1.407 antecedentes semánticos directos; 385 cierres de gestión permanecen pendientes científicamente. Nueve blobs fuente exactos y reconstrucción Python coincidente; segunda comprobación independiente. No se añaden decisiones ni recibos, no se cambia piloto, catálogo ni universo: 220 I globales, 182/220 recibos terminales de índice, censo 178/198. Siguiente acción: localizar actas y resúmenes preexistentes sin reconsultar rutas cerradas, resolver nuevas candidaturas solo con evidencia suficiente; pendientes la conciliación de citas y la ronda de saturación. Fase 1 y F-0001 abiertos.

## 2026-12-26 · E-05 · cotejo de referencias NEMO

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). [Expediente reproducible](replicacion/fase-1-roles/e05-cruce-59-nemo-20261226/README.md). Se conciliaron las 59 referencias bibliográficas (25 W2749216932 y 34 SRC-0332) con sus ordinales físicos de #376. Tres coincidencias a nivel de obra ya I, una asociación probable reservada por discrepancia de título/serie, 55 no resueltas a catálogo/cohorte; no se afirma identidad de manifestación, citas del cuerpo, elegibilidad nueva ni saturación. Cinco blobs de contraste exactos, tabla metadata-only, originales bajo custodia privada. 693/2.346 definitivas, 1.653 pendientes, 220 I globales, 182/220 terminales de índice y censo 178/198 intactos. Siguiente acción: resolver destinos únicamente mediante identidad exacta y evidencia autorizada nueva; mantener el saldo y la ronda de citas abiertos.

## 2026-12-26 · E-05 · censo de 220 recibos propios

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). [Expediente reproducible](replicacion/fase-1-roles/e05-censo-recibos-220-20261226/README.md). Censo actual de 220 I y 182 terminales de índice (W distintos), 38 sin terminal: 24 W controlados y 14 sin W propio inequívoco; 1 parcial (100/1.361), 1 intento de estado desconocido, 1 HTTP429, 8 no ejecutadas después de 429, 24 sin recibo acreditado, 3 sin W exacto del delta. No transferir W de 4 manifestaciones relacionadas ni contar consultas incidentales como recibos propios. Nueve blobs fuente íntegros y reproducción exacta de 220 filas por Python. Se conserva censo histórico 178/198. Sin cambios a piloto, catálogo, selección, ni nuevas consultas o recibos: 693/2.346 definitivas, 1.653 pendientes, fase 1 abierta. Siguiente acción: conservar límites y obtener evidencia propia de las W controladas solo cuando sea legítimamente posible; continuar revisión de salientes y ronda de nuevas elegibles sin inferir saturación.

## 2026-12-26 · E-05 · cotejo de 174 antecedentes

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). [Expediente reproducible](replicacion/fase-1-roles/e05-cotejo-174-antecedentes-20261226/README.md). Tres bloques disjuntos del saldo #378: 137 actas preexistentes P (123 P conservada, 14 retener a P; 149 apariciones de propuesta no final; nueve revisiones posteriores P), 24 campos de resumen archivados (23 sustantivos, uno descripción breve), 13 custodia histórica privada verificada en matriz171 pero ningún PDF actualmente corroborado. La evidencia de custodia histórica no se confunde con la disponibilidad actual; localización acotada en diez paquetes y dos índices no halló asociación exacta, entorno histórico sin espacio; no se declara pérdida. Nueve blobs fuente exactos y tres tablas reconstruidas dos veces, 137 ordinales corroborados independientemente. Ningún pasaje nuevo sustentó adjudicación; no se consultan proveedores ni se repiten rutas. Se mantienen 693/2.346 definitivas, 1.653 pendientes, 220 I, 182/220 terminales de índice y censo histórico 178/198. Próximo paso: buscar únicamente evidencia nueva legítima o copia preexistente accesible, mantener selección, citas y ronda de saturación abiertas.

## 2026-12-26 · E-05 · DOCK y alias OrgMAP

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-dock-i-20261226/README.md). Dos decisiones definitivas de cohorte fija: W4251558372/SRC-0333, I parcial DOCK (Girodon, Monticolo, Bonjour 2015), §§3.1–3.4 pp.115–117 y figs.1–2: rol definido por organización y asumido por actor, actividades, grado de responsabilidad y posterior asignación de funciones; sin identidad persistente, autoridad jurídica, mandato, vigencia ni ejercicio real. Original editorial exacto bajo custodia privada, discrepancia de metadato Title registrada; segunda lectura de la misma fuente coincide, sin verificación binaria independiente. W2341156570 D bibliográfica de W2402149256 por índice exacto, autores/actas y fuente oficial común, superviviente en P (se registra fila P; HTTP503 impide comprobar PDF). Otros dos grupos quedan P. 25 localizadores bibliográficos DOCK no equivalen a recibo propio. Cinco gestiones limitadas de recuperación cerradas, no exclusiones por acceso: tres 403, un 503 y redirección a página VPN, no reintentos. Si se integra: piloto 758 filas, catálogo 316, 221 I globales, 695/2.346 definitivas (29,62%), 1.651 pendientes; 182/221 recibos terminales del índice, 39 sin terminal, censo histórico 178/198 intacto. Fase 1 y F-0001 abiertos; siguiente acción: continuar las rondas dirigidas y conservar las copias autorizadas; no declarar saturación.

## 2026-12-26 · E-05 · Dos capítulos de State Capability

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-capitulos-state-capability-20261226/README.md). Dos propuestas I parciales de la cohorte fija: W2588328111/SRC-0334, cap. 4, DOI 10.1093/acprof:oso/9780198747482.003.0005, pp. 79–82 y tabla 4.1 (RQ04/05: separación de reglas, hechos administrativos, organización autorizada y resultado); W2588414102/SRC-0335, cap. 5, DOI 10.1093/acprof:oso/9780198747482.003.0006, pp. 99–103 y tabla 5.1 (RQ03/04/05: relaciones principal-agente, delegación, recursos, información y motivación, sin inferir ejercicio efectivo). Son identidades capitulares distintas de un libro ya incluido, no libros ni fuentes independientes. W2588815788 y W2588593506 permanecen P. Original editorial OUP de 276 páginas, SHA-256 719a0c75a8b7bd3139c71efcb16369665460fba02c4b9fe4eb902474370ced95, segundo cotejo directo de los mismos bytes y custodia privada verificada; no redistribución en el repositorio. Si se integra: 697/2.346 definitivas (29,71 %), 1.649 pendientes, 760 filas del piloto, 318 del catálogo, 223 I globales, 182/223 recibos terminales y 41 sin terminal; censo histórico 178/198 sin cambio. No se declara saturación ni cierre de fase, y los trabajos de selección, recuperación y citas continúan.

## 2026-12-26 · E-05 · Trece dictámenes dirigidos

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-trece-dictamenes-20261226/README.md). Trece decisiones históricas: 9 I parciales con doble cotejo textual de los mismos originales, 3 D bibliográficas con tres supervivientes P, 1 E1 por objeto inequívoco del resumen exacto. Dieciséis filas añadidas de piloto, nueve de catálogo; no equiparar versiones autoriales con VOR, ni contar los supervivientes P como definitivos. Dos PDF editoriales CC BY 4.0 conservados íntegros en ref/pub/pdf con atribución y huellas (SRC-0339, SRC-0344); siete originales restantes bajo custodia privada, no redistribuidos. W1480865297, W4391591831, SRC-S-0707, W4214893372 y SRC-S-1071 se conservan P por pertinencia, identidad, custodia o acceso según el caso. Proyección tras integración: 710/2.346 (30,26 %), 1.636 pendientes; 776 piloto, 327 catálogo, 232 I globales; 182/232 terminales, 50 sin terminal. Censo histórico 178/198 inalterado; los localizadores de bibliografía no son recibos nuevos, ni cierre de citas. Fase 1 y F-0001 abiertas y sin declarar saturación.

## 2026-12-26 · E-05 · Cinco I y 89 gestiones

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-cinco-I-gestiones89-20261226/README.md). Cinco I parciales de cohorte histórica por doble cotejo directo de originales: W4413442015 (actores, funciones, competencias, vínculos), W2328729312 (rol del agente contextual y temporal), SRC-022 (rol conceptual separado del conocimiento portador), SRC-S-0143 (separación formal de posición, rol, contexto y desempeño, no expectativas socioculturales por sí mismas), SRC-025 (kind, roleMixin y relator). No equiparar manuscritos a VOR, ni inferir identidad persistente, autoridad legal, mandato o ejercicio. Originales en custodia privada, no redistribución. Ledger de 89 gestiones disjuntas: 10 definitivas anteriores, cinco I propuestas, 74 P conservadas; una ruta fallida no es exclusión. Proyección tras integración: 715/2.346 (30,48 %), 1.631 pendientes, 781 piloto, 332 catálogo, 237 I globales, 182/237 recibos terminales y 55 sin terminal. Histórico 178/198 intacto. Citas, selección y saturación no cerradas.

## 2026-12-26 · E-05 · Cruce documental de 116 localizadores

Responsable: César Benjamín. [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). [Expediente reproducible](replicacion/fase-1-roles/e05-cruce-116-localizadores-20261226/README.md). Cotejo documental congelado al corte #384 (07758c3e0a2faa41903cbebbca98fdd24c1eb8db), cuatro manifestaciones I con 116 localizadores impresos: 67 RIT, 22 CEUR, 21 TR y 6 AAMAS. Tres enlaces a dos destinos I ya existentes, cuatro a P existentes, cuatro probables reservados, 102 sin identidad exacta acreditada y tres reservas de alcance. No se infiere coincidencia ausente fuera del conjunto revisado, ni se convierten referencias en consultas de índice, recibos o decisiones. No se publican originales; verificación offline con insumos exactos y PDF privados opcionales. Si se integra, selección y recepción al corte #385 sin cambio: 715/2.346 (30,48%), 1.631 pendientes, 182/237 terminales, 55 sin. Histórico 178/198 intacto; citas y saturación abiertas.

## 2026-12-26 · E-05 · Seis dictámenes y 36 gestiones

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-seis-dictamenes-20261226/README.md). Seis claves históricas nuevas: cuatro I parciales (MacDonald, Zaharia, Wallace, Dignum), una E2 textual de manifestación autorial (Ferro et al.) y una D bibliográfica (SRC-S-0856 → SRC-S-0859, superviviente P y dos DOI). Siete filas piloto; cinco textos íntegros preservados en privado y doble cotejo directo de mismos bytes. Dignum: 561 tokens normalizados de p1 CEUR/raw idénticos, discrepancia sede EUMAS/COIN explícita y equivalencia de edición/bytes no acreditada. E2 por objeto/texto y no por acceso; D no equivalencia binaria. Ledger J/K de 36 claves distintas (5 propuestas textuales y 31 P conservadas, D aparte). Proyección: 721/2.346 (30,73%), 1.625 pendientes; 788 piloto, 337 catálogo, 241 I globales, 182/241 terminales, 59 sin terminal. Censo histórico 178/198 intacto. No nueva consulta temática ni cierre de citas/fase/saturación.

## 2026-12-26 · E-05 · Dieciséis decisiones y 97 gestiones

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-dieciseis-gestiones97-20261226/README.md). Dieciséis claves históricas nuevas con segundo cotejo directo: 14 I parciales, 1 E2 del borrador autorial íntegro, 1 E1 del resumen ICTERI exacto, sin extender a manifestaciones no evaluadas. Doce I nuevas se agrupan con las cuatro disposiciones del frente inicial L/M/N; no implican 16 mecanismos independientes ni 97 decisiones. Ledger 97 identidades L/M/N/O/P/Q, 16 propuestas y 81 P; tres pares bibliográficos mantienen 6 P separados, no D. Una copia arXiv v1 licencia CC BY-SA 4.0 en ref/pub/pdf con atribución y SHA exacta; las demás originales en custodia privada, sin redistribución. Rescate adicional de 29 ZIP/53 PDF no acredita coincidencias con 13 originales de custodia histórica sin bytes comprobados; no afirmar pérdida ni reintentar proveedor. Proyección 737/2.346 (31,42%), 1.609 pendientes; 804 piloto, 352 catálogo, 255 I globales, 182/255 terminales, 73 sin. Censo histórico 178/198 intacto. Fase 1, citas y saturación abiertas.

## 2026-12-26 · E-05 · Once dictámenes dirigidos

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-once-gestiones56-20261226/README.md). Once claves históricas nuevas: nueve I parciales (relación rol/portador/meta/contexto, ingreso/salida, compromiso y estado, identificador técnico, membresía temporal y desempeño), una E1 por objeto del resumen íntegro QM4MAS y una E2 tras lectura de escenarios e-learning completos. Diez originales exactos en custodia privada con dos lecturas directas, sin redistribución ni equiparar manuscritos/preprints a VOR; alcance y atribución de antecedentes explícitos, no inferencia de mandato jurídico ni ejercicio. 56 gestiones R/S/T, diez propuestas y 46 P conservadas; W1496126757 viene de O ya registrado. Proyección: 748/2.346 (31,88%), 1.598 pendientes, 815 piloto, 362 catálogo, 264 I globales, 182/264 terminales, 82 sin. Censo histórico 178/198 intacto, no recibos nuevos por bibliografía ni cierre de selección o saturación.

## 2026-12-26 · E-05 · Once decisiones y 65 gestiones

Responsable: César Benjamín. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). [Expediente reproducible](replicacion/fase-1-roles/e05-once-gestiones65-20261226/README.md). Once claves históricas nuevas (7 I parciales,3 E2 por objeto de textos íntegros cotejados,1 D bibliográfica y 1 P superviviente), 12 filas piloto y 9 altas de catálogo. gUFO SRC-S-0213 enlaza fuente SRC-0007 exacta previamente documentada E01, sin nueva alta ni copia TTL ni fuente independiente. Pippi vinculado por location DOI arXiv y 152 tokens de resumen idénticos, sin equiparar acta/DOI retrospectivo. Aliases BRACIS bibliográficos preservados ambos sellos y fechas, no igualdad de archivos; W133077321 P por contradicción de DOI retrospectivo. Copias privadas, variante pública IOP CC BY3.0 solo ocho páginas de artículo sin cubierta de descarga, original privado y huella distinta declarada; no redistribuir otros textos. Ledger 65 identidades U/V/W/X después de deduplicar una observación repetida; 10 nuevas propuestas del ledger, 53 P conservadas y dos D históricas no formalizadas, Liang en S aparte. Proyección 759/2.346 (32,35%),1.587 pendientes,827 piloto,371 catálogo,271 I globales,182/271 terminales y 89 sin. Censo histórico 178/198 intacto. No atribuir a gestiones ni bibliografías nuevos recibos o cierre de saturación.

### 26-12-2026 · E-05 · Adenda de originales y resúmenes exactos

Dos inclusiones parciales SRC-0389 y SRC-0390 y 14 exclusiones E1 por objeto inequívoco de resumen íntegro asignable (sin lectura de texto completo). Dieciséis claves históricas nuevas; originales privados con huellas, sin redistribución acreditada. Reservas P por posible pertinencia o evidencia insuficiente. Proyección al integrar: 775/2.346 (33,03%), 1.571 pendientes, 843 piloto, 373 catálogo, 273 I globales, 182/273 recibos terminales (91 sin); censo histórico 178/198 inalterado. Fase 1 y saturación abiertas.

### 26-12-2026 · E-05 · Searle y cribado offline de 420 identidades

Una I parcial de Searle SRC-0391 (original editorial privado con huella, sin licencia de redistribución) y seis exclusiones E1 por objeto inequívoco del resumen íntegro asignable. Nueve bloques offline con 420 claves distintas; de 27 propuestas iniciales E1, 14 ratificadas (8 en #391 y 6 en esta adenda) y 406 P preservadas. Dos discrepancias de huella de segunda lectura en P. Proyección al integrar 782/2.346 (33,33%), 1.564 pendientes, 850 piloto, 374 catálogo, 274 I globales, 182/274 terminales (92 sin); histórico 178/198 intacto. No equivale a cierre de fase; gestión, citas y saturación separadas.

### 26-12-2026 · E-05 · Cuatro I parciales y una E1; censo de alias congelado #391

Cuatro inclusiones parciales de claves históricas: tesis FORT SRC-0392 (original nuevo privado, marco ya documentado SRC-0239), capítulo Witt enlazado a SRC-0293 y capítulos 9 y 10 OUP enlazados a SRC-0200 existente. Tres claves no añaden copia, catálogo ni mecanismo independiente; una E1 por objeto inequívoco del resumen exacto. Seguimiento adicional 73 identidades offline, 72 P preservadas; no se cuenta gestión como decisión. Censo alias exactos congelado #391: 1.571 pendientes, 3 pares, cero nuevas D; no prueba saturación. Proyección 787/2.346 (33,55%), 1.559 pendientes, 855 piloto, 375 catálogo, 278 I globales, 182/278 terminales (96 sin), histórico 178/198 intacto. Fase 1, citas y saturación abiertas.

### 26-12-2026 · PR-10 / #29 · SID v26: vigencia de roles frente a asociaciones entre roles

Contraste documental GB922-72 v26.0 (PartyRole, PartyRoleAssociation y PartyRoleSpecification) con Oracle Fusion y OFBiz ya versionados. Los atributos de estado/intervalo de asociación se distinguen de los de rol. Cuatro controles sintéticos con proyección idéntica de roles: vigencia diferente de asociación, cobertura distinta de estado y falta de constancia distinta de inexistencia. Seis blobs de fuente y anclas cotejados exactos, dos ejecuciones deterministas; no validación de productos, C1/C2, PK/multiplicidades ni mandato/ejercicio. #29 permanece abierta; 6/6 cobertura descriptiva, 0/6 persistencia, 0/3 episodio atribuible. E-05 no cambia: 787/2346 (33,55%),1559 pendientes. [Expediente reproducible](replicacion/29-sid-vigencias-asociacion/README.md).

### 26-12-2026 · E-05 · Tres E1 y conciliación administrativa completa del residual596

Tres exclusiones E1 por objeto inequívoco del resumen íntegro asignable, no acceso. 596 fichas de seguimiento disjuntas del conjunto previo 963 del saldo fijo #394: 150 AF (7 propuestas,3 E1 ratificadas), 91 AG y225 AH (metadatos/actas históricos, sin nuevos originales),39 D históricas de insuficiencia (no duplicados),91 AJ (trazas y reservas, 11 A conservadas). 582 P y 11 A permanecen en ese residual. Cobertura administrativa de los 1.559 del corte #394, no lectura integral, no saturación científica ni cierre de fase. Proyección al integrar 790/2.346 (33,67%),1556 pendientes,858 piloto,375 catálogo y278 I globales intactos,182/278 terminales y96 sin. Histórico178/198. [Expediente reproducible](replicacion/fase-1-roles/e05-tres-e1-cribado-af-20261226/README.md).

### 26-12-2026 · PR-11 / #119 · Trazabilidad documental de antecedentes

Expediente de calibración E-07, 14 archivos exactos versionados; nueve antecedentes de PR-10 (no nueve ensayos independientes) y seis comparadores CloudEvents, OpenFeature, OpenFGA, OPA, SPIFFE/SPIRE y Keycloak ND por falta de evidencia primaria versionada. Verificación documental offline, dos parejas de salidas históricas idénticas, sin nuevos escenarios H-11 ni ejecución de productos. H-11 indeterminada; puertas 1–3 abiertas o condicionadas. No se afirma necesidad de especificación, candidatura, cumplimiento de entregables ni implementación. #119 sigue abierta, independiente de #29; E-05 790/2346 (33,67%),1556 pendientes y Fase 1 abierta, sin cambios por este paquete. [Expediente reproducible](replicacion/119-trazabilidad-antecedentes/README.md).

### 26-12-2026 · E-05 · Censo de 278 I y cruce de citas congelado #394

182 terminales propios, 96 sin terminal (38 del corte anterior y 58 I posteriores); 71 W controlados en cola condicional, 25 reservas (14 sin W inequívoco, 8 no ejecutadas tras 429, 1 429, 1 parcial, 1 desconocida). Censo histórico 178/198 inalterado. Cruce de 1.241 salientes +173 entrantes =1.414 filas por capa, 1.398 W en la unión. 22 P (20 salientes,2 entrantes) cotejadas sin nueva evidencia material ni nueva inclusión elegible; no inferir cero elegibles en una ronda completa. Se preservan 170/198 sin lista saliente indexada localizada. No reconsulta ni nuevos recibos atribuidos por este paquete. No se acredita saturación ni parada, #3/#131 abiertas. E-05 actual 790/2346 (33,67%),1556 pendientes; sin cambios de piloto/catálogo. [Censo y cola](replicacion/fase-1-roles/e05-censo-recibos-278-20261226/README.md) · [Cruce y 22 P](replicacion/fase-1-roles/e05-cruce-citas-394-20261226/README.md).

### 26-12-2026 · E-05 · Ronda dirigida de citas entrantes: 71 W terminales

Evidencia de nueva ronda oficial OpenAlex limitada al corte de publicación 12-dic-2026: 80 páginas HTTP200, 71 semillas propias terminales, 14 ceros explícitos de ese filtro, 1.845 aristas únicas y 1.828 citantes distintos. Cuota diaria gratuita 0,0080 USD, sin cargos adicionales acreditados. 75 insumos Git exactos materializados y SHA, 10 controles negativos reproducidos, dos corridas con custodia privada coincidentes; conservar ZIP privado de cuerpos saneados separado. 70 citantes enlazan claves pendientes (68 P +2 A), ninguna nueva adjudicación por recibo, no nueva elegibilidad automática de las 1.664 sin enlace exacto. Proyección al integrar **253/278 recibos terminales**, 25 reservas intactas, histórico178/198 preservado; piloto y catálogo no modificados, 790/2346 (33,67%),1556 pendientes. Fase 1 y saturación abiertas. [Expediente reproducible](replicacion/fase-1-roles/e05-entrantes-71w-20261227/README.md).

### 26-12-2026 · E-05 índice RQ y PR-11 contraste primario con custodia

Índice RQ adenda de 60 I globales (2 de #376 y 58 posteriores a #380), 218 históricas contrastadas +60=278 I en #394. No se asignan retrospectivamente RQ individuales, no son 278 decisiones históricas ni transfieren recibos. 29 blobs verificados, fuentes y límites explícitos. [Adenda RQ](replicacion/fase-1-roles/e05-indice-rq-adenda60-20261226/README.md).

PR-11: 13 copias exactas de 8 fuentes, cuatro LICENSE Apache-2.0 y NOTICE, SRC-0393–0396 documentales complementarias fuera de E-05, en ref/pub con manifiesto, preservación de avisos y atribución. 3 comparadores reproducibles CE/OF/FGA (9 C acotados,7 ND,2 NA), los otros 3 OPA/SPIRE/Keycloak 18 ND: guías no inmovilizadas/no verificadas retiradas como evidencia; quedan como pistas, no deficiencia. H11 ND, cero escenarios, no implementación/candidatura. [Contraste primario corregido](replicacion/119-contraste-primario-seis-20261226/README.md). 379 fuentes de catálogo (375+4 fuera E-05), 278 I intactas, 253/278 recibos terminales,25 reservas, 790/2346=33,67%,1556 pendientes. #119 y Fase 1 abiertas.

### 27-12-2026 · E-05 · Ocho recibos antes no ejecutados, Tantra y auditoría saliente

Ronda condicionada de ocho W que nunca fueron ejecutadas tras el límite antiguo; prueba nueva de acceso legítimo, no reintenta 429/parcial/desconocido. Ocho HTTP200 en ocho páginas, 68 aristas/66 citantes, 0 ceros, cuota gratuita 0,0008 USD, 81 insumos exactos y 10 negativos reproducidos dos veces con custodia privada saneada. 261/278 recibos terminales proyectados, 17 reservas previas intactas (14 sin W, tres otros estados), histórico178/198 intacto. Un citante P adicional sin adjudicar. [Ocho recibos](replicacion/fase-1-roles/e05-entrantes-8w-20261227/README.md).

I parcial nueva W3135312249/SRC-0397, arXiv original íntegro privado, 226 tokens de resumen normalizados idénticos, Tantra relacionado SRC-0385, no aporte independiente. 70 citantes de #401 cotejados,67 P+2 A, una I por original, no por cita. Auditoría salientes: 170 históricas sin lista adicional acreditada (59/59 JSON), delta58 con 2 listas explícitas (1 vacía, 1 con4 destinos: 1 I/par existente y3 sin enlace exacto),55 sin campo y1 CSV. 14 reservas sin W propio revisadas sin nuevo W ni recibo. Proyección integrada de ambos bloques **791/2346 (33,72%),1555 pendientes,859 piloto,380 fuentes,279 I,261/279 recibos terminales (18 sin:17 reservas previas +1 I nueva)**. Censo histórico178/198 intacto, no prueba saturación/cero ni cierre Fase1. [Citantes70](replicacion/fase-1-roles/e05-tantra-citantes70-20261227/README.md) · [Salientes170](replicacion/fase-1-roles/e05-salientes-historicas170-20261227/README.md) · [Salientes58](replicacion/fase-1-roles/e05-salientes-indexadas-58-20261226/README.md) · [Reservas14](replicacion/fase-1-roles/e05-reservas-sin-w14-20261227/README.md).

### 27-12-2026 · E-05 · Registro administrativo de 1556 y cola saliente exacta

Registro congelado #401: 1.556 pendientes (1.545 P+11 A) conciliadas por identidad; 359 cierres de gestión de ruta por barrera acreditada sin nueva vía, 25 cierres históricos de otros límites, 1.161 sin cierre de acceso acreditado y 11 A preexistentes. Mantener estado P/A, no inferir inaccesibilidad universal, no E1/E2 por acceso. 20 insumos Git exactos, verificador reproducido byte a byte. Después #402 W3135312249 I (antes P por resumen insuficiente, no cierre acceso), 791/2346 y 1555 pendientes, sin reescribir foto #401. [Registro administrativo](replicacion/fase-1-roles/e05-registro-admin1556-401-20261227/README.md).

Censo salientes complementario: 22 I entre #363 y #380, dos listas explícitas con 251 pares (249 W), otros sin campo o sin W; 17 insumos exactos y 4 negativos. Unión exacta censo278: 32 listas propias explícitas (29 no vacías,3 vacías); 246 sin lista localizada,14 sin W propio inequívoco,232 W controladas de las cuales 2 reserva 429/desconocido y230 cola condicional disjunta. Delta #402 W3135312249 separado, sin lista en raw exacto. [Censo y cola de salientes](replicacion/fase-1-roles/e05-salientes22-cola230-20261227/README.md). Nueva ronda dirigida exclusiva a consultor Cloud; no resultados de proveedor atribuidos aún ni saturación. Conteo actual 791/2346 (33,72%),1555 P/A,279 I,261/279 terminales,18 sin; piloto/catálogo no se modifican.

### 27-12-2026 · E-05 · Referencias salientes y recibo de Tantra

Se cotejaron las 230 W de #403 en orden contra la transcripción del corte #402. W3029173285 y W1972567977 ya tenían listas explícitas en los objetos históricos. Se consultaron las 228 restantes y W3135312249, cuya única serie entrante terminó con un citante. Las 34 listas ya archivadas y las 229 consultas individuales suman 263 listas. La reproducción local comprobó 118 insumos históricos, el CSV de #403 y 14 controles negativos. Se conservan las reservas de edición, las decisiones del piloto y la custodia separada. [Expediente y comprobación de #403](replicacion/fase-1-roles/e05-salientes-231w-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).

### 27-12-2026 · Fuentes primarias de OPA, SPIFFE/SPIRE y Keycloak

Se conservaron 47 archivos originales con sus licencias Apache-2.0 y se cotejaron 50 rangos de evidencia. Para OPA solo se usaron el README y la licencia de raíz. El catálogo de #403, idéntico en #404, conserva sus 380 filas iniciales y añade SRC-0398 a SRC-0401 fuera de E-05. La auditoría técnica de Keycloak no acredita acto de negocio ni mandato. [Matriz y copias verificables](replicacion/119-contraste-pinned-delta-20261227/README.md) · [#119](https://github.com/xiidigital/PartyRole-Spec/issues/119).

## 2026-12-26 · E-05 · Originales de R6

César Benjamín · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Entre las 20:14 y las 20:15 de México (27 de diciembre UTC) se registraron los accesos a los tres [originales cotejados](replicacion/e05-tres-i-ccby-20261227/README.md). La doble lectura sostiene tres I parciales sobre asignación, alcance funcional y componentes de relaciones. Se conservan seis cierres administrativos y un antecedente sin reintento. La conciliación local con #405 mantiene aparte las cuatro altas complementarias. Pendientes el desacuerdo sobre W3155661433 y los recibos propios de las tres nuevas I.

### 27-12-2026 UTC · E-05 · Metadatos y cotejo de referencias salientes

Se cotejaron 9.481 destinos de #404 y se apartaron 22 con antecedentes adicionales. El lote 70 quedó sin validar por un control preventivo de privacidad. Se reservan sus 98 W y se distinguen de las 2.476 sin consultar en ese corte. El expediente independiente sobre #406 conserva dos propuestas externas, la recuperación de custodia de Genovese en P y siete reservas. Se verificaron las anclas documentales sin redistribuir los originales. [Metadatos de #404](replicacion/fase-1-roles/e05-metadatos-salientes-69-terminales-20261227/README.md) · [Tres fuentes externas en #406](replicacion/e05-salientes-3-fuera-cohorte-20261227/README.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Metadatos de destinos y citas propias de SRC-0402 a SRC-0404

Se cotejaron las 2.476 W de los lotes 71 a 95 con las consultas anteriores. De ellas, 2.206 devolvieron metadatos exactos y 270 quedaron sin devolución en core. El lote 70 permaneció reservado. Las tres semillas de #406 quedan fuera de la cola de 9.459 W. Sus listas aportan 152 referencias y sus series entrantes nueve citantes. De los 161 pares dirigidos, tres ya constaban en los conjuntos cotejados. La reproducción local de los dos expedientes incluyó sus huellas, controles negativos y contraste con las custodias separadas. [Metadatos de los lotes 71 a 95](replicacion/fase-1-roles/e05-metadatos-salientes-71-95-20261227/README.md) · [Citas propias de las tres inclusiones de #406](replicacion/fase-1-roles/e05-citas-propias-406-tres-20261227/README.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Criba de títulos y examen de índices de resumen

Se cotejaron los 8.094 candidatos externos con las proyecciones de #407 y #408. El examen de resúmenes conserva los antecedentes de #406 y reproduce en orden la cola R1/R2 de 223 W. Tras 13 reservas previas, tres lotes terminales documentan 210 resultados exactos. Se distinguen 16 prioridades de lectura, 44 comparadores, 43 indicios indirectos, seis reservas documentales, tres de alcance y 98 índices nulos. No se adjudicaron inclusiones ni exclusiones. Para reproducir la proyección pública de resúmenes, copiar su carpeta como `public` en un directorio temporal y ejecutar allí `python3 -B public/verificar.py`. [Criba de 8.094 títulos](replicacion/fase-1-roles/e05-cribado-salientes-8094-20261227/README.md) · [Primer bloque de 223 referencias](replicacion/fase-1-roles/e05-resumenes-salientes-223-20261227/README.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Referencias externas de las colas de 490 y 155

Sobre #409 se verificaron sin nuevas consultas las huellas y las proyecciones de tres expedientes. Las 190 W del complemento reproducen en orden las posiciones 301–490 de la primera cola. El cotejo individual confirma que las 490 y las 155 W son disjuntas. En la primera cola hubo 200 identidades verificadas, 199 W agrupadas en dos lotes retenidos, una reserva de identidad y 90 W sin consulta al corte documentado. En la segunda se apartaron cuatro antecedentes. Las 151 respuestas exactas aportaron 15 prioridades, 49 comparadores, 41 indicios indirectos, siete reservas documentales y 39 índices nulos. Para verificar el bloque de 155, copiar su directorio como `public` en un directorio temporal y ejecutar allí `python3 -B public/verificar.py`. No se adjudicaron decisiones E-05. [Cola R3/R4](replicacion/fase-1-roles/e05-resumenes-salientes-r3r4-490-20261227/README.md) · [Complemento de 190](replicacion/fase-1-roles/e05-resumenes-salientes-r4-301-490-20261227/README.md) · [Bloque de 155](replicacion/fase-1-roles/e05-resumenes-salientes-155-20261227/README.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Cotejo de R4 y ronda externa sobre #410

César Benjamín · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Las [posiciones 401–490](replicacion/fase-1-roles/e05-resumenes-salientes-r4-lote5-90-20261227/README.md) se cotejaron por separado de las colas de 223 y 155. Entre las 90 coincidencias hay 32 índices nulos, 20 reservas y 38 notas preliminares, nueve de prioridad A. Las identidades exactas de las cuatro entregas suman 210 + 200 + 151 + 90 = 651. Los lotes de 100 y 99 permanecen retenidos sin reconstrucción ni reintento. Las 13 y cuatro reservas previas de las colas de 223 y 155, junto con la variante de la posición 328, completan las 868 referencias.

La [ronda de seis textos editoriales](replicacion/fase-1-roles/e05-ronda-externa-6-20261227/README.md) procede de una cita entrante de R1 y cinco referencias salientes. La doble lectura respalda comparaciones acotadas sobre potestades, asignación de roles, contratos, organizaciones y rendición de cuentas. Las seis obras quedan fuera de las 2.346 identidades históricas. Se preservaron los registros anteriores del piloto y del catálogo. La custodia de los originales sigue siendo privada. El siguiente paso es comprobar las citas propias de las seis incorporaciones en ambas direcciones, sin transferir recibos de sus fuentes de origen.

### 27-12-2026 UTC · E-05 · Corte documental A58 y adenda de una referencia saliente

César Benjamín · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#275](https://github.com/xiidigital/PartyRole-Spec/issues/275#issuecomment-8110384578). El [censo A58](replicacion/fase-1-roles/e05-gestiones-58-externas-20261227/README.md) conserva la situación de #411. De sus seis inclusiones externas, cinco pertenecían a A58. La de Griffo y colaboradores procedía de una cita entrante ajena a ese conjunto. W326827024 figuraba entonces como candidata.

La [adenda posterior](replicacion/fase-1-roles/e05-ronda-externa-1-20261227/README.md) registra W326827024 como SRC-0411 tras el doble cotejo de la edición AAAI 2013, pp. 697–703. El artículo distingue el compromiso bilateral entre deudor y acreedor de la meta individual y diferencia variables e instancias. La comparación queda limitada a esas distinciones, sin inferir mandato ni ejercicio de facultades. El DOI procede de la ficha editorial. El original permanece en custodia privada. El alta añade una fila a cada maestro y conserva el saldo fijo. El rastreo propio en ambas direcciones queda pendiente.

### 27-12-2026 UTC · E-05 · Citas propias de SRC-0405 a SRC-0411

El cotejo de SRC-0405 a SRC-0410 sobre #411 produjo 108 referencias y 5.650 registros entrantes. El par SRC-0405 → SRC-0410 aparece por ambas vías y se cuenta una vez entre los 5.757 pares distintos. La adenda de SRC-0411 sobre #412 aporta 19 referencias y 33 citantes. W2296564582 → W326827024 ya constaba desde el citante. Los verificadores se ejecutan con los maestros de sus respectivos cortes. No se efectuaron adjudicaciones ni cambios de catálogo. [Seis fuentes de #411](replicacion/fase-1-roles/e05-citas-propias-405-410-20261227/README.md) · [Adenda de #412](replicacion/fase-1-roles/e05-citas-propias-411-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).

### 27-12-2026 UTC · E-05 · Dos decisiones del saldo fijo tras el cotejo documental

En el corte previo de 794 decisiones sobre 2.346 se localizaron 570 combinaciones de ruta, versión y licencia en 466 identidades del saldo. Las respuestas de las cuatro rutas seleccionadas fueron HTML (un 403 y tres 503). Se mantienen las cuatro P y se preservan sin consulta otras seis alternativas con antecedentes. Siete auditorías complementarias aportaron 545 observaciones de 544 identidades. La única superposición entre esas siete auditorías fue SRC-S-1035, en edición y custodia. Estos recuentos describen distintas revisiones del mismo saldo y no se suman.

En ese corte SRC-S-0234 figuraba como P con una propuesta condicionada. La doble lectura posterior del original (folios efectivos 45–61) sustenta E2 por falta de una estructura conceptual inspeccionable en el estudio empírico de participación política y electoral. El PDF permanece en custodia privada. Por otra parte, el cotejo de título normalizado, tres autores y año fundamenta D para W2408441917. Se conserva P en SRC-S-0910, también presente en la auditoría previa. El enlace por W2001082261 no acredita igualdad de ediciones ni permite transferir recibos.

Los expedientes individuales proyectan por separado 795 decisiones y 1.551 pendientes sobre los mismos maestros de #412, intactos en #413. Al combinar las adendas sobre #413 se conservan las 869 filas originales y se añaden en orden la E2, la P canónica y la D. El resultado es **796 decisiones y 1.550 pendientes**. Ambos verificadores se ejecutaron en modo individual y combinado. No hubo nuevas inclusiones ni cambios de catálogo.

[Rutas del saldo de 1.552](replicacion/fase-1-roles/e05-saldo1552-gestiones4-20261227/README.md) · [Auditorías de 544 identidades](replicacion/fase-1-roles/e05-auditorias-complementarias-544-20261227/README.md) · [E2 de SRC-S-0234](replicacion/fase-1-roles/e05-e2-src-s-0234-20261227/README.md) · [Duplicado de SRC-S-0910](replicacion/fase-1-roles/e05-alias-0910-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).

### 27-12-2026 UTC · E-05 · Reservas de citas y contraste de siete fuentes externas

Se reprodujeron el censo y su historial en el árbol de #413. Catorce inclusiones carecen de W propia inequívoca, dos conservan impedimentos previos y una tiene una página entrante parcial y lista saliente acreditada. La cola ejecutable está vacía. La adenda de F-0001 contrasta siete inclusiones externas sobre seis insumos de ese corte. No se realizaron consultas nuevas ni se modificó el hallazgo maestro.

[Censo de reservas](../registro-investigacion/replicacion/fase-1-roles/e05-censo-17-16-20261227/README.md) · [Contraste provisional de F-0001](../08-vacios-investigacion/f0001-contraste-411-412-20261227.md) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 27-12-2026 UTC · E-05 · Cruce de citas y criba de contrapartes externas

Se reprodujeron 5.758 observaciones de seis inclusiones mediante 101 insumos de #412 y las proyecciones de #413. El par W4386508424 → W3040098638 aparece en las dos direcciones de captura. De los 5.757 pares distintos, 16 ya constaban y 5.741 son adicionales respecto de las fuentes contrastadas. En la adenda de SRC-0411 se identificó un par anterior entre 52, con 51 adicionales. Se conservaron por separado los indicios de edición y las identidades de las dos series.

La criba sobre las 5.548 W sin antecedente localizado en la primera serie reúne 98 directas condicionales, 2.282 posibles, 279 aparentemente ajenas, 2.825 reservas y 64 sin título. De las 98 directas, 88 cumplen el filtro inicial de DOI y año anterior a 2026 sin alerta de metadatos. Una de esas 88 conserva una coincidencia interna de título. Las categorías orientan el cotejo posterior, sin asignar D, E1, E2 ni I. Se ejecutaron los ocho controles negativos del cruce y cuatro de la adenda. Los recuentos históricos de 794 decisiones y 1.552 pendientes preceden a las dos decisiones de #414. El saldo actual se mantiene en 1.550 pendientes.

[Cruce de las seis inclusiones](replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/README.md) · [Adenda de SRC-0411](replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/adenda/README.md) · [Criba de 5.548 contrapartes](replicacion/fase-1-roles/e05-criba-citas-5548-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3).

### 27-12-2026 UTC · SESsION y reservas documentales de E-05

Sobre #416 se asignó SRC-0412 a la propuesta de SESsION. El README y el OWL conservan los bytes y la atribución CC BY 4.0 del commit `263f03fcbf27508b52798f0732d9d8a55415057d`. El examen estático no ejecutó la ontología. La implementación posterior no resuelve la P de W4285227395.

La verificación de W2522026380 usa el corte de #413. El texto de 2007 se conserva por separado de la edición de 2008. La auditoría histórica de 1.552 P/A distingue 288 ubicaciones de versiones enviadas y 20 de versiones aceptadas, correspondientes en conjunto a 264 identidades. Las filas 41 y 42 se vinculan por DOI a W1584612305 y mantienen la marca de coincidencia no estricta.

El apéndice reutiliza las 19 referencias y los 33 citantes de SRC-0411 sin volver a sumar los pares. Entre las 14 prioridades directas se separaron ocho candidatas y una reserva sin DOI tras revisar antecedentes. Para reproducir el control de solapamiento se usan la proyección de #413, las dos tablas de identidades de #416 y la cola histórica externa `queue63.csv` con SHA-256 `1cf32c66db4350d9e2a9f9d3aef845c1e332a646727aeff614d2bd34ef312dcd`. La cola y los originales privados no se duplican aquí.

[SESsION 1.0](../ref/pub/SRC-0412_SESsION-1.0-2024/ATRIBUCION.md) · [Reserva de versión](../registro-investigacion/replicacion/fase-1-roles/e05-reserva-version-W2522026380-20261227/README.md) · [Criba de SRC-0411](../registro-investigacion/replicacion/fase-1-roles/e05-criba-apendice-src0411-20261227/README.md) · [Ubicaciones de autor](../registro-investigacion/replicacion/fase-1-roles/e05-autor308-20261227/README.md)

### 27-12-2026 UTC · E-05 · Dos inclusiones parciales externas tras el cotejo de 96 claves

Las tres capturas reúnen 25, 8 y 63 claves disjuntas. De las 96, tres quedaron en reserva antes de consultar y 62 se detuvieron sin conservar los cuerpos. Las 31 identidades exactas dieron siete índices nulos, tres reservas de alcance y 21 notas. Doce notas recibieron prioridad de lectura. Se recuperaron cuatro originales editoriales, dos rutas terminaron sin original y otras seis gestiones carecieron de original. El doble cotejo ratificó dos inclusiones parciales y mantuvo diez P.

En SRC-0413 el índice del resumen difiere del texto impreso. La lectura se apoya en la versión editorial. En SRC-0414 el antecedente SMC de 2007 sigue sin recuperarse, por lo que no se presupone independencia conceptual. Los DOI proceden de las fichas editoriales. Los originales se conservan en custodia privada.

Los verificadores reproducen la propuesta sobre #415 y reconstruyen la criba histórica desde la versión enriquecida de #416. La asignación efectiva de SESsION como SRC-0412 en #417 permite incorporar las dos adendas a continuación. El catálogo pasa de 395 a 397 y el piloto de 872 a 874 filas, con 291 I globales. El corte fijo conserva 796 decisiones de 2.346 y 1.550 P/A. Las etiquetas condicionales de los expedientes describen el momento previo al alta.

[Síntesis de las 96 claves](../registro-investigacion/replicacion/fase-1-roles/e05-sintesis-capturas96-A12-20261227/README.md) · [Doce gestiones de lectura](../registro-investigacion/replicacion/fase-1-roles/e05-gestiones-A12-externas-20261227/README.md) · [Evidencia y adendas](../registro-investigacion/replicacion/fase-1-roles/e05-ronda-externa-2-20261227/README.md)

### 27-12-2026 UTC · E-05 · Inclusión parcial de la tesis OREA

Sobre #418 se añadió una sola fila al piloto y otra al catálogo. W3006834538 pertenece al conjunto fijo R6, mantiene P en la primera etapa y recibe I parcial en la segunda. El expediente de acceso OTRA conserva el corte previo de 1.552 pendientes y documenta 126 rutas de 122 claves. La recuperación de la tesis y su decisión científica corresponden a la misma obra. La decisión se contabiliza únicamente en la adenda OREA. No se redistribuyen los originales.

El control de OREA reproduce la nota definitiva de SRC-0412 en el catálogo de #417 y coteja las filas externas de #418. Los once insumos de la adenda de F-0001 se verificaron con el catálogo congelado de #415 y los registros de SRC-0413 a SRC-0415 en el candidato. El hallazgo maestro permanece intacto. Las nueve prioridades B conservan P, incluidas las dos con original recuperado.

[Tesis OREA](../registro-investigacion/replicacion/fase-1-roles/e05-orea-20261227/README.md) · [Auditoría de 126 rutas](../registro-investigacion/replicacion/fase-1-roles/e05-otra126-20261227/README.md) · [Nueve comparadores](../registro-investigacion/replicacion/fase-1-roles/e05-criba-b9-b2-20261227/README.md) · [Contraste provisional de F-0001](../08-vacios-investigacion/f0001-contraste-3-propuestas-20261227.md)

### 27-12-2026 UTC · E-05 · Citas propias de SRC-0413, SRC-0414 y SRC-0415

El control sobre #418 distinguió las dos menciones previas como citantes de SRC-0406 de las consultas propias de ambas obras. Ward y Henderson-Sellers aportan 33 referencias y ocho citantes. Zhang aporta 27 referencias y 17 citantes. Sobre #419, la tesis OREA se identificó por W, título, autor, año y versión institucional sin DOI. Su lista contiene 78 referencias, entre ellas W2039048406, que ya la registraba como citante. La consulta entrante de OREA devolvió cero resultados en OpenAlex hasta el 12 de diciembre de 2026. El capítulo relacionado W1666452064 permanece separado.

Las seis consultas bibliográficas devolvieron HTTP 200 al primer intento. Cada página entrante agotó el total declarado con cursor final nulo. El cotejo de las dos capturas evita sumar dos veces las 289 inclusiones de partida. Las proyecciones públicas y las respuestas saneadas en custodia separada reprodujeron los mismos pares. El piloto mantiene 875 filas, el catálogo 398 fuentes y el saldo fijo 1.538 P y 11 A.

[Ward y Henderson-Sellers y Zhang](../registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-413-414-20261227/README.md) · [Tesis OREA](../registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-415-20261227/README.md) · [Conciliación de ambos cortes](../registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-415-20261227/conciliar.py)

### 27-12-2026 UTC · #119 · Función de las fuentes documentales

El cotejo estático del cuarto entregable de #119 reprodujo las 60 rutas preservadas por #400 y #405 y los cinco documentos de control del corte #419. Las licencias de SPIFFE y SPIRE coinciden byte por byte, de modo que hay 59 contenidos distintos. Se verificaron cuatro vínculos documentales sin ejecutar las tecnologías.

CloudEvents, OpenFeature y OpenFGA conservan 9 C, 7 ND y 2 NA. OPA, SPIFFE/SPIRE y Keycloak conservan 8 C y 10 ND. El registro no modifica las matrices ni incorpora fuentes nuevas. Quedan pendientes la evaluación de conformidad y el contraste de H-11.

[Alcance](../registro-investigacion/replicacion/119-tipologia-60-20261227/README.md) · [Registro de 60 artefactos](../registro-investigacion/replicacion/119-tipologia-60-20261227/ledger-60.csv) · [Vínculos](../registro-investigacion/replicacion/119-tipologia-60-20261227/vinculos.csv)

### 27-12-2026 UTC · E-05 · Cobertura del índice por pregunta

El cotejo de 26 insumos de Git y de las adendas de #402, #406, #411, #412, #418 y #419 reprodujo las 14 fichas que distinguen los pilotos de #400 y #422. SRC-0398 a SRC-0401 y SRC-0412 son complementos documentales fuera de E-05. La adenda conserva los dictámenes anteriores y las 797 decisiones de la cohorte fija de 2.346 obras.

[Alcance](../registro-investigacion/replicacion/fase-1-roles/e05-indice-rq-delta14-422-20261227/README.md) · [Índice de las 14 inclusiones](../registro-investigacion/replicacion/fase-1-roles/e05-indice-rq-delta14-422-20261227/delta-14.csv)

### 27-12-2026 UTC · E-05 · Referencias de SRC-0413 a SRC-0415

Las 163 relaciones de #421 corresponden a 160 contrapartes distintas. El cotejo recuperó 25 títulos de citantes y 29 de metadatos previos. W2039048406 se apartó por antecedente. Las 105 claves del plan coinciden con las de los cinco recibos de metadatos. De las 103 fichas devueltas, 80 permiten situar la publicación dentro del corte y 23 carecen de precisión declarada.

La petición única de resúmenes de las 12 prioridades recibió HTTP 200 y se detuvo por un control de alcance del lote. No se conservó el cuerpo. Se desconoce qué activó el control, cuántas fichas se devolvieron y si contenían resúmenes. No se atribuye la alerta a ninguna obra ni se infiere saturación.

[Cotejo de 160 contrapartes](../registro-investigacion/replicacion/fase-1-roles/e05-citas3-novedad160-20261227/README.md) · [Metadatos de 105 referencias](../registro-investigacion/replicacion/fase-1-roles/e05-metadatos105-20261227/README.md) · [Reserva del lote de 12](../registro-investigacion/replicacion/fase-1-roles/e05-reserva12-20261227/README.md)

### 27-12-2026 UTC · E-05 · Balance parcial de la ronda

El cotejo sobre #424 mantuvo las 36 referencias posibles y las 44 aparentemente ajenas. Entre ellas hay 14 comparadores sin promoción. Las otras 66 se distribuyen en 22 posibles, 43 aparentemente ajenas y una posible con indicios de identidad pendientes. La revisión separada de 43 ubicaciones de OTRA126 conservó las 42 claves en P. No se incorporaron originales ni se emitieron dictámenes.

[Nota metodológica](../registro-investigacion/replicacion/fase-1-roles/ronda-cobertura-parcial-no-saturacion.md) · [Cotejo de 80 referencias](../registro-investigacion/replicacion/fase-1-roles/e05-segundo-cotejo80-20261227/README.md) · [Reservas de licencia](../registro-investigacion/replicacion/fase-1-roles/e05-reservas-licencia43-20261227/README.md)

### 27-12-2026 UTC · [#275](https://github.com/xiidigital/PartyRole-Spec/issues/275) · Cotejo de antecedentes de acceso

Se verificó el [expediente de ResearchGate](../registro-investigacion/replicacion/fase-1-roles/e05-275-dos-controles-20261227/README.md) contra #424 y se contrastaron [dos resultados de Bolonia](../registro-investigacion/replicacion/fase-1-roles/e05-275-cotejo-institucional-20261227.md) con DOC-02 y DOC-03 de A58. La dirección de las actas coincide con el intento institucional previo. La ficha CRIS difiere de la ruta de autor fallida y no acredita por sí sola un original. No se solicitaron PDF ni se emitieron dictámenes. Piloto y catálogo intactos.

### 27-12-2026 UTC · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · F-0001 provisional

César Benjamín · Abierta. [PRO y PSO](../08-vacios-investigacion/f0001-spar-20261227/README.md) aportan dos originales complementarios (SRC-0416 y SRC-0417, catálogo de 400 fuentes). El portador único por situación y el evento de adquisición de estado no determinan continuidad tras una baja. Queda contrastar rectificación y reingreso con evidencia de identidad. Sin cambios en E-05.

### 27-12-2026 UTC · [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · F-0001 provisional

César Benjamín · Abierta. [TVC 1.1.1](../08-vacios-investigacion/f0001-tvc-20261227/README.md) aporta el dominio de la relación de valor y dos reglas temporales condicionadas. SRC-0418 eleva el catálogo a 401 sin alterar E-05. Las importaciones carecen de versión fijada. Queda por distinguir rectificación y nueva asignación tras una baja.

### 27-12-2026 UTC · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · Borrador pendiente de cobertura parcial

César Benjamín · [Propuesta de entrega parcial de roles](propuesta-corte-parcial-131.md) pendiente de admitir o diferir en la próxima revisión. Se conserva SRC-0419 como complemento de reporte, fuera de E-05. Se verificaron la licencia de las listas PRISMA 2020 y el ítem 16a del PDF. Sin nuevas adjudicaciones ni reaperturas.

### 27-12-2026 · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · Cobertura parcial v1

César Benjamín [aprobó](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8114557051) la entrega parcial y la continuación exploratoria a la 01:08 de Ciudad de México. [Inventario v1](corte-parcial-v1/README.md). La compilación sobre #429 concilia las 2346 claves, las razones de las 1549 pendientes y el cruce de las 292 I por sentido. Sin nuevas solicitudes bibliográficas ni adjudicaciones. Queda documentar por separado el contraste RQ-04 y su sensibilidad. Fase 1 en curso, sin saturación acreditada.

### 27-12-2026 · RQ-04 · Contraste exploratorio del [corte parcial v1](corte-parcial-v1/README.md)

Se aplicó el [diseño acotado](../registro-investigacion/replicacion/fase-1-roles/rq04-instancias-sensibilidad-20261227/diseno.md) a doce I existentes y tres complementos documentales. Los [nueve escenarios](../registro-investigacion/replicacion/fase-1-roles/rq04-instancias-sensibilidad-20261227/sensibilidad.csv) y las [retiradas por familia](../registro-investigacion/replicacion/fase-1-roles/rq04-instancias-sensibilidad-20261227/retiros.csv) distinguen el índice local de SRC-0413 del intervalo explícito de SRC-0297 y SRC-0416. El [análisis](../registro-investigacion/replicacion/fase-1-roles/rq04-instancias-sensibilidad-20261227/README.md) deja abiertos el caso de intervalo idéntico, la rectificación y el reingreso. Se conservan las decisiones de selección y F-0001. Continúa la Fase 1 en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), sin inferir saturación.

### 27-12-2026 · Adenda de trazabilidad del [corte parcial v1](corte-parcial-v1/README.md)

César Benjamín · Se reprodujo el [cruce de 218 inclusiones](../registro-investigacion/replicacion/fase-1-roles/e05-rq218-trazas-20261227/README.md) con los [84 insumos de #430](../registro-investigacion/replicacion/fase-1-roles/e05-rq218-trazas-20261227/manifest.json) sobre la base de #431. Se verificó la separación de las otras 60 y 14 inclusiones y se rechazaron 13 mutaciones. Las [60 referencias localizadas](../registro-investigacion/replicacion/fase-1-roles/e05-rq218-trazas-20261227/pasajes.md) corresponden a 54 pares de clave y pregunta en 41 inclusiones. Se preservan versiones y límites sin agregar dictámenes ni inferir saturación. Siguen abiertos [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3).

### 27-12-2026 · RQ-04 · Sensibilidad al contexto y a la unidad contada

César Benjamín · Sobre #432 se verificaron las [cuatro variantes históricas](../registro-investigacion/replicacion/fase-1-roles/rq04-peticiones-432-20261227/variacion.csv) y las retiradas del [panel reciente](../registro-investigacion/replicacion/fase-1-roles/rq04-controles74/contraste.csv), con seis y diez controles negativos respectivamente. El [resultado conjunto](../registro-investigacion/replicacion/fase-1-roles/rq04-contrastes-432-20261227.md) distingue función, asignación y vigencia sin agregar recuentos de familias ni modificar #431, E-05 o F-0001. Siguen abiertos [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3).

### 27-12-2026 · RQ-04 · Sensibilidad de la prueba de vigencia

César Benjamín · Se verificaron dos bloques disjuntos de 66 claves sobre #433, con una reserva por fuente compartida en A. Pasaron once controles negativos en A y diez en B. La [síntesis](../registro-investigacion/replicacion/fase-1-roles/rq04-vigencia-433-20261227.md) mantiene separadas las variantes de ejercicio y tenencia y la reserva de identidad de W7138911676. Continúan abiertos [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) sin modificar E-05 ni F-0001.


### 27-12-2026 UTC · E-05 · Cotejo textual de JaCaMo+ AAMAS 2015

La segunda lectura confirmó los bytes del PDF aportado (577.404 bytes; SHA-256 `7b096a3a77e1c5bfdc3187f97551a69d88493b37d64a0236f5a87214da17f6a5`). W2268617385 pasa a I parcial de etapa 2 y mantiene P en etapa 1. El texto relaciona la ejecución de un rol con poderes sociales y con compromisos dirigidos; no define identidad persistente de la asignación Party–Role, continuidad, autoridad jurídica, mandato o ejercicio real. W2250713304 conserva D; W7124158316 conserva P sin traslado de DOI ni dictamen; El original no se publica por falta de licencia de redistribución acreditada. El piloto queda en 875 filas y 293 I, la cohorte fija en 798/2.346 y 1.548 P/A, y el catálogo en 403 fuentes. No hay cambio de citas ni declaración de saturación. [Expediente y verificador](replicacion/fase-1-roles/e05-jacamo-plus-texto-20261227/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

### 28-12-2026 UTC · E-05 · Custodia de W3013986085

César Benjamín · Recuperé por Library el paquete ya conservado de arXiv 2003.13806v3 (ZIP 240.513 B; SHA-256 `8a2e089e67b5c26b2138f35c3f9c98ccfcee50100d05d81c2e736eba70fd11b2`); verifiqué PDF de 18 páginas (267.330 B; SHA-256 `296808c80e134149d73d36751fc162954ebf5cee9378f4aea643be800954ba70`) y el sidecar de atribución. La ficha versionada oficial enlaza CC BY 4.0 para v3. Se preserva el PDF sin cambios en `ref/pub/` con atribución; la licencia no se extiende al capítulo Springer ni afirma equivalencia editorial. El cotejo científico existente queda intacto: I parcial comparativa no independiente, sin identidad persistente, autoridad o ejecución acreditadas. [Expediente](replicacion/fase-1-roles/e05-w301-custodia-arxiv-v3-20261228/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
### 28-12-2026 UTC · PR-10 / #29 · Ensayo discriminante OFBiz C1/C2 · PR #462
César Benjamín · Se preserva el ensayo ya ejecutado, sin repetir llamadas ni modificar fixture o volúmenes. C1: una actualización ordinaria cambió `thruDate` manteniendo el `fromDate` original; el servicio específico posterior con `fromDate=2025-01-05` dejó dos filas con inicios `2025-01-05` y `2025-01-10`, ambas con fin `2025-02-15`. Las fechas eran históricas respecto del reloj del runtime y el resultado se limita a estas llamadas; no establece una regla general sobre claves primarias. C2: con los mismos P/O/R y tipo, dos intervalos disjuntos dieron 1/0/1 y uno continuo 1/1/1 en los mismos puntos; las lecturas después del reinicio coincidieron. Las identidades y relaciones son sintéticas, sin asignación real observada. El registro del 26-XII sobre aprovisionamiento bloqueado se conserva como antecedente histórico y no se reescribió. El expediente y sus trazas no se volvieron a ejecutar; la cobertura integrada permanece 0/6, sin cambio E-05 y con #29 abierto. [Expediente](replicacion/29-ofbiz-c1c2-discriminante-20261228/README.md) · [PR #462, pendiente de revisión exacta](https://github.com/xiidigital/PartyRole-Spec/pull/462) · [coordinación de #76, comentario 8147798927](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8147798927).
### 28-12-2026 UTC · [#119](https://github.com/xiidigital/PartyRole-Spec/issues/119) · Esquemas vLEI
Se contrastaron estáticamente tres JSON Schema v1.0.0 del commit fijado de GLEIF-IT/vLEI-schema y su LICENSE Apache-2.0. Coincidieron sus SHA de blob Git y SHA-256; el verificador Draft 7 aceptó cuatro instancias sintéticas y rechazó dos controles negativos. La autorización representada es para emitir ECR, no un mandato de acto; `dt` es emisión y no fecha efectiva de adscripción. No se validaron credenciales criptográficas ni se ejecutaron productos. El complemento no altera comparadores, E-05 o matrices H-11; revisión exacta pendiente. [Expediente](replicacion/119-contraste-vlei-schemas-20261228/README.md).
Al corregir el P1 de custodia de #463, se trasladaron sin cambios los tres esquemas originales a `ref/pub/SRC-0448`–`SRC-0450`; el expediente mantiene una sola copia de LICENSE. Se actualizan manifiesto, verificador y catálogo de fuentes (430→433), sin cambiar los seis comparadores base, las 36 celdas H-11 ni E-05. La nueva revisión exacta del head corregido queda pendiente.
### 30-12-2026 · E-05 · Lote dirigido sin nuevas consultas
Sobre la base exacta 58914a5579c52c296058e235e3d99fda1e71f4d9 se verificaron por clave literal las 39 identidades de #131, comentarios 8206666652 y 8207152245: todas P, sin fila previa de piloto ni intersección con las 35 gestiones administrativas de #459. La unión con W2288284502 de #468 y las cuatro claves de #469 es de 44 identidades distintas. Se preparan 23 disposiciones y se dejan 16 propuestas de I en P. No se consultaron fuentes externas ni se agregaron originales. El destino de W7124141022 es W2214661414 P; se agrega solo una fila retenida P para satisfacer el enlace directo de D. SRC-S-0358 se mantiene P porque la nueva lectura delimita estructura propia de identidad comunitaria y no satisface claramente E2. No se cambia catálogo, semántica ni saldo. [Expediente y verificador](replicacion/fase-1-roles/e05-lote-23-sin-catalogo-20261230/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
