# Ejecución verificada

- `reproducir.py` ejecutado dos veces con los mismos bytes de origen y los mismos tres insumos de cruce.
- Ambas salidas se compararon byte a byte (`cmp`): idénticas y equivalentes a `apariciones.csv`.
- El verificador aceptó las 101 filas: SRC-0011=21, SRC-0013=36, SRC-0014=44; nueve coincidencias exactas y un DOI impreso.
- Negativos en memoria: omisión de fila detectada; duplicación de locator detectada; sustitución de W50216991 por W99999999 detectada.
- Los tres originales se procesan desde el ZIP de entrada en temporal; el paquete de salida no contiene originales ni texto bibliográfico completo.
- Cotejo regenerado con el catálogo exacto de #362: dos ejecuciones idénticas; se añaden los dos enlaces de SRC-0013 a SRC-0172 y SRC-0314. El censo histórico no se modifica.
