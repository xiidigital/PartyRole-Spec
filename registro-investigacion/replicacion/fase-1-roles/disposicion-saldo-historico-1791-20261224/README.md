# Fase 1 — Disposición documental del saldo histórico (corte congelado)

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Corte congelado de main `439471fc7d18948c01f004eefa222f3550482d67`, con anclas de inventario y piloto exactas en [manifiesto.json](manifiesto.json). No sustituye la adjudicación científica ni modifica los maestros.

## Qué representa el archivo

[disposicion-1791.csv](disposicion-1791.csv) registra una fila por identidad canónica exacta del saldo histórico, sin títulos, abstracts, binarios originales ni datos de custodia privada. Los 1659 pendientes de la unión de trabajo y los 132 del complemento son conjuntos disjuntos. El corte contiene **2346 identidades históricas, 555 definitivas (118 I, 421 E1, 13 E2, 3 D) y 1791 pendientes**, de las que 13 tienen A preexistente en piloto y 1778 no tienen fila formal. Entre estas últimas, 41 contienen **D histórico en inventario no formalizado**, no una decisión D nueva ni una reducción del saldo. Las cuatro I externas (R7/R8) se excluyen del universo histórico y no se descuentan.

Columnas: clave canónica exacta, origen (unión o complemento), indicador conservador de evidencia, siguiente disposición documental, estado formal del piloto al corte, marca del inventario histórico, ancla pública y fila física de CSV (encabezado en fila 1). `PILOTO_CONGELADO` y `INVENTARIO1969` se resuelven en el manifiesto; el archivo y clave identifican la fila sin búsqueda por título. La acción documental **no es un dictamen ni un cierre administrativo**, ni declara que todos los textos estén accesibles.

## Unión de 1659: prioridades por evidencia mínima registrada

| Indicador conservador, sin doble conteo | n | Condición de avance |
|---|---:|---|
| A preexistente en piloto | 13 | Preservar estado; conciliación formal cuando se acredite causa y versión. |
| PDF histórico verificado, P | 15 | Custodia legítima actualmente revalidable y pertinencia; no presumir disponibilidad actual ni copiar original privado. |
| PDF de versión no acreditada | 1 | Conciliar edición exacta, no sustituir. |
| Íntegro visible antes, sin custodia | 1 | No prometer reproducción; revisar custodia y permiso. |
| Parcial visible antes | 3 | No extrapolar ni repetir denegaciones. |
| Impedimento literal registrado | 148 | Conservar motivo específico (ficha, texto, permiso, versión, etc.); no reintentar ruta denegada ni cerrar automáticamente. |
| Resumen asignable, mecanismo plausible | 251 | Mayor rendimiento potencial para contraste conceptual legítimo; resumen no acredita I ni E por sí solo. |
| Resumen asignable, otras categorías | 661 | Conservar P salvo evidencia positiva suficiente, sin excluir por dominio o título. |
| Sin resumen asignable | 382 | Sin exclusión automática ni inferencia de falta de lectura previa. |
| Edición/respuesta no conciliada | 4 | Identidad exacta y edición, no fusionar. |
| Pasaje histórico de nivel no uniforme | 151 | Localizar acta/recibo ya existente; no afirmar lectura íntegra. |
| Resumen histórico de nivel no uniforme | 29 | Localizar resumen exacto preexistente; no reconsultar ni inferir exclusión. |
| **Total** | **1659** | **Cero decisiones nuevas**. |

La clasificación sigue precedencia de evidencia más específica disponible: A, versión PDF incierta, PDF privado verificado, visible íntegro, visible parcial, impedimento literal, resumen asignable con y sin mecanismo plausible, sin resumen, edición no conciliada, pasaje/resumen histórico. No afirma exclusividad material permanente ni exhaustividad de custodias. La campaña previa tiene trazas de ledger y adjudicación semántica ancladas en el manifiesto; su contenido no se reproduce.

## Complemento de 132: disposición documental

| Acción registrada | n |
|---|---:|
| Ficha sin resumen asignable, no decidir | 34 |
| Resumen previo no decisivo, sin relectura operativa | 47 |
| Conciliar identidad/edición sin fusionar | 6 |
| Candidato conceptual insuficiente | 2 |
| Preservar impedimento, no reintentar | 2 |
| D histórico con E1 propuesta previa, conciliar | 4 |
| D histórico, conservar insuficiencia | 37 |
| **Total** | **132** |

Los 89 P originales del complemento se distribuyen entre 51 con resumen previo asignable y 38 sin él; los 41 D no formales y dos impedimentos completan el conjunto. Ninguna acción modifica el piloto o introduce I/E1/E2/D formal.

## Previsión responsable

La cola inicial se ordena por posibilidad documental y señal conceptual: conservar impedimentos y A, conciliar ediciones, verificar custodias legítimas existentes, priorizar contrastes con mecanismo explícito y separar resúmenes/pasajes e índices nulos. No hay fecha fiable de resolución para una evidencia ausente, edición no conciliada o permiso no acreditado. Los recuentos sirven para reasignar esfuerzo y detectar cuellos de botella; no extrapolar tiempos ni restar acciones administrativas, citas o cotejos como decisiones definitivas.

El corte de 1791 queda **intacto**. [Delta real #288](delta-real-288.json): main `8f7533695ba4153bc2c09ba1d6326479e134d4a6`, piloto 574 filas, dos nuevas E1 formales exactas W4411095839 (etapa 2) y W4389238056 (etapa 1), 572 filas anteriores sin cambios. El saldo posterior verificado es **1789**, con 557 definitivas históricas. Son decisiones de #288 ya fusionado, no de este expediente. No eliminar las filas históricas ni modificar el piloto.

## Verificación offline reproducible

La verificación toma las copias exactas de los dos CSV públicos del corte, no consulta Git ni red. Si el piloto del checkout es posterior, proporcionar la copia congelada cuya huella se indica en el manifiesto. Se comprueba por separado el conjunto exacto del universo como unión de inventario y piloto histórico menos las decisiones definitivas (usar etapa2 cuando existe, si no etapa1), integridad del CSV y de las filas, particiones, conteos, 13 A, 41 D no formales y anclas de filas. Ledger y semántica pueden pasarse con `--ledger` y `--semantica` para comprobar sus bytes exactos; se reportan explícitamente como anclas documentales no disponibles en la réplica local de esta ejecución, sin fingir relectura científica.

```sh
python3 verificar.py --paquete . \
  --inventario <inventario-pd-1969.csv-del-corte> \
  --piloto-congelado <piloto.csv-del-corte> \
  --piloto-post288 <piloto.csv-en-main-post-288> --self-test
```

[Resultado reproducido](resultado-verificacion.json): dos ejecuciones idénticas, seis negativos rechazados (duplicado, ajuste de conteo, eliminación, identidad errónea, fila de ancla errónea, dictamen nuevo). El control valida identidad, integridad y consistencia documental, no mérito científico ni disponibilidad actual de las obras. Sin nuevas consultas ni ampliación del corpus.

## Delta administrativo separado OA4

[Cuatro registros OA4](delta-administrativo-OA4.json) conservan la identidad canónica del corte: dos aperturas únicas (una respuesta HTML 200 sin PDF, licencia ni contenido editorial verificados; una respuesta 403), y dos diferimientos **sin apertura individual** por una señal 503 de otro artículo del mismo servicio. Las cuatro permanecen P; no se cierra gestión de las dos diferidas, no se reintenta lo fallido y no se altera el saldo congelado.

La conciliación administrativa separada conserva 129 gestiones previas (122 referencias, siete issues) y añade dos rutas exactas OA4 terminadas sin texto, sin coincidencia previa exacta en registros auditados: 131 gestiones (124 referencias, siete issues). Las dos diferidas no cuentan como cierre. Esta medida no altera el saldo científico ni constituye exclusión.
