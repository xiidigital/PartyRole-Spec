# Propuesta para #131 · Entrega versionada de cobertura parcial de roles

**Borrador no operativo, 27 de diciembre de 2026 UTC.** La decisión que se propone a César Benjamín en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) es si admite, en la siguiente revisión del calendario, una entrega intermedia de Fase 1 y permite ensayar una comparación exploratoria acotada a evidencia ya extraída. La aceptación de este documento en el repositorio solo conservaría la propuesta. No constituye autorización, entrega, cambio de fase ni decisión de elegibilidad.

La [nota de #425](replicacion/fase-1-roles/ronda-cobertura-parcial-no-saturacion.md) documenta el alcance de las gestiones de #424 y las condiciones de reapertura. Aquí se propone **qué podría entregarse, cómo comprobarlo y cuándo abstenerse de comparar**. El investigador podría diferir la decisión sin cambiar el calendario registrado ni generar trabajo de recuperación.

## Punto de partida verificable

La base documental es [#428, dee02c8e28339c46ee58934d43dc28b3d632a1a9](https://github.com/xiidigital/PartyRole-Spec/commit/dee02c8e28339c46ee58934d43dc28b3d632a1a9). El corte bibliográfico de E-05 sigue siendo el 12 de diciembre de 2026. Las fechas posteriores de gestión identifican cuándo se documentó la evidencia.

| Unidad y ancla | Lectura del corte |
|---|---|
| Combinaciones de recuperación de roles, [#240](https://github.com/xiidigital/PartyRole-Spec/pull/240) y [estado histórico](../STATUS.md#L240-L244) | 22/22 ejecutadas. Las apariciones por consulta pueden repetirse. Esta cobertura operativa no mide selección, cobertura de otras líneas ni saturación. |
| Claves de la cohorte fija, [saldo conciliado en #420](replicacion/fase-1-roles/e05-saldo419-posibles-20261227/README.md) | 797 decisiones definitivas de 2346 claves. Las 1549 pendientes se dividen en 1538 P y 11 A. Una decisión definitiva puede tener un resultado distinto de inclusión. |
| Manejo documental de esas mismas pendientes, [balance del saldo](replicacion/fase-1-roles/e05-saldo419-posibles-20261227/saldo/balance.json) | 365 claves con cierre de ruta o gestión concreta, 25 con otros límites históricos, 11 A sin reapertura y 1148 sin cierre de acceso acreditado. Es una partición administrativa histórica de #420. No se recalcula con actuaciones posteriores ni se atribuye una única ruta a cada clave. |
| Inclusiones del [piloto](piloto.csv) y [desglose de #423](replicacion/fase-1-roles/e05-indice-rq-delta14-422-20261227/README.md) | 292 I globales en 875 filas del piloto. Hay inclusiones externas a la cohorte fija. Solo en el incremento de 14 hay cinco fijas y nueve externas. Ese incremento no da el reparto de las 292. Los complementos de #427 y #428 quedan fuera de las I. |
| Cobertura propia de citas, [#421](../STATUS.md#L932-L936) | 275/292 con recibo entrante terminal y 276/292 con lista saliente propia. Faltan 17 y 16 respectivamente. Una misma I podría tener ambas carencias. Un par de citas ajeno no sustituye el recibo de la obra. |

```mermaid
flowchart TD
    F["2346 claves fijas"] --> D["797 decisiones definitivas"]
    F --> P["1549 pendientes"]
    P --> E["Selección · 1538 P y 11 A"]
    P --> G["Otra vista de las mismas 1549 · gestión en #420"]
    G --> R["365 con cierre de ruta o gestión"]
    G --> L["25 con otros límites"]
    G --> A["11 A sin reapertura"]
    G --> S["1148 sin cierre acreditado"]
    I["292 I globales · incluyen externas"] --> C["275 con recibo entrante"]
    I --> B["276 con lista saliente"]
```

El diagrama representa dos universos con solapamiento. Las dos vistas de pendientes se comprueban por separado. Para obtener un flujo completo faltarían, como mínimo, la correspondencia entre apariciones, claves, manifestaciones e informes, la distribución por etapa y motivo y la intersección de coberturas por dirección. Este resumen no aporta esos cruces ni una cifra de informes inequívocamente no recuperados. Se dejarían como indeterminados hasta disponer de conciliación trazable.

## Inventario propuesto para una entrega futura

Se reutilizaría la [proyección histórica confirmada en #420](replicacion/fase-1-roles/e05-saldo419-posibles-20261227/saldo/proyeccion-1549-SOLO-SI-419.csv) por referencia. Se registrarían únicamente cambios sustentados y enlaces a sus antecedentes. Una clave podría enlazar varias manifestaciones y cada manifestación, varias gestiones. Se conservarían por separado la decisión científica vigente y estas descripciones de reporte.

| Descripción | Unidad y prueba mínima | Consecuencia para el reporte |
|---|---|---|
| Expediente en espera | Clave con impedimento identificado, evidencia enlazada y condición concreta de desbloqueo, por ejemplo versión pendiente de cotejo. | Conservar P o A según el registro. Indicar qué falta y quién puede revisarlo. |
| Gestión cerrada | Actuación con vía, fecha, resultado y ancla verificable. Un 403 documentado cierra ese intento. | Conservar el resultado aun si otra vía obtiene después el informe. Un error interno sin recibo no acredita un estado HTTP. |
| Informe inequívocamente no recuperado en el corte | Manifestación exacta cuya obtención se buscó y para la cual el inventario de vías autorizadas del alcance está conciliado, con resultados terminales, sin copia recuperada ni gestión pendiente que pueda alterar ese balance. | Informar solo para esa manifestación, alcance y fecha. Si no se puede probar el conjunto de vías o la identidad, dejar la recuperación indeterminada. Nunca convertirlo en exclusión ni indisponibilidad universal. |
| Caso aún por investigar | Clave sin fundamento suficiente para describir el impedimento o sin conciliación de resultados. | Señalar la pregunta pendiente. La ausencia de cierre no acredita que exista una vía nueva ni autoriza buscarla. |

La espera y la investigación pendiente describen el expediente. Las otras dos categorías corresponden a unidades distintas y pueden coexistir con la espera. Un original recuperado que aún exige cotejo de identidad puede seguir pendiente de decisión. Los 1148 sin cierre acreditado tampoco constituyen automáticamente 1148 casos sin investigar.

**Esquema mínimo por razón.** Cada fila de resumen identificaría versión, unidad de cuenta, estado y etapa vigentes, razón principal documentada, número de claves distintas, número de informes identificados, casos sin identidad resuelta, evidencia de origen y condición de revisión. El detalle enlazado conservaría clave, identificador de manifestación, identificador de gestión, fecha, responsable, resultado, ancla o huella, restricciones y cambio respecto de la versión anterior. Se distinguirían acceso, licencia, identidad o versión, falta de índice, traducción, alcance, lectura pendiente y motivo indeterminado solo cuando proceda. Las razones secundarias se anotarían sin sumar otra clave. Cuando no se pueda escoger una razón principal con evidencia, se declararía indeterminada. El resumen público omitiría cuerpos, textos restringidos y datos privados.

## Condiciones para presentar y utilizar el corte

1. **Fijar la entrega.** Tras una decisión favorable, identificar versión, responsable, fecha, commit y huellas del piloto, saldo, evidencias de citas y fichas usadas. Distinguir explícitamente la fecha de búsqueda de la fecha de compilación. Conservar el corte anterior y documentar cada diferencia. Una modificación sin antecedente bloquearía la entrega hasta aclararla.
2. **Conciliar las unidades.** Exigir 797 + 1549 = 2346, 1538 + 11 = 1549 y 365 + 25 + 11 + 1148 = 1549 en la base de referencia. Comprobar además igualdad de conjuntos de claves entre vistas, sin duplicados ni pérdidas. Conciliar las direcciones por ID dentro de las 292 I. Separar las reservas externas, las gestiones posteriores y los datos indeterminados. Una suma correcta por sí sola no acredita esas coincidencias.
3. **Acotar una comparación.** Antes de examinar resultados, fijar una RQ, la unidad, el propósito común, la pregunta discriminante y las fichas incluidas. Por ejemplo, para [RQ-04](../00-proyecto/preguntas-investigacion.md#L8) se podría preguntar qué evidencia distingue dos instancias con igual portador y contexto. Exigir para cada celda fuente, manifestación, pasaje o axioma, alcance de lectura y excepción o contraejemplo. Separar declaración, interpretación e inferencia con sus premisas. Si faltan dos casos comparables, entregar solo el inventario y aplazar el contraste.
4. **Examinar sensibilidad.** Formular una lectura inicial con las I que tengan evidencia primaria pertinente y localizable. Repetir la comparación, sin reabrir búsquedas, incorporando por separado las variantes históricas y fuentes de menor transparencia ya admisibles, y después los complementos documentales identificados como tales. Agrupar versiones vinculadas para observar si la inferencia depende de contar una misma familia varias veces. Por celda registrar qué soporte cambia, se mantiene o queda indeterminado y por qué. Mostrar ambas lecturas si divergen. Para cada razón de espera, indicar qué evidencia ausente podría contradecir la conclusión. Si falta material para un escenario, marcarlo sin evaluar. No imputar resultados a pendientes ni presentar estabilidad local como saturación.
5. **Limitar el uso.** Solo una comparación que supere esos controles podría circular como hipótesis exploratoria de Fase 1 con sus reservas. Un cambio de conclusión o una dependencia de una sola familia se destacaría expresamente. El [paso formal a Fase 2](../ROADMAP.md#L6-L7) seguiría pendiente de decisión e incidencia propia.

## Controles contra conclusiones indebidas

| Ejemplo rechazado | Motivo |
|---|---|
| Informar 2346 decisiones definitivas sumando las 1549 P/A a 797 | Confunde una partición contable con el término del cribado. |
| Declarar 365 obras irrecuperables o tratar una copia relacionada como la obra exacta | El cierre se aplica a la gestión y la identidad requiere evidencia propia. |
| Dividir 292 por 2346 como tasa de inclusión fija o sumar 17 y 16 como obras distintas | Mezcla poblaciones o presupone conjuntos disjuntos. |
| Afirmar saturación por 22/22, una cola vacía o el lote de doce detenido en #424 | Ninguno demuestra una ronda completa sin nuevas obras elegibles. El lote se conserva sin reintentos ni particiones. |
| Usar PRISMA para reclasificar reservas o ratificar enmiendas | Una guía de comunicación no decide la elegibilidad del proyecto. |

## Referencias de contraste pendientes de formalización

El fundamento operativo de cualquier entrega seguiría siendo el protocolo de PartyRole. Las referencias siguientes sirven únicamente para discutir la forma del reporte. Sus identificadores son locales a esta propuesta. Antes de invocarlas como fuentes incorporadas al proyecto quedaría pendiente verificar los permisos de cada edición, conservar los originales que corresponda y vincularlos a identificadores del catálogo. Esta propuesta no acredita ese archivo.

| Referencia local | Pasaje consultado el 27 de diciembre de 2026 UTC | Límite de la referencia |
|---|---|---|
| PRISMA-16a | PRISMA 2020, lista ampliada, apartado de resultados de selección, ítem 16a, p. 7 | Se usó la lista oficial. El artículo BMJ n160 queda como referencia bibliográfica sin lectura directa. |
| PRISMA-flujo | PRISMA 2020, página del diagrama, explicación inicial y distinción de plantillas por origen de los registros | No se reprodujo una plantilla ni se validó el flujo del proyecto contra ella. |
| MECIR-R59 | Edición de febrero de 2022, R59, *Studies awaiting classification*, recomendación y justificación | Consulta dirigida de la entrada R59. El criterio se refiere a revisiones de intervenciones. |
| Handbook-4 | Lefebvre et al., *Searching for and selecting studies*, actualización de marzo de 2025, versión 6.5.1, §4.4.10 y pasos de §4.6.3 sobre vinculación de informes | El enlace a la edición corriente puede cambiar. No atribuir a una versión posterior los pasajes de este corte. |

Como analogía de reporte, [PRISMA 2020, Page et al., BMJ 372:n160](https://www.bmj.com/content/372/bmj.n160), [lista ampliada, ítem 16a, p. 7](https://www.prisma-statement.org/prisma-2020-checklist) y [diagrama oficial](https://www.prisma-statement.org/prisma-2020-flow-diagram) orientan a distinguir registros, informes buscados y no recuperados, informes evaluados, motivos de exclusión y estudios incluidos. Se consultaron la lista ampliada y la página del diagrama el 27-12-2026 UTC. El acceso directo al artículo de BMJ no estuvo disponible. El diagrama de esta propuesta es propio y parcial.

[MECIR, edición de febrero de 2022, R59](https://www.cochrane.org/sites/default/files/uploads/PDFs/MECIR/MECIR%20Version%20February%202022.pdf#page=93) recomienda describir los estudios terminados potencialmente elegibles aún sin incorporar y considerar cómo afectan a la estabilidad de los resultados. El [Handbook de Cochrane, capítulo 4, versión 6.5.1, §§4.4.10 y 4.6.2–4.6.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04) distingue la espera de clasificación y la vinculación de varios informes de un estudio. Estas referencias metodológicas, consultadas el 27-12-2026 UTC, inspiran la separación de unidades y el examen de sensibilidad. No se equiparan las P/A con estudios terminados potencialmente elegibles ni se declara conformidad con esas guías.

## Seguimiento propuesto para [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131)

César Benjamín sería el responsable de decidir. La revisión quedaría pendiente hasta la siguiente evaluación del calendario. Su único registro aquí es este borrador vinculado a #131. Para incorporarlo al seguimiento ordinario faltaría enlazar la decisión desde el estado, el índice y la bitácora, con su fecha y alcance efectivos. La mera publicación del borrador no ejecuta ese registro.

**Paso mínimo propuesto.** En la próxima revisión, el investigador podría registrar en #131 si admite o difiere una entrega parcial para una sola comparación, con alcance, responsable y fecha de revisión. Hasta esa decisión no se produciría el inventario propuesto ni se iniciaría el ensayo. Seguirían vigentes [E-05 y las reglas de cierre](../01-protocolo-investigacion/protocolo-investigacion.md#L67-L108). [E-06 y E-08](../01-protocolo-investigacion/enmiendas.md#L38-L65) conservarían su condición de propuestas. Cualquier cambio de estrategia, criterio o extracción requeriría documentar previamente su motivo e impacto conforme al [protocolo](../01-protocolo-investigacion/protocolo-investigacion.md#L51-L53).

Una reapertura requeriría evidencia nueva, lícita y verificable que cambie el impedimento concreto. Se enlazarían el antecedente, el hecho nuevo y el alcance permitido antes de cualquier actuación. La fecha del calendario, la aceptación de un corte o el mero paso del tiempo no autorizan reintentos.

**Para el cierre final** quedarían la resolución documentada de la selección pendiente, la conciliación de duplicados, versiones y resultados por etapa, la cobertura de referencias y citas sobre las incorporaciones hasta acreditar una ronda completa sin nuevas obras elegibles, las extracciones y comparaciones justificadas y la conciliación del mapa por cada línea. Mientras falten textos o índices se informarían cobertura parcial y pendientes por separado. El cierre de esta entrega intermedia, si se aprueba, no sustituiría esas condiciones.
