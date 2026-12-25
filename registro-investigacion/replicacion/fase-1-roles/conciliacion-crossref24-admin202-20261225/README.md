# E-05 · Dos rondas Crossref exactas, 23 gestiones administrativas adicionales

Base integrada [#302](https://github.com/xiidigital/PartyRole-Spec/pull/302) `08c46683fff3ade361de2e06aede189e6e19400b`. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8057892029) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8057890565).

## Alcance y resultados

24 identidades históricas diferentes, todas de la categoría NO_ASIGNABLE en el [balance #301](../balance-admin-179-y-recibos-300-20261225/README.md), excluidas las gestiones ya terminadas. Dos rondas acotadas de 12 DOI cada una; cotejo exacto contra inventario y raw OpenAlex (DOI primario coincidente, abstract nulo). No se consultó Scopus ni se usaron credenciales. [Recibos Crossref sanitizados](recibos-crossref-24.json): 24 HTTP200 y DOI exactos; primera ronda 0 resúmenes, segunda 2 resúmenes de posted-content, restantes 22 sin resumen. Las huellas de las respuestas privadas y campos de resumen preservan trazabilidad; no se redistribuye el texto de los resúmenes, no se usa enlace TDM ni similarity-checking como acceso al documento. No se confunde registro bibliográfico con acceso al texto.

[Gestiones editoriales de 24 claves](gestiones-24.csv) y [matriz](matriz.json): 23 consultas exactas con resultado documental no verificable íntegramente (herramienta no accesible o ficha/vista previa restringida; no atribuir códigos HTTP al editor cuando no fueron devueltos). La restante W2749216932 se consultó una vez, pero el resultado quedó fuera de la salida recuperable: no afirmo acceso/denegación ni la cierro administrativamente; no reintentar sin nueva evidencia. Todos los casos conservan P, no I/E1/E2.

- **SRC-S-0203**: DOI 10.2139/ssrn.6110328, resumen exacto de preprint recuperado y revisado independientemente. Modelo de capacidad adaptativa relaciona agencia, regulación individual, contexto organizacional/estructural y participación económica; no acredita mecanismo propio PartyRole ni permite descartarlo. Ruta editorial no accesible; P, cierre de gestión textual.
- **SRC-S-0819**: DOI 10.2139/ssrn.7233383, resumen exacto de preprint revisado independientemente. Distingue pluralidad ontológica, casos de sustitución, identidad e individuación; no acredita regla universal de roles, tampoco exclusión afirmativa. Ruta editorial no accesible; P, cierre de gestión textual.
- **W3134625525**: ficha editorial exacta Mirski/Bickhard (2021) con resumen e introducción contextual de cognición social; cuerpo requiere acceso institucional o compra. P, mecanismo de interacción contextual no descartado. No se atribuye licencia ni se reproduce texto.

## Registro administrativo (202 claves)

[Registro acumulado](cierres-administrativos-202.csv): se conserva prefijo íntegro de 179 gestiones anteriores y se agregan 23 con DOI/W exactos, motivo y referencia verificable. El estado de selección sigue P; los accesos de los dos preprints y de la ficha con resumen se cierran por falta de cuerpo verificable, no por ausencia de resumen. No se presume que todas las fuentes sean inaccesibles por el mismo motivo. No se repite ninguna gestión sin evidencia nueva legítima.

[Saldo disjunto](saldo-historico-1752.csv) mantiene las mismas 1.752 claves pendientes: 13 A, 202 ADMIN, 986 MATRIZ, 325 NO_ASIGNABLE fuera de ambas, 57 ASIGNABLE_SIN_MATRIZ y 169 OTRAS. Traslada exclusivamente las 23 claves de NO_ASIGNABLE a ADMIN, sin cambiar decisión científica. NO_ASIGNABLE se refiere a la campaña histórica y la precedencia del balance, no a si se encontró un resumen adicional en otra fuente. MATRIZ mantiene el alcance de las 35 matrices auditadas y #300, no se incrementa por una fila de metadatos sola.

594/2.346 históricas definitivas, 1.752 pendientes; piloto 627 filas, fuentes 240, global614 definitivas/145 I, recibos propios 144/145 (única ECGI sin W exacta). No saturación ni cierre de fase. El registro de acceso resuelve gestiones, no decisiones científicas.

Verificar `python registro-investigacion/replicacion/fase-1-roles/conciliacion-crossref24-admin202-20261225/verificar.py --raiz .`.
