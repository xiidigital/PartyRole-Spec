# E-05 · Citas propias y cruce fijo de W2799899844

Tras [#450](https://github.com/xiidigital/PartyRole-Spec/pull/450), commit `02b3d7d5e8a68e646a65168107bba8144c5a3a70`, se verificó que W2799899844 no tenía recibo propio en censo #421 o adendas #439/#441/#444/#446/#449. Consulta exacta OpenAlex el 28-12-2026 UTC, 17 solicitudes incluidas cuota y lista propia; uso de cuota gratuita 0,0015 USD, sin cargos adicionales, reintentos ni ampliación temática.

| Semilla | Referencias salientes indexadas | Citantes al corte 2026-12-12 | Páginas entrantes |
|---|---:|---:|---:|
| W2799899844 | 154 | 1.478 | 15 (14×100 + 78) |

Lista propia exacta; recibo entrante HTTP200 terminal tras 15 páginas, 14 transiciones de cursor verificadas, 1.478 IDs únicos y total agotado. En este lote: 1.632 pares dirigidos distintos. Frente a unión de 14 fuentes históricas de #439 más pares #439/#441/#444/#446/#449 (24.219 pares distintos), cinco coincidencias exactas:

- W2799899844 → W2039048406
- W3129065358 → W2799899844
- W4389000967 → W2799899844
- W7166687330 → W2799899844
- W7212292950 → W2799899844

1.627 no se localizaron en este subconjunto; no novedad global. No se vuelven a computar las cinco ni se modifica maestro de aristas. Datos mínimos de OpenAlex CC0, [documentación oficial](https://help.openalex.org/api/); capturas y recibos sin credenciales/cabeceras de cuenta ni originales protegidos.

## Cruce con saldo fijo

[pendientes-25.csv](pendientes-25.csv) identifica **25 claves P exactas** entre los extremos de los 1.632 pares y el saldo fijo de #450: se ancla la tabla #447 de 1.534 y se restan las dos I de #448 y la I de #450 (1.531 pendientes =1.520 P+11 A). El cruce no prueba relación editorial, pertinencia científica ni una ruta de recuperación nueva. Se conservan las restricciones y etiquetas administrativas heredadas; varias filas tienen cierres, reservas o custodia previa explícita. Ninguna se reabre por mera aparición en la cita o ausencia de coincidencia en el subconjunto. No se extrapola a la cobertura completa del índice.

De integrarse: 294/311 recibos entrantes y 295/311 listas propias, sin cambio de 815/2.346 definitivas fijas ni 1.531 P/A. Persisten 17/16 reservas históricas; no se certifica saturación ni cierre de Fase 1.

## Reproducción offline

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-w2799899844-20261228/verificar.py --repo . --pruebas
```

Verifica el índice exacto, paginación, unicidad, recibo terminal, 1.632 pares, cinco coincidencias, los 25 P y los tres ensayos negativos (terminalidad, duplicación, transición de cursor). `capturar.py --verificar-plan` valida alcance sin red; no reutilizar el procedimiento para repetir capturas históricas, exige salida privada nueva y autorización nueva.
