# RQ-04 · Qué debe mantenerse fijo al comparar dos adscripciones

**Prueba de sensibilidad posterior al [panel de #431](../rq04-instancias-sensibilidad-20261227/README.md), 27 de diciembre de 2026 UTC.** La identidad del contexto importa antes de contar instancias. En SRC-0198, dos intervenciones de un mismo miembro en la misma comunidad pueden corresponder a peticiones distintas. La comunidad por sí sola no controla el contexto de la función en ese ejemplo. La petición tampoco es un segundo índice dentro de un contexto ya fijado.

## Límite y método

Se tomaron exclusivamente las [anclas RQ-04 de #432](../e05-rq218-trazas-20261227/pasajes.md#rq-04). De 16 pares con 20 localizadores se apartaron SRC-0001, SRC-0002 y SRC-0003, ya presentes en #431. Quedaron 13 claves y 17 localizadores, incluidos tres por cada una de SRC-0231 y SRC-0232. La coincidencia de SRC-S-0001 con la cifra de SRC-0001 no las hace equivalentes.

El índice indica dónde se usó una obra. Para interpretar cada pasaje se volvió a la constancia de lectura registrada, con su edición, o al fragmento OWL preservado. No se releyeron originales privados. Se aplicaron las mismas [seis pruebas](../rq04-instancias-sensibilidad-20261227/diseno.md) sin recodificar el panel ni considerar las menciones como evidencia suficiente. Esta nota registra únicamente los cambios de soporte y los controles que afectan su interpretación. No agrega decisiones a E-05.

## Cambios de soporte

**T · Función distinguible del portador.** (1) En Osman, Sierra y Schorlemmer, SRC-0198, *Charters for Self-Evolving Communities*, EUMAS 2013, pp. 114–118, §2.1 y §§3.1–3.2, se distinguen miembros y peticiones. Solicitante y voluntario se determinan por petición. (2) Es posible mantener fijo el miembro al especificar qué función se examina. Por eso hay soporte local para T. (3) El plazo de una obligación no delimita la vigencia del papel. La descripción de la función por petición no proporciona un objeto numerado para dos altas en esa misma petición. [Registro de lectura](../adenda-171-olas01-05-20261224/datos.json#L43-L60) y [piloto, línea 530](../../../piloto.csv#L530).

**Contraprueba de granularidad para D.** Construcción analítica, sin atribuir el caso a los autores. Supóngase un miembro que interviene como voluntario en las peticiones p y q dentro de una comunidad. Si se oculta la petición quedan dos observaciones con iguales miembro, comunidad y función. Al reponer p y q cambia el referente de la función. Si se fuerza p = q, el ejemplo deja de aportar un discriminante. Añadir una fecha común tampoco lo restituye. Esto refuta la suficiencia de fijar solo la comunidad para este caso. No contradice el índice local de SRC-0413, que se interpreta dentro de otra propuesta.

**T bajo una lectura estructural.** En SRC-0185, Mustafa et al., el papel estructural de quien asigna o recibe se distingue de las partes y de las posiciones normativas. La activación de una regla constituye un relator normativo. Para T se puede aceptar la distinción funcional si se admiten lugares estructurales, como en la lectura relacional de #431. Si se exige que una función se asigne por un referente explícito, se conserva como límite. En ambos casos, contar relaciones normativas no acredita el número de adscripciones de rol. [Cotejo](../cotejo-cuatro-textos-20261223/README.md#L13) y [piloto, línea 510](../../../piloto.csv#L510), edición editorial §§2–3, §5 tabla 1 y defs. 5.1–5.2, manuscrito aceptado pp. físicas 5, 7–8 y 11. Ambas manifestaciones aportan un solo contraste.

## Dos falsos positivos

- **O y D.** En SRC-0267 el identificador de la def. 1 individúa el compromiso. Dos compromisos identificados por separado podrían concernir a las mismas partes sin duplicar sus adscripciones. Además, transferir el sujeto cambia el portador controlado. [Udupi y Singh, AAAI 2006, pp. 722–724, fig. 1 y defs. 1–2](../segunda-lectura-otras-20261226/decisiones.csv#L2). No hay un segundo testimonio del índice de instancia de Ward.
- **O, V y G.** Para W4404868183, el [acta textual, líneas 13–15](../adenda-vinculos-documentales-69I-20261224/actas-conservadas/seguimiento-etapa-2-W4404868183-392.md#L13-L15) separa nombramiento, acto que asigna clase e impartición. La edición de 2025, §3.3 fig. 3 pp. 288–289 y §4 fig. 5 pp. 291–292, permite distinguir esos actos. Dos encargos de clase no obligan a postular dos nombramientos. El horario no fija la duración del vínculo ni prueba baja y reingreso. La resolución de inclusión vigente se consulta en el [piloto, línea 16](../../../piloto.csv#L16), no en el estado preliminar del acta.

## Sensibilidad y límites

El [desglose reproducible](variacion.csv) parte del escenario AHMC de #431. T tiene 11 fichas con soporte explícito. Contar solo SRC-0198 como aporte da 12. Admitir también la lectura estructural de SRC-0185 da 13. Son recuentos condicionales de fichas, no estimaciones de familias independientes. Si se retira SRC-0198 se pierde el contraejemplo de la petición, aunque se mantenga el contraste normativo. Si se retira SRC-0185 persiste el de la petición. Quitar ambas restituye el punto de partida. La prueba posterior no sustituye la selección previa.

Para O se mantiene el límite entre describir una función o un acto de asignación e identificar una instancia del vínculo de rol. Para V no se transfiere el tiempo de una promesa, una actividad o un plazo a la adscripción. No surge soporte suficiente nuevo en D, R ni G para decidir igualdad de intervalo, rectificación o reingreso. Retirar SRC-0413 sigue eliminando el único índice local acreditado en el ensayo. La columna de procedencia de [control.csv](control.csv) conserva el tipo de ancla de #432 y la columna de límite explicita por qué no se promueven las restantes analogías. Ninguna conclusión sobre ejercicio, mandato, brecha o saturación.

## Reproducción

Desde esta carpeta, ejecutar `python3 -B verificar.py /ruta/PartyRole-Spec` con la historia de #432. Si el repositorio local llega solo a la cabeza revisada de #431, usar `--pasajes ruta/pasajes.md` con el blob exacto de #432. El fichero de [insumos](insumos.csv) distingue ambos cortes. Las líneas del piloto son físicas. El lector puede contrastar las anclas con los registros, sin descargar textos. El script comprueba el conjunto, la procedencia, la separación de paneles y las variantes de recuento. No automatiza el juicio de lectura.
