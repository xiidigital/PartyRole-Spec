# Cobertura y estados de evidencia de rol

Paquete sintético reproducible de seguimiento a #8. El fixture distingue cuatro resultados de evidencia: asignación no acreditada, registro completo sin fila para el alcance, declaración explícita de vacancia por una fuente y asignación registrada sin constancia de ejercicio. Incluye controles para una afirmación en otro contexto, una asignación fuera del intervalo, una asignación con solapamiento parcial y otra que solo toca el extremo del intervalo consultado.

## Precisión del criterio

Una fuente de asignaciones con cobertura completa puede permitir la frase acotada «en este registro no figura ninguna asignación para esta posición, contexto e intervalo». Eso no demuestra por sí solo que la posición exista formalmente, esté habilitada para cubrirse o haya sido declarada vacante. El fixture codifica por separado evidencia de existencia de una posición y una afirmación positiva de vacancia; esta última se presenta como declaración sintética de su fuente, no como verdad jurídica verificada. La cobertura completa sola no genera vacancia. Las filas de asignación requieren identidad coincidente de posición, tipo y contexto, y solapamiento de intervalos válidos. Para este fixture, `[inicio, fin)` usa fechas ISO, inicio inclusivo y fin exclusivo; tocar un extremo no es solapamiento. No se generaliza a otros calendarios ni convenciones temporales.

Solo se reconoce una declaración con tipo explícito `explicit_vacancy_declaration` y alcance exactamente coincidente de posición, tipo, contexto e intervalo; una cadena descriptiva no tipada no basta. Si una asignación y una declaración explícita contradicen el mismo alcance, el verificador rechaza esa entrada como fuera del fixture en vez de resolverla. La ausencia de fila o triple nunca se usa para inferir una afirmación de vacancia. Si hay una asignación, pero el registro de actividad parcial no contiene un acto, la salida es «sin evidencia de ejercicio en los registros disponibles», no «no ocurrió ejercicio». La lógica sirve solo para estos ejemplos con contexto e intervalo explícitos; no es regla universal, especificación de PartyRole ni razonamiento OWL.

## Anclajes ya publicados

| Diferencia | Evidencia existente | Límite preservado |
|---|---|---|
| No se documenta titular ≠ vacancia | [#8, comentario de relevo](https://github.com/xiidigital/PartyRole-Spec/issues/8#issuecomment-7716859061); [F-0001](https://github.com/xiidigital/PartyRole-Spec/blob/main/08-vacios-investigacion/registro-hallazgos.md#seguimiento-pr-03) | Cero ocupantes inferidos no implica vacancia. |
| Vacancia local bajo cobertura declarada | [Relevo ORG/Popolo: resultados y contraejemplo](https://github.com/xiidigital/PartyRole-Spec/blob/main/02-bibliografia/relevo.md#resultados) | El cálculo exige alcance, intervalo, enlaces y cobertura explícita; retirar cobertura suspende el resultado. Una declaración sobre otra posición o contexto no se traslada. |
| Asignación y participación son datos diferentes | [Episodios: asignación y participación](https://github.com/xiidigital/PartyRole-Spec/blob/main/02-bibliografia/episodios.md#caso-y-criterio); [criterio del reclamo #105](https://github.com/xiidigital/PartyRole-Spec/issues/105) | Las actividades observadas no fechan por sí solas una asignación; asignación tampoco acredita realización. |
| Unidades ontológicas sin equivalencia | [BFO SRC-0006](https://github.com/xiidigital/PartyRole-Spec/blob/main/02-bibliografia/SRC-0006.md), [gUFO SRC-0007](https://github.com/xiidigital/PartyRole-Spec/blob/main/02-bibliografia/SRC-0007.md), [DnS](https://github.com/xiidigital/PartyRole-Spec/blob/main/02-bibliografia/dolce.md#contraste-con-bfo-y-gufo) | Particular dependiente, tipo antirrígido y concepto definido se mantienen como lecturas distintas de los artefactos. |
| Identidad contextual | [#156](https://github.com/xiidigital/PartyRole-Spec/issues/8#issuecomment-7792158656) y [#158](https://github.com/xiidigital/PartyRole-Spec/pull/158) | Los IDs técnicos y el caso sintético no identifican una instancia ontológica ni prueba de ejercicio. |
| Recuperación por procedencia | [#166](https://github.com/xiidigital/PartyRole-Spec/pull/166) | La traza recupera IDs sintéticos asociados por tabla; no determina cuál asignación participó. |

El aporte estrecho del candidato es hacer que un solo control no colapse estos estados al probar qué afirmación permite cada cobertura, fecha y contexto. No agrega fuentes ni cambia las interpretaciones ontológicas ya registradas.

## Tabla de decisión del fixture

| Caso | Posición/contexto/intervalo | Registro de asignaciones | Evidencia de vacancia | Ejercicio | Salida limitada |
|---|---|---|---|---|---|
| A | POS-01 / ORG-01 / abril 2026 | Parcial; cero filas | Ninguna | Registro parcial | Asignación no acreditada; vacancia indeterminada |
| B | POS-01 / ORG-01 / abril 2026 | Completo para alcance; cero filas | Ninguna | Registro parcial | No figura una asignación en ese registro y alcance; no se establece vacancia |
| C | POS-01 / ORG-01 / abril 2026 | Completo para alcance; cero filas | La fuente declara vacante exactamente ese alcance | No inferido | La fuente declara vacancia para ese alcance |
| D | POS-01 / ORG-01 / abril 2026 | Completo; consta ASG-01 para P-17 | Ninguna | Parcial; cero actos registrados | Asignación documentada; ejercicio sin evidencia disponible |
| E | POS-01 / ORG-01 / abril 2026 | La fuente cubre ORG-02 | Declara vacante en ORG-02 | Parcial | La cobertura/afirmación de otro contexto no resuelve ORG-01 |
| F | POS-01 / ORG-01 / abril 2026 | Completo para abril; ASG-OUT es de marzo | Ninguna | Parcial | ASG-OUT no intersecta abril; no establece vacancia |
| G | POS-01 / ORG-01 / abril 2026 | Completo; ASG-PARTIAL es del 10 al 20 de abril | Ninguna | Parcial | El solapamiento parcial cuenta como fila en alcance |
| H | POS-01 / ORG-01 / abril 2026 | Completo; ASG-TOUCH empieza el 1 de mayo | Ninguna | Parcial | Tocar el extremo final exclusivo no es solapamiento |

La cobertura del caso B o F informa solo lo registrado para una posición/contexto/intervalo exactos. No resuelve la habilitación formal de una posición. El caso C conserva la fuente de la afirmación y no la convierte en conclusión independiente del modelo.

```mermaid
flowchart LR
  A[Sin fila y cobertura parcial] --> U[Asignación no acreditada<br/>vacancia indeterminada]
  B[Cobertura completa exacta<br/>sin fila ni declaración] --> R[No figura en el registro<br/>vacancia no establecida]
  C[Cobertura completa exacta<br/>fuente declara vacancia] --> V[Vacancia declarada<br/>solo en ese contexto/intervalo]
  D[Asignación documentada<br/>sin acto en registro parcial] --> X[Ejercicio sin evidencia<br/>no prueba de inactividad]
  E[Declaración/cobertura<br/>de otro contexto] -. no se traslada .-> U
  F[Asignación totalmente fuera] --> R
  G[Asignación con solapamiento parcial] --> D
  H[Empieza en el extremo final exclusivo] --> R
  N[Ausencia de fila o triple] -. no implica .-> V
  K[Cobertura completa sola] -. no implica .-> V
```

## Reproducción

Requiere Python 3 estándar, sin red ni dependencias externas. Desde este directorio:

```sh
python3 verificar.py entrada.json > run-1.json
python3 verificar.py entrada.json > run-2.json
cmp run-1.json run-2.json
cmp run-1.json resultado-esperado.json
sha256sum -c SHA256SUMS
```

`verificar.py` compara identidad y contexto de forma exacta e intersección de intervalos `[inicio, fin)` para filas de asignación; aplica aserciones para los ocho casos, un control de declaración no tipada y uno de evidencia contradictoria (rechazada como fuera del fixture). Los nombres de campos e identificadores técnicos se conservan; las etiquetas de salida, explicaciones y límites se presentan en español. No parsea OWL/RDF, no cambia ni valida las ontologías, no prueba cobertura de un corpus real y no es un razonador sobre mundo abierto o cerrado. La evidencia de las fuentes enlazadas se limita a sus cotejos ya publicados; el fixture no los amplía.
