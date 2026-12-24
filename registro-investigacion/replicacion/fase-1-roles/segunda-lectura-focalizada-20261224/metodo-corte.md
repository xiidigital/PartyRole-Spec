# Saldo exacto E-05 y manifiesto de la segunda lectura dirigida, 24 diciembre 2026

Main fijo: `cb759df86ea12f172f0e5a98a613a3cdf401182c`. Solo se leyeron blobs versionados del repositorio autorizado xiidigital/PartyRole-Spec. No se abrieron URL editoriales ni externas, no se usó Scopus, no se hicieron descargas nuevas ni cambios en Git. No se modifica piloto ni se presume decisión definitiva. El verificador del paquete comprueba los bytes de los diez JSON completos; la primera conciliación de identidades se documenta con su método y conteos.

## Balance reproducido

Blob piloto `3a7ad77ecd838da95968882bbf6f720ede76823f`: 517 identidades distintas, 83 I, 411 E1, 7 E2, 3 D y 13 A. Las 377 identidades históricas y 1969 del inventario (blob Git `f281d75879a8c94e7334468c3f952f7e4f6a0953`) son disjuntas. La intersección del inventario y el piloto vigente es exactamente 140 (130 E1 y 10 I), coincide con las 140 filas posteriores al prefijo de 377. Por tanto: 504 definitivas; 1829 identidades fuera del piloto + 13 A dentro = 1842 pendientes de 2346. No es porcentaje global de fase 1.

Las 1829 fuera del instrumento son 1570 P de campaña (1050 con resumen exacto asignable; 504 sin resumen; 13 solo DOI en locations; 3 faltantes), 181 resumen/pasaje previamente registrado, 24 resúmenes exactos previamente evaluados, 5 R6 resumen antes evaluado, 6 R6 sin resumen, 41 D insuficiencia preservadas y 2 impedimentos distintos (403 sin reintentar, fecha de publicación pendiente). El CSV `campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv` blob `7999906fc1e023f3b74896f4283880a66cc30673` contiene 1708 claves distintas, todas y solo las 1708 en plan de consultas, con motivo y base de evidencia; no hay fila de la campaña sin cribado inicial. Intersección de campaña con piloto: 125 E1 semánticas, 5 E1 posteriores, 8 I de los P; otras dos I del inventario fueron de las 13 consultas previas. La adenda #266 conserva 192 dictámenes y los 5 E1, no se repite.

## Método: unión de cortes dedicados dentro de los 1050

Partimos de 1050 filas de `adjudicacion-semantica-1708.csv` con decision_semantica=P, resumen_asignable_a_edicion=si e identidad ausente del piloto de 517. Normalizamos claves de identidad/grupo SRC/SRC-S, ID OpenAlex solicitado y devuelto (retirar prefijo openalex.org/works/), DOI esperado y DOI primario confirmado (minúsculas sin https://doi.org/ o doi:), sin hacer uniones por título semejante ni por los DOI de ubicación. Se excluyó conservadoramente cualquier fila que coincidiera por cualquiera de estas claves exactas con cualquier corte dedicado. Conteos por conjunto (no sumar, porque se intersectan):

- `consolidado-907-propuestas-20261222/adjudicacion-final.csv`: 205; `salientes-43-nuevas-20261222/piloto-propuesto-326.csv`: 0; 210 definitivas del 907 ya están en el piloto.
- `e05-segunda-lectura-adjudicada-20261222/adjudicacion-segunda-lectura.csv` 1131: 205; `reevaluacion-501-ajeno.csv`: 68; `reevaluacion-560-d.csv`: 130; `resumenes-json-exactos-e05-20261222/resumenes-json-exactos.csv`: 0; `adjudicacion-r4-p-20261222.csv` 35: 0.
- `cribado-r6-local-20261222/propuestas-iniciales-145.csv`: 51; `revision-titular-76.csv`: 9.
- Campaña `propuestas-e1-320-reconciliacion.csv`: 215 por coincidencia exacta de clave/DOI; `propuestas-e1-88-extra-27.csv`: 5; `prioridades-tecnicas-274-revision.csv`: 205; unión `prioridades-tecnicas-top20.csv` + `prioridades-tecnicas-nuevas-20.csv` (40 únicas: 34 en 274 y 6 fuera): 30.
- Inventario residual 91/181: 0; `formalizacion-r6-51-e1-etapa1-20261223/consultas-dirigidas-openalex-13-20261223/dictamenes-e05-13.csv`: 0.
- `adenda-seleccion-y-recibos-20261224/dictamenes.csv` 192: 187; `seis-prioridades.csv`: 5. IDs W mencionados en bloques prioritarios posteriores de #131 (comentarios 8019215096, 8019663622, 8020637738, 8014239637 y 8014506767): 11.
- Catálogo `02-bibliografia/fuentes.csv` 178: 0 adicionales. Piloto vigente excluido primero por identidad; 0 adicional por ID/DOI explícitos en los conjuntos cotejados.

La unión de las coincidencias excluye 691 registros de los 1050; queda corte disjunto de 359 P con resumen exacto, todos cribados semánticamente en #254, pero sin formar parte de los cortes dedicados anteriores. Cero identidades repetidas ni colisiones en las claves ID OpenAlex esperado/devuelto o DOI esperado/primario; 359 huellas de resumen, 88 sin DOI.

Este corte se divide así: 183 P con mecanismo plausible (59 modelo-agentes-organizacion-o-relacion, 80 P_E05_PLAUSIBLE_LECTURA_PRIORITARIA, 35 mecanismo_agente_posible_requiere_texto, 2 relacion_actor_organizacion_posible_requiere_texto, 6 P_mecanismo_especifico_requiere_texto, 1 mecanismo_central_explicito_alta_prioridad), **no reabrir ese grupo por abstract**. Los 176 restantes admiten posible segunda lectura por objeto explícitamente ajeno, sin inferir que todos sean resolubles; ante duda se conservan P.

## Grupos del único pase acotado

- A: 72 aplicación con roles funcionales para contraste. dictamenes-176.csv, cohorte A
- B: 52 objeto identificado y duda concreta. dictamenes-176.csv, cohorte B
- C: 52 objeto/mecanismo no resuelto (48 resumen_no_resuelve_objeto_o_mecanismo + 4 objeto-no-resuelto). dictamenes-176.csv, cohorte C

Son grupos disjuntos entre sí y con los 691 retirados por coincidencia exacta. No repetir ni reclasificar por ausencia de resumen, disciplina, palabras aisladas, acceso o publicación. E1 etapa 1 únicamente si el resumen asignable describe inequívocamente objeto y contribución fuera de temática; ante duda pasa P a texto según criterio vigente. No E2/I desde abstract; no E1 automática por actas/volumen ni reabrir los 183 plausibles. Propuestas no son piloto. El análisis debe preservar los motivos previos y aportar razón específica nueva, verificable, no solo una reformulación genérica.

## Localización y validación de originales

Los 176 fueron reconstruidos de sus diez JSON versionados; para cada W hubo exactamente un resultado, puntero `$.results[n].abstract_inverted_index`, donde n = índice 0-based guardado en las tablas. Reconstituyendo los tokens por posición en cada índice, concatenados por un espacio, obtuve exactamente los resúmenes del CSV; recalculé y comparé SHA-256 UTF-8 de los 176, 176/176 coincidencias. La columna SHA de respuesta se toma del manifiesto previo; no afirmo haber recalculado los hashes completos de los JSON. Verifiqué el blob Git de cada JSON cargado. Las rutas son relativas a registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/ y main exacto.
- responses/raw/OPENALEX-ID-01.json: blob Git 09e5aaeea553c791a7ecdc58cdb6b749ed0e95c2; SHA-256 de respuesta en registro c1f04c79e9740f6c9488b2026065cc6084c98af73ee73b0a7eab58e0a4f8b365; 2 registros del corte.
- responses/raw/OPENALEX-ID-02.json: blob Git 161cdc16d89111c79c748824ad04370cf1b8a5ae; SHA-256 de respuesta en registro d43b5f081f4c5f3d8948704efcb27af696a1a1577d7c0a2f817e49c01bf72be8; 2 registros del corte.
- responses/raw/OPENALEX-ID-08.json: blob Git 1c3efe8e8e0b9a4460ae69bb037199d1577fe652; SHA-256 de respuesta en registro 459f52c472725b518626b9d48d0defece07ca85eea3a439e837fe74d707f78fb; 8 registros del corte.
- responses/raw/OPENALEX-ID-09.json: blob Git fb005803ca5c3a076736b64c304b560116032034; SHA-256 de respuesta en registro ed952541711d2578ebcfdc9f43e38abb952186c33894b1886dbcb0b4259239b4; 13 registros del corte.
- responses/raw/OPENALEX-ID-10.json: blob Git 3e4a7649be6f971a244f0a75607bb720a1772df7; SHA-256 de respuesta en registro a8b30194c5e2902ee5e689a6cc80544c28f3996bc083f284267808e1afecad02; 12 registros del corte.
- responses/raw/OPENALEX-ID-11.json: blob Git 37d71d4bec8e3dd49e3cea3043b446d64027ce29; SHA-256 de respuesta en registro 6d1abe6a7e43c83caa0861a92ef6e1ba23c89b61f682999cb75c03c8797656e3; 15 registros del corte.
- responses/raw/OPENALEX-ID-12.json: blob Git 6331017f361dc9966204c2c1ef785ade9fe1b5f2; SHA-256 de respuesta en registro 7caf707c82b09c61597299d19793be9c1c30543190c869efcb35845dd4703c77; 47 registros del corte.
- responses/raw/OPENALEX-ID-13.json: blob Git 9b8bb38eef56596a8268aab05495d6acd711f856; SHA-256 de respuesta en registro 2ae7f18e67d10dae046b6c3d0ef8a2038cfed555925943f3bb4e366c7da34917; 37 registros del corte.
- responses/raw/OPENALEX-ID-14.json: blob Git b20dc4d4442ca44d0f4ff8df12d1a615400d4f68; SHA-256 de respuesta en registro 01b297e905c343f0ba4f527e67bf7b86b081248ab8d7e959204c35e2396a30bd; 39 registros del corte.
- responses/raw/OPENALEX-ID-15.json: blob Git 3c7d97fcec7cad6d52feae5d0df726d443ace1e3; SHA-256 de respuesta en registro 1faf8f9d5b92d19218dba1bebb4f471501af8614e6057b64c9fa84d454088c91; 1 registros del corte.

Los 183 excluidos por mecanismo plausible se registran únicamente por ID, categoría (no volver a cribar):
W100123578 | modelo-agentes-organizacion-o-relacion
W1016663295 | modelo-agentes-organizacion-o-relacion
W101758198 | modelo-agentes-organizacion-o-relacion
W113276989 | modelo-agentes-organizacion-o-relacion
W118380698 | modelo-agentes-organizacion-o-relacion
W133077321 | modelo-agentes-organizacion-o-relacion
W136459803 | modelo-agentes-organizacion-o-relacion
W142322153 | modelo-agentes-organizacion-o-relacion
W1462662782 | modelo-agentes-organizacion-o-relacion
W1491753525 | modelo-agentes-organizacion-o-relacion
W149777310 | modelo-agentes-organizacion-o-relacion
W1504697732 | modelo-agentes-organizacion-o-relacion
W1504759603 | modelo-agentes-organizacion-o-relacion
W151657593 | modelo-agentes-organizacion-o-relacion
W1529883528 | modelo-agentes-organizacion-o-relacion
W1532667613 | modelo-agentes-organizacion-o-relacion
W1536304742 | modelo-agentes-organizacion-o-relacion
W153691119 | modelo-agentes-organizacion-o-relacion
W1547346432 | modelo-agentes-organizacion-o-relacion
W1548826881 | modelo-agentes-organizacion-o-relacion
W1567484702 | modelo-agentes-organizacion-o-relacion
W1577253654 | modelo-agentes-organizacion-o-relacion
W1579334756 | modelo-agentes-organizacion-o-relacion
W1587498047 | modelo-agentes-organizacion-o-relacion
W1596333033 | modelo-agentes-organizacion-o-relacion
W1602306 | modelo-agentes-organizacion-o-relacion
W1605246570 | modelo-agentes-organizacion-o-relacion
W167683769 | modelo-agentes-organizacion-o-relacion
W172095630 | modelo-agentes-organizacion-o-relacion
W1725560551 | modelo-agentes-organizacion-o-relacion
W1758946657 | modelo-agentes-organizacion-o-relacion
W1763547586 | modelo-agentes-organizacion-o-relacion
W180767974 | modelo-agentes-organizacion-o-relacion
W182098287 | modelo-agentes-organizacion-o-relacion
W1850277874 | modelo-agentes-organizacion-o-relacion
W1856215971 | modelo-agentes-organizacion-o-relacion
W1907529801 | modelo-agentes-organizacion-o-relacion
W1911903701 | modelo-agentes-organizacion-o-relacion
W1929665174 | modelo-agentes-organizacion-o-relacion
W1971142667 | modelo-agentes-organizacion-o-relacion
W1972470233 | modelo-agentes-organizacion-o-relacion
W1973599940 | modelo-agentes-organizacion-o-relacion
W1977434981 | modelo-agentes-organizacion-o-relacion
W1979542777 | modelo-agentes-organizacion-o-relacion
W1986004686 | modelo-agentes-organizacion-o-relacion
W1987769722 | modelo-agentes-organizacion-o-relacion
W1989724403 | modelo-agentes-organizacion-o-relacion
W199135338 | modelo-agentes-organizacion-o-relacion
W1992113815 | modelo-agentes-organizacion-o-relacion
W1993498066 | modelo-agentes-organizacion-o-relacion
W1998325934 | modelo-agentes-organizacion-o-relacion
W2001336837 | modelo-agentes-organizacion-o-relacion
W2002016913 | modelo-agentes-organizacion-o-relacion
W2008667303 | modelo-agentes-organizacion-o-relacion
W2010855491 | modelo-agentes-organizacion-o-relacion
W2011290684 | modelo-agentes-organizacion-o-relacion
W2014440494 | modelo-agentes-organizacion-o-relacion
W201563358 | modelo-agentes-organizacion-o-relacion
W2017435659 | modelo-agentes-organizacion-o-relacion
W202553942 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2026935461 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2028757404 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2028849736 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2030129595 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2049922650 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2051023402 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2051036002 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2053762485 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2055846261 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2057800888 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2071644147 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2072628914 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2076478804 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2076701290 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2083177526 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2102018008 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2102351437 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2107144769 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2108986446 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2114513455 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2117419628 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2129021112 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2131590212 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2133901799 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2136511974 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2137937046 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2137996442 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2138677310 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2145548735 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2161284502 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2164670370 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2165885337 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2167196636 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2183829215 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2185517699 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2186065504 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2204362653 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2211931215 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2216910355 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2217881103 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W227217632 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2275210004 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2288666599 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2294035167 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2294310174 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2303689427 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2305485667 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2344925513 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2398235009 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2398661026 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2400648181 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2480608200 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2488833732 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2489092935 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2491173414 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2497874741 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2499237081 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2514588022 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2525347903 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2526422355 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2537127395 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2542132164 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2572491855 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2574801296 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2588328111 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2588414102 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2593975166 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W259864207 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2622723110 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2735569652 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2754151200 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2782411803 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W278280333 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2788664570 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2884811652 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2892520266 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2898603920 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2904427176 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2945450199 | P_E05_PLAUSIBLE_LECTURA_PRIORITARIA
W2948754327 | mecanismo_agente_posible_requiere_texto
W2952245401 | relacion_actor_organizacion_posible_requiere_texto
W2981234900 | mecanismo_agente_posible_requiere_texto
W3008357906 | mecanismo_agente_posible_requiere_texto
W3099129590 | mecanismo_agente_posible_requiere_texto
W3119877651 | mecanismo_agente_posible_requiere_texto
W3120231246 | mecanismo_agente_posible_requiere_texto
W3134765885 | mecanismo_agente_posible_requiere_texto
W3138187926 | mecanismo_agente_posible_requiere_texto
W3155035913 | P_mecanismo_especifico_requiere_texto
W3171954428 | mecanismo_agente_posible_requiere_texto
W3175943338 | P_mecanismo_especifico_requiere_texto
W3183286777 | mecanismo_agente_posible_requiere_texto
W3211445425 | mecanismo_agente_posible_requiere_texto
W3213527005 | mecanismo_agente_posible_requiere_texto
W4200336792 | mecanismo_agente_posible_requiere_texto
W4205526871 | mecanismo_agente_posible_requiere_texto
W4210927892 | mecanismo_agente_posible_requiere_texto
W4214893372 | mecanismo_agente_posible_requiere_texto
W4244210118 | mecanismo_agente_posible_requiere_texto
W4245116098 | mecanismo_agente_posible_requiere_texto
W4292494775 | mecanismo_agente_posible_requiere_texto
W4308578607 | mecanismo_agente_posible_requiere_texto
W4317676816 | P_mecanismo_especifico_requiere_texto
W4324377016 | relacion_actor_organizacion_posible_requiere_texto
W4360845889 | mecanismo_agente_posible_requiere_texto
W4367721858 | mecanismo_agente_posible_requiere_texto
W4386427404 | mecanismo_agente_posible_requiere_texto
W4392493465 | mecanismo_agente_posible_requiere_texto
W4396877447 | mecanismo_agente_posible_requiere_texto
W4403797100 | P_mecanismo_especifico_requiere_texto
W4405709703 | mecanismo_agente_posible_requiere_texto
W4405974156 | mecanismo_agente_posible_requiere_texto
W4407138791 | mecanismo_agente_posible_requiere_texto
W4407139466 | mecanismo_agente_posible_requiere_texto
W4410287455 | mecanismo_agente_posible_requiere_texto
W4410404941 | mecanismo_agente_posible_requiere_texto
W4412959843 | mecanismo_agente_posible_requiere_texto
W4413442015 | P_mecanismo_especifico_requiere_texto
W4414272372 | P_mecanismo_especifico_requiere_texto
W4415180326 | mecanismo_agente_posible_requiere_texto
W4416131323 | mecanismo_agente_posible_requiere_texto
W4417348094 | mecanismo_agente_posible_requiere_texto
W7161224003 | mecanismo_central_explicito_alta_prioridad


## Adenda autorizada al instrumento

Este método conserva el balance histórico de 517 filas y las tres cohortes como corte previo. Tras autorización explícita del titular, la rama candidata incorpora exclusivamente las cuatro E1 propuestas en el CSV de adenda, y preserva 172 P sin añadir filas. El verificador de la rama exige el prefijo histórico exacto y el sufijo de cuatro registros; no reinterpreta el corte ni formaliza una nueva decisión fuera de él.
