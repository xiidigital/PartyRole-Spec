# W3003391406 · comparación parcial fuera del universo fijo

## Identidad y evidencia exacta

OpenAlex W3003391406 identifica a Fumiaki Toyoshima (2019), “A Foundational View on Roles in Conceptual Modeling”, CEUR Workshop Proceedings, volumen 2518, paper SOLEE6, 10 páginas. El registro bibliográfico existente SRC-0012 ya representa esta misma obra. Su ficha no aporta DOI; no se crea otra fuente ni se asigna un DOI.

El PDF exacto ya versionado es [SRC-0012_toyoshima-2019.pdf](../../../../ref/pub/pdf/SRC-0012_toyoshima-2019.pdf), con blob Git 9e3de0a0cd3fd4430798d6b19f4b09c9f9060ced y SHA-256 7f70fce25cca9f1bbc51ac15893b53f73d150dcf231a9f59ba1c029745492768. La primera página declara CC BY 4.0. No se descargó ni copió de nuevo.

En el cruce E-05, las dos consultas archivadas de OpenAlex, “role conceptual modeling” y “role conceptual modelling”, devuelven el mismo W en posición p1#33; ambas filas quedaron como PERTINENTE_TITULO. El cruce de filas está en [cruce-filas-validas-22.csv, líneas 1477 y 1777](../e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv#L1477-L1777); la decisión de esas dos variantes está en [main-role-conceptual-decisiones.csv, líneas 234 y 434](../e05-relaciones-pendientes-20261219/datos/main-role-conceptual-decisiones.csv#L234-L434). La deduplicación por título, autor inicial y año conserva las dos procedencias en [deduplicacion_trazable.csv, líneas 544–545](../consultas-modelado-conceptual-20261218/deduplicacion_trazable.csv#L544-L545).

El resultado archivado de R2 incluye W3003391406 como citing_work respecto de la semilla SRC-0001/W2038429440, p. 3, posición 59 ([citing_pairs.jsonl, línea 259](../citas-entrantes-r2-20261218/citing_pairs.jsonl#L259)). Es un par de índice, no inspección directa de una cita en el cuerpo ni recibo de citas entrantes propio. Por separado, el cotejo bibliográfico de SRC-0003 registra una referencia a SRC-0012, ordinal 129, p. 32; no son el mismo tipo de evidencia.

## Lectura y adjudicación

La lectura del original respalda un comparador parcial, no un modelo completo de asignación:

- §§2.2–2.3, p. 4: distingue especificación de rol y posición relativa a un contexto.
- §2.4, p. 5: modela el potencial como capacidad circunstancial fundamentada en un jugador; no requiere que ocurra una realización.
- §3.5, p. 6 y §§3.14–3.15, pp. 7–8: tratan adquisición, abandono y dependencia del jugador; no proponen una condición universal de identidad diacrónica.
- §4, p. 9: el módulo genérico se presenta como posibilidad de formalización futura, no como una teoría acabada.

Se conserva P de etapa 1 como resultado del cribado preliminar y se registra I parcial en etapa 2 para RQ-03, RQ-04 y RQ-06. No se infiere nombramiento, asignación, mandato, autoridad ni ejercicio real, y no se presenta el texto como solución universal.

## Relación con la cohorte fija

El cruce exacto del inventario congelado de 1.969 registros y del piloto congelado de 572 filas no contiene W3003391406, SRC-0012 ni el título exacto. Los blobs de esas entradas históricas son f281d75879a8c94e7334468c3f952f7e4f6a0953 y a7a5369a95c78b47ab14dc11ddc3f26adcfc6010. Por ello, esta I parcial queda fuera de la cohorte fija de 2.346. No se expande el denominador ni se reduce el saldo histórico de 1.670 pendientes.

En el árbol resultante, piloto.csv pasa de 727 a 728 filas y las I de etapa 2 de 198 a 199. La métrica fija permanece 676/2.346, con 1.670 pendientes. El catálogo mantiene 296 fuentes porque SRC-0012 ya existe. El corte de recibos previamente conciliado, 178/198, no cambia; este registro no agrega ni presume un recibo.

El verificador reconstruye el delta de una fila, comprueba la identidad en las capturas archivadas, confirma su ausencia en los dos blobs congelados y valida que los archivos de fuente ya versionados permanezcan intactos.
