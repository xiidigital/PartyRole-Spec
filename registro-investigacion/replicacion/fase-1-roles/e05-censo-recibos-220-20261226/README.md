# Censo conciliado de recibos propios para 220 inclusiones

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Corte de selección [#376](https://github.com/xiidigital/PartyRole-Spec/commit/5a6b06234ae5295d138d98449c507531161d44f2); corte de documentación [#379](https://github.com/xiidigital/PartyRole-Spec/commit/461694152a123956d0a2bfbfc24cbfffd2e417a0). Las 220 filas I del piloto se concilian por identidad literal: 198 del censo histórico y 22 posteriores. Las cuatro terminales nuevas de la consulta de cinco se suman a las 178 históricas, sin cambiar ese censo congelado. Los W de los 182 recibos terminales son distintos. No equivale a cobertura de todas las bibliografías impresas ni a saturación.

## Saldo propio de citas entrantes según los cortes conciliados

| Estado | Identidades |
|---|---:|
| Terminal acreditado respecto al índice/corte consultado | 182 |
| Sin recibo acreditado (incluye 11 sin W propio) | 24 |
| Sin W propio inequívoco en delta posterior | 3 |
| Parcial, primera página de W2108234081 (100/1.361) | 1 |
| Intento antiguo de estado desconocido, no repetir | 1 |
| HTTP 429, no recibo | 1 |
| Consulta no ejecutada después de 429 | 8 |
| Total | 220 |

Son 38 sin terminal acreditado; 24 con W controlado y 14 sin W propio inequívoco. Identidad bibliográfica, manifestación y estado de consulta se mantienen separados. No se atribuye ausencia universal ni cero citas a una fila sin recibo. En particular, no se transfieren los W de ediciones relacionadas de SRC-003, SRC-S-0198, SRC-S-0881 o SRC-S-0282; sus restricciones se conservan en columnas separadas. Los alias W exactos de SRC-S-0314 y SRC-S-0879 se registran según la adenda versionada, pero siguen sin terminal.

Las últimas seis I posteriores a la tanda de nueve se mantienen sin recibo acreditado en los cortes conciliados (cuatro ya cotejadas en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8103545672); dos del #376 sin nueva consulta). Las citas incidentales hacia otras semillas, el acceso a un texto y las aristas de bibliografía no equivalen a una respuesta terminal propia. Tampoco se atribuyen resultados no observados de una página parcial ni se repiten consultas tras una denegación o un límite de peticiones.

## Replicación y próxima acción

`recibos-220.csv` contiene clave exacta de piloto, ordinal de registro (incluye cabecera como registro 1, no línea física), W controlado, estado, ancla y localizador, conteo observado/declarado cuando el delta los acredita y límite. `manifest.json` fija los blobs. Ejecutar `python3 registro-investigacion/replicacion/fase-1-roles/e05-censo-recibos-220-20261226/verificar.py` desde la raíz del repositorio. Verifica blobs y reproduce la matriz sin acceso a red. El censo histórico no se altera. No se incluyen credenciales, respuestas completas de proveedores ni datos personales de contacto.

Siguiente acción: conservar reservas de identidad y las condiciones de acceso; los W controlados que no tienen terminal requieren un recibo propio utilizable cuando sea legítimamente posible, sin eludir límites. Mantener además el cotejo de referencias impresas y repetir las rondas de nuevas elegibles según E-05; no declarar ronda sin nuevas elegibles por la mera falta de una respuesta. 693/2.346 decisiones definitivas y 1.653 pendientes intactas; Fase 1 abierta.
