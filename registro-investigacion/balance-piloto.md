# Balance del piloto del 2026-12-12

[PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Protocolo](../01-protocolo-investigacion/protocolo-investigacion.md) · [Consultas](bitacora-busquedas.csv) · [Fuentes](../02-bibliografia/fuentes.csv)

## Auditoría de las doce A activas (2026-12-26)

Sobre la base integrada f2e7396f408e0b21a9d317415b1c2c944e007bcf, la segunda lectura de la copia exacta de Trubina resuelve el acceso documental y sustenta un contraste parcial: P/A pasa a P/I, con localizador pp. 112–114. No se cambia etapa 1. Las otras once filas conservan A por falta del texto exacto o por falta de cotejo de la manifestación indicada. El candidato mantiene las 727 filas del piloto y, si se integra, cambia el saldo histórico de 675/2.346 a 676/2.346; 1.671 a 1.670 pendientes; 197 a 198 I y 12 a 11 A. El detalle y control reproducible están en la [auditoría de A activas](replicacion/fase-1-roles/auditoria-12-a-activas-20261226/README.md). El corte de recibos 178/197 no se modifica en este registro previo a la integración; no se infiere un recibo para W4405285128.

| Procedencia | Unidades registradas | Decisión | Alcance |
|---|---:|---|---|
| S-0001 a S-0003 | 3 obras semilla | 3 pasan por título, 0 excluidas, 3 esperan texto | [Piloto](piloto.csv), SRC-0001 a SRC-0003 |
| S-0004 | 2 guías | SRC-0004 leída en texto completo; SRC-0005 en resumen, texto pendiente | Apoyo metodológico; cotejo en la sección de guías |
| S-0007 a S-0011 | 6 documentos principales de 5 fuentes | 5 lecturas focalizadas | SRC-0006 a SRC-0010, selección dirigida |
| S-0005, S-0006 y S-0012 a S-0015 | Cantidad desconocida | Sin respuesta de los índices | Los reintentos no añaden registros |
| S-0016 (OpenAlex) | 100 de 31 552 declarados | Primera página clasificada por título; diez primeros con decisión registrada | [Exportación](exportaciones/2026-12-12-openalex-social-roles-ontology-pagina-1.csv), [piloto](piloto.csv) |
| S-0017 (Crossref) | 100 de 3 501 970 declarados | Primera página clasificada por título, procedencia separada | [Exportación](exportaciones/2026-12-12-crossref-social-roles-ontology-pagina-1.csv) |

Las diez fuentes catalogadas tienen identificadores distintos. Los dos documentos de Popolo describen una misma edición. Las licencias y los avisos legales se excluyen del recuento documental. La búsqueda exploratoria inicial carece de exportaciones completas. Por ello no se puede calcular su tasa de exclusión ni estimar la prevalencia de las características observadas.

<a id="seguimiento-pr-02"></a>

## Reanudación

[Incidencia PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Fila del índice](../incidencias/indice.md#pr-02) · [Estado](../STATUS.md#pr-02)

El proxy rechazó la conexión a ambos índices antes de recibir resultados (S-0005, S-0006 y S-0012 a S-0015). El 2026-12-12 a las 19:56, hora de México (America/Mexico_City), las consultas literales de [OpenAlex](https://api.openalex.org/works?search=%22social%20roles%22%20ontology&filter=to_publication_date:2026-12-12&per_page=100&cursor=*) y [Crossref](https://api.crossref.org/works?query.bibliographic=%22social%20roles%22%20ontology&filter=until-pub-date:2026-12-12&rows=100&cursor=*) respondieron, con 31 552 y 3 501 967 registros declarados. La ejecución del piloto literal se registra a continuación; la muestra de Crossref se mantiene separada para el contraste.

El [ensayo sintético de selección](ensayo-sintetico/README.md#resultados-esperados-y-observados) contrasta las reglas con entradas ficticias contabilizadas por separado.

## Ejecución del piloto literal (S-0016 y S-0017)

El 2026-12-12 a las 20:34, hora de México, se descargó la primera página completa de cada índice con la consulta literal y el corte 2026-12-12, sin enmendar antes el protocolo. Como desviación instrumental declarada se añadió el parámetro de selección de campos (`select=id,doi,title,publication_year,authorships` en OpenAlex; `select=DOI,title,author,published,score,type` en Crossref) para hacer manejable la exportación: no altera consulta, orden ni totales, lo que se verificó contra la respuesta sin `select` de las 19:56 (mismo total en OpenAlex y mismo primer registro en ambos índices; en Crossref el total declarado pasó de 3 501 967 a 3 501 970 entre ambas lecturas, porque el índice es vivo). Las exportaciones conservan orden, identificador, DOI, título, año, autor inicial y clasificación por título.

**Evidencia.** Clasificación por título solamente (pertinente: el título indica definición, formalización o comparación de roles o de identidad/participación de actores; dudoso: mención ambigua; ajeno: otro dominio o «roles» en sentido causal):

| Índice y tramo | Pertinente | Dudoso | Ajeno | Precisión por título (pertinente) |
|---|---:|---:|---:|---:|
| OpenAlex 1–10 | 7 | 2 | 1 | 70 % |
| OpenAlex 11–50 | 22 | 11 | 7 | 55 % |
| OpenAlex 51–100 | 7 | 22 | 21 | 14 % |
| OpenAlex 1–100 | 36 | 35 | 29 | 36 % |
| Crossref 1–10 | 0 | 0 | 10 | 0 % |
| Crossref 11–50 | 0 | 2 | 38 | 0 % |
| Crossref 51–100 | 0 | 4 | 46 | 0 % |
| Crossref 1–100 | 0 | 6 | 94 | 0 % |

**Recuentos.** OpenAlex: 100 recuperados = 0 duplicados internos (sin W-id ni DOI repetidos; 17 registros sin DOI) + 100 únicos. En el lote de decisión de los diez primeros: 10 = 1 duplicado de la semilla SRC-0002 (W7250647378, Masolo 2004) + 9 únicos; 9 únicos = 1 exclusión E1 + 0 exclusiones E2 + 8 pases P, registrados en [piloto.csv](piloto.csv); al finalizar ese primer cribado, los 8 pases esperaban contraste de resumen. Su estado posterior se documenta en la sección de relectura. Crossref: 100 recuperados = 0 duplicados por DOI + 100 únicos (un título repetido con dos DOI, «Five Economic Activities Likely to Dominate the New Millennium», se conserva como dos registros según la regla de agrupar por DOI; 8 registros sin autor inicial). No hay ningún DOI común entre ambas primeras páginas.

**Inferencia.** La ordenación por relevancia de OpenAlex concentra la pertinencia al principio y se degrada con rapidez (70 %, 55 % y 14 % por tramo), de modo que seguir el cursor hasta agotar 31 552 registros no es un cribado viable ni reproducible en la práctica. `query.bibliographic` de Crossref no impone la frase exacta ni los términos: su primera página no contiene ningún título pertinente y no solapa con OpenAlex, por lo que, tal como está formulada, no sirve como contraste. Ambas observaciones fundamentan la enmienda E-05, que rige para la fase 1 y no reclasifica este piloto.

## Resúmenes de los pases y relectura (2026-12-12)

[PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Piloto](piloto.csv)

El 2026-12-12 hacia las 20:50, hora de México, se comprobó la disponibilidad de resumen para los 8 pases del lote de diez. Siete resúmenes se localizaron por vías legítimas (OpenAlex, editorial Springer, repositorio institucional de la Universidad de Luxemburgo) y los siete pasan a texto completo, pendientes de lectura: Trubina (2023, caso límite de identidad y elección de roles; ante duda pasa), Natanson (1966, rol, posición y yo), Loebe (2007, roles abstractos frente a sociales), Boella y van der Torre (2007, dependencia definicional y poderes del rol), Calafiore et al. (2017, roles sociales frente a funcionales de artefactos), Witt (2023, normatividad de roles fundada en posiciones e instituciones; la duda por título queda resuelta) y Asuquo y Usip (2018, ontología implementada de roles de usuarios). Fales (1977, DOI 10.1177/004839317700700202) queda en acceso pendiente (A): OpenAlex, Crossref, la editorial SAGE y PhilPapers no ofrecen resumen accesible; queda pendiente de que Niji entregue el resumen o el texto, sin inventar contenido. Recuento del lote: 10 = 1 duplicado de SRC-0002 + 9 únicos; 9 = 1 E1 + 0 E2 + 8 pases; 8 pases = 0 exclusiones de segunda etapa + 8 pendientes (7 a lectura completa y 1 de acceso) + 0 incluidos. Las decisiones y motivos están en [piloto.csv](piloto.csv).

La relectura de dudosos y de cada décimo ingreso cubrió 61 comprobaciones (35 dudosos de OpenAlex, 6 de Crossref y 10 décimos por página), 56 registros únicos. Es segunda lectura del mismo responsable: mide consistencia intra-revisor y no permite estimar acuerdo entre revisores. Se confirmaron 49 registros y se resolvieron 7 discrepancias: pasan a pertinente OpenAlex 30 («Digital Avatars and the Ruist Ontology of Selfhood», identidad del actor representado), 62 (ontología de la fuerza de vínculos entre actores) y 80 (sistemas multiagente y vínculos organizacionales); pasan a ajeno OpenAlex 47, 87 y 92 (ontología general, ética hegeliana y metaética sin indicación de rol o participación) y Crossref 90 (ontología de un cuestionario). Con la resolución asentada, la clasificación por título de la primera página queda en OpenAlex 39 pertinentes / 29 dudosos / 32 ajenos (precisión 39 %, frente al 36 % de la primera clasificación, que se conserva como registro histórico de S-0016) y Crossref 0 / 5 / 95. El lote de decisión de los diez primeros no cambia.

## Cotejo de guías SRC-0004 y SRC-0005 (2026-12-12)

[PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Registro de fuentes](../02-bibliografia/registro-fuentes.md) · [Enmienda E-06](../01-protocolo-investigacion/enmiendas.md#e-06--cotejo-con-las-guías-sms-y-ajustes-previos-a-la-ampliación-del-cribado)

**Evidencia.** SRC-0004 (Petersen et al., 2008, DOI 10.14236/ewic/EASE2008.8) se leyó en texto completo en su versión abierta de BCS/autor (acceso 2026-12-12, hora de México; pp. 68–77 en las actas, 1–10 en la versión consultada). El registro identifica la obra y la paginación general. Queda pendiente localizar en páginas o secciones precisas los pasajes sobre clasificación, facetas y tratamiento de la calidad. SRC-0005 (DOI 10.1016/j.infsof.2015.03.007) consta consultada por resumen y metadatos. Su texto completo sigue pendiente. El expediente menciona una consulta secundaria sin identificar el documento ni sus pasajes.

**Propuesta metodológica.** E-06 plantea subpreguntas, un libro de códigos, revisión independiente, auditoría de la parada, seguimiento de citas, tratamiento de calidad y reporte. La atribución de esas reglas a una guía concreta queda pendiente de localizadores verificables. Antes de ratificar E-06 se deberá precisar también cómo computar la página de auditoría. Mientras tanto sigue vigente la regla de E-05.

## Lista de reanudación

- [x] Cuando haya acceso a los índices, ejecutar las consultas de la sección [Reanudación](#reanudación). Guardar fecha y hora de México, filtros, orden, identificadores, paginación, exportaciones y totales declarados. Distinguir una respuesta vacía de un fallo. Mantener separadas las procedencias de OpenAlex y Crossref. Cumplido en S-0016 y S-0017.
- [ ] Completar el requisito de diez registros distintos tras el cruce con las semillas. Se examinaron diez entradas de OpenAlex: una duplica SRC-0002 y nueve son nuevas. De estas, una se excluyó y ocho pasaron por título/resumen. Cuatro pases leídos e incluidos el 2026-12-13; Trubina, Natanson y Witt en acceso pendiente, como Fales. Véase [lectura de segunda etapa](../02-bibliografia/pases-piloto.md). La relectura de dudosos y décimos y el contraste por separado con Crossref constan arriba. [Decisiones del lote](piloto.csv).
- [ ] Al disponer de los textos, cotejar SRC-0004 y SRC-0005 y documentar las decisiones sobre SRC-0001–SRC-0003 con pasajes. Mantener A o L mientras subsista el impedimento. Avance: SRC-0004 cotejada en texto completo y enmienda E-06 formulada; falta que Niji entregue el texto completo de SRC-0005 (DOI 10.1016/j.infsof.2015.03.007) para ratificar el cotejo, y las decisiones sobre SRC-0001–SRC-0003 quedaron asentadas con pasajes el 2026-12-13.
- [x] Por lote, conciliar entradas = duplicados + únicos; únicos = exclusiones de primera etapa + pases a texto; pases = exclusiones de segunda etapa + pendientes + incluidos. Contrastar las sumas con los ID y explicar cualquier diferencia antes de ampliar el cribado. Cumplido para el lote de los diez primeros y para ambas primeras páginas en la sección de ejecución.

El piloto literal quedó ejecutado, la enmienda E-05 formulada con su evidencia, los resúmenes contrastados, la relectura asentada y SRC-0004 cotejada con la enmienda E-06 resultante. PR-02 sigue abierta: faltan el texto completo de SRC-0005 para ratificar el cotejo, el resumen o texto de Fales (1977) y los textos de Trubina, Natanson y Witt; los otros 4 pases quedaron leídos e incluidos y SRC-0001–SRC-0003 incluidos con pasajes el 2026-12-13; la fase 0 no se declara cerrada. [Seguimiento de PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2).

## Lectura de segunda etapa (2026-12-13)

[PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Fichas de los pases](../02-bibliografia/pases-piloto.md) · [Decisiones](piloto.csv)

Loebe (2007), Boella y van der Torre (2007, versión de autor), Calafiore et al. (2017) y Asuquo y Usip (2018, caso límite) se leyeron completos y quedan incluidos. Trubina (2023), Natanson (1966) y Witt (2023) quedan en acceso pendiente con impedimentos documentados. SRC-0001 a SRC-0003 quedan incluidas con los pasajes de la lectura dirigida. Recuento de los 8 pases: 0 exclusiones de segunda etapa + 4 pendientes de acceso (incluido Fales) + 4 incluidos.
