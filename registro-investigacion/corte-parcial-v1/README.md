# Roles · Entrega de cobertura parcial v1

**27 de diciembre de 2026 · Fase 1 en curso.** César Benjamín [aprobó la entrega y la continuación exploratoria en #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8114557051) el 27 de diciembre a la 01:08 de Ciudad de México. Se entrega el inventario contemplado en la [propuesta de #429](../propuesta-corte-parcial-131.md). La comparación RQ-04 se tramita por separado. Esta entrega no anticipa sus resultados.

Base documental [059b9adadd83736bbd2b179e86ba03e088183885](https://github.com/xiidigital/PartyRole-Spec/commit/059b9adadd83736bbd2b179e86ba03e088183885). Corte bibliográfico del 12 de diciembre de 2026. Compilación local sobre registros ya incorporados, sin solicitudes bibliográficas, adjudicaciones ni cambios de criterios.

## Qué cubre el corte

Las [22 de 22 combinaciones ejecutadas](../../STATUS.md#L240-L244) miden recuperación operativa de roles. Las apariciones pueden repetirse entre consultas. La cohorte fija tiene **797 decisiones definitivas de 2346 claves**. Las 1549 pendientes siguen abiertas. El número de inclusiones globales solo se interpreta separando las dos capas del piloto.

```mermaid
flowchart TD
    F["2346 claves fijas"] --> D["797 definitivas"]
    D --> R["267 I · 490 E1 · 30 E2 · 10 D"]
    F --> S["1549 pendientes"]
    S --> P["1538 P"]
    S --> A["11 A"]
    R --> I["267 I fijas"]
    X["60 filas externas del piloto"] --> Y["25 I externas"]
    X --> Z["35 E1 externas"]
    I --> G["292 I globales"]
    Y --> G
    G --> B["275 con ambos campos"]
    G --> L["1 solo con lista"]
    G --> N["16 sin ninguno acreditado"]
```

### Selección y trazabilidad

| Unidad | Resultado | Cómo se enlaza |
|---|---|---|
| Clave fija | 2346 | La reconstrucción de [#413 y su cruce posterior](../replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/README.md) usa 572 filas congeladas menos cuatro externas y la unión con 1969 claves de inventario. El solapamiento es 191. El conjunto resultante coincide con la [cohorte histórica](../replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv). |
| Enlace con el piloto | 90 literales y seis equivalencias históricas dentro de la [conciliación de 96](../replicacion/fase-1-roles/conciliacion-saldo1653-20261226/conciliacion-96.csv) | Se verifican cuatro por W y dos por DOI contra el inventario. Para el resto rige la clave literal. Ninguna clave de piloto enlaza dos claves fijas. Se mantienen separadas las filas D y sus destinos. |
| Decisión fija | Etapa 1 con 444 E1 y 10 D. Etapa 2 con 46 E1, 30 E2 y 267 I | Las 794 definitivas históricas aumentaron en tres. SRC-S-0234 pasó a E2 y W2408441917 a D en #414. W3006834538 pasó a I en #419. Cada resultado coincide con el [piloto](../piloto.csv) y conserva su motivo en la etapa correspondiente. |
| Pendiente fija | 1538 P y 11 A | Las claves coinciden exactamente con la [proyección confirmada por #420](../replicacion/fase-1-roles/e05-saldo419-posibles-20261227/README.md). De las P, siete figuran directamente en el piloto y 1531 constan en la cohorte y el saldo sin fila propia enlazada en el piloto. Las 11 A sí tienen fila. |
| Fila de piloto | 815 fijas y 60 externas, total 875 | [Distribución por capa y etapa](piloto-por-etapa.csv). Las 60 externas se distribuyen en 35 E1 de primera etapa y 25 I. Son externas respecto del conjunto de claves y enlaces fijados. No es una afirmación de independencia entre publicaciones. |

El catálogo de 402 entradas tiene una unidad distinta. El alta metodológica SRC-0419 no es una I. El cociente 292/2346 mezclaría capas. Las P de etapa 1 que ya tienen dictamen definitivo de etapa 2 se cuentan una sola vez según su resultado final.

## Inventario por razón y unidad

[Tabla cruzada de 17 combinaciones](razones.csv) · [Detalle de referencia por clave](../replicacion/fase-1-roles/e05-saldo419-posibles-20261227/saldo/proyeccion-1549-SOLO-SI-419.csv). La razón científica se toma de `motivo_cientifico_actual` y la gestión de `manejo_admin_actual` y `cierre_acceso_actual`. Se conservan las razones del saldo y se enlazan por separado los antecedentes posteriores. Cada fila de la tabla cuenta claves distintas con una combinación registrada. No suma actuaciones como si fueran obras.

| Estado y razón registrada | Claves | Evidencia necesaria para revisar la reserva |
|---|---:|---|
| P · Evidencia textual insuficiente | 668 | Pasaje primario legítimo y localizable que resuelva el mecanismo pendiente. |
| P · Sin causal científica adicional documentada | 398 | Antecedente trazable que permita precisar la razón. El impedimento administrativo por sí solo no la establece. |
| P · Sin resumen asignable | 298 | Evidencia admisible vinculada inequívocamente a la manifestación. |
| P · Reserva de alcance | 44 | Aclaración documentada del alcance y de la pertinencia permitida. |
| P · Indicio histórico de duplicación insuficiente | 41 | Identidad y destino comprobados. Se mantienen fuera de las diez D formales. |
| P · Custodia previa sin nuevo dictamen | 30 | Lectura acreditada con fundamento específico. |
| P · Reserva de edición | 29 | Cotejo inequívoco de versión. |
| P · Lectura no certificada | 29 | Pasaje, versión y lector verificables. |
| P · Manifestación relacionada | 1 | Para W2522026380 se requiere resolver la relación entre versiones sin trasladar la I. |
| A · Acceso pendiente preexistente | 11 | Nueva vía lícita acreditada para la obra exacta. |

**Vista administrativa de esas mismas 1549 claves.** Hay 365 con cierre de ruta o gestión concreta (359 históricos y seis posteriores), 25 con otros límites históricos, 11 A sin reapertura y 1148 sin cierre de acceso acreditado. En este último grupo figuran 1140 sin nuevo manejo acreditado, tres errores internos sin HTTP, tres búsquedas terminadas sin original, una redirección no seguida y una copia privada con reserva de versión. Las [15 gestiones documentadas](../replicacion/fase-1-roles/e05-saldo419-posibles-20261227/saldo/cambios-ruta-15.csv) mantienen sus resultados. Las 365 claves no equivalen a 365 informes no recuperados.

**Reservas posteriores.** Las [43 ubicaciones de #425](../replicacion/fase-1-roles/e05-reservas-licencia43-20261227/ledger-43.csv) se enlazan con 42 P ya contadas. La [nota de cobertura](../replicacion/fase-1-roles/ronda-cobertura-parcial-no-saturacion.md) mantiene las doce prioridades retenidas como lote sin causa imputada a una obra. [W2137901434 y W2054509941](../replicacion/fase-1-roles/e05-275-dos-controles-20261227/README.md) son prioridades externas sin alta en este piloto ni en la cohorte. Ninguna fila adicional se suma al saldo por esas gestiones.

**Datos indeterminados.** El expediente en espera tiene un impedimento concreto y conserva su P o A. Una gestión cerrada describe un intento, aunque otro termine en recuperación. Una clave sin causal adicional requiere investigación documental para precisar su motivo. Estas descripciones pueden coexistir. Por cada razón siguen indeterminados el número de informes distintos, las identidades de manifestación aún sin conciliar y los informes inequívocamente no recuperados. Faltan una correspondencia exhaustiva entre claves, versiones e informes y el inventario completo de vías admisibles por manifestación, con sus resultados terminales y control de copias existentes. Ni la falta de resumen ni la falta de fila propia en el piloto prueban ausencia de texto. El corte no estima un flujo completo desde apariciones hasta estudios independientes.

## Cobertura propia por dirección

[Cruce de las 292 I por identificador del piloto](citas.csv). El campo `terminal` registra recibo entrante terminal. El campo `lista` incluye listas salientes vacías acreditadas. Un cero en esas columnas significa falta del campo acreditado, nunca cero citas. Las columnas de estado conservan la distinción. La clave fija queda vacía solo para la capa externa.

| Capa | I | Ambas | Solo entrante | Solo saliente | Ninguna | Entrantes terminales | Listas propias |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fija | 267 | 254 | 0 | 1 | 12 | 254 | 255 |
| Externa | 25 | 21 | 0 | 0 | 4 | 21 | 21 |
| Global | 292 | 275 | 0 | 1 | 16 | 275 | 276 |

Se conservan las 289 filas coincidentes de los dos censos de #421. De [c291](../replicacion/fase-1-roles/e05-citas-propias-413-414-20261227/censo-291.csv) se toman también W2042468128 y W2128189640. Del [censo de OREA](../replicacion/fase-1-roles/e05-citas-propias-415-20261227/censo-292-solo-orea.csv) solo se agrega W3006834538. Los dos marcadores fuera de ese expediente no sustituyen resultados propios. Se cotejan los seis recibos correspondientes. Hay 268 listas no vacías y ocho vacías.

Las [17 reservas de entrada](../replicacion/fase-1-roles/e05-censo-17-16-20261227/reservas-17.csv) incluyen las 16 carencias de salida. Catorce carecen de W propia inequívoca. Para W4381888725 se desconoce el resultado del intento y para W50216991 consta HTTP 429. La única I con lista y entrada parcial es SRC-029, W2108234081. Las 33 carencias de campo afectan a 17 I. La cobertura se basa en los censos documentados, sin una nueva inspección de cuerpos privados ni extrapolación de pares ajenos.

## Reproducción y límites

Desde la raíz con Python 3.9 o posterior y el objeto Git local de #429, sin red ni dependencias externas.

```sh
python3 -B registro-investigacion/corte-parcial-v1/reproducir.py
python3 -B registro-investigacion/corte-parcial-v1/negativos.py
```

El [manifiesto](manifest.json) fija SHA-256 de insumos, código, informe y resultados. El verificador lee los objetos de la base por Git y compara los resultados byte a byte. Para materializar las 2346 filas sin duplicarlas aquí, añadir `--detalle /ruta/nueva/claves.csv` al primer comando con un directorio existente y un archivo nuevo. Una celda vacía en el detalle indica que no hay enlace a una fila del piloto o que la clave definitiva no pertenece al saldo, según la columna. La opción de construcción `--generar` reescribe las salidas locales y el manifiesto. No se usa para verificar. Los quince controles negativos alteran únicamente copias en memoria.

La comparación exploratoria y su sensibilidad requieren evidencia localizada por celda. Esta entrega no evalúa hipótesis ni demuestra estabilidad. Se mantienen [E-05 y sus requisitos de cierre](../../01-protocolo-investigacion/protocolo-investigacion.md#L67-L108) y el carácter pendiente de [E-06 y E-08](../../01-protocolo-investigacion/enmiendas.md#L38-L65). Solo evidencia nueva, lícita y vinculada al impedimento permitiría considerar una reapertura. Quedan selección pendiente, cobertura de citas y conciliación del mapa por línea. No se acredita una ronda completa sin nuevas elegibles, saturación, cierre de Fase 1 ni inicio formal de Fase 2.
