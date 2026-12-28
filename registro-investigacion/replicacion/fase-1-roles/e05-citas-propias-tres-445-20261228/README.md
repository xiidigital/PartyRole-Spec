# E-05 · Citas propias de tres I de #445

Tras [#445](https://github.com/xiidigital/PartyRole-Spec/pull/445), commit `b72763b859732bf101dd08814ceac7f7ab4ad418`, se consultaron tres W por ID exacto en OpenAlex, 28-12-2026 UTC, dentro de cuota gratuita verificada (0,0003 USD de cuota, siete solicitudes incluida comprobación). Sin cargos adicionales ni reintentos. DOI/título del índice no acreditan equivalencia editorial de los ejemplares.

| Semilla | Referencias salientes indexadas | Citantes hasta 2026-12-12 |
|---|---:|---:|
| W2908020756 | 146 | 0 |
| W3013986085 | 28 | 16 |
| W2139056146 | 27 | 40 |
| Total | 201 | 56 |

Tres listas propias y tres recibos HTTP200 terminales de una página, incluida la respuesta vacía terminal de W2908020756. Total agotado y cursor nulo. Hay 257 pares dirigidos distintos; frente a la unión de los 14 insumos de #439 más sus pares y los de #441 y #444 (23.896 pares distintos), se identifican cinco coincidencias exactas:

- W2793890341 → W2139056146
- W2908020756 → W1991237325
- W2908020756 → W2039048406
- W3013986085 → W1991237325
- W3013986085 → W2039048406

No se vuelven a computar las cinco; 252 pares no se localizaron en ese subconjunto, sin afirmar novedad global ni ausencia universal. No se cambia el maestro de aristas; las referencias y citas no deciden elegibilidad.

#445 acredita 308 I globales y 812/2.346 definitivas fijas, 1.534 P/A. De integrarse esta adenda: 291/308 recibos y 292/308 listas. Cohorte, piloto y catálogo intactos; fase abierta y saturación no acreditada. [Capturas seleccionadas](capturas.jsonl) y [recibos](recibos.jsonl) conservan huellas y filtros sin credencial, cabeceras de cuenta ni originales protegidos. Datos de OpenAlex CC0, [documentación oficial](https://help.openalex.org/api/).

Reproducción sin red desde la raíz de un checkout:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-tres-445-20261228/verificar.py --repo . --pruebas
```

Verifica los blobs históricos exactos, identidad, cardinalidad, terminalidad y 257 pares, con dos pruebas negativas. `capturar.py --verificar-plan` valida el alcance histórico de tres W sin red. La captura solo admite un directorio privado nuevo fuera del checkout y no debe repetirse sin autorización nueva.
