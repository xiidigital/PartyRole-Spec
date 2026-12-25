# E-05 · Recibos propios entrantes de SRC-0236 y SRC-0237

Corte bibliográfico 12 de diciembre de 2026. Base integrada [#297](https://github.com/xiidigital/PartyRole-Spec/pull/297), `ddd940c24a27cd8b7c7024dfc22aa6e2164f9f15`. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8056716704) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8056717484).

Dos consultas de identidad y dos consultas propias `cites:W,to_publication_date:2026-12-12`, sin credenciales; cuatro HTTP 200. Ambas series terminales, con total declarado cero, cero filas y cursor siguiente ausente. Los metadatos no incluyen resúmenes ni textos. No confundir cero comprobado con falta de consulta.

| Fuente | W | Citas globales del índice | Entrantes al corte | Referencias salientes de índice |
|---|---|---:|---:|---:|
| SRC-0236 | W7239473325 | 0 | 0 | 28 |
| SRC-0237 | W7225471760 | 0 | 0 | 14 |

Para SRC-0236 se conserva la identificación del trabajo de 2022: el [volumen CEUR 3805](https://ceur-ws.org/Vol-3805/) distingue el evento y derechos de los artículos en 2022 de la publicación del volumen el 25-oct-2024, año devuelto por OpenAlex. Se trata de la misma edición editorial exacta y W, sin DOI consignado. Fuente SRC-0237: año 2024. Las 42 referencias salientes de índice son pares; 41 W distintas. No equivalen a referencias impresas cotejadas ni nuevas obras elegibles. No surge una frontera de citantes en estas dos consultas.

Cobertura propia W: 126/129 antes, 128/129 después. Subsiste la limitación anterior de una inclusión sin recibo terminal; no se acredita saturación ni una ronda sin nuevas obras elegibles. Los dos ceros no alteran estados de selección. En la base #297 eran 576 decisiones históricas/2.346, 1.770 pendientes; 596 definitivas globales, 129 I, 224 fuentes. La adenda simultánea de cuatro I se contabiliza por separado en [su expediente](../adenda-cuatro-I-y-dos-recibos-20261224/README.md).

Verificar localmente: `python registro-investigacion/replicacion/fase-1-roles/citas-propias-2i-0236-0237-20261224/verificar.py`.
