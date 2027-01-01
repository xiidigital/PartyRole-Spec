# Custodia pública de W3186680930

Este cambio conserva íntegro el PDF institucional de Jaime Ramos Romero, *Entorno de desarrollo de bots basados en ontologías para la moderación de debates: Desarrollo de un Bot para moderar debates de carácter político*, en e-Spacio UNED. El archivo está en [`ref/pub/SRC-0475_ramos-romero-2016.pdf`](../../../../ref/pub/SRC-0475_ramos-romero-2016.pdf).

La clave histórica de la cohorte es `SRC-S-0257`; no es un identificador canónico de fuente. `SRC-0257` ya identifica otra obra en el catálogo. Tras verificar `main` y las reservas visibles en las ramas y PR activos hasta #474, se propone provisionalmente `SRC-0475` para esta manifestación. El head #475 (`b6dd1093…`) conserva como ancestro el head #474 (`59a8e890…`). No se agrega una fila a `02-bibliografia/fuentes.csv`.

El manifiesto registra la URL institucional, la fecha de acceso conservada en el registro previo (2026-12-30), la atribución, el aviso de licencia CC BY-SA 4.0 de la copia y las comprobaciones técnicas. La licencia se enlaza en <https://creativecommons.org/licenses/by-sa/4.0/>. El archivo no se modifica ni se extraen partes.

## Verificación y alcance

La copia comprobada tiene 80 páginas, 4.106.705 bytes y SHA-256 `3a08de497746213219d0913100632c84dcd0ca569835270ad97f95dc610cbed9`. La verificación completa requiere Python 3, `pdfinfo` (Poppler) y el PDF presente. En una recuperación dispersa que omite el PDF, el modo `--masters-only --pruebas` verifica los blobs reales de piloto y catálogo contra el predecesor local #474, los recuentos, la fila P de `SRC-S-0257` en el saldo y la adjudicación P real de `W3186680930`; también rechaza cuatro mutaciones negativas. No verifica tamaño, SHA-256 ni páginas del PDF en ese modo. Desde la raíz del repositorio se puede repetir:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/custodia-w3186680930-20261230/verificar.py
python3 registro-investigacion/replicacion/fase-1-roles/custodia-w3186680930-20261230/verificar.py --masters-only --pruebas
sha256sum -c registro-investigacion/replicacion/fase-1-roles/custodia-w3186680930-20261230/SHA256SUMS
```

Este es un expediente de custodia. No afirma una lectura analítica del contenido. La verificación de maestros comprueba que W3186680930 conserva P en la adjudicación semántica y que SRC-S-0257 sigue P en el saldo; los blobs actuales de piloto y catálogo son idénticos al predecesor local #474 y al head publicado #475. SRC-0475 no aparece en el catálogo y no se agrega fila de piloto.


## Reconciliación local del head publicado

El merge local `795efc137fafd89b159898dfe1c22b7ba8ffe7b8` (árbol `6692ff34884da6afed0f4a36393148b47eb1dc65`) conserva como primer padre el predecesor local #474 `3b70eb18459ba2ee5b6cfb5254dc47ad5248c803` (árbol `3942a9f4fb7a7601018b95c3d941bcd20d44d580`) y como segundo padre el head exacto de #475. En este checkout disperso el PDF no se materializó y no se ejecutó `pdfinfo`. Sí se leyó su blob Git publicado en streaming, sin escribir el PDF: object `f5ade39d2f9720487baa2e54a18c62f19d5d0fb3`, 4.106.705 bytes, SHA-256 `3a08de497746213219d0913100632c84dcd0ca569835270ad97f95dc610cbed9`, coincidente con el manifiesto. Esto confirma el blob y no la cantidad de páginas. `--masters-only --pruebas` valida masters/P y marca los bytes PDF como omitidos.
