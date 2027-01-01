# E-05 · W2288284502: I parcial de etapa 2

## Identidad y manifestación cotejada

El corte fijo identifica W2288284502 como Mattijs Ghijsen, *Methods and models for the design and study of dynamic agent organizations* (tesis doctoral, Universiteit van Amsterdam, 2014; ISBN 9789462591240 según el registro de identidad). La manifestación leída es el extracto institucional del capítulo 2, recuperado de [UvA](https://pure.uva.nl/ws/files/2046965/137847_06.pdf). La cubierta coincide en título, autor y año. El archivo tiene ocho páginas físicas: cubierta y páginas impresas 9–15. La ISBN proviene del registro de identidad y no aparece en esta copia parcial.

El extracto se mantuvo en custodia local privada, con 279.070 bytes y SHA-256 `a29fc02a55bd00353bc08976f424346832d6e3bae8e1ccae6b09a07b7715025b`. La copia no se incorpora al repositorio ni se redistribuye; no se acreditó licencia abierta y se respetó la limitación de uso personal comunicada para UvA. Este expediente contiene referencias y metadatos de verificación, no el PDF.

## Evidencia localizada y disposición

En §2.2, p. 10 impresa (p. 3 física), el texto distingue estructura organizacional y comportamiento, presenta agente y tarea como elementos del modelo y relaciona ambos mediante `assigned-to`; permite más de una tarea por agente. Describe la estructura social mediante roles organizacionales de agentes y relaciones entre roles, y menciona relaciones de autoridad y de trabajo. Distingue esa estructura de interacción/comunicación y separa tareas operacionales de tareas de gestión que actúan sobre la organización.

La primera lectura y una segunda lectura independiente concordaron en que el pasaje aporta evidencia textual pertinente para una inclusión parcial de etapa 2 bajo RQ-03, RQ-04 y RQ-05. El alcance se limita a esa representación organizacional explícita. El pasaje no determina por sí solo una entidad de rol independiente del agente ni una identidad persistente o temporal de la adscripción. No acredita continuidad tras retiro/reingreso, autoridad jurídica, mandato ni acto. No se leyó la tesis completa ni se infiere un comportamiento de sistema a partir del modelo conceptual.

Se conserva `etapa1 = P`: el resumen exacto asignable a la identidad no permitía delimitar este mecanismo. Se propone `etapa2 = I` parcial por el pasaje localizado. No se altera ninguna cita, recibo o lista saliente.

## Efecto condicionado y orden

La integración, si supera la revisión independiente y las puertas del repositorio, cambiaría la cohorte fija de 815 a 816 decisiones de 2.346 (34,78 %) y el saldo de 1.531 a 1.530 P/A (1.519 P y 11 A). El piloto pasaría de 898 a 899 filas, las I globales de 314 a 315 y el catálogo de 433 a 434 fuentes en el predecesor acumulado exacto. Estas son proyecciones del PR, no cifras de `main`. Fase 1 continúa abierta; no se declara saturación.

La verificación toma como predecesor acumulado exacto `de60b868f36ff7e8200086750a7cf5f58850c714`; la reserva provisional SRC-0453 y el orden propuesto después de #460–#467 constan en [#76, comentario 8205862125](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8205862125). Este expediente no modifica las ramas de esos PR ni la cobertura integrada.

El verificador obtiene el delta real de `BASE..HEAD` con Git y exige igualdad exacta con `decision.json.changed_paths`. También inspecciona todos los archivos presentes en el directorio candidato, incluso los ignorados, y rechaza cualquier ruta que no exista en el árbol Git candidato. Rechaza los PDF que se agregan al delta y los que aparecen localmente sin seguimiento; permite que PDF históricos permanezcan intactos y no trata una modificación o eliminación histórica como una incorporación nueva.

Esta cobertura atiende la observación de [revisión 5117589126](https://github.com/xiidigital/PartyRole-Spec/pull/468#discussion_r5117589126). La regresión usa un PDF sintético de cero bytes y lo elimina al terminar; también comprueba que un PDF histórico modificado o eliminado no se clasifique como una adición. No accede a PDF privados.

## Reproducción

Desde un checkout con el commit base exacto disponible, ejecutar:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-w2288284502-20261230/verificar.py --repo . --candidate-dir . --pruebas
```

La verificación no necesita el PDF privado ni conexión de red. Si se tiene autorización personal para verificar el ejemplar en el entorno privado donde se conserva, se puede añadir `--pdf <ruta-privada>`; el programa comprueba sus bytes y SHA-256, sin copiar el archivo. Los controles negativos rechazan el cambio de P en etapa 1, la duplicación de identidad, la desvinculación entre fuente e identidad, la mutación de P en los insumos de saldo y adjudicación semántica, una lista `changed_paths` incompleta y un PDF vacío sintético no rastreado.
