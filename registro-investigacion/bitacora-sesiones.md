# Bitácora de sesiones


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

## 2026-12-16 · PR-13: contexto de roles

[#133](https://github.com/xiidigital/PartyRole-Spec/issues/133) · S-0263–S-0265 · [Pasajes y control](../02-bibliografia/roles-contexto-fase-1.md). Textos de Boella/van der Torre y Henriksson et al. leídos de forma dirigida; Plate limitado a resumen y notas editoriales. Se mantuvieron separados tipo elegible, asignación, facultad, ejercicio y posición relacional. Ocho filas sintéticas, cinco controles y dos salidas byte a byte idénticas. No se agregó ningún PDF ni se modificó el cribado histórico.


## 2026-12-16 · Continuación OpenAlex de PR-12 bajo E-05

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · S-0266 · [PR #136](https://github.com/xiidigital/PartyRole-Spec/pull/136) · [consulta, cursor, exportación y decisiones por título](replicacion/fase-1-roles/README.md). Se verificó OPENALEX_API_KEY solo por presencia no vacía y se usó en `Authorization` (sin guardar el valor). El cursor de la página 1 respondió HTTP 200: 100/100, total declarado 270 sin cambio. El borde previo W7222372351 antecede a W4414000528; no se repiten IDs ni DOI con las páginas previas. Cribado manual: 0 pertinentes, 10 dudosos y 90 ajenos; E-05 detuvo la consulta por rendimiento, tras 200 de 270 declarados. No se agotó el corpus ni se repitió Crossref. La réplica local por ID estable coincidió byte a byte.

```mermaid
flowchart LR
  C[Cursor original] --> A[Authorization; HTTP 200]
  A --> P[100 títulos; 0 pertinentes]
  P --> E[Parada E-05]
  E --> L[200/270 recuperados; 70 no recorridos]
```

Siguiente bloque: contrastar compromisos entre partes en la fuente primaria DOI 10.3233/apo-2007-043; sin tocar #3, #8 ni #29.


## 2026-12-16 · PR-14: compromisos sociales y roles de comunicación

[#135](https://github.com/xiidigital/PartyRole-Spec/issues/135) · [PR #137](https://github.com/xiidigital/PartyRole-Spec/pull/137), apilado sobre [PR #136](https://github.com/xiidigital/PartyRole-Spec/pull/136) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · SRC-0175/S-0267 · [ficha y contraste](../02-bibliografia/compromisos-sociales-agentes.md) · [control estructural reproducible](replicacion/pr-14-compromisos/README.md). Crossref respondió HTTP 200 con metadatos DOI 10.3233/apo-2007-043; la ruta editorial consultada devolvió HTTP 403; la copia de autor respondió HTTP 200, 43 páginas, SHA-256 registrado. Su encabezado difiere de los metadatos de la publicación y conserva derechos reservados; no se afirma versión final ni licencia abierta. Lectura dirigida de §§2.1, 4–6. Se distinguen compromiso dirigido debtor–creditor, agente y rol de comunicación situado en sesión. El control estructural conserva dirección y estados del ejemplo de solicitud, rechazo y propuesta recíproca; no ejecuta Role-SL. No se tocaron los alcances de #3, #8 o #29.

```mermaid
flowchart LR
  P[Agentes participantes] --> R[Instancias de rol por sesión]
  R --> C[Compromisos dirigidos]
  C --> D[Debtor y creditor preservados]
  C -. no demuestra .-> A[Autoridad organizativa]
```


## 2026-12-16 · S-0268: cruce DOI de los dudosos OpenAlex p. 1

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · S-0268 · [PR #138](https://github.com/xiidigital/PartyRole-Spec/pull/138) · [datos, decisiones por ID y reproducción offline](replicacion/S-0268-doi-dudosos-openalex-p1/README.md). Se cotejaron 33 filas dudosas de la página 1 por `openalex_id` y 31 DOI exactos: Crossref devolvió 27 HTTP 200 y cuatro HTTP 404; los cuatro se resolvieron con registros alternativos (tres DataCite, uno DOI.org/Japan Link Center). Dos filas carecen de DOI. Disposición adicional: siete prioridades para lectura dirigida, seis fuera del alcance directo de roles de partes, 18 conservan la duda y dos siguen sin cruce. Las 33 filas permanecen `dudoso` en el corte E-05; no se relanzó la búsqueda por cadena ni se continuó la paginación.

```mermaid
flowchart LR
  D[33 dudosos; ID OpenAlex] --> X[31 DOI exactos]
  X --> C[27 Crossref 200]
  X --> A[4 no hallados en Crossref; resueltos en otros registros]
  D --> N[2 sin DOI]
  C --> R[7 priorizar; 6 fuera del alcance directo; 18 conservar]
  A --> R
  N --> R
  R --> E[E-05 histórico intacto]
```


## 2026-12-16 · S-0269: lectura dirigida de contrastes sobre roles sociales

[#140](https://github.com/xiidigital/PartyRole-Spec/pull/140) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · SRC-0176/0177 · [comparación](../02-bibliografia/roles-sociales-contrastes.md) · [traza de DOI, licencias, artefactos y hashes](replicacion/S-0269-lectura-dirigida/README.md). DataCite y Zenodo respondieron HTTP 200 para los DOI originales y sus DOI de versión. OCS OWL v1-002 y PDF descriptivo v1-001 tienen CC BY 4.0. El PDF no da un recuento en el resumen; §1.1 p. 1 dice “700+”, §4.4 p. 3 dice 674 y p. 8 declara 654 OCS + 36 BFO con total 701 (suma 690). El conteo reproducible directo de v1-002 arroja 665 declaraciones `owl:Class` locales; importa BFO, que no se expandió. No se comparan como una misma versión ni se armonizan. Miyata se clasifica como preprint, sin etiqueta de versión, con CC BY 4.0; se leyeron sus pasajes sobre coordinación, fijación y reorganización de roles. Ambos se reservan como contraste, no como prueba de asignación concreta, autoridad o validación empírica. No se reanudó OpenAlex, Crossref, Scopus ni E-05.

```mermaid
flowchart LR
  O[S-0268 candidatos DOI] --> M[Metadatos y licencias HTTP 200]
  M --> A[SRC-0176 OCS OWL v1-002]
  M --> B[SRC-0177 preprint]
  A --> C[Contrastes dirigidos]
  B --> C
  C --> D[Sin prueba de asignación Party–Role]
```

Siguiente bloque: revisión del PR #140 dependiente de #138; en paralelo, resolver el P1 de archivo durable de SRC-0172/0173 indicando un destino persistente autorizado antes de afirmar retención.


## 2026-12-16 · Verificación del recuento OCS y del pendiente P1

La revisión del [PR #140](https://github.com/xiidigital/PartyRole-Spec/pull/140) motivó cotejar nuevamente el PDF descriptivo exacto, DOI 10.5281/zenodo.21351407, v1-001. En lectura visual y extracción de texto del PDF de 11 páginas: el resumen no tiene un recuento; §1.1 p. 1 dice “700+ classes”; §4.4 p. 3 dice “674 classes”; p. 8 declara 654 clases OCS más 36 BFO y lo llama 701. La operación de los sumandos da 690. El conteo separado del RDF/XML v1-002 encontró 665 elementos `owl:Class`, 665 IRI locales únicos, sin expandir el `owl:imports` de BFO. Se añadieron script y resultado reproducibles; por ser versiones diferentes no se usa el conteo de OWL para corregir el PDF. La ficha, matriz, CSV, README, bitácora y descripción de PR se corrigieron antes de responder al hallazgo.

Respondí con estos localizadores y conteos al hilo de revisión de #140. Aunque verifiqué y corregí el hallazgo de cifras, la herramienta rechazó resolver el hilo porque considera pendiente el P1 independiente de archivo durable de SRC-0172/0173; el hilo de recuentos queda abierto y no se intentó otra vía.

La búsqueda de Google Drive por SRC-0172, SRC-0173 y nombre del proyecto no encontró destino para esos documentos; no hay unidades compartidas accesibles. La búsqueda amplia que devolvió un PDF era ajena al proyecto. El repo documenta `ref/priv/` para documentos restringidos proporcionados por el usuario, pero esa carpeta no existe en el checkout examinado y las copias exactas disponibles están en `ref/pub/pdf/` local, sin rastrear ni compartir; no se trasladaron. Los metadatos revisados no dan licencia explícita para SRC-0172 y atribuyen copyright Springer-Verlag 2008 a SRC-0173, sin licencia abierta localizada. La presencia pública de las URL no autoriza conservación adicional por sí misma; no se halló una autorización ni destino a la vez privado, durable y verificable. Se mantiene abierto el P1 de [#139](https://github.com/xiidigital/PartyRole-Spec/pull/139).

El diff actual de #139 no contiene los PDF SRC-0172/0173, pero sí contiene el análisis derivado de su lectura; no lo describo como independiente de esas fuentes. Los avances de #136 (página 2) y #137 (compromisos) no dependen de esos PDF y permanecen presentes, sin borrar #134 ni duplicar la cadena. Si el dueño determina que el P1 bloquea la integración total, se puede preparar una integración parcial independiente y rehacer explícitamente la dependencia de #138/#140; no se hace aquí porque crearía una segunda cadena de integración concurrente.

```mermaid
flowchart LR
  A[#139 conserva notas PR-13 sin binarios] --> B[P1 de SRC-0172/0173 permanece abierto]
  C[#136 página 2] --> D[avance independiente]
  E[#137 compromisos] --> D
  B -. destino autorizado requerido .-> F[archivo durable verificable]
```

Próximo paso: revisión del dueño, conservando #139 → #138 → #140; confirmar si prefiere mantener una sola integración abierta o autorizar una integración parcial de los avances independientes mientras el P1 siga abierto.
