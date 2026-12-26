# Estado E-05 tras integrar #351 y #352

Corte: 26 de diciembre de 2026. Base comprobada: main 26ddc1c0994ca30b9bcaedaebbaf01202df45b04; árbol f715f8cbf1e1b0f8e7b163babc0deca2d15ad7a8.

## Saldo integrado

- El piloto conserva 727 filas. Hay 676 decisiones definitivas de la cohorte fija de 2.346 y 1.670 pendientes.
- La etapa 2 registra 198 I; quedan 11 A.
- El catálogo bibliográfico tiene 296 registros.
- El ledger administrativo de rutas documentadas registra 385 gestiones. Es un conteo de gestión documental y no una decisión científica ni una exclusión.

La decisión de etapa 2 para W4405285128 (Trubina) pasó de A a I parcial en #352. Su etapa 1 sigue P. El cotejo no acredita asignación concreta, autoridad de nombramiento ni ejercicio. Las otras once filas A permanecen sin cambio. #352 añadió SRC-0313 para la obra ya representada, sin duplicar su DOI ni publicar la copia privada. Véanse [PR #352](https://github.com/xiidigital/PartyRole-Spec/pull/352), [#79](https://github.com/xiidigital/PartyRole-Spec/issues/79) y [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## Conciliación administrativa de #351

#351 integró 100 identidades cotejadas contra 77 respuestas de ruta previamente obtenidas. W4407139466 ya era E1 y fue la única de esas 100 con decisión definitiva; las otras 99 no recibieron una decisión nueva. Siete coincidían con gestiones de ADMIN322 y no se agregaron como cierres nuevos. De doce observaciones HTTP 403, siete rutas exactas sí constituyeron gestiones nuevas y acotadas: ADMIN pasó de 378, corte de #348, a 385. Las siete conservan su estado científico P. Cuatro redirecciones 10.65109→10.5555 no acreditaron equivalencia de obra y W4391682072 ya tenía antecedente; no se contabilizaron como gestiones nuevas.

#351 también corrigió la lectura del recibo W2514588022: la captura terminal completa tiene 15 de 15 páginas y 1.440 IDs únicos. Ya estaba contada antes del merge; no se suma por segunda vez. La cobertura integrada después de #352 es 178/198 recibos propios terminales. El agregado deja 20 identidades sin recibo terminal registrado; no permite afirmar que sean consultas con cero resultados ni atribuirlas todas a una lista fila por fila. Véanse [PR #351](https://github.com/xiidigital/PartyRole-Spec/pull/351), el [expediente de conciliación](consolidado-100-rutas-77-admin385-20261226/README.md) y [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## Alcance de E-05 y cobertura

E-05 admite un saldo P residual cuando queda conciliado y se documentan sus límites; no exige convertir las 1.670 pendientes en decisiones definitivas. Sí requiere revisar las referencias salientes y las citas entrantes de cada I, y repetir rondas completas hasta que una ronda no produzca obras nuevas elegibles. Las 22 combinaciones con paradas locales documentadas no prueban saturación del universo ni una ronda global completa. Por eso la fase 1 continúa abierta.

El agregado de recibos y el saldo de selección son medidas distintas. Una identidad sin recibo terminal propio conserva ese estado documental; la falta de recibo no prueba ausencia de citas ni produce una decisión científica.

## Prioridades de #275 y límites no duplicados

La conciliación de las veinte prioridades de #275 quedó registrada en el [comentario aditivo 8093100206](https://github.com/xiidigital/PartyRole-Spec/issues/275#issuecomment-8093100206). El estado de #352 no modifica esa lista: W4405285128 no forma parte de las veinte. Cinco prioridades de #275 siguen entre las once A activas; su lista y el documento exacto que falta se mantienen en #275. La prioridad de recuperación no cambia.

W3012288473 corresponde al capítulo de Witt de 2020, DOI 10.4324/9780429435393-7. Es distinto de W4381888725, el libro de Witt de 2023. El estado histórico P/A de W301 no recibe por transferencia la lectura o las páginas del W4381888725; esta distinción ya está documentada en los artefactos de fase 0 y no agrega una decisión al saldo.

No se encontró en este pase una decisión científica nueva fuera de lo integrado en #352. Los comparadores CEUR SRC-0309 y SRC-0310 conservan P tras la segunda lectura archivada. Las copias restringidas o privadas no se publican.

## Cambios y control

Este estado se añadió como adenda posterior a #351/#352. Los cortes anteriores permanecen como registros históricos. Este cambio documental no modifica el piloto, el catálogo de fuentes, los recibos ni los expedientes privados. Referencias de coordinación: [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) y [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
