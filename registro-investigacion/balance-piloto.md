# Balance del piloto del 2026-12-12

[PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Protocolo](../01-protocolo-investigacion/protocolo-investigacion.md) · [Consultas](bitacora-busquedas.csv) · [Fuentes](../02-bibliografia/fuentes.csv)

| Procedencia | Unidades registradas | Decisión | Alcance |
|---|---:|---|---|
| S-0001 a S-0003 | 3 obras semilla | 3 pasan por título, 0 excluidas, 3 esperan texto | [Piloto](piloto.csv), SRC-0001 a SRC-0003 |
| S-0004 | 2 guías | Lectura completa pendiente | SRC-0004 y SRC-0005, apoyo metodológico |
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

**Recuentos.** OpenAlex: 100 recuperados = 0 duplicados internos (sin W-id ni DOI repetidos; 17 registros sin DOI) + 100 únicos. En el lote de decisión de los diez primeros: 10 = 1 duplicado de la semilla SRC-0002 (W7250647378, Masolo 2004) + 9 únicos; 9 únicos = 1 exclusión E1 + 0 exclusiones E2 + 8 pases P, registrados en [piloto.csv](piloto.csv); los 8 pases quedan pendientes de contraste de resumen, sin incluidos ni exclusiones de segunda etapa todavía. Crossref: 100 recuperados = 0 duplicados por DOI + 100 únicos (un título repetido con dos DOI, «Five Economic Activities Likely to Dominate the New Millennium», se conserva como dos registros según la regla de agrupar por DOI; 8 registros sin autor inicial). No hay ningún DOI común entre ambas primeras páginas.

**Inferencia.** La ordenación por relevancia de OpenAlex concentra la pertinencia al principio y se degrada con rapidez (70 %, 55 % y 14 % por tramo), de modo que seguir el cursor hasta agotar 31 552 registros no es un cribado viable ni reproducible en la práctica. `query.bibliographic` de Crossref no impone la frase exacta ni los términos: su primera página no contiene ningún título pertinente y no solapa con OpenAlex, por lo que, tal como está formulada, no sirve como contraste. Ambas observaciones fundamentan la enmienda E05, que rige para la fase 1 y no reclasifica este piloto.

## Lista de reanudación

- [x] Cuando haya acceso a los índices, ejecutar las consultas de la sección [Reanudación](#reanudación). Guardar fecha y hora de México, filtros, orden, identificadores, paginación, exportaciones y totales declarados. Distinguir una respuesta vacía de un fallo. Mantener separadas las procedencias de OpenAlex y Crossref. Cumplido en S-0016 y S-0017.
- [ ] Con las exportaciones, aplicar la [regla de registro](../01-protocolo-investigacion/protocolo-investigacion.md#registro-de-decisiones). Conservar versiones con diferencias conceptuales. Revisar los diez primeros distintos de OpenAlex y contrastar por separado con Crossref. Releer dudosos y cada décimo ingreso. Avance: decisiones de primera etapa de los diez primeros y clasificación por título de ambas páginas registradas; falta la relectura de dudosos y de cada décimo ingreso, y el contraste de resúmenes de los 8 pases.
- [ ] Al disponer de los textos, cotejar SRC-0004 y SRC-0005 y documentar las decisiones sobre SRC-0001–SRC-0003 con pasajes. Mantener A o L mientras subsista el impedimento.
- [x] Por lote, conciliar entradas = duplicados + únicos; únicos = exclusiones de primera etapa + pases a texto; pases = exclusiones de segunda etapa + pendientes + incluidos. Contrastar las sumas con los ID y explicar cualquier diferencia antes de ampliar el cribado. Cumplido para el lote de los diez primeros y para ambas primeras páginas en la sección de ejecución.

El piloto literal quedó ejecutado y la enmienda de recuperación E05 formulada con su evidencia. PR-02 sigue abierta: faltan el cotejo de las guías SRC-0004 y SRC-0005, la relectura de dudosos y de cada décimo ingreso, y el contraste de resúmenes de los pases; la fase 0 no se declara cerrada. [Seguimiento de PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2).
