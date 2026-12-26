# F-0001 · Contraste de las 139 inclusiones I residuales posteriores a PR-04

**Corte:** `main` `3e471356f3840765fb40b3f8fbabc4f1097e3ae8`, después de #354.  
**Piloto:** `registro-investigacion/piloto.csv`, blob `fcf08df6d47865211f65d94bc2644201bc71790a`.  
**Trabajo relacionado:** [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [síntesis PR-04 RQ-03–RQ-06](./sintesis-pr04-rq03-rq06.md), [adenda de 52 inclusiones #354](./actualizacion-sintesis-198i-20261226.md) y [registro F-0001](./registro-hallazgos.md).

## Alcance y método

El cotejo por clave exacta encuentra 198 filas con `etapa2=I` en el piloto vigente. El piloto del corte PR-04, commit `ec0f4defc5d4ab12bf832d63f8583000c099e40a`, contiene 7 I. La adenda #354 documenta 52 claves I posteriores a ese corte, todas distintas y todavía presentes en el piloto vigente. El conjunto que faltaba contrastar aquí es, por tanto, **139 claves**: 198 − 7 − 52 = 139. No hay solapamiento entre los tres conjuntos y cada clave residual aparece una sola vez.

Estas 139 son claves de fila del piloto, no 139 obras independientes ni 139 teorías. Se conservan literalmente los IDs W, SRC y DOI del instrumento; no se colapsan alias por título, DOI compartido, autor o pertenencia a una familia. Las notas del piloto registran niveles de lectura distintos. Esta adenda compara esas fichas y sus localizadores integrados; no afirma una nueva lectura de 139 originales ni convierte una I de etapa 2 en respaldo de cada afirmación de la obra completa.

El resumen comparativo se limita a los pasajes que el piloto identifica. La tabla final enumera todas las claves residuales y enlaza la fila exacta, donde permanecen el motivo, los pasajes, las referencias y los límites individuales. No se modifican `piloto.csv`, `fuentes.csv`, las adjudicaciones ni el denominador de selección.

## Contraste por pregunta

### RQ-03 · Definiciones y unidades

En el residual aparece una distinción repetida entre **tipo o especificación**, **posición o relación**, **portador** y **episodio contextual de participación**. W7138911676 ([§§8.1, 8.3–8.4 y 8.6; defs. 8.1–8.2](../registro-investigacion/piloto.csv#L15)) separa cualificación, entrada, enactment, desactivación y relaciones temporales. W3161906559 ([§§3, 4.1–4.2; figs. 6–8](../registro-investigacion/piloto.csv#L20)) distingue `role` de `roleMixin` y sus restricciones, sin identificar una party asignada. W2133727307 ([JOT 6(2), §§2–4](../registro-investigacion/piloto.csv#L21)) distingue jugador, institución, rol, poderes y llamadas. W2213201536 ([§§2, 3.1 y 4.4, fig. 4](../registro-investigacion/piloto.csv#L24)) diferencia jugador potencial, portador y dependencia de un evento pasado o futuro.

Un contraejemplo delimita la categoría de portador: W4405931524 ([§§2 y 3.3–3.4](../registro-investigacion/piloto.csv#L107)) distingue disposición interna, rol adquirido por condición externa y manifestación; su ejemplo de una piedra usada como pisapapeles advierte que desempeñar un papel no convierte cualquier entidad en una party. Esto corrige una lectura demasiado amplia de “rol”, pero no aporta una definición universal de party-role.

### RQ-04 · Compromisos, reglas y restricciones

W4404868183 ([§3.3, fig. 3; §4, fig. 5](../registro-investigacion/piloto.csv#L16)) separa nombramiento, asignación de clase y acto de impartirla. W7165746909 ([§§2–3 y §5, tabla 1, defs. 5.1–5.2](../registro-investigacion/piloto.csv#L510)) distingue parties y roles estructurales de posiciones normativas, y relaciona reglas activadas con assigner y assignee. W2400648181 ([§2.1, pp. 114–115; §§3.1–3.2, pp. 116–118](../registro-investigacion/piloto.csv#L530)) diferencia miembros, solicitudes, función por solicitud y norma dirigida a destinatarios. W2519125769 ([§1–3; defs. 1–3, 5–7 y 10](../registro-investigacion/piloto.csv#L511)) modela dos parties fijadas, asignación explícita de cláusulas y permisos, obligaciones, prohibiciones y cumplimiento individual.

La ampliación es concreta: hay modelos que hacen inspeccionable quién ocupa qué posición normativa o recibe qué cláusula, bajo qué condición. El límite también es constante: el modelo de una norma o contrato no demuestra que el nombramiento haya ocurrido, que el instrumento sea jurídicamente válido en un caso real ni que la persona haya cumplido. W7167210501 ([§§3.1–3.2 y §4.4](../registro-investigacion/piloto.csv#L545)) distingue autoridad nominal y real y explicita actor, acción, objeto, contexto y procedencia; la ficha limita la inferencia y no afirma personería o mandato legal.

### RQ-05 · Capacidades, fortalezas y limitaciones

W7134900205 ([§4.2.2, §4.4.2, §5.1, §§5.3.1–5.3.2 y §5.4](../registro-investigacion/piloto.csv#L18)) presenta actor/grupo, rol, tarea y perfil, pero sus evaluaciones no son trazas de asignación ni actos externos. W4319881075 ([§§5.2–5.3, figs. 5, 7–8](../registro-investigacion/piloto.csv#L35)) mantiene separadas capacidad o licencia, papel en un intercambio, compromiso aceptado y cumplimiento. W2130256646 ([§IV-A y §VI](../registro-investigacion/piloto.csv#L508)) distingue solicitud de rol, capacidad requerida, respuesta del agente, decisión del gatekeeper y notificación del enactment. W2131480331 ([pp. 636–642, §III](../registro-investigacion/piloto.csv#L509)) separa descubrimiento, selección, cumplimiento, evaluación y desvinculación.

Los contraejemplos evitan elevar señales técnicas a observaciones sociales: W2171475148 ([§§2.5 y 3.4, tabla 1, fig. 6](../registro-investigacion/piloto.csv#L27)) registra clic o selección de una recomendación, no la prestación del servicio; W7251523862 ([§2.4, tabla 2](../registro-investigacion/piloto.csv#L551)) admite varios papeles para un mismo modelo y separa participación temporal, resultado y asignación. Esto aporta ciclos y condiciones que pueden compararse, no prueba ejercicio real, identidad persistente de la asignación ni autoridad independiente del participante.

### RQ-06 · Correspondencias, incompatibilidades y versiones

W4390048845 ([§4, reglas R09/R11/R13/R15/R22](../registro-investigacion/piloto.csv#L89)) formaliza inferencias sobre categorías de tipos de rol, fase y mixin, pero la preparación del conjunto colapsa categorías históricas y por ello no valida vigencia a nivel de instancias. W4415421906 ([§II y fig. 1](../registro-investigacion/piloto.csv#L104)) estudia la transformación de restricciones de OntoUML a bases relacionales; una clave foránea no es automáticamente una asignación y validar un esquema no prueba una actuación.

Las versiones se preservan sin equivalencias supuestas. Para W2056265290 ([§2.2, defs. 2.2.2–2.2.5, pp. 43–44; §2.3, p. 45; fig. 3, p. 50](../registro-investigacion/piloto.csv#L513)), la ficha conserva distintos el DOI del archivo y el impreso, junto con sus fechas, tras identificar el trabajo por título, autores, revista, año y páginas; no se equiparan los identificadores. W2213201536 es una copia atribuida a Mizoguchi y la ficha no afirma igualdad binaria con la edición Springer. W2130485792 corresponde a una manifestación LNCS de 2008 y se mantiene separada de OntoUML 2 de 2021. W4390048845 conserva el límite de su conjunto categorial y no cuenta un resumen relacionado como una obra independiente.

Las formulaciones técnicas relacionadas tampoco se suman como corroboraciones independientes solo por usar vocabulario semejante: las fichas de W2133727307, W2145906432, W2130311044, W4250862576 y W2167427590 conservan sus diferencias de modelo, fecha, mecanismo y relación de antecedente. En conjunto permiten comparar vínculos, activación, estado global y asignación, pero no prueban equivalencia entre ontologías ni una incompatibilidad global.

## Efecto en F-0001

**Lo que cambia:** frente al corte PR-04 y la adenda #354, las 139 fichas residuales amplían los comparadores de unidades ontológicas a mecanismos organizacionales, contractuales y de software. Hay pasajes concretos para separar tipo, posición, portador, asignación, regla, capacidad, participación, activación y realización. Esa separación hace más precisa la matriz de preguntas y los casos que una especificación futura tendría que distinguir.

**Lo que no cambia:** no se deduce una entidad universal `PartyRole`, una regla longitudinal de identidad de asignación, una inferencia de vacancia desde la ausencia documental, ni un criterio global de equivalencia o contradicción entre BFO, gUFO, DnS y modelos sectoriales. Tampoco se acredita un acto, mandato jurídico o cumplimiento real por el mero hecho de que un modelo lo represente. El conjunto no prueba saturación bibliográfica. F-0001 permanece provisional y la fase 1 sigue abierta; el residual puede quedar documentado como P cuando corresponda bajo E-05.

## Inventario exacto del residual

Cada clave se contrasta contra la fila `etapa2=I` del piloto vigente. El vínculo va a la línea física de esa fila, que conserva el pasaje/localizador y el límite propios; los registros no se renombran ni se fusionan. Orden por fecha y, dentro de la fecha, por posición en el instrumento.

### 2026-12-13 · 1 claves

| Clave del piloto | Fila exacta | Evidencia y localizador conservados |
|---|---|---|
| `W4405285128` | [fila 6](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L6) | `motivo_etapa2` de la fila enlazada |

### 2026-12-20 · 23 claves

| Clave del piloto | Fila exacta | Evidencia y localizador conservados |
|---|---|---|
| `W7138911676` | [fila 15](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L15) | `motivo_etapa2` de la fila enlazada |
| `W4404868183` | [fila 16](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L16) | `motivo_etapa2` de la fila enlazada |
| `W7241990778` | [fila 17](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L17) | `motivo_etapa2` de la fila enlazada |
| `W7134900205` | [fila 18](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L18) | `motivo_etapa2` de la fila enlazada |
| `W4206325157` | [fila 19](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L19) | `motivo_etapa2` de la fila enlazada |
| `W3161906559` | [fila 20](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L20) | `motivo_etapa2` de la fila enlazada |
| `W2133727307` | [fila 21](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L21) | `motivo_etapa2` de la fila enlazada |
| `W3204449497` | [fila 22](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L22) | `motivo_etapa2` de la fila enlazada |
| `W1577370705` | [fila 23](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L23) | `motivo_etapa2` de la fila enlazada |
| `W2213201536` | [fila 24](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L24) | `motivo_etapa2` de la fila enlazada |
| `W2019546779` | [fila 25](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L25) | `motivo_etapa2` de la fila enlazada |
| `W2130485792` | [fila 26](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L26) | `motivo_etapa2` de la fila enlazada |
| `W2171475148` | [fila 27](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L27) | `motivo_etapa2` de la fila enlazada |
| `W4387492937` | [fila 28](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L28) | `motivo_etapa2` de la fila enlazada |
| `W4400020954` | [fila 29](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L29) | `motivo_etapa2` de la fila enlazada |
| `W4385073874` | [fila 30](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L30) | `motivo_etapa2` de la fila enlazada |
| `W4311858218` | [fila 31](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L31) | `motivo_etapa2` de la fila enlazada |
| `W4405376743` | [fila 32](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L32) | `motivo_etapa2` de la fila enlazada |
| `W7140189198` | [fila 34](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L34) | `motivo_etapa2` de la fila enlazada |
| `W4319881075` | [fila 35](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L35) | `motivo_etapa2` de la fila enlazada |
| `W3199651620` | [fila 36](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L36) | `motivo_etapa2` de la fila enlazada |
| `W2145906432` | [fila 37](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L37) | `motivo_etapa2` de la fila enlazada |
| `W2160536524` | [fila 38](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L38) | `motivo_etapa2` de la fila enlazada |

### 2026-12-22 · 45 claves

| Clave del piloto | Fila exacta | Evidencia y localizador conservados |
|---|---|---|
| `W1495712467` | [fila 39](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L39) | `motivo_etapa2` de la fila enlazada |
| `W33605851` | [fila 40](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L40) | `motivo_etapa2` de la fila enlazada |
| `W1555191384` | [fila 42](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L42) | `motivo_etapa2` de la fila enlazada |
| `W2076402187` | [fila 43](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L43) | `motivo_etapa2` de la fila enlazada |
| `W2790823473` | [fila 44](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L44) | `motivo_etapa2` de la fila enlazada |
| `W2130311044` | [fila 45](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L45) | `motivo_etapa2` de la fila enlazada |
| `W4250862576` | [fila 46](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L46) | `motivo_etapa2` de la fila enlazada |
| `W1515209525` | [fila 47](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L47) | `motivo_etapa2` de la fila enlazada |
| `W3102588535` | [fila 51](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L51) | `motivo_etapa2` de la fila enlazada |
| `W2167427590` | [fila 53](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L53) | `motivo_etapa2` de la fila enlazada |
| `W2103912058` | [fila 56](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L56) | `motivo_etapa2` de la fila enlazada |
| `W2399729479` | [fila 57](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L57) | `motivo_etapa2` de la fila enlazada |
| `W1982283142` | [fila 58](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L58) | `motivo_etapa2` de la fila enlazada |
| `W1769989737` | [fila 59](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L59) | `motivo_etapa2` de la fila enlazada |
| `W2189000686` | [fila 60](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L60) | `motivo_etapa2` de la fila enlazada |
| `W1967195989` | [fila 61](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L61) | `motivo_etapa2` de la fila enlazada |
| `W2324096654` | [fila 66](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L66) | `motivo_etapa2` de la fila enlazada |
| `W2325923102` | [fila 67](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L67) | `motivo_etapa2` de la fila enlazada |
| `W4200230695` | [fila 68](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L68) | `motivo_etapa2` de la fila enlazada |
| `W4317615175` | [fila 69](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L69) | `motivo_etapa2` de la fila enlazada |
| `W4417539639` | [fila 73](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L73) | `motivo_etapa2` de la fila enlazada |
| `W2272042402` | [fila 74](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L74) | `motivo_etapa2` de la fila enlazada |
| `W2740307432` | [fila 76](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L76) | `motivo_etapa2` de la fila enlazada |
| `W4405775388` | [fila 84](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L84) | `motivo_etapa2` de la fila enlazada |
| `W4390048845` | [fila 89](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L89) | `motivo_etapa2` de la fila enlazada |
| `W4415421906` | [fila 104](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L104) | `motivo_etapa2` de la fila enlazada |
| `W4405931524` | [fila 107](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L107) | `motivo_etapa2` de la fila enlazada |
| `10.1145/1120694.1120697` | [fila 125](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L125) | `motivo_etapa2` de la fila enlazada |
| `10.5220/0006507302190225` | [fila 146](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L146) | `motivo_etapa2` de la fila enlazada |
| `W2760186826` | [fila 148](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L148) | `motivo_etapa2` de la fila enlazada |
| `W2893621800` | [fila 150](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L150) | `motivo_etapa2` de la fila enlazada |
| `W2937399832` | [fila 152](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L152) | `motivo_etapa2` de la fila enlazada |
| `W2092140509` | [fila 171](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L171) | `motivo_etapa2` de la fila enlazada |
| `10.3233/978-1-61499-676-7-161` | [fila 186](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L186) | `motivo_etapa2` de la fila enlazada |
| `10.2507/ijsimm11(4)1.193` | [fila 235](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L235) | `motivo_etapa2` de la fila enlazada |
| `10.1038/s44401-026-00117-9` | [fila 241](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L241) | `motivo_etapa2` de la fila enlazada |
| `10.65109/hwbd7426` | [fila 244](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L244) | `motivo_etapa2` de la fila enlazada |
| `10.5220/0002657404890492` | [fila 255](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L255) | `motivo_etapa2` de la fila enlazada |
| `10.5220/0002453500750080` | [fila 279](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L279) | `motivo_etapa2` de la fila enlazada |
| `10.1017/s0269888905000317` | [fila 280](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L280) | `motivo_etapa2` de la fila enlazada |
| `10.21203/rs.3.rs-4197325/v1` | [fila 281](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L281) | `motivo_etapa2` de la fila enlazada |
| `W2258198775` | [fila 283](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L283) | `motivo_etapa2` de la fila enlazada |
| `10.1007/s11245-008-9036-1` | [fila 302](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L302) | `motivo_etapa2` de la fila enlazada |
| `W1485087672` | [fila 380](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L380) | `motivo_etapa2` de la fila enlazada |
| `W1677686081` | [fila 381](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L381) | `motivo_etapa2` de la fila enlazada |

### 2026-12-23 · 7 claves

| Clave del piloto | Fila exacta | Evidencia y localizador conservados |
|---|---|---|
| `W2130863642` | [fila 507](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L507) | `motivo_etapa2` de la fila enlazada |
| `W2130256646` | [fila 508](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L508) | `motivo_etapa2` de la fila enlazada |
| `W2131480331` | [fila 509](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L509) | `motivo_etapa2` de la fila enlazada |
| `W7165746909` | [fila 510](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L510) | `motivo_etapa2` de la fila enlazada |
| `W2519125769` | [fila 511](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L511) | `motivo_etapa2` de la fila enlazada |
| `W7155966901` | [fila 512](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L512) | `motivo_etapa2` de la fila enlazada |
| `W2056265290` | [fila 513](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L513) | `motivo_etapa2` de la fila enlazada |

### 2026-12-24 · 63 claves

| Clave del piloto | Fila exacta | Evidencia y localizador conservados |
|---|---|---|
| `W7223121227` | [fila 519](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L519) | `motivo_etapa2` de la fila enlazada |
| `W4410404941` | [fila 524](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L524) | `motivo_etapa2` de la fila enlazada |
| `W2497874741` | [fila 525](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L525) | `motivo_etapa2` de la fila enlazada |
| `W1911903701` | [fila 526](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L526) | `motivo_etapa2` de la fila enlazada |
| `W201563358` | [fila 527](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L527) | `motivo_etapa2` de la fila enlazada |
| `W7161224003` | [fila 528](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L528) | `motivo_etapa2` de la fila enlazada |
| `W2952245401` | [fila 529](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L529) | `motivo_etapa2` de la fila enlazada |
| `W2400648181` | [fila 530](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L530) | `motivo_etapa2` de la fila enlazada |
| `W2131590212` | [fila 531](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L531) | `motivo_etapa2` de la fila enlazada |
| `W2514588022` | [fila 532](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L532) | `motivo_etapa2` de la fila enlazada |
| `W2735569652` | [fila 533](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L533) | `motivo_etapa2` de la fila enlazada |
| `W4210927892` | [fila 534](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L534) | `motivo_etapa2` de la fila enlazada |
| `W4417348094` | [fila 535](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L535) | `motivo_etapa2` de la fila enlazada |
| `W1529883528` | [fila 536](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L536) | `motivo_etapa2` de la fila enlazada |
| `W1972470233` | [fila 537](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L537) | `motivo_etapa2` de la fila enlazada |
| `W2010855491` | [fila 538](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L538) | `motivo_etapa2` de la fila enlazada |
| `W2017435659` | [fila 539](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L539) | `motivo_etapa2` de la fila enlazada |
| `W2963529363` | [fila 544](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L544) | `motivo_etapa2` de la fila enlazada |
| `W7167210501` | [fila 545](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L545) | `motivo_etapa2` de la fila enlazada |
| `W7225258514` | [fila 546](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L546) | `motivo_etapa2` de la fila enlazada |
| `W2073578776` | [fila 547](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L547) | `motivo_etapa2` de la fila enlazada |
| `W2080338380` | [fila 548](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L548) | `motivo_etapa2` de la fila enlazada |
| `W2727498108` | [fila 549](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L549) | `motivo_etapa2` de la fila enlazada |
| `W7225778180` | [fila 550](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L550) | `motivo_etapa2` de la fila enlazada |
| `W7251523862` | [fila 551](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L551) | `motivo_etapa2` de la fila enlazada |
| `W7220930677` | [fila 552](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L552) | `motivo_etapa2` de la fila enlazada |
| `W4404863412` | [fila 553](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L553) | `motivo_etapa2` de la fila enlazada |
| `W1553227658` | [fila 560](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L560) | `motivo_etapa2` de la fila enlazada |
| `W2051409319` | [fila 561](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L561) | `motivo_etapa2` de la fila enlazada |
| `W4385783247` | [fila 562](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L562) | `motivo_etapa2` de la fila enlazada |
| `W4403793726` | [fila 563](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L563) | `motivo_etapa2` de la fila enlazada |
| `SRC-003` | [fila 565](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L565) | `motivo_etapa2` de la fila enlazada |
| `W4397028772` | [fila 567](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L567) | `motivo_etapa2` de la fila enlazada |
| `W7111828212` | [fila 568](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L568) | `motivo_etapa2` de la fila enlazada |
| `W7134024130` | [fila 569](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L569) | `motivo_etapa2` de la fila enlazada |
| `W7160988562` | [fila 570](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L570) | `motivo_etapa2` de la fila enlazada |
| `W4415532933` | [fila 571](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L571) | `motivo_etapa2` de la fila enlazada |
| `W3154360074` | [fila 572](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L572) | `motivo_etapa2` de la fila enlazada |
| `W7152552949` | [fila 573](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L573) | `motivo_etapa2` de la fila enlazada |
| `W7225742120` | [fila 574](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L574) | `motivo_etapa2` de la fila enlazada |
| `SRC-S-1070` | [fila 578](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L578) | `motivo_etapa2` de la fila enlazada |
| `SRC-S-1032` | [fila 579](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L579) | `motivo_etapa2` de la fila enlazada |
| `SRC-S-0001` | [fila 580](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L580) | `motivo_etapa2` de la fila enlazada |
| `W4380486257` | [fila 581](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L581) | `motivo_etapa2` de la fila enlazada |
| `W3024064975` | [fila 584](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L584) | `motivo_etapa2` de la fila enlazada |
| `W7239473325` | [fila 610](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L610) | `motivo_etapa2` de la fila enlazada |
| `W7225471760` | [fila 611](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L611) | `motivo_etapa2` de la fila enlazada |
| `SRC-S-0259` | [fila 612](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L612) | `motivo_etapa2` de la fila enlazada |
| `W7239505276` | [fila 613](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L613) | `motivo_etapa2` de la fila enlazada |
| `W7239515272` | [fila 614](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L614) | `motivo_etapa2` de la fila enlazada |
| `W7239705695` | [fila 615](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L615) | `motivo_etapa2` de la fila enlazada |
| `W7233544000` | [fila 616](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L616) | `motivo_etapa2` de la fila enlazada |
| `W2256641276` | [fila 617](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L617) | `motivo_etapa2` de la fila enlazada |
| `W7239825939` | [fila 618](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L618) | `motivo_etapa2` de la fila enlazada |
| `W2261790196` | [fila 619](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L619) | `motivo_etapa2` de la fila enlazada |
| `W2397171753` | [fila 620](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L620) | `motivo_etapa2` de la fila enlazada |
| `W2398186315` | [fila 621](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L621) | `motivo_etapa2` de la fila enlazada |
| `W3129065358` | [fila 622](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L622) | `motivo_etapa2` de la fila enlazada |
| `W4391645829` | [fila 623](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L623) | `motivo_etapa2` de la fila enlazada |
| `W7239580970` | [fila 624](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L624) | `motivo_etapa2` de la fila enlazada |
| `W7239631131` | [fila 625](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L625) | `motivo_etapa2` de la fila enlazada |
| `W4379801496` | [fila 626](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L626) | `motivo_etapa2` de la fila enlazada |
| `W7135599665` | [fila 629](https://github.com/xiidigital/PartyRole-Spec/blob/3e471356f3840765fb40b3f8fbabc4f1097e3ae8/registro-investigacion/piloto.csv#L629) | `motivo_etapa2` de la fila enlazada |

## Reproducción del conteo

Desde una copia del repositorio, el siguiente procedimiento vuelve a calcular los conjuntos por clave exacta y comprueba que las 139 entradas y sus anclas correspondan a las filas actuales. No decide elegibilidad ni valida la interpretación científica:

```sh
python3 - <<'PY'
import csv, io, subprocess
from collections import Counter

PILOTO = "registro-investigacion/piloto.csv"
DOC_354 = "08-vacios-investigacion/actualizacion-sintesis-198i-20261226.md"
DOC_ACTUAL = "08-vacios-investigacion/sintesis-139i-residuales-pr04-20261226.md"
ACTUAL = "3e471356f3840765fb40b3f8fbabc4f1097e3ae8"
DOCUMENTO = "53f40eeaf37ae4a2bab94c5372620394ff6b4943"
CORTE = "ec0f4defc5d4ab12bf832d63f8583000c099e40a"

def filas(ref):
    raw = subprocess.check_output(
        ["git", "show", f"{ref}:{PILOTO}"], text=True, encoding="utf-8"
    )
    reader = csv.reader(io.StringIO(raw, newline=""))
    header = next(reader)
    previo = reader.line_num
    result = {}
    for values in reader:
        inicio = previo + 1
        previo = reader.line_num
        row = dict(zip(header, values))
        if row.get("etapa2") == "I":
            key = row["id"]
            assert key not in result
            result[key] = (inicio, row)
    return result

current = filas(ACTUAL)
cutoff = filas(CORTE)
doc354 = subprocess.check_output(
    ["git", "show", f"{ACTUAL}:{DOC_354}"], text=True, encoding="utf-8"
)
incluidas_354 = []
for line in doc354.splitlines():
    if "· [" in line and "../registro-investigacion/piloto.csv#L" in line:
        inicio = line.index("· [") + 3
        fin = line.index("](", inicio)
        incluidas_354.append(line[inicio:fin])

residual = set(current) - set(cutoff) - set(incluidas_354)
doc_actual = subprocess.check_output(
    ["git", "show", f"{DOCUMENTO}:{DOC_ACTUAL}"], text=True, encoding="utf-8"
)
inventario = []
for line in doc_actual.splitlines():
    if line.startswith("| `") and "| [fila " in line:
        fields = [part.strip() for part in line.strip("|").split("|")]
        key = fields[0].strip("`")
        referencia = fields[1]
        n = referencia.index("fila ") + len("fila ")
        fila = int(referencia[n:referencia.index("]", n)])
        ancla = int(referencia.split("#L", 1)[1].split(")", 1)[0])
        inventario.append((key, fila, ancla))
assert len(current) == 198
assert len(cutoff) == 7
assert len(incluidas_354) == 52 and len(set(incluidas_354)) == 52
assert set(incluidas_354).isdisjoint(cutoff)
assert set(incluidas_354) <= set(current)
assert len(residual) == 139
assert len(inventario) == 139
assert len({key for key, _, _ in inventario}) == 139
assert {key for key, _, _ in inventario} == residual
assert all(
    int(fila) == current[key][0] == int(ancla)
    for key, fila, ancla in inventario
)
fechas = Counter(current[key][1]["fecha"] for key in residual)
assert dict(fechas) == {
    "2026-12-13": 1, "2026-12-20": 23, "2026-12-22": 45,
    "2026-12-23": 7, "2026-12-24": 63,
}
print("I actual:", len(current))
print("I en corte PR-04:", len(cutoff))
print("I en #354:", len(incluidas_354))
print("I residuales con ancla exacta:", len(inventario))
print("Fechas:", dict(sorted(fechas.items())))
PY
```

La reproducción verifica la partición y cada ancla del inventario. La lectura científica y sus límites siguen siendo los que constan en las filas enlazadas y sus expedientes.
