# E-05 · Adenda de índice RQ: brecha #376 y delta posterior a #380

**Corte exacto:** integración #394, commit `b53d5588f8b1ff6db6f89f65f99cc2ea47156aa6`. Este expediente documental no modifica `piloto.csv`, catálogo, adjudicaciones, estado de accesos ni recibos. No contiene textos originales, transcripciones, algoritmos, procedimientos ni nuevas consultas de fuentes.

## Cobertura por conjuntos

- Los cuatro conjuntos históricos de índice (#374 y antecedentes) contienen 7, 52, 139 y 20 claves: 218 I distintas. Se conservan como **cobertura de conjunto**, no como asignación RQ individual retrospectiva; el archivo `conjuntos218.json` registra únicamente sus claves.
- Censo #380: 220 I globales. Brecha exacta de dos I de #376, `W2749216932` (cohorte fija) y `SRC-0332` (manifestación autorial fuera de cohorte fija, sin nueva decisión histórica), se registra por separado como `BRECHA_PRE380`.
- Delta posterior a #380: 58 I distintas. Esta adenda contiene esas 58 más las dos de la brecha, = 60. La unión disjunta con las 218 claves anteriores es **278 I globales** en el piloto #394. No equivale a 278 decisiones de la cohorte histórica, ni mide el cierre de fase, ni acredita saturación, ni pretende individualizar retrospectivamente las RQ de las 218 claves anteriores.

## Lectura del índice

`indice-rq-adenda60.csv` vincula cada clave de piloto a su ordinal y registro de adenda, al registro de catálogo exacto, a la asignación de RQ que consta expresamente, al localizador adjudicado y a los límites científicos. Hay 56 altas de catálogo (dos capítulos de una matriz bibliográfica existente), cuatro enlaces sin nueva alta: gUFO `SRC-0007`, Witt `SRC-0293` y dos capítulos de State Capability `SRC-0200`. En las tres filas capitulares que usan catálogo preexistente, las RQ provienen del campo explícito `rq` del dictamen JSON de #394. La fila gUFO reproduce solo las RQ de su fuente de catálogo existente: **no constituye nueva asignación RQ independiente**. Una alta bibliográfica no demuestra independencia conceptual de otra fuente. Se conservan las dependencias/atribuciones explícitas del expediente y ninguna equivalencia entre preprint, manuscrito autorial y edición editorial se presume. No se deducen facultades jurídicas, vigencia, identidad persistente, mandato o ejercicio no acreditados.

Los recibos se presentan con el estado constatado en la instantánea derivada de censo 278; en particular, la ausencia de recibo no equivale a cero citas y el recibo del libro/manifestación relacionada no se transfiere a capítulos u otras claves.

## Reproducción offline

Desde un árbol que contenga los archivos versionados del commit exacto #394, sin red:

```sh
python3 verificar.py --base /ruta/al/checkout-congelado
```

Si se conserva también la instantánea derivada del censo 278, añadir `--censo /ruta/censo-278.csv` para comprobar los estados y vínculos de recibo exactos. El resultado registrado se obtuvo con ambas entradas. `manifest.json` contiene los 29 blobs Git, tamaños y SHA-256 para validar las rutas de origen, y distingue los conjuntos históricos y el censo derivado (no son blobs Git de #394). El verificador comprueba los conjuntos y la unión, rutas/ordinales del piloto y de las adendas, filas RQ del catálogo, las relaciones de capítulos/artefacto con fuente existente, y la no transferencia de recibos. No descarga ni modifica el repositorio. `SHA256SUMS` autentica los archivos del expediente. Los campos de localizadores, límites y dependencia son metadatos del dictamen y no constituyen un nuevo análisis textual.
