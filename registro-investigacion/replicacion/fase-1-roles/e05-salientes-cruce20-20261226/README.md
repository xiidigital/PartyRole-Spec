# Cotejo de nueve W pendientes y once DOI de referencias salientes

**Base exacta:** PartyRole-Spec commit `1bc0efa80c7d75725ad5e12da762ad0cfe541acf` (#363 integrado). La primera pasada utiliza exclusivamente metadatos y bibliografías versionadas. La segunda registra seis gestiones primarias dirigidas; no se amplió el rastreo de índice ni se repitió una ruta.

## Método y alcance

1. Tomé los 23 registros P de `e05-salientes-indexadas-198-20261226/p23-priority.csv` y resté exactamente los 14 IDs de `p23-local-abstract-audit.csv`. Quedan 9 W distintos. El conjunto se mantiene separado de las 150 claves residuales del cruce #361.
2. Para cada W cotejé la clave y el estado con `full-intersection-v2-w1241.csv`, el localizador de inventario y el de disposición que fija `p23-priority.csv`, y busqué ID/DOI exactos en `02-bibliografia/fuentes.csv` y `registro-investigacion/piloto.csv` al mismo commit. No usé títulos aproximados como puentes.
3. Para Telang tomé las 11 filas con DOI en `e05-salientes-rodantes-20261226/enumeracion-rodante.csv`. Comparé DOI normalizado literalmente con las columnas DOI de catálogo/piloto y con los cuatro cotejos archivados del propio CSV (catálogo, inventario 1969, cruce 364 y semántica 1708). Revisé los logs de respuesta/ruta indicados abajo; no abrí las rutas.

## Los 9 W P fuera de la auditoría de 14 abstracts

Todos tienen una coincidencia W exacta, una aparición indexada cada uno, pertenencia `IN_FROZEN_2346` y estado P en el cruce v2. Ninguno tuvo enlace directo en `fuentes.csv` ni fila W directa en `piloto.csv`. Los dos claves canónicas SRC que sí aparecen abajo vienen del enlace explícito de disposición; no son nuevos dictámenes del piloto.

| W | DOI archivado | Fuente I que lo referencia; apariciones | Locator histórico exacto | Clave canónica / reserva |
|---|---|---|---|---|
| W1542600392 | `10.1007/978-3-642-14843-9_8` | W3129065358; 1 | inventario `cribado-1467.csv:67`; disposición `fila_csv=58` | W1542600392; `impedimento_literal_registrado`, conservar impedimento y no reintentar ruta |
| W1549434660 | `10.1007/978-3-642-00899-3_6` | W2398186315; 1 | `cribado-1467.csv:70`; disposición `fila_csv=61` | W1549434660; impedimento archivado, no reintentar ruta |
| W1978812883 | `10.5840/philtopics19952324` | SRC-S-1070; 1 | disposición `fila_csv=1912` | SRC-S-1120; sin resumen asignable; no hay fila exacta en piloto |
| W1986158028 | `10.1016/j.engappai.2011.02.003` | W3129065358; 1 | `cribado-1467.csv:165`; disposición `fila_csv=146` | W1986158028; impedimento archivado, no reintentar ruta |
| W2008710717 | `10.1007/s10115-010-0349-1` | W3129065358; 1 | `cribado-1467.csv:190`; disposición `fila_csv=170` | W2008710717; impedimento archivado, no reintentar ruta |
| W2009390327 | `10.1007/s11186-008-9068-y` | W4405775388; 1 | disposición `fila_csv=1899` | SRC-S-1106; sin resumen asignable. Ya existe localizador de abstract Springer en el inventario; no propongo ruta nueva |
| W229104840 | `10.1007/978-3-319-13191-7_1` | W2256641276; 1 | `cribado-1467.csv:430`; disposición `fila_csv=389` | W229104840; P, sin resumen asignable ni impedimento registrado; posible DOI resolver indicado abajo |
| W2406101076 | — | W2256641276; 1 | `cribado-1467.csv:480`; disposición `fila_csv=435` | W2406101076; P sin resumen; no DOI y no ruta primaria exacta identificada |
| W2492414288 | `10.4018/978-1-60566-256-5.ch002` | W2398186315; 1 | `cribado-1467.csv:508`; disposición `fila_csv=460` | W2492414288; impedimento archivado, no reintentar ruta |

## Los 11 DOI literales de SRC-0179/Telang

Los 11 son apariciones bibliográficas distintas del mismo origen `SRC-0179`; localizadores JATS `pone.0141202.refNNN`. En el paquete rodante, los cuatro campos de coincidencia DOI están vacíos para todos; el cotejo exacto independiente con catálogo y piloto tampoco produjo coincidencias. Una referencia no acredita cita en el cuerpo, identidad de un W, selección ni inclusión.

| DOI literal (normalizado) | Locator exacto | Descripción bibliográfica breve | Resultado de cruce |
|---|---|---|---|
| `10.1016/j.datak.2006.04.007` | `pone.0141202.ref001` | Procesos de atención sanitaria | Sin enlace DOI exacto en fuentes, inventario, cruce 364, semántica 1708 ni piloto |
| `10.1109/tsc.2011.4` | `pone.0141202.ref005` | Modelos de negocio interorganizacionales, enfoque orientado a agentes | Sin enlace exacto |
| `10.1109/mic.2013.86` | `pone.0141202.ref010` | Compromisos en participación de servicios | Sin enlace exacto |
| `10.1023/a:1008319631231` | `pone.0141202.ref013` | Ontología de compromisos en sistemas multiagente | Sin enlace exacto |
| `10.1016/j.jbi.2009.11.006` | `pone.0141202.ref023` | Guías clínicas y errores médicos | Sin enlace exacto |
| `10.1109/mc.2009.347` | `pone.0141202.ref024` | Arquitectura orientada a servicios basada en compromisos | Sin enlace exacto |
| `10.1016/j.artmed.2011.08.005` | `pone.0141202.ref025` | Trabajo colaborativo en equipos sanitarios | Sin enlace exacto |
| `10.4018/jehmc.2010040103` | `pone.0141202.ref032` | Interacción entre procesos clínicos concurrentes | Sin enlace exacto |
| `10.1007/s10458-013-9233-1` | `pone.0141202.ref033` | Protocolos de negocio basados en compromisos | Sin enlace exacto |
| `10.1023/b:agnt.0000018806.20944.ef` | `pone.0141202.ref037` | Metodología de desarrollo de software orientada a agentes | Sin enlace exacto |
| `10.1016/j.artmed.2013.03.008` | `pone.0141202.ref040` | Conceptos SNOMED de listas de problemas en EHR | Sin enlace exacto |

## Rutas candidatas en el corte previo a la gestión dirigida

Al comparar los DOI con `attempts.jsonl`, `response-ledger.csv`, `transport-calls.csv` y los archivos locales de ruta/acceso/gestiones, no encontré solicitudes directas de texto para los DOI siguientes. Esto se limita a los registros versionados examinados; no prueba una ausencia universal fuera de esos registros. No hubo acceso en la primera pasada; los resultados de las aperturas posteriores están al final de esta nota.

| Prioridad | Obra identificada por localizador/DOI | Ruta primaria sugerida | Razón / límite |
|---:|---|---|---|
| Alta | W229104840, PosoMAS, DOI `10.1007/978-3-319-13191-7_1` | `https://doi.org/10.1007/978-3-319-13191-7_1` | P, sin resumen y sin impedimento en su fila; título señala proceso de ingeniería para sistemas abiertos autoorganizados. El registro previo OpenAlex es metadata, no lectura editorial. |
| Alta | SRC-0179 ref. 5, DOI `10.1109/tsc.2011.4` | `https://doi.org/10.1109/tsc.2011.4` | El título identifica modelado interorganizacional orientado a agentes; plausible mecanismo de coordinación entre parties. Solo candidato de lectura, sin decisión. |
| Alta | SRC-0179 ref. 13, DOI `10.1023/a:1008319631231` | `https://doi.org/10.1023/a:1008319631231` | Ontología de compromisos multiagente; posible distinción de compromiso, partes y norma. |
| Alta | SRC-0179 ref. 33, DOI `10.1007/s10458-013-9233-1` | `https://doi.org/10.1007/s10458-013-9233-1` | Protocolos de negocio basados en compromisos; posible mecanismo relacional y temporal. |
| Media-alta | SRC-0179 ref. 10, DOI `10.1109/mic.2013.86` | `https://doi.org/10.1109/mic.2013.86` | Compromisos en interacción de servicios; confirmar si explicita parties y efectos. |
| Media-alta | SRC-0179 ref. 24, DOI `10.1109/mc.2009.347` | `https://doi.org/10.1109/mc.2009.347` | SOA basada en compromisos; verificar mecanismo, no inferir rol por título. |
| Media | SRC-0179 ref. 37, DOI `10.1023/b:agnt.0000018806.20944.ef` | `https://doi.org/10.1023/b:agnt.0000018806.20944.ef` | Metodología orientada a agentes; posible formalización de objetivos/roles, pero el título no prueba representación de parties. |

No propongo ruta para los otros cinco DOI de Telang: sus títulos describen procesos clínicos, trabajo de equipo o registros de salud sin mecanismo parties/roles explícito. Tampoco propongo ruta nueva para W1542600392, W1549434660, W1986158028, W2008710717 ni W2492414288: el expediente registra “no reintentar ruta”. Para W1978812883 y W2009390327 ya hay localizadors archivados; para W2406101076 falta DOI/ruta exacta. Las siete rutas fueron propuestas de revisión en la primera pasada; seis se abrieron una vez posteriormente y W229104840 se descartó como ruta por insuficiencia del requisito previo, sin adjudicar la obra. Véase el resultado de la segunda pasada.

## Fuentes exactas y reproducción

Todos los insumos corresponden al commit `1bc0efa80c7d75725ad5e12da762ad0cfe541acf`:

- `e05-salientes-indexadas-198-20261226/p23-priority.csv`, blob `0cd624586fa5be380c6910d50aa8eeb5033c18dc`.
- `e05-salientes-indexadas-198-20261226/p23-local-abstract-audit.csv`, blob `5bc4e572fc8aa583aadb2da5ab5beb4960ef8d2f`.
- `e05-salientes-indexadas-198-20261226/full-intersection-v2-w1241.csv`, blob `6dee9d0391c9b9c4e3cd305616b1942b7e8c54b3`.
- `e05-salientes-rodantes-20261226/enumeracion-rodante.csv`, blob `3aea8a39457155528dd375eafae0154715132b1a`.
- `e05-salientes-rodantes-20261226/enlaces-catalogo-cotejados.csv`, blob `097fd88d7d655db5a96de0e7a924e04a524964fb`.
- `02-bibliografia/fuentes.csv`, blob `5e1935689e6f4aacbee51956f0818a9514056ee4`; `registro-investigacion/piloto.csv`, blob `0a8f57e5dd9e8509c17281490faf5d7c713ad2d2`.

La reproducción es un cruce exacto por W/DOI y aliases explícitos de los archivos nombrados, sin inferencia por título, acceso de texto o expansión del universo. La versión rodante es una bibliografía impresa; las listas `referenced_works` del índice son evidencia de índice, no bibliografía impresa.

## Revisión dirigida de las siete rutas propuestas

Revisé primero la evidencia bibliográfica archivada. No cambié los nueve estados P; W229104840 quedó en ese grupo y su DOI no se abrió. En los seis registros de SRC-0179 que se revisaron, la cadena de fecha de la referencia está concatenada con el mes (por ejemplo, `20127`); se conserva literalmente y no se normaliza como dato editorial confirmado. Las aperturas abajo fueron únicamente los resolutores DOI exactos, una vez por candidato, sin autenticación, seguimiento alternativo ni descarga.

| Candidato | Identidad tal como está en el registro archivado | Relevancia evaluada antes de apertura | Resultado de la única apertura / límite |
|---|---|---|---|
| Telang ref. 5, `10.1109/tsc.2011.4` | Telang PR; Singh MP. “Specifying and Verifying Cross-Organizational Business Models: An Agent-Oriented Approach”. Cadena de fecha `20127`; IEEE Transactions on Services Computing 5(3):305–318. | Mecanismo potencial para representar modelos de negocio entre organizaciones mediante agentes; pertinente para contrastar parties/roles, pero el título no demuestra que modele roles formales. | DOI redirigió a IEEE Xplore, [documento 5710868](https://ieeexplore.ieee.org/document/5710868/). La página exigió verificación antiautomatización; sin resumen ni texto verificable. Ruta cerrada, sin reintento. |
| Telang ref. 10, `10.1109/mic.2013.86` | Telang PR; Kalia AK; Singh MP. “Engineering Service Engagements via Commitments”. Cadena de fecha `20145`; IEEE Internet Computing 18(3):46–54. | Los compromisos pueden formalizar una relación entre participantes de un servicio; falta confirmar si especifica parties, rol, obligación, intervalo o ejercicio. | El resolutor exacto no devolvió una respuesta auditable. Sin estado HTTP verificable ni contenido. No reintenté. |
| Telang ref. 13, `10.1023/a:1008319631231` | Singh MP. “An Ontology for Commitments in Multiagent Systems: Toward a Unification of Normative Concepts”. Cadena `19993`; Artificial Intelligence and Law 7(1):97–113. | Una ontología de compromisos multiagente puede ofrecer una relación formal entre agentes; su transferencia a parties/roles queda por comprobar. | El resolutor exacto no devolvió una respuesta auditable. Sin estado HTTP verificable ni contenido. No reintenté. |
| Telang ref. 24, `10.1109/mc.2009.347` | Singh MP; Chopra AK; Desai N. “Commitment-Based Service-Oriented Architecture”. Cadena `200911`; IEEE Computer 42(11):72–79. | La arquitectura basada en compromisos podría precisar relaciones entre participantes de servicios; no se puede inferir del título si define roles o identidad de las parties. | DOI redirigió a IEEE Xplore, [documento 5331908](https://ieeexplore.ieee.org/document/5331908/). La página exigió verificación antiautomatización; sin resumen ni texto verificable. Ruta cerrada, sin reintento. |
| Telang ref. 33, `10.1007/s10458-013-9233-1` | Baldoni M; Baroglio C; Marengo E; Patti V; Capuzzimati F. “Engineering Commitment-Based Business Protocols with the 2CL Methodology”. Cadena `20147`; JAAMAS 28(4):519–557. | Protocolos empresariales de compromisos son un candidato directo para comparar participantes, estados relacionales y condiciones de ejecución; todavía no prueba modelado de party/role. | El resolutor exacto no devolvió una respuesta auditable. Sin estado HTTP verificable ni contenido. No reintenté. |
| Telang ref. 37, `10.1023/b:agnt.0000018806.20944.ef` | Bresciani P; Perini A; Giorgini P; Giunchiglia F; Mylopoulos J. “Tropos: An Agent-Oriented Software Development Methodology”. Cadena `20045`; JAAMAS 8(3):203–236. | Contextual: la metodología orientada a agentes podría aportar modelos de actores/objetivos/dependencias, pero el título no establece mecanismo de party-role de dominio. Se mantuvo como candidato de lectura por esa posible comparación, no como evidencia directa. | El resolutor exacto no devolvió una respuesta auditable. Sin estado HTTP verificable ni contenido. No reintenté. |
| W229104840, `10.1007/978-3-319-13191-7_1` | Título PosoMAS archivado: “An Extensible, Modular SE Process for Open Self-organising Systems”. La fila prioritaria no conserva autor ni fecha. | No superó el requisito previo: el título sugiere proceso de ingeniería de sistemas multiagente, pero no identifica explícitamente parties, roles o un mecanismo relacional transferible; autor/fecha no pudieron verificarse con los registros acotados consultados. | No abrí el DOI. Se conserva P; no se marca como fallo ni como cero. |

En los seis intentos no se obtuvo texto completo, resumen verificable ni evidencia de licencia/custodia. No descargué ni retuve binarios. En las cuatro aperturas sin respuesta auditable no se atribuye un HTTP 4xx/5xx al editor. Las dos respuestas antiautomatización de IEEE se consideran bloqueos observados y no se vuelven a intentar. Ninguna apertura cambia las disposiciones históricas ni convierte referencias en candidatas incluidas. Las nueve identidades mantienen P; los once DOI no tienen enlace exacto en las anclas cotejadas. No se trata la falta de enlace como exclusión ni como novedad.

## Reproducción local

El [programa de conciliación](conciliar.py) coteja los siete blobs de insumo fijados, los nueve W P y las once referencias por DOI exacto; dos ejecuciones generaron el [CSV](destinos-20.csv) idéntico. El programa no reproduce las aperturas de red, que no se reintentan. Desde el directorio del expediente:

    python conciliar.py --snapshot-dir RUTA_SNAPSHOT_363
    sha256sum -c SHA256SUMS
