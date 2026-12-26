# Cotejo de metamodelo MaaS y gestión de 23 candidatas prioritarias

Seguimiento #131 y #3. Base 370: a2e44b4b56edadbcfa55bd323368cf2820e4ae13. De un lote de 50 resúmenes conservados P (sin decisiones nuevas por mera lectura abstractiva) se priorizaron 23 para texto íntegro. Se cotejaron los W, DOI y punteros de los raw históricos, distinguiendo el estado OA del índice y acceso efectivo a la copia. La matriz disposicion-23.csv registra las 23 claves y razones; no es una nueva ronda temática ni una tabla de exclusiones. Las 23 permanecían sin decisión formal en el piloto de la base; una tiene evidencia íntegra cotejada que permite proponer I parcial.

## W3048956412 / SRC-0323 — I parcial

Catarina Raquel da Silva Ferreira, *Social Simulation of Mobility as a Service in Closed Communities*, tesis de máster integrado en Engenharia Informática e Computação, Universidade do Porto, 23 julio 2020. DOI de obra 10.34626/kn2d-4847 y [handle institucional 10216/128549](https://hdl.handle.net/10216/128549). R6 fila 772 del cribado, estado P. El archivo exacto de OpenAlex archivado OPENALEX-ID-08.json (blob 1c3efe8e8e0b9a4460ae69bb037199d1577fe652), objeto results[96], registra el DOI y la ruta de PDF de la institución, etiquetada submittedVersion. La copia recibida HTTP200 desde la ruta primaria [repositorio de U Porto](https://repositorio-aberto.up.pt/bitstream/10216/128549/2/412409.pdf) tiene portada coincidente en título, autor, fecha y tipo de tesis: 205 páginas físicas, 10.264.671 bytes, SHA-256 743a9f84fb43f538eb4da390d624a82723938537915d3d09e71099e51838b38d.

El DOI no aparece impreso en el PDF; el [registro oficial de DataCite](https://api.datacite.org/dois/10.34626/kn2d-4847), HTTP200, coincide en título, autora, fecha 2020-07-23, tipo master thesis y el mismo handle que identifica la ubicación de la copia archivada. La resolución del DOI había entregado redirección hacia ítem institucional y expiró sin bytes de ficha; no se repitió esa ruta. El registro DataCite es corroboración de metadatos, no una copia ni comparación byte a byte con otra manifestación. La licencia de redistribución no consta expresamente (other-oa de índice y rightsList sin valores en DataCite); original íntegro preservado privadamente.

Cotejo independiente sobre la copia y verificación de los localizadores conceptuales:

- §2.1.5.1 p.10 impresa (PDF 32), fig. 2.2 y §2.1.6 pp.12–15 (PDF 34–37), figs.2.4–2.6: los roles de operación e integración de MaaS son diferenciados; los tipos de actores que los ocupan varían con el escenario organizativo y un participante puede reunir ambos o separarlos. Las figuras son adaptaciones de literatura previa, no se atribuye invención.
- §3.1 p.27 (PDF 49) y §3.2 pp.28–31 (PDF 50–53): fig.3.1 p.29 (PDF 51), metamodelo de partes participantes y relaciones; tabla 3.1 p.30 (PDF 52), funciones diferenciadas de autoridad de movilidad, operador MaaS, operador de movilidad, viajero y proveedor tecnológico. El contexto de comunidad cerrada acota la función Authority a Community Administrator, no acredita una autoridad legal. Se mencionan relaciones y objetivos y la eventual relación contractual sin formalización jurídica, tabla 3.2 p.31 (PDF 53).
- §3.3 pp.31–32 (PDF 53–54): el comportamiento de agentes simulados relativa a movilidad no prueba identidad individual, ejercicio real ni facultades jurídicas. Se distingue representación conceptual de realización.

I parcial RQ-03–RQ-06 por metamodelo explícito de participantes, roles funcionales, relaciones y asignación dependiente de contexto en MaaS. No se presume personalidad jurídica, titularidad, mandato, vigencia definida o autoridad normativa; no se reconstruye el modelo publicado ni se afirma que formalice toda la semántica de instancias de rol. Se mantiene P en etapa 1. Esta clave pertenece al corte histórico fijo; se propone I de etapa 2 sin duplicar ni añadir otras identidades.

## Estado de las otras gestiones

De las 23 priorizadas, 18 tienen señal de índice cerrado y sin ruta OA de texto completo inequívoca, una ruta OA sin versión/URL PDF acreditada (W2159718782) y un intento previo IEEE HTTP202 (W2065325215). No se convierten indicios de acceso en exclusión. De las tres rutas candidatas de repositorio sin intento previo registrado:

- W2041445599, DOI 10.1145/544862.544876: URL de UNU registrada como submittedVersion, HTTP202 sin bytes; no se repite ni se infiere inexistencia del texto.
- W2765905913, DOI 10.1109/isap.2017.8071411: la ficha institucional registrada por handle devuelve HTTP200 sin enlace explícito a PDF en la respuesta; la ubicación adicional Zenodo, ya registrada como versión de autor, responde HTTP403. No se repite ni elude la denegación.
- W3048956412: PDF exacto recuperado y cotejado como se documenta arriba, con DOI verificado como identificador de obra, no DOI impreso. La gestión de acceso sí concluye con texto.

rutas-reales.csv registra las respuestas efectivamente observadas, incluso ficha y registro DOI. No son seis nuevas obras. Se registran notas de cierre de gestión, no una recategorización automática ADMIN ni una exclusión científica. Las otras 22 P siguen sin decisión definitiva.

## Salientes impresas y reproducción

La bibliografía de la tesis contiene 91 entradas de claves autor/año, pp.177–183 impresas (PDF 199–205); el listado conserva clave, ordinal y página, no texto del cuerpo. No equivale a 91 obras nuevas ni sustituye la resolución de identidad de cada referencia o los recibos propios entrantes.

El control verificar.py usa la base #370 (checkout) y los archivos candidatos, verifica anclas de raw, inventario, prefijos y correspondencias de las 23 identidades y las 91 referencias. Opcionalmente recibe directorio de custodia privada para comprobar hash de la copia. El extractor de referencias recibe el PDF autorizado local y no consulta red. Se conservan los hashes de las respuestas observadas sin republicar raw completos, datos personales o binarios. Fase 1 continúa abierta.
