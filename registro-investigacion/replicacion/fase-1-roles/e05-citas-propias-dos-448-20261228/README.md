# E-05 · Citas propias de las dos I de #448

Tras [#448](https://github.com/xiidigital/PartyRole-Spec/pull/448), commit `7f1e78bbf23bcba59dd9f78e390cc46035b02076`, se verificó ausencia de recibos propios de estas dos W en el censo #421 y las adendas #439/#441/#444/#446. Se consultaron por ID en OpenAlex el 28-12-2026 UTC, cinco solicitudes incluida cuota (0,0002 USD de cuota gratuita, sin cargos adicionales ni reintentos). DOI y año del índice no certifican versión editorial del ejemplar de taller de W4389000967.

| Semilla | Referencias salientes del índice | Citantes hasta 2026-12-12 |
|---|---:|---:|
| W4389000967 | 39 | 3 |
| W2282664606 | 20 | 13 |
| Total | 59 | 16 |

Dos listas propias, dos recibos HTTP200 terminales de una página, total cotejado y cursor nulo. 75 pares dirigidos distintos; frente a la unión de los 14 insumos históricos de #439 más #439/#441/#444/#446 (24.148 pares distintos), cuatro coincidencias exactas:

- W2282664606 → W2039048406
- W2282664606 → W2144804481
- W4389000967 → W2039048406
- W4389000967 → W2144804481

71 no localizadas en ese subconjunto; no novedad global, no duplicar las cuatro ya localizadas. No modificar maestro de aristas ni inferir elegibilidad de las citas.

Selección fija 814/2.346, 1.532 P/A; 310 I globales. De integrarse esta adenda: **293/310 recibos entrantes y 294/310 listas propias**. El censo histórico de [reservas 17/16](../e05-censo-17-16-20261227/reservas-17.csv) permanece: 14 sin W propio (cinco vinculaciones a otra manifestación no transferibles), una entrada de intento desconocido sin bytes, un HTTP429 y una entrada parcial de SRC-029 con lista saliente ya acreditada. No repetir rutas ni la página parcial. Las nuevas 21 I posteriores al censo de 289 disponen de recibo terminal y lista propia en #421/#439/#441/#444/#446 y esta adenda; no se declara ronda de saturación ni cierre. [Capturas](capturas.jsonl) y [recibos](recibos.jsonl) conservan proyección mínima sin credencial o cabeceras de cuenta. Datos de OpenAlex CC0, [documentación oficial](https://help.openalex.org/api/).

Reproducción offline:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-dos-448-20261228/verificar.py --repo . --pruebas
```

Verifica identidad, cardinalidad, terminalidad, histórico exacto y 75 pares, con dos negativos. `capturar.py --verificar-plan` valida alcance sin red; cualquier ejecución requiere salida privada nueva fuera del checkout y autorización nueva. No repetir capturas históricas.
