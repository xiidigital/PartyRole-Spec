# E-05 · Citas propias de las dos I externas de #443

Tras [#443](https://github.com/xiidigital/PartyRole-Spec/pull/443) se consultaron las dos W por ID exacto en OpenAlex, 28-12-2026 UTC, dentro de cuota gratuita verificada (0,0002 USD de cuota, cinco solicitudes incluida comprobación). Sin cargos adicionales ni reintentos. DOI y título del índice no certifican equivalencia editorial de las manifestaciones autorales leídas.

| Semilla | Referencias salientes indexadas | Citantes hasta 2026-12-12 |
|---|---:|---:|
| W4360617840 | 22 | 1 |
| W1991237325 | 22 | 77 |
| Total | 44 | 78 |

Dos listas propias y dos recibos HTTP200 terminales de una página, total agotado y cursor nulo. Se obtienen 122 pares dirigidos distintos sin duplicación dentro del lote. Frente a la unión de los 14 insumos de #439 más sus 1.417 pares y los 8 de #441 (23.776 pares distintos en el subconjunto), hay dos coincidencias exactas en #439: W4360617840→W4213418540 y W3138187926→W1991237325. No se cuentan de nuevo; las otras 120 no se localizaron en este subconjunto, no se declaran globalmente nuevas. Las citas no adjudican elegibilidad y no cambia un maestro de aristas.

#443 acredita 305 I globales, 810/2.346 definitivas fijas y 1.536 P/A. Esta adenda, de integrarse, lleva las citas propias a 288/305 entradas y 289/305 listas, sin cambio de decisiones, piloto, catálogo ni cohorte histórica. Fase 1 abierta y sin saturación. Las [capturas seleccionadas](capturas.jsonl) y [recibos](recibos.jsonl) conservan huellas y filtros sin credencial, ni cabeceras de cuenta, ni originales protegidos. Datos de OpenAlex CC0; [documentación oficial](https://help.openalex.org/api/).

Reproducción sin red desde raíz de checkout con blobs fijados:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-dos-443-20261228/verificar.py --repo . --pruebas
```

El verificador comprende identidad, cardinalidad, recibos terminales, 122 pares y los dos controles negativos; no consulta la API. `capturar.py --verificar-plan` valida el alcance de dos W sin red. El procedimiento requiere salida privada nueva fuera del repositorio, nunca sobrescribe la evidencia existente. No repetir captura histórica sin autorización nueva.
