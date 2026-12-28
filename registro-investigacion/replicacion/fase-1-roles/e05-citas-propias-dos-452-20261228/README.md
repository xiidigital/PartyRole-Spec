# E-05 · Citas propias de las dos I externas de #452

Base integrada [#452](https://github.com/xiidigital/PartyRole-Spec/pull/452), commit `9d0d4497ecbf34b7d92902ce7352df25bc03f6d6`. Las dos identidades incluidas no figuraban como semillas en los recibos propios anteriores cotejados. Consulta exacta OpenAlex el 28-12-2026 UTC, cinco solicitudes incluida cuota; coste 0,0002 USD dentro de cuota gratuita, sin reintento ni ampliación temática.

| Identidad | Referencias salientes indexadas | Citantes al 12-12-2026 | Recibo |
|---|---:|---:|---|
| W4308856034 | 15 | 1 | Una página terminal |
| W7221748380 | 27 | 0 | Una página terminal vacía |

42 salientes y un citante; 43 pares dirigidos distintos. En la unión de 25.846 pares del subconjunto histórico de #439, #441, #444, #446, #449 y #451, dos coincidencias exactas: W4308856034 → W2799899844 y W7221748380 → W2799899844. Los restantes 41 no se localizaron en este subconjunto; no equivale a novedad global. No se modifica el maestro de aristas ni se acredita ausencia universal de citas. Los datos mínimos del índice OpenAlex son CC0; [documentación oficial](https://help.openalex.org/api/). Se excluyen credenciales, cabeceras de saldo de cuenta y originales protegidos.

El cruce con el saldo fijo de 1.531 (tabla #447 menos las dos I de #448 y la de #450) identifica únicamente W2071644147 P. Tiene antecedente versionado y cierre documental histórico por otro límite, reclamo CIERRE_NO_REABRIR. No se reabre ni se adjudica por mera coincidencia de cita. Véase [pendiente-1.csv](pendiente-1.csv).

Si se integra: 296/313 recibos entrantes y 297/313 listas salientes; las reservas previas 17/16 siguen separadas. Sin cambio de 815/2.346 definitivas fijas (34,74 %), 1.531 P/A, piloto 897, catálogo 425, 313 inclusiones globales. Fase 1 abierta; no se acredita saturación.

## Reproducción offline

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-dos-452-20261228/verificar.py --repo . --pruebas
```

Verifica las capturas, dos recibos terminales, dos listas, pares, cruces exactos y antecedentes por blob, incluyendo pruebas negativas de recibo no terminal y duplicación. `capturar.py --verificar-plan` no hace red; nueva captura requeriría autorización nueva, no repetir este lote. Los originales de los recibos se conservaron en custodia privada.
