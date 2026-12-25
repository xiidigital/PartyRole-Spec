# E-05 · Balance documental, 179 gestiones administrativas cerradas, una I histórica y cuatro recibos #300

Base integrada [#300](https://github.com/xiidigital/PartyRole-Spec/pull/300), `63d25a14350f3d4cb7afaee28b65d125cd8b097e`. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8057537152) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8057535904).

## Balance histórico sin solapamientos

No equivale a porcentaje global de Fase 1. El universo congelado es 2.346 identidades históricas; en la base hay 593 decisiones definitivas y 1.753 pendientes (1.740 claves del inventario sin fila definitiva más 13 A). Se propone una I nueva, quedando 1.752. No se amplía el universo.

| Categoría documental disjunta, por precedencia | Pendientes proyectadas |
|---|---:|
| A del piloto, sin decisión de selección | 13 |
| ADMIN: gestión de recuperación/custodia/edición terminada con límite documentado | 179 |
| MATRIZ: clave presente en al menos una matriz auditada, sin cierre ADMIN | 986 |
| NO_ASIGNABLE: campaña 1708 sin resumen asignable, fuera de ADMIN y MATRIZ | 348 |
| ASIGNABLE_SIN_MATRIZ: campaña con resumen asignable sin coincidencia en matrices auditadas ni ADMIN | 57 |
| OTRAS: restantes categorías documentales y dudas históricas | 169 |
| **Total** | **1.752** |

La [partición por clave](saldo-historico-1752.csv) tiene una fila por identidad y clasifica por esa precedencia; no modifica categorías científicas. MATRIZ indica presencia en 35 matrices auditadas anteriores y las 83 gestiones de #300, no prueba de doble lectura sustantiva para todas. ASIGNABLE_SIN_MATRIZ no significa ausencia de cribado inicial: hay antecedentes en campaña1708 y #247. Se normalizan únicamente identificadores exactos, no similitud de títulos. El anexo de [matriz y anclas](matriz.json) identifica cada huella. No se promete que el resto pueda cerrarse sin evidencia.

## Cierre administrativo separado de la selección

[Registro de 179 gestiones](cierres-administrativos-179.csv), cada una con identidad, W/DOI cuando constan, motivo, evidencia y acción. Se consolidan **128 antecedentes terminales explícitos y 51 designaciones adicionales** basadas en gestiones de #297–300 y cotejo dirigido de SRC-S-0872: 43 no acreditan acceso textual exacto, cinco no permiten confirmar edición exacta y tres no pudieron custodiarse. No son 51 nuevas consultas ni 179 exclusiones. Se cierran administrativamente las gestiones con su límite: no repetir sin nueva evidencia legítima exacta; conservar P científica. Los 128 antecedentes incluyen 112 filas/comentarios de #131 y 16 registros de matrices/issues, con localizador específico. No se afirma exhaustividad de todo historial ni se cierra #275, que conserva textos prioritarios para adquisición legítima cuando sea posible.

SRC-S-0872, W2065685266, DOI 10.1108/eb021183: raw DOI-LIST-02.json ordinal0 23, blob c936bf93c62f85acd49c82bb2f3b74abf0fe3597, resumen temáticamente plausible. Una consulta legítima a DOI exacto no obtuvo cuerpo verificable; índice sin edición OA/PDF. P, cierre de gestión, sin reintento. SRC-137 conserva P por discrepancia entre título y resumen atribuido, sin nueva recuperación ni exclusión. La ausencia de nueva evidencia no convierte acceso en decisión científica.

## Una inclusión histórica a partir de la cita propia

**SRC-0255 · W7135599665** ([editorial](https://ceur-ws.org/Vol-3882/foam-5.pdf)): antecedentes #273/#293 sólo resumen. Nueva lectura exacta y revisión independiente concordantes; §4 pp.5–6 fig.2; §6 pp.9–11 figs.4–5; §7 p.12: Modelo propio distingue recursos de agente social colectivo, declaración contextual y descripción normativa, requisitos de comunidad y compromiso de miembros. Comparador de actor colectivo, vínculo/acto/contexto normativo; las definiciones generales de rol y role mixin son UFO ajenas. No acredita identidad persistente de rol, asignación universal, mandato, autoridad jurídica ni validación ampliada. [Copia PDF CC BY exacta](../../../../ref/pub/SRC-0255_magagna-et-al-2024.pdf), atribuida y con huella de la matriz. No se aplica equivalencia por semejanza de título ni se añaden nuevas identidades al universo.

## Cuatro recibos propios de #300

Cuatro consultas exactas de identidad y cuatro `cites:W,to_publication_date:2026-12-12`, sin credenciales ni resúmenes, 8 HTTP200. Cuatro series terminales, un cero comprobado.

| Fuente | W | Entrantes al corte | Salientes de índice |
|---|---|---:|---:|
| SRC-0251 | W4391645829 | 12 | 27 |
| SRC-0252 | W7239580970 | 0 | 32 |
| SRC-0253 | W7239631131 | 1 | 22 |
| SRC-0254 | W4379801496 | 13 | 35 |
| Total | | 26 | 116 |

26 pares entrantes y W citantes únicas; 116 pares salientes de índice, 111 W distintas. [Cruce exacto](cruce-26.csv) contra inventario1969, piloto/fuentes de base y fronteras/cruces previos: coincide W4390048758, E1 ya en piloto (no recuenta); W7135599665, histórica P que pasa I sólo por nuevo texto anterior; 24 sin coincidencia en anclas conservan frontera sin adjudicar, no altas históricas. No inferir elegibilidad, equivalencia de ediciones o referencias impresas desde índice.

143 de 144 inclusiones anteriores con recibo propio terminal por W. Excepción ECGI 2018 SRC-003/SRC-0222 sin W exacta propia, no sustituir por Cambridge 2019 ni contar cero. Tras la nueva I: 143/145 inclusiones con recibo terminal, nueva W7135599665 pendiente de su propia serie y la limitación anterior. No saturación.

Proyección: **594/2.346 históricas definitivas, 1.752 pendientes**, global 614 definitivas,145 I,453 E1,13 E2,3 D,13 A;627 filas piloto,240 fuentes. Fase 1 abierta. La gestión administrativa se registra aparte.

Verificar `python registro-investigacion/replicacion/fase-1-roles/balance-admin-179-y-recibos-300-20261225/verificar.py --raiz .`.
