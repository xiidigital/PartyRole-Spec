# Expediente documental: asignación y voto registrado de Raskin

**Seguimiento:** PR-10 · [issue #29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Paquete de avance del PR #169; el material descrito aquí no se archiva localmente.

## Pregunta acotada

¿Qué permite sostener el enlace entre una selección para un comité, una función de liderazgo reportada y una participación registrada en una votación nominal, sin tratar el nombre/cargo como identificador de asignación ni atribuir el acto exclusivamente al cargo?

## Fuentes oficiales y lectura

| Fuente | Procedencia/fecha | Evidencia localizada | Nivel y límites |
|---|---|---|---|
| [H. Res. 15, engrossed in House](https://www.govinfo.gov/content/pkg/BILLS-118hres15eh/html/BILLS-118hres15eh.htm) | GPO/GovInfo; 10-ene-2023; líneas 9–23 | La resolución elige a Raskin para el Committee on Oversight and Accountability. No lo elige *Ranking Member*. | Instrumento primario de elección para el comité. La mención no da un identificador de asignación ni un intervalo de vigencia. |
| [Comunicado de la oficina de Raskin](https://raskin.house.gov/2022/12/rep-jamie-raskin-to-lead-democrats-on-house-oversight-committee) | Oficina oficial del miembro; 22-dic-2022; línea 7 | Reporta que el caucus demócrata lo eligió *Ranking Member* para el 118.º Congreso. | Comunicado institucional del titular; evidencia de lo reportado sobre la selección partidaria. No es H. Res. 15 ni el instrumento de elección de miembros a comités por la Cámara. |
| [Evento organizativo 115267](https://docs.house.gov/Committee/Calendar/ByEvent.aspx?EventID=115267) y [roster adjunto, p. 1](https://docs.house.gov/meetings/GO/GO00/20230131/115267/HMTG-118-GO00-20230131-SD002.pdf#page=1) | Repositorio oficial del Comité; reunión del comité pleno, 31-ene-2023 | El evento enlaza un roster del comité pleno del 118.º Congreso. El roster lista Jamie Raskin (MD), *Ranking Member*, y Eleanor Holmes Norton (DC); declara cero vacantes. | Registro primario de composición en esa fecha. El ID de la página de evento y el código `GO00` son contexto de navegación/ruta; no son IDs de persona o asignación citados por la votación. El roster no identifica un ID de asignación. |
| [Vote 001, p. 1](https://docs.house.gov/meetings/GO/GO00/20230131/115267/CRPT-118-GO00-Vote001-20230131-U1.pdf#page=1) | Repositorio oficial del Comité; 31-ene-2023 | Voto sobre una enmienda a las reglas ofrecida por Raskin. La fila “Mr. Raskin (MD) (Ranking Member)” marca Aye. La fila distinta “Ms. Norton (DC)” también marca Aye. El evento informa 19 Ayes, 23 Nays; falló. | Acta nominal primaria de un voto registrado. La fila repite el rótulo del cargo y registra la participación del miembro; no dice que votó en virtud exclusiva de ese cargo ni enlaza la resolución o un ID de asignación. |
| [Acta impresa oficial GPO, paquete CHRG-118hhrg51118](https://www.govinfo.gov/app/details/CHRG-118hhrg51118) ([HTML oficial](https://www.govinfo.gov/content/pkg/CHRG-118hhrg51118/html/CHRG-118hhrg51118.htm); [política de uso y copyright](https://www.govinfo.gov/about); [política de preservación](https://www.govinfo.gov/about/policies)) | U.S. Government Publishing Office; *House Hearing, 118th Congress — Organizational Meeting*, 31-ene-2023; SuDoc Y 4.OV 2:OR 3; ILS 001230035 | Fuente oficial distinta de Vote 001 y del roster. HTML líneas 1428–1431 identifica la primera votación pospuesta como enmienda Raskin No. 1; líneas 1503–1508 registran Raskin Aye y Norton Yes. En líneas 1572–1578 el secretario corrige el primer recuento verbal: 23 noes y 19 yes, la enmienda falla; luego empieza la votación de la enmienda Raskin No. 2. Localizador impreso: pp. 25–27. | Corroboración primaria, no sustituto del formulario Vote 001 ni del roster. GPO declara que presta acceso permanente a productos gubernamentales en sus servidores y ofrece metadatos de identificación; se registró el SHA-256 `1de1f482d36ec6ea90ffad0e1b396671a39d20b452d55e8651f91b25d9336c7c` (103508 bytes; HTTP 200; `text/html`) de la respuesta recibida el 17-dic-2026 sin conservarla. El SHA identifica esos bytes recibidos, no certifica la estabilidad futura del recurso ni prueba derechos de cada componente. La política de GovInfo dice que, en general, las obras del Gobierno de EE. UU. entran bajo 17 USC §105, y advierte que incluir material protegido en una publicación gubernamental no autoriza reutilizarlo. No se verificó licencia específica para todos los componentes de este paquete. |

### <a id="limite-de-conservacion"></a>Conservación pendiente

No se descargan ni archivan los PDF. No se ha verificado una licencia de redistribución para los adjuntos; este candidato conserva solo metadatos, localizadores y datos factuales mínimos derivados. No afirma que el sitio o los adjuntos estén bajo una licencia abierta. La regla general de AGENTS.md pide preservar fuentes públicas; aquí no se cumple porque la instrucción de este bloque prohíbe copiar los PDF o texto sustancial. En esta interacción se cotejaron el roster y Vote 001 desde los enlaces oficiales, aunque la revisión automática informó 403 para esos PDF; esos dos artefactos concretos no se guardan ni quedan reproducibles offline. Se identificó una fuente primaria oficial adicional en GovInfo: paquete persistente CHRG-118hhrg51118, con HTML oficial y metadatos estables. Se comprobó el HTML y se anotó un SHA-256 de la respuesta (103508 bytes, HTTP 200) sin conservar su copia. GovInfo documenta acceso permanente a publicaciones en sus servidores, pero también advierte que incluir obras protegidas en una publicación gubernamental no autoriza reutilizarlas. No se comprobó una licencia específica para todos los componentes del acta. Este registro externo y su huella facilitan reencontrar y cotejar la transcripción; no cumplen el requisito de copia local en `ref/pub/`, no archivan roster/Vote 001 ni permiten reproducción offline. La conservación integral exigida por AGENTS y el cotejo reproducible de los dos PDF permanecen pendientes.

## Unión y conclusión limitada

El verificador conserva dos objetos de contexto separados, cada uno con su propio artefacto y procedencia: el roster y Vote 001. Valida por separado sus campos transcritos y después los compara; ambos se asocian externamente a la misma página oficial del evento, fecha, comité e ID de evento. La prueba compara esos campos de manera independiente; no copia un mismo objeto `ctx` en ambos argumentos. El par `nombre + estado` distingue a Raskin (MD) de Norton (DC); Norton funciona como control de otra fila, no como evidencia de Raskin. También rechaza mutaciones que cambian fecha, comité o evento de un solo lado, y cambia únicamente el estado de Raskin conservando su nombre. Antes de afirmar corroboración GPO, coteja los metadatos transcritos del voto principal (número, asunto, resultado y totales) con el primer voto del acta; controles que alteran uno de esos campos o sustituyen el voto por el No. 2 de Lynch fallan. Es una **reproducción de transcripción manual**, no extracción automática ni validación de autenticidad criptográfica.

Lo que queda respaldado es: (1) la resolución eligió a Raskin para el comité; (2) la oficina del miembro reportó su elección partidaria como *Ranking Member*; (3) el roster lo presenta con esa función en la fecha del evento; (4) el acta atribuye a Raskin un voto Aye en esa sesión. Es defendible llamar al último dato **participación/voto nominal registrado**. No queda demostrado que la designación causara el voto, que actuara exclusivamente por el cargo, que ese acto pruebe autoridad, que el voto equivalga a ejecución de una tarea, ni que el registro defina el intervalo entero del nombramiento.

No se enlazan IDs de miembro, comité, resolución, evento o asignación como si estuvieran citados en la fila del voto. La página oficial del evento y la ruta del documento sirven como procedencia/contexto externo; no suplen un ID de relación. La unión externa usa los dos campos visibles `Raskin + MD` y el mismo evento documental.

## Reproducción

Requiere Python 3, solo biblioteca estándar. El JSON registra datos derivados y anota qué contexto proviene de la página del evento, no del texto de la tabla. El control con nombre sin estado/contexto debe fallar cerrado; la fila de Norton debe conciliarse consigo misma sin asignarse a Raskin.

```sh
python3 verify.py case.json
```

`run-1.json` y `run-2.json` son salidas de dos ejecuciones. `SHA256SUMS` fija el paquete. El verificador exige los campos fuente que distinguen la elección para el comité de la elección partidaria reportada como Ranking Member, rechaza mutaciones que borren cualquiera de esos bloques y verifica los localizadores y el recuento corregido del paquete GPO. Rechaza por separado cambios sintéticos de fecha, comité, evento o estado entre roster y voto, y mutaciones del número, asunto, desenlace o recuento del voto principal incompatibles con la transcripción GPO. El control prueba una regla de unión sobre datos estructurados manualmente; no extrae los originales ni valida por sí mismo la corrección de la transcripción. El SHA de GovInfo es una huella de una respuesta consultada, no una copia archivada ni una firma de la votación.

## Diagrama

```mermaid
flowchart LR
  H[H. Res. 15 · 10 ene 2023<br/>elige a Raskin para el comité] --> P[Comité: miembro elegido]
  A[Comunicado de oficina<br/>22 dic 2022<br/>reporta elección como Ranking Member] -. fuente distinta .-> R[Roster · 31 ene 2023<br/>Raskin MD, Ranking Member]
  G[GPO CHRG-118hhrg51118<br/>pp. 25–27 · acta impresa] -. corroboración oficial<br/>distinta .-> V
  P -. no identifica instancia/intervalo .-> R
  R -->|nombre + estado + contextos concordantes asociados por separado| V[Vote 001 · Raskin MD, Aye]
  N[Norton DC, Aye<br/>control de otra fila] -->|no coincide con Raskin| V
  R -. sin ID de asignación citado .-> V
  V -. no demuestra .-> X[acto exclusivamente en virtud del cargo,<br/>autoridad o mandato]
```

## Próximo paso

Revisar el paquete como un caso independiente de los sintéticos y de S-0274/#152. La conservación/versionado de Sea Cliff sigue siendo otro problema; no se resuelve ni se sustituye aquí. #29 permanece abierto.
