# E-05 · Cotejo editorial exacto de siete registros históricos

Corte 25-12-2026 CDMX; base eabfe7dbed7a3d9425de48dc3c0c4e994fd13ea0. [Primer cotejo](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8061700786) y [segundo cotejo](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8061739907). Dos textos editoriales accesibles pero sin custodia PDF (403), un anticipo de suscripción, una ficha no accesible mediante consulta y un PDF oficial sin respuesta tras 40 s (0 bytes), documentados como cinco gestiones terminales **P**, no exclusiones. No repetir rutas agotadas ni confundir error de herramienta con HTTP editorial. No se amplía corpus.

| Identidad | Evidencia y límite |
|---|---|
| W3121834766 | Kalbantner et al. 2021, DOI 10.3390/en14030606. Texto editorial describe participantes y posiciones transaccionales; PDF403. Comparador posible, P. |
| W3148151105 | Vale et al. 2021, DOI 10.3390/en14071820. Plataforma de gestión/ensayo; PDF403, unidad conceptual no resuelta. P. |
| W4416739505 | Straka, publicado 2025, edición 2026, DOI 10.1007/978-3-032-12063-2_3. Resumen editorial exacto sobre compromisos y ejecución, anticipo bajo suscripción; P. |
| W1867825113 | Costa, DOI 10.5281/zenodo.1331578. Registro no accesible mediante consulta; no afirmar HTTP ni descartar. P. |
| SRC-S-0123 | Zgalat-Lozynska et al., DOI 10.31521/modecon.v57(2026)-10. Ficha editorial y PDF indexado; descarga agotó 40 s, 0 bytes, sin código HTTP editorial. [Política CC BY](https://modecon.mnau.edu.ua/home/polit-vidkr-dostup/). P; el registro de vinculadas y control requiere cotejo íntegro conservado. |
| W7235365858 | Ben Chaaben, Giraudet, Combemale y Sahraoui, [arXiv:2611.18952v1](https://arxiv.org/abs/2611.18952), DOI 10.48550/arXiv.2611.18952, 13-XI-2026. PDF exacto HTTP200, 1.343.689 bytes, 26 páginas, SHA-256 en matriz; CC BY 4.0. §§3.2.2–3.2.3 pp.7–9: el esquema de anotación atribuye categorías y relaciones a elementos del lenguaje de modelado. No equivale automáticamente a un modelo de identidad de parte, asignación o vigencia; tampoco cabe afirmar ausencia de estructura conceptual. P hasta segunda lectura independiente, conservado fuera de Git por ahora. |
| SRC-137 | El resumen antiguo describe una entrevista a Massumi; ficha del capítulo de Grosz (DOI 10.1515/9780748645268-005) no permite atribuirle el resumen. P por discordancia del contenido, no excluir por título. |

Balance histórico: 13 A + 309 ADMIN + 883 MATRIZ + 323 NO_ASIGNABLE + 53 ASIGNABLE_SIN_MATRIZ + 168 OTRAS = 1749 pendientes científicas. 597/2346 decisiones históricas definitivas; 637 globales, 148 I, 473 E1, 13 E2, 3 D, 13 A. Piloto y fuentes intactos. 147/148 recibos W; frontera62 intacta. Ninguna saturación ni cierre de fase.

Verificación offline: `python registro-investigacion/replicacion/fase-1-roles/saldo309-cotejo-editorial-20261225/verificar.py --raiz .`. Opcional: `--pdf-privado archivo.pdf` verifica la huella de la copia exacta arXiv.
