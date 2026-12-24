# Conciliación archivada E-05: 251 identidades, nueve E1

Corte 24 diciembre 2026, [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8046552927) y [avance #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8046556677).

Tras #271 integrado en `4bb370ffece134e3f41a2782be86ae29fcbb1829`, se concilian dos bloques independientes de resúmenes archivados asignables (120 y 131). Revisión independiente de 14 E1 propuestas: nueve ratificadas (6+3) y cinco retenidas P; 242 registros continúan P sin nuevas filas. El candidato añade sólo nueve E1 de etapa 1: 560 filas únicas (109 I, 424 E1, 11 E2, 3 D, 13 A), 547 decisiones definitivas de 2.346 identidades trazadas y 1.799 pendientes. Preserva byte por byte las 551 filas previas y fuentes existentes; no añade fuente, PDF, citas ni acceso nuevo. SRC-S-0254 = W3169639103 = DOI 10.14483/23448350.17644 se representa mediante una sola fila canónica. Cotejo exacto de 251 registros y resúmenes SHA-256; E1 por delimitación positiva del objeto, nunca por ausencia terminológica, dominio o acceso fallido. Sin cierre de fase 1. Revisión exacta e integración serial pendientes.

Las discrepancias W2071647554, W2042063428, W2104589278, W2134606428 y W4391957742 conservan P; no se anexan. Base piloto `f6e05139b3dc915a8b44165dd20a357813f99e81`, candidato `44831893593e8e2ab7e8a8e1b41f9134dcc17c1f`. Fuentes intactas `a7d437fb6eea61fd208430f379870b5f0ee1aa1e`.

## Registro reproducible

- Bloque 120: [matriz 1](matriz-120-1.csv), [matriz 2](matriz-120-2.csv), [revisión](revision-independiente-120.md) y [adenda](adenda-120.csv).
- Bloque 131: [matriz 1](matriz-131-1.csv), [matriz 2](matriz-131-2.csv), [matriz 3](matriz-131-3.csv), [revisión](revision-independiente-131.md) y [adenda](adenda-131.csv).
- [Verificador](verificar.py), [resultado](resultado-verificacion.json), [negativos](pruebas-negativas.json), [manifiesto](manifiesto.json).

Extraer el piloto base exacto (no el piloto ya anexado) del commit indicado. El verificador sólo lee, crea el candidato en memoria y coteja hash, alias y prefijo.

```bash
python verificar.py --base piloto-base.csv --expected-base-blob f6e05139b3dc915a8b44165dd20a357813f99e81 --matrix1 matriz-120-1.csv --matrix2 matriz-120-2.csv --matrix131 matriz-131-1.csv matriz-131-2.csv matriz-131-3.csv --adenda adenda-120.csv --adenda131 adenda-131.csv --campaign ../campana-metadata-e05-pd-1969-local-20261223
```

Dos pases de los cinco segmentos de matrices sobre respuestas archivadas y dos validaciones de prefijo/apéndice en memoria concordaron tras la rectificación del W2071647554, que conserva P por el modelado del entorno y agente planificador; ya no se anexa. Diez cambios negativos de base, alias, matriz, etapa, prefijo y huellas rechazados. No se confunde resumen con texto completo.
