# E-05 · Citas propias W4407248674

Base integrada [#454](https://github.com/xiidigital/PartyRole-Spec/pull/454), commit `0e31f71b6cf4d7704d65bb049db3b1724a6cdbde`. La I externa de #454 corresponde a W4407248674; no había recibo propio en los antecedentes cotejados. Consulta exacta de OpenAlex 28-12-2026 UTC, tres solicitudes incluida cuota y lista propia, coste de 0,0001 USD dentro de cuota gratuita. Sin otros identificadores semilla, reintentos ni consultas temáticas.

17 referencias salientes indexadas, cuatro citantes al corte 12-12-2026, una página entrante terminal HTTP200 con cuatro IDs distintos. 21 pares dirigidos, una coincidencia (W4407248674 → W2799899844) en subconjunto histórico de 25.887 pares, 20 no localizados en ese subconjunto, no novedad global. Cruce exacto con saldo 1.531: ninguna identidad P/A; la ausencia en este cruce no implica ausencia universal de relación. No cambiar maestro de aristas.

Con integración, 297/314 recibos entrantes y 298/314 listas propias; 17/16 reservas históricas conservadas. 815/2.346 definitivas de cohorte fija y 1.531 P/A intactas. No saturación. Capturas mínimas del índice OpenAlex CC0 ([documentación](https://help.openalex.org/api/)), sin credenciales ni saldo de cuenta; recibos originales en custodia privada.

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-w4407248674-20261228/verificar.py --repo . --pruebas
```

Verifica identidad, lista, página terminal, pares, histórico por blob, cruce vacío y ensayos negativos de duplicación y terminalidad falsa. `capturar.py --verificar-plan` no hace red; no repetir esta captura.
