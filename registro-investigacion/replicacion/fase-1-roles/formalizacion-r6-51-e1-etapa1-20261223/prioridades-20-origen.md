# Saldo de priorización E-05 · 2026-12-23

Corte conciliado con #251 corregido (`08abd98cb35a2bc616f5fa450a6a6b39419fbeb5`), corte base de #247 `79225f367e13b6de215f9510474075b0278d8ab4`, y los artefactos de #250 que formalizaron ocho E1 de etapa 2. No se consultaron proveedores ni se repitieron cribados.

## Conciliación exacta

- R6: 1.467 identidades = 136 históricas preservadas + 1.331 nuevas. Tras revisar 76 E1 iniciales: 51 E1 propuestas y 1.280 P en las nuevas. Las 145 candidatas originales quedan en 51 E1 + 94 P (69 P iniciales + 25 que volvieron a P).
- #247: 907 filas; 188 E1 + 6 E2 + 16 I adjudicadas, y 697 P/D. Las ocho filas E1 de etapa 2 formalizadas en #250 son un subconjunto exacto de esos 697: siete por DOI y una por OpenAlex ID (`W2584043987`, sin DOI). Por tanto quedan **689 P/D**.
- La intersección exacta entre las 1.280 P nuevas de R6 y los 689 P/D restantes de #247 es **cero** (ID OpenAlex y DOI normalizado). Saldo activo combinado: **1.969 identidades**. Las tres coincidencias entre #247 residual y filas históricas de R6 (W2001082261, W2140108047, W2319157307) no se suman a las P activas de R6: están fuera de sus 1.280 P y permanecen representadas en #247.
- Las 13 filas A del piloto se mantienen como seguimiento separado, fuera del denominador P/D. Dos IDs, W4417469616 y W10714571, aparecen también en las filas históricas de R6; ninguno está en las 1.280 P nuevas ni en las 689 restantes de #247. Los otros 11 A no tienen coincidencia exacta con esas dos colas.
- Las 14 coincidencias adicionales históricas de R6 se preservan con su estado anterior; no se convierten en nuevas decisiones. #251 no toca `piloto.csv`.

## Próximas prioridades

El CSV adjunto fija 20 casos por identidad y fuente conservada. Siete vienen de #247 y trece de R6. Cinco (#0672, #0687, #0707, #0774, #0779) ya se pueden resolver de forma conservadora como comparadores contextuales/P usando pasajes y localizadores ya registrados; no justifican I. #0704 permanece P porque falló la obtención binaria exacta y no se reintenta. #0894 permanece P por falta de fecha exacta. Los trece de R6 solo tienen título/ID/DOI/año capturados: sirven para priorizar una lectura exacta, no para adjudicar ahora. Los siete registros #247 conservan su DOI y localizador de la adjudicación original; W0774/W0779 además tienen los pasajes aportados en el expediente.

## Fuentes ya conservadas y límites

- R6: `registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222/cribado-1467.csv`, `fuente-cruce-a4.csv` y `saldo.json`; blob de captura `a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc`.
- #247: `registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/adjudicacion-final.csv` y `salientes-43-nuevas-20261222/formalizacion-8-e1.csv`; las coincidencias se cotejaron por ID OpenAlex y DOI normalizado, no por título.
- #247 8 formalizadas (por grupo): SRC-S-0088, SRC-S-0199, SRC-S-0370, SRC-S-0987, SRC-S-1019, SRC-S-1040, SRC-S-1058, SRC-S-1059. Las ocho decisiones no añaden nueva identidad: su estado anterior en #247 era P.
- #247 residual ya tiene localizadores de etapa 2 para los casos seleccionados; las P/D sin acceso no se excluyen. R6 no conserva resumen ni texto. No se afirma saturación ni cierre de E-05/fase 1.

## Reproducción del saldo

Conteos calculados con los CSV preservados: R6 `decision_propuesta=P_PENDIENTE`, #247 `decision_final in (P,D)`, formalizaciones #250 comparadas por ID/DOI; cada conjunto se deduplica por identidad exacta, nunca por título. Las huellas de los dos CSV principales son:

- R6 `cribado-1467.csv`: `bfe1e83be931f5c71b34f326eec6563b1476a131f28b79539f96297b50257362`
- #247 `adjudicacion-final.csv`: `1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70`
