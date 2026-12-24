# Conciliación archivada E-05: 251 identidades, cuatro E1

Corte 24 diciembre 2026, [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8046552927) y [avance #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8046556677).

Tras #271 integrado en `4bb370ffece134e3f41a2782be86ae29fcbb1829`, se concilian dos bloques independientes de resúmenes archivados asignables (120 y 131). Revisión independiente de 14 E1 propuestas: cuatro ratificadas (2+2) y diez retenidas P; 247 registros continúan P sin nuevas filas. El candidato añade sólo cuatro E1 de etapa 1: 555 filas únicas (109 I, 419 E1, 11 E2, 3 D, 13 A), 542 decisiones definitivas de 2.346 identidades trazadas y 1.804 pendientes. Preserva byte por byte las 551 filas previas y fuentes existentes; no añade fuente, PDF, citas ni acceso nuevo. SRC-S-0254 = W3169639103 = DOI 10.14483/23448350.17644 se representa mediante una sola fila canónica. Cotejo exacto de 251 registros y resúmenes SHA-256; E1 por delimitación positiva del objeto, nunca por ausencia terminológica, dominio o acceso fallido. Sin cierre de fase 1. Revisión exacta e integración serial pendientes.

Las discrepancias W2234660643, W2299131875, W2325860717, W2338242991, W4411143959, W2071647554, W2042063428, W2104589278, W2134606428 y W4391957742 conservan P; no se anexan. Base piloto `f6e05139b3dc915a8b44165dd20a357813f99e81`, candidato `23f7a1925b04e30df543c8b7bd8cabab28bc4769`. Fuentes intactas `a7d437fb6eea61fd208430f379870b5f0ee1aa1e`.

## Registro reproducible

- Bloque 120: [matriz 1](matriz-120-1.csv), [matriz 2](matriz-120-2.csv), [revisión](revision-independiente-120.md) y [adenda](adenda-120.csv).
- Bloque 131: [matriz 1](matriz-131-1.csv), [matriz 2](matriz-131-2.csv), [matriz 3](matriz-131-3.csv), [revisión](revision-independiente-131.md) y [adenda](adenda-131.csv).
- [Verificador](verificar.py), [resultado](resultado-verificacion.json), [negativos](pruebas-negativas.json), [manifiesto](manifiesto.json).

Extraer el piloto base exacto (no el piloto ya anexado) del commit indicado. El verificador sólo lee, crea el candidato en memoria y coteja hash, alias y prefijo.

```bash
python verificar.py --base piloto-base.csv --expected-base-blob f6e05139b3dc915a8b44165dd20a357813f99e81 --matrix1 matriz-120-1.csv --matrix2 matriz-120-2.csv --matrix131 matriz-131-1.csv matriz-131-2.csv matriz-131-3.csv --adenda adenda-120.csv --adenda131 adenda-131.csv --campaign ../campana-metadata-e05-pd-1969-local-20261223
```

Dos pases de los cinco segmentos de matrices sobre respuestas archivadas y dos validaciones de prefijo/apéndice en memoria concordaron tras la rectificación del W2071647554, que conserva P por el modelado del entorno y agente planificador; ya no se anexa. Quince cambios negativos de base, alias, matriz, etapa, prefijo y huellas rechazados. No se confunde resumen con texto completo.

Segunda revisión #272 (5050302030): cinco identidades adicionales conservan P por posible modelado/implementación conceptual de agentes (W2234660643, W2299131875, W2325860717, W2338242991, W4411143959); únicamente cuatro E1 de objeto inequívocamente delimitado permanecen.
