# Custodia pública de W3186680930

Este expediente conserva íntegro el PDF institucional de Jaime Ramos Romero, *Entorno de desarrollo de bots basados en ontologías para la moderación de debates: Desarrollo de un Bot para moderar debates de carácter político*, de e-Spacio UNED. La ruta registrada es [`ref/pub/SRC-0475_ramos-romero-2016.pdf`](../../../../ref/pub/SRC-0475_ramos-romero-2016.pdf).

La clave histórica de cohorte es `SRC-S-0257`; no es un identificador canónico de fuente. `SRC-0257` ya identifica otra obra. `SRC-0475` queda como reserva provisional de esta custodia. No se agrega una fila a `02-bibliografia/fuentes.csv` ni al piloto. El expediente mantiene `P` para la fila `SRC-S-0257` del saldo y para la adjudicación de `W3186680930`.

El manifiesto registra la URL institucional, la fecha de acceso conservada en el registro previo (2026-12-30), la atribución y el aviso de licencia CC BY-SA 4.0 de la copia. La licencia se enlaza en <https://creativecommons.org/licenses/by-sa/4.0/>. El archivo se conserva sin modificaciones ni extracción de partes.

## Integridad y límites

El blob de Git tiene 80 páginas, 4.106.705 bytes y SHA-256 `3a08de497746213219d0913100632c84dcd0ca569835270ad97f95dc610cbed9`. El verificador comprueba que el archivo local, si está materializado, coincide byte por byte con el blob del merge local; si el checkout disperso omite el archivo, lee el blob local desde Git y usa un archivo temporal solo para `pdfinfo`. En ambos casos verifica tamaño, SHA y páginas, sin descargar de nuevo la fuente.

También compara `02-bibliografia/fuentes.csv` y `registro-investigacion/piloto.csv` con el predecesor local exacto #474. Verifica que tengan 453 fuentes y 947 filas de piloto, que `SRC-0475` no se agregue al catálogo, y que las dos disposiciones P sigan presentes. `--pruebas` ejecuta cuatro controles negativos.

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/custodia-w3186680930-20261230/verificar.py --pruebas
python3 registro-investigacion/replicacion/fase-1-roles/custodia-w3186680930-20261230/verificar.py --masters-only --pruebas
(cd registro-investigacion/replicacion/fase-1-roles/custodia-w3186680930-20261230 && sha256sum -c SHA256SUMS)
```

El expediente es de custodia y no afirma una lectura analítica del artículo ni propone un cambio de selección.

## Reconciliación local

El head publicado actual de #475 es `c9e48e16f514a21c4a347c3d2f603fe35dd01620`, árbol `9561ef57c2054136834fdaa3922506f5f927a9e6`. El head publicado anterior de #474 (`3b70eb18459ba2ee5b6cfb5254dc47ad5248c803`) es ancestro de aquel head. El predecesor local corregido de #475 es `a01d1d78563763c79b66c98b9834266c4f5a6908`, árbol `402ded1e4aa4b59738a6a7042485a335df5ca3d3`; ese commit no es ancestro del head publicado de #475.

El merge local `a7d89317918b8a96b9d22327e5d7f0972872c754` (árbol `1e419a7317b2546fb3e7e15ecb719175a2c074eb`) conserva como primer padre el predecesor local #474 y como segundo padre el head publicado #475. El delta #474→merge contiene únicamente el PDF de custodia y los cuatro archivos de este expediente. El verificador prueba la ascendencia, los padres, el delta exacto y los maestros; no declara fusionado ningún PR.
