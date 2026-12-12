# Ensayo sintético de selección y conciliación

PR-02 · [Incidencia #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Estado](../../STATUS.md#pr-02) · [Índice](../../incidencias/indice.md#pr-02) · [Protocolo 1.0](../../01-protocolo-investigacion/protocolo-investigacion.md#decisiones-y-control)

Todos los títulos, autores, DOI, lotes y pasajes son ficticios. T01–T12 identifican filas exclusivamente dentro de este ejercicio. Alfa y Beta permiten comprobar la conservación de procedencias. El [piloto observado](../balance-piloto.md) conserva sus propios denominadores.

## Procedimiento de repetición

1. Abrir únicamente las [entradas en orden de ingreso](entradas.csv). En una copia vacía de las columnas del [piloto](../piloto.csv), anotar fecha, responsable, ID, etapa 1, motivo, etapa 2 y pendiente. El [registro de decisiones](decisiones.csv) utiliza el ID de la fila retenida y el motivo de la segunda etapa. Ocultar ese registro durante la repetición.
2. Normalizar el DOI en minúsculas y retirar el prefijo URL. Si falta, cotejar título sin diferencias de caja o puntuación, primer autor y año. Dentro de cada coincidencia comparar versión y contenido. Conservar el orden y ambos lotes al vincular un duplicado con su representante.
3. Antes de leer la columna de texto, clasificar por metadatos y resumen con la prioridad D, E1, E2, P del protocolo. Pasar las dudas. Consultar el texto simulado solo para las filas P y registrar P, E1, E2, A o L según corresponda. Dejar vacía la segunda etapa cuando la primera sea terminal.
4. Releer las coincidencias dudosas, el resumen ambiguo y cada décima fila del orden original. Registrar cualquier discrepancia y su fundamento. Para conciliar manualmente, tachar primero los duplicados y asignar cada ID restante a una sola salida final. Contar los ID de cada salida y cotejar con los resultados siguientes.

## Resultados esperados y observados

| Salida | Esperado por construcción | Observado al aplicar las reglas |
|---|---:|---|
| Entradas | 12 | T01–T12 |
| Duplicados | 2 | T02 → T01 por DOI; T04 → T03 sin DOI |
| Únicos | 10 | T01, T03, T05–T12 |
| Excluidos en título/resumen | 2 | T06 (E1), T07 (E2) |
| Pasan a segunda etapa | 8 | T01, T03, T05, T08–T12 |
| Excluidos en texto | 1 | T08 (E2) |
| Abiertos | 2 | T09 (A), T11 (L) |
| Incluidos en la simulación | 5 | T01, T03, T05, T10, T12 |

La conciliación manual da **12 = 2 + 10**, **10 = 2 + 8** y **8 = 1 + 2 + 5**. La suma de salidas terminales y abiertas recupera las doce entradas una sola vez.

## Relectura y límites

T03 y T05 comparten título, primer autor y año. Una deduplicación automática por esa clave daría nueve únicos y perdería la segunda versión. La relectura de §1 conserva T05 porque exige titular donde T03 admite vacante. T04 reproduce la versión y el pasaje de T03. T10, a la vez dudoso y décimo ingreso, pasa por duda en la primera etapa y queda incluido por la relación explícita de §1. T08 muestra por qué la promesa en el resumen solo se puede descartar después de examinar el texto.

Los recuentos esperados y observados coinciden. Al realizar el ensayo, el instrumento del piloto tenía un único campo de motivo y carecía de una columna para enlazar duplicados. El ensayo propuso conservar el representante y el motivo de segunda etapa como en este ejercicio. La [decisión posterior](../../01-protocolo-investigacion/enmiendas.md#instrumento-de-selección) incorpora ambas columnas al instrumento real. Se mantienen los criterios del protocolo 1.0. La relectura asistida dentro de una sesión no estima acuerdo entre personas ni acredita recuperación externa.
