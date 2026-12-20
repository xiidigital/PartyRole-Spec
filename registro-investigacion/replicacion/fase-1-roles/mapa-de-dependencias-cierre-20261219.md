# Dependencias verificables para la salida de fase 1

**Corte de repositorio:** `main` `525fe2c770ea42ffb46386883edc3d9c81fa900b`. **Protocolo vigente:** E-05; [protocolo fijado](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/01-protocolo-investigacion/protocolo-investigacion.md#L71-L126), blob `152454ac78484f237d5093e6f7428b61649fdbc6`. **Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Este mapa ordena trabajo ya registrado; no ejecuta consultas, decide inclusión formal, ratifica enmiendas ni cierra fase.

## Ruta vigente · 19-12-2026, 22:32 CDMX

El plan anterior se conserva abajo como corte histórico. Esta es la secuencia operativa; no abre nuevas búsquedas ni cambia el protocolo.

| Entregable | Estado verificable | Qué falta |
|---|---|---|
| Recuperación de las 11 cadenas | **6/22 integradas**; las otras **16/22 documentadas** en el [borrador #240, `b6c6bff`](https://github.com/xiidigital/PartyRole-Spec/commit/b6c6bff3ac4ad7b26257c2ecfa57f822ccd1d218). Se comprobó la reconstrucción doble de 2.241 filas y 1.915 claves de cotejo, no obras únicas. La segunda lectura cubre 1.131 apariciones y dos celdas sin casos aplicables. | Mantener la distinción entre evidencia del borrador e integración. Resolver el [desacuerdo de Crossref-03 p2](https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879964662): 7 P/100 históricas y 17 P/100 si se aceptaran diez propuestas; los cotejos documentales no se suman a un recuento titular. No pedir página 3 por esa sensibilidad. |
| Selección de la primera tanda | [#217 está integrado](https://github.com/xiidigital/PartyRole-Spec/pull/217). Quedaron registradas [dos decisiones por texto](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880522957) y [dos adicionales y un pendiente de edición](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880634946): **4 P de texto para contraste, 1 A por versión, 0 inclusiones definitivas**. | Incorporar la distinción entre vínculo, permiso e invocación de SocialRbSC y la distinción entre responsabilidad y ejecución de Grote a la extracción. Mantener explícitos los límites: no recuperé el HTML histórico original ni resolví la cardinalidad de la tesis. E-CARGO sigue A, no E1 ni E2. |
| Referencias y citas | [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184) y [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215) están integrados; hay 634 pares dirigidos, 587 IDs de OpenAlex y 425 DOI distintos no vacíos. Son tandas de semillas diferentes, no rondas sucesivas de la misma cohorte elegible. | Después de la selección, cruzar la lista elegible con los pares ya guardados. Separar sin archivo, fallo, cero citas y cero elegibles nuevos. No contar el inventario saliente de [#3/#207](https://github.com/xiidigital/PartyRole-Spec/pull/207) como cobertura entrante. Sin una ronda completa y trazable con cero elegibles nuevos no hay cierre de fase. |

Para la generalización, las decisiones de texto se sostienen en dos contrastes: **cualificación ≠ entrada/salida del rol** (Hulstijn, §§8.1, 8.3–8.4 y 8.6) y **nombramiento ≠ asignación de una tarea ≠ su ejecución** (Weigand et al., §§3.3–4, figs. 3 y 5). Son mecanismos para comparar, no prueba de autoridad legal ni de hechos ejecutados.

```mermaid
flowchart LR
  A["6 integradas + 16 documentadas en #240"] --> B["Adjudicar parada sin alterar historial"]
  C["#217: cuatro P de texto y una A"] --> D["Registrar selección por obra y pasaje"]
  D --> E["Cruzar con citas ya guardadas"]
  B --> F["Verificar requisitos de cierre E-05"]
  E --> F
```

### Contraste de cuatro mecanismos: qué hecho acredita cada evidencia

Estas son decisiones de **extracción para RQ-03/RQ-04**, no de inclusión definitiva. Uso las [fichas de texto de la primera tanda](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880522957) y su [cotejo complementario](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880634946). Las cuatro fuentes se retienen para este contraste porque no responden a la misma pregunta de evidencia.

| Fuente y decisión de extracción | Objeto y alcance que retengo | Contraejemplo a una equivalencia indebida |
|---|---|---|
| Hulstijn · `W7138911676` · §§8.1, 8.3–8.4, 8.6, defs. 8.1–8.2 | Condición de cualificación y entrada/salida de un vínculo de rol; relación conceptual y temporal. | Una parte puede reunir las condiciones sin haber adoptado el rol. Una salida documentada acota el vínculo; no prueba que se ejerció antes. |
| Weigand, Johannesson y Guizzardi · `W4404868183` · §3.3 fig. 3 y §4 fig. 5, pp. 288–292 | Nombramiento de la profesora, asignación de una clase e impartición como hechos distintos en el modelo. | Aunque el horario vincule a una profesora con una clase, el registro de programación no acredita que la clase se impartió. |
| Oruç y Aßmann · `W7241990778` · [§5.7, P1–P3](https://www.mdpi.com/2674-113X/5/4/55#sec5dot7-software-05-00055) | Vínculo registrado y evento de alta (P1), control de acceso de método (P2), transición tras una llamada exitosa (P3). Evidencia interna de software. | Un evento de alta no es una invocación. Un permiso no acredita una transición; y una transición interna no acredita un acto externo. Lectura del HTML editorial actual, no réplica de bytes ni ejecución del generador. |
| Grote · `W7134900205` · [§5.2.1, p. 134 impresa](https://digital.ub.uni-paderborn.de/hs/download/pdf/8239121#page=154) | Responsabilidad y realización personal distinguidas por participantes del taller; conocimiento técnico, competencia para decidir y facultad para actuar no se usan como sinónimos. | Una matriz que señala a una persona como responsable no identifica por sí sola quién hizo el trabajo ni con qué facultad. No resuelve la cardinalidad de la figura ni equivale a un mandato. |

**Inferencia de diseño, no afirmación de las fuentes.** Si un modelo general de parties y roles quiere responder *quién podía*, *quién quedó vinculado*, *quién tenía facultad* y *quién actuó*, no debe comprimir las cuatro preguntas en una sola etiqueta o un solo estado. Para el contraste conviene registrar por separado identidad de la parte, tipo de rol, contexto y vigencia del vínculo, facultad con su ámbito, y evidencia del acto. Una misma fuente puede respaldar más de un hecho solo si documenta cada uno. «No consta el acto» no significa «el acto no ocurrió». Tampoco impongo una cardinalidad general ni equiparo permiso técnico con representación jurídica.

```mermaid
flowchart LR
  Q["Cualificación documentada"] -. "no acredita por sí sola" .-> V["Vínculo contextual y vigente"]
  V -. "no acredita por sí solo" .-> F["Facultad con alcance identificado"]
  F -. "no acredita por sí sola" .-> E["Acto observado o registrado"]
```

**Tres controles de lectura.** Con un alta de software sin evento de invocación, se admite *vínculo* y se deja *invocación no acreditada*; con horario sin constancia de impartición, se admite *asignación* y se deja *ejercicio no acreditado*; con perfil de responsabilidad sin identificador del ejecutor ni instrumento habilitante, se admite *responsabilidad prescrita* y se dejan *acto y mandato no acreditados*. Son contraejemplos documentales reproducibles leyendo los pasajes, no ensayos de código ni observaciones nuevas.

## Corte de ejecución anterior · 19-12-2026, Ciudad de México

Este plan sustituye las indicaciones de trabajo de los cortes históricos de abajo, que se conservan como antecedentes. En `main` [`8c9785b`](https://github.com/xiidigital/PartyRole-Spec/commit/8c9785b2907fdf7841b778afcf1a26d377f60db0) ya están integrados #182 (matriz), #184 y #215 (R2 y conciliación reproducida desde `main`) y #217 (cinco fichas). La cola de PR no define el cierre metodológico.

| Orden | Acción y entregable | Criterio para dejar de trabajar ese bloque |
|---|---|---|
| 1 · Selección, en ejecución | Trabajar primero las fuentes cuyo texto ya está disponible. Dejar por DOI/ID una decisión de etapa 2 o un impedimento concreto, con edición, pasaje, motivo, RQ y responsable. Consolidar esta primera tanda antes de agregar otra. | Ninguna de las cinco filas queda sin decisión registrada o sin un faltante accionable. Título o resumen no bastan para una inclusión definitiva; no imputar E1 si falta acceso. |
| 2 · Cobertura, en paralelo sin consultas | Cotejar los reportes y archivos existentes contra las [16 celdas reauditoradas](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7862647501). Solo cambiar una celda si existe un comprobante asociable a consulta, proveedor, fecha, página, recuento y parada, o un fallo documentado. | Una pasada por los registros existentes identificados y un listado finito de faltantes. Si no aparecen, la entrega documenta 6/22 con evidencia y 16 sin respaldo verificable; el bloque documental se agota, pero no se declara cobertura completa ni se relanza una búsqueda. |
| 3 · Citas, después de adjudicar elegibilidad | Fijar la lista de obras elegibles y cotejar cuáles tienen una ejecución entrante válida ya guardada. Separar «sin archivo», «falló», «cero citas» y «citas sin nuevas obras elegibles». Registrar el delta de nuevas elegibles después de deduplicación y selección. | Solo una ronda completa por todas las obras de esa ronda, con cero elegibles nuevas y evidencia por entrada, satisface E-05. Si no se puede reconstruir con archivos, registrar el faltante exacto y separar cualquier futura consulta en un bloque acotado; no abrirla a escondidas ni declarar saturación. |

### Primera tanda ejecutada: cinco obras cotejadas

Corte y responsable: 19-12-2026 (CDMX), César Benjamín. Fuente de decisiones, pasajes, versiones y enlaces por fila: [matriz integrada #217](https://github.com/xiidigital/PartyRole-Spec/blob/948c99f0322d90a15722f126b5804c2deb669faf/registro-investigacion/replicacion/fase-1-roles/evaluacion-conjunta-etapa2-calidad-20261219.md). Se conserva la P histórica de etapa 1 en las cinco filas de R2. Confirmación o propuesta de **etapa 2** no equivale a inclusión definitiva del corpus.

| Obra / ordinal / ID | Decisión o impedimento registrado | Evidencia decisiva y acción siguiente |
|---|---|---|
| Hulstijn / 374 / `W7138911676` | **P textual confirmada para contraste RQ-03/04**, no inclusión final. | Capítulo editorial identificado y preservado; §§8.1, 8.3–8.4, 8.6, defs. 8.1–8.2. Aporta cualificación, adopción y cese; extraer esas distinciones, no atribuirle un acto observado. |
| Weigand, Johannesson y Guizzardi / 392 / `W4404868183` | **P textual confirmada para contraste RQ-03/04**, no inclusión final. | Capítulo publicado, §3.3 fig. 3 y §4 fig. 5, pp. 288–292. Extraer nombramiento, asignación y actuación como tres sucesos, conservando el límite de ejemplo y no redistribución. |
| Oruç y Aßmann / 383 / `W7241990778` | **P textual propuesta**, alcance de software; conservación histórica no comprobada. | §§5.1–5.3: C2/C3/C7; §7.8 y tablas 13–14 limitan el alcance. Cotejar la versión editorial accesible contra los localizadores antes de consolidar; no afirmar que sus bytes son los del HTML leído ni que prueba autoridad externa. |
| Grote / 372 / `W7134900205` | **P textual propuesta**, alcance de modelos organizacionales; no usar la cardinalidad en disputa como resultado. | Tesis institucional, §§4.2.2, 4.4.2 y 5.1–5.4. Extraer separación actor/rol/tarea y el método de evaluación; llevar a una nota separada la discrepancia figura/prosa y no redistribuir el PDF mientras no se aclare la licencia. |
| Zhu / 278 / `W4213032647` | **Pendiente por versión**: P provisional, sin E1 ni inclusión. | §§4.3.1–4.3.2 de copia atribuida al autor. Identificar manifestación; no usar la ecuación 4.36 ni la cardinalidad hasta cotejarlas en una copia verificable. Si la copia no aparece en el siguiente cotejo, mantener el pendiente explícito, sin repetir búsqueda general. |

**Balance de la tanda:** 2 P textuales confirmadas, 2 propuestas para consolidación tras los cotejos señalados y 1 pendiente por versión; 0 inclusiones definitivas. La siguiente tanda empieza por convertir las cuatro candidatas en fichas de extracción comparables (cualificación, asignación, facultad, ejercicio y límites), no por aumentar el universo.

### Extracción comparativa inicial: cuatro fuentes sobre cinco ejes

Síntesis a partir de [las fichas fijadas en #217](https://github.com/xiidigital/PartyRole-Spec/blob/948c99f0322d90a15722f126b5804c2deb669faf/registro-investigacion/replicacion/fase-1-roles/evaluacion-conjunta-etapa2-calidad-20261219.md#matriz-comparativa). «No acreditado» se refiere al pasaje cotejado, no a la ausencia del concepto en toda la fuente. No se vuelve a leer un original ni se heredan evidencias entre fuentes.

| Cotejo | Cualificación | Asignación y contexto | Facultad | Ejercicio | Vigencia |
|---|---|---|---|---|---|
| Hulstijn, 374, §8.6 defs. 8.1–8.2; §§8.1, 8.3–8.4 | La condición de cualificación no realiza la entrada. | La entrada abre una relación de rol contextual, no un nombramiento institucional observado. | Poder del rol como mecanismo conceptual; no mandato jurídico comprobado. | La relación de ejercicio no es una traza de un acto concreto. | Entrada y salida acotan la relación; que no se vea la salida no prueba vigencia indefinida. |
| Weigand et al., 392, §3.3 fig. 3 y §4 fig. 5/props. 1–3 | En el ejemplo, nombramiento no equivale a un criterio de elegibilidad ya verificado. | La posición de profesora y la asignación de la clase aparecen como sucesos distintos. | El ejemplo atribuye al decano el acto de asignar; no traslada esa autorización a quien imparte ni prueba un mandato real. | Asignar la clase e impartirla son eventos diferentes; el horario prueba programación en el ejemplo, no ejecución. | La secuencia conceptual no fija un intervalo jurídico verificable. |
| SocialRbSC, 383, §§5.1–5.3 C2/C3/C7, §7.8 y tablas 13–14 | `@PlayableRoles` registra tipos permitidos. | C2/C3 validan declaraciones y referencia contextual; no acreditan una asignación externa. | La validación de referencias es una regla de software, no una autorización organizacional. | C7 limita jugadores simultáneos; no acredita un acto fuera del sistema. | Simultaneidad no equivale a fechas de alta/baja ni a vigencia de un mandato. |
| Grote, 372, §4.2.2 fig. 4-2 pp. 92–94 y §4.4.2 fig. 4-8 pp. 107–108 | Capacidad y repertorio de roles se distinguen del perfil. | Metamodelo actor–rol–tarea; no instancia fechada. Figura y prosa no se usan para imponer cardinalidad. | Derechos y deberes del perfil son descripción de responsabilidad, no evidencia de delegación válida. | Tarea prescrita no es tarea ejecutada. | Repertorio en distintos momentos no documenta un intervalo concreto. |

**Resultado para RQ-03/RQ-04:** los cuatro alcances justifican tratar la posibilidad, el vínculo, la facultad y el acto como datos distintos. Como comprobación conceptual, un agente habilitado y un profesor programado son contraejemplos a «rol posible o asignado implica hecho ejecutado»; un perfil con facultades descritas no prueba que una persona recibió autorización. La primera distinción se sustenta en los mecanismos comparados; las reglas de prueba de un caso institucional siguen siendo una inferencia de diseño, no una conclusión empírica de las fuentes. E-CARGO queda fuera de esta extracción por versión, no por irrelevancia. Ninguna fila cambia la inclusión definitiva.

## 1. Recuperación E-05: integrado frente a no verificable

El protocolo vigente tiene **11 cadenas literales**, cada una por separado en OpenAlex y Crossref: 22 combinaciones planeadas. Para OpenAlex prescribe título/resumen, corte 2026-12-12, páginas de 100 y cursor; para Crossref, título, mismo corte y 100 filas. La parada ocurre al bajar de 10 % pertinente en una página completa o alcanzar 500 registros por combinación. Se registra la página y su precisión; el total declarado no equivale a agotamiento. Se conservan parámetros, hora CDMX, filas y procedencia. Se deduplica por DOI normalizado y, si falta, por título/autor inicial/año. Ante duda, se pasa a texto completo; A (acceso pendiente) y L (traducción pendiente) permanecen abiertos. Estos son requisitos del protocolo, no resultados de búsqueda.

En los artefactos integrados se puede respaldar **3/11 cadenas y 6/22 combinaciones**: la cadena inicial de roles (#180) y las dos variantes de modelado conceptual de #183, cada una en ambos proveedores. [#131, balance](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7850886285) registra el cotejo de esas 6 combinaciones y 900 **filas de proveedor** (300 de #180 y 600 de #183); no son 900 obras ni decisiones de inclusión. #183 terminó integrado en el main fijado e informa 37 apariciones pertinentes por título, no un número de obras únicas verificado. 

La [matriz que hoy está en main](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/registro-investigacion/replicacion/fase-1-roles/cobertura-plan-20261218.md), procedente de #180, aún conserva el corte antiguo 1/11 y 2/22. El [PR #182](https://github.com/xiidigital/PartyRole-Spec/pull/182), head `ec3fa19b2319b03e8eefdda56442f7b10cc95871`, agrega la primera tanda entrante de #181 pero también mantiene esas cifras antiguas. Su base es `12155fd4f7fa385188fa05d01e09eb8a8ab04c5c`; contra el main actual está 2 commits adelante y 1 atrás y modifica esa misma matriz. Antes de integrarlo hay que reconciliarlo con #183 y con el estado entrante real. 

Las otras **16 combinaciones** carecen de artefactos reproducibles en main según la revisión documentada en #131. «Sin evidencia reproducible en main» no significa «nunca ejecutadas» ni autoriza a inferir su parada. El primer paso es comprobar si los manifiestos, exportaciones y trazas de esas ejecuciones se pueden recuperar legítimamente de registros existentes; si no se recuperan, se deja la brecha explícita. Este corte no autoriza repetir consultas ni cambiar E-05. No se deben repetir lotes a partir de un total declarado ni contar reportes históricos como una corrida reproducible.

## 2. Selección, calidad y textos: PRs pendientes no son corpus aprobado

El protocolo separa recuperación, cribado, revisión de texto y decisión. P no es inclusión; E1 requiere motivo; E2 exige revisar si falta estructura conceptual inspeccionable; ante duda se pasa a texto; A/L quedan abiertos hasta resolver el impedimento. La segunda etapa registra motivo, pasaje, versión y pendiente por obra. La selección debe quedar conciliada con duplicados, registros únicos, excluidos, pendientes e incluidos.

- **R1 de citas entrantes:** [#181](https://github.com/xiidigital/PartyRole-Spec/pull/181) está integrado: 167 pares dirigidos/163 obras; D=4, E1=12, P=147. Es una primera tanda por semillas; no contiene decisiones de texto para las 147 P ni prueba una ronda completa.
- **R2 por semillas:** [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184), head `64526b7f9e7c8184b2e62b863c2275e33c023704`, sigue abierto en borrador. El pin de datos de origen `465404299015010c2c24b6c63ab327fb311614a5` es distinto del head. Registra 467 pares/467 IDs de obra en la segunda tanda, 43 obras cruzadas con R1, más las prioridades B1 y el cribado B2–B8. Los estados P/A/E1/D y las lecturas anotadas siguen siendo los estados del paquete; no son selección consolidada.
- **Conciliación R1/R2:** [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215), head `9203c0d9b81c715caf2f22ef21e676f11b60737f`, salió de borrador y reporta 634 pares dirigidos, 587 IDs OpenAlex distintos de citantes y 425 DOI distintos no vacíos. Estos denominadores no son equivalentes entre sí. Depende del paquete R2 de #184: el orden verificable es revisar/integrar #184 antes de usar el agregado de #215 como base integrada. La conciliación de denominadores no sustituye selección ni nuevas rondas de citas.
- **Calidad y elegibilidad:** [#217](https://github.com/xiidigital/PartyRole-Spec/pull/217), head `43c1a22939957aab8c52c6e04419d750620182b8`, salió de borrador; propone cuatro fichas para comparación y conserva E-CARGO como provisional. [#218](https://github.com/xiidigital/PartyRole-Spec/pull/218), head `b1f15353b4b7244f946053e5315e99e327803d38`, propone decisiones de etapa 2 para ordinales 269, 324 y 394 y también sigue en borrador. Ninguno cambia por sí solo la selección formal.
- **Acceso de texto:** siguen abiertos [#214](https://github.com/xiidigital/PartyRole-Spec/issues/214) (Grote et al., ordinal 211), [#219](https://github.com/xiidigital/PartyRole-Spec/issues/219) (Wood, 269) y [#220](https://github.com/xiidigital/PartyRole-Spec/issues/220) (Weigand et al., 394). Sus resúmenes o metadatos no reemplazan los pasajes. Si el acceso no se resuelve, se conserva A con el faltante concreto; no se convierte en E1.

Parte de las evaluaciones de texto ya puede avanzar con pasajes y versiones existentes, una vez revisados sus PR; eso no requiere más literatura. Las obras aún ambiguas o con texto inaccesible requieren lectura primaria legítima o una decisión explícita de mantenerlas pendientes, nunca una inferencia de exclusión.

## 3. Citas entrantes y referencias salientes son carriles distintos

El mismo apartado de cierre del protocolo manda revisar citas entrantes mediante OpenAlex `cites`, registrar pares dirigidos y repetir sobre incorporaciones hasta **una ronda completa sin nuevas obras elegibles**. #181 acredita solo una primera tanda de citas por semillas; #184 es otra tanda por semillas y está sin integrar. #215 solo concilia sus denominadores. Antes de declarar saturación hay que resolver elegibilidad de texto, ejecutar citas para las obras elegibles, conservar dirección y procedencia y repetir rondas sobre las incorporaciones. Esas consultas posteriores aportan evidencia nueva; no se pueden cerrar con el conteo 634/587 ni con aprobar PR de selección.

El inventario saliente de [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) tiene otro denominador: **15 menciones / 14 obras** desde las semillas. El [PR #207](https://github.com/xiidigital/PartyRole-Spec/pull/207), abierto y no integrado en el corte, concilia 8 cotejos directos y 6 obras sin cotejo directo; Toyoshima sigue siendo una obra con dos llamadas, con localizadores finos pendientes. Esto no equivale a una ejecución `cites`, a cobertura de las 11 cadenas ni a selección formal. #3/F-0001 permanece abierto y provisional.

## 4. PR-10 / #29 es análisis comparativo paralelo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) conserva la evaluación de referentes y límites de inferencia para estándares/modelos empresariales. Sus fuentes y casos pueden sustentar el componente de análisis de fuentes de la fase 1, pero su estado no sustituye recuperar cada cadena E-05, formalizar selección ni documentar la ronda entrante. El [#221](https://github.com/xiidigital/PartyRole-Spec/pull/221) es un control sintético y no agrega evidencia empírica ni cierra esos requisitos. Las decisiones de #29 deben seguir su criterio propio; no se usan para rellenar registros de búsqueda o la tabla saliente de #3.

## 5. Orden de trabajo que sigue del protocolo

1. Reconciliar #182 contra main/#183 y corregir la matriz existente desde los artefactos integrados de #180, #183 y #181; no repetir una consulta para “arreglar” una cifra.
2. Revisar #184 como fuente de la tanda R2; después integrar o corregir #215 para que el cruce R1/R2 refiera al mismo paquete aceptado y no se describa como corpus.
3. Revisar propuestas #217/#218 y tomar por obra decisiones documentadas con evidencia disponible. Mantener pendientes #214/#219/#220 mientras falte el texto exacto; no cambiar estados históricos ni imponer inclusión.
4. Desde la lista de textos elegibles, ejecutar y registrar las citas entrantes requeridas por el protocolo y continuar las rondas hasta una ronda completa sin nuevas obras elegibles. Esta es la evidencia nueva más clara que no aporta un recuento acumulado de pares.
5. Cerrar por separado la conciliación saliente de #3: conservar 15/14, los 8 cotejos y 6 pendientes, resolver los localizadores no finos de las dos llamadas repetidas cuando el texto citante lo permita y mantener F-0001 provisional mientras corresponda.
6. Conciliar las 11 líneas y sus 22 combinaciones, motivos de parada y deduplicación. Para las 16 sin evidencia reproducible en main, primero recuperar trazas existentes; si no se recuperan, no afirmar cobertura. Cualquier ejecución futura bajo E-05 queda fuera de este bloque. Cerrar el mapa solo cuando cada línea, su cribado, selección, extracción y rastreo de citas tengan estado y denominador explícitos.

```mermaid
flowchart TD
  E["E-05: 11 cadenas × 2 índices"] --> R["Registros por página, parada y procedencia"]
  R --> D["Deduplicación y cribado por etapa"]
  D --> T["Texto, calidad y decisión por obra"]
  T --> C["Lista de obras elegibles"]
  C --> I["Citas entrantes OpenAlex cites"]
  I --> S["Rondas hasta una completa sin nuevas elegibles"]
  R --> G["Cobertura integrada: 6/22; 16 sin evidencia reproducible en main"]
  G --> H["Reconciliar #182 con #183"]
  D --> J["R1 #181 integrado; R2 #184 borrador"]
  J --> K["#215 depende de #184 para el agregado R1/R2"]
  T --> L["#217 en revisión y #218 borrador; #214/#219/#220 acceso/texto"]
  O["Referencias salientes de #3: 15 menciones / 14 obras"] -. "carril distinto" .-> C
  X["Análisis de estándares #29"] -. "no sustituye E-05 ni cites" .-> C
```

## Corte de integración · 2026-12-19, 11:09 CDMX

El listado de GitHub devolvió 52 PR abiertos (13 borradores) y 22 issues abiertos. De los PR abiertos, 25 se crearon el 19 de diciembre UTC; la búsqueda de fusiones para ese mismo corte devolvió cero. Es una foto de cola, no un conteo de bloqueos de investigación.

1. **Cola principal:** revisar primero el contenido y la navegación de #184, manteniendo explícito el conflicto preexistente de #175 en bitácora y sin presentar el borrador como integrado. Verificar después que #215 use los mismos insumos aceptados de R2. No fusionar por separado los PR dependientes para simular avance.
2. **Seguimiento compartido:** #206 permanece abierto y se trata por separado. Las adendas PR-03 y PR-12 esperan el estado efectivo de `main`; no multiplicar ediciones a STATUS, índice o bitácora en cada rama.
3. **Cierre metodológico:** cobertura, decisiones por obra y ronda de citas son tres entregables distintos. No iniciar más búsquedas ni abrir PR adicionales para este corte. Las lecturas, los ensayos sintéticos y la limpieza de cola no sustituyen esos entregables.

## Límites del mapa

Este documento no afirma agotamiento, saturación, corpus final ni selección ratificada. Los conteos citados mantienen sus unidades originales. Un PR abierto o una observación en comentarios cuenta como borrador o evidencia reportada, no como integración a main. No se reabren búsquedas, no se cambian E-05/E-06/E-08 y no se infiere que las combinaciones sin registro nunca se ejecutaron.
