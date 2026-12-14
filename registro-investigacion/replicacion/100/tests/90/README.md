# Prueba #90: protocolo de reproducción

**Tipo:** réplica local del bloque de código conservado · **Entrada:** literales incluidos en el script · **Dependencias:** Python estándar; ninguna externa.

## Procedencia y alcance

Fuente de trabajo: borrador local `02-bibliografia/borrador-pr10-reclamo-90.md`, no incluido en esta publicación. Referencia remota: [issue #90](https://github.com/xiidigital/PartyRole-Spec/issues/90) y [PR-10/#29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Este paquete no contiene fuentes de terceros. Código ejecutado: `source-snippet.py (bloque original copiado sin cambios)`. Código extraído íntegro del bloque Python del borrador #90; no hubo lectura de una implementación productiva.

## Comando exacto

Desde la raíz del checkout, con Python 3.12.14:

```sh
python3 registro-investigacion/replicacion/100/tests/90/source-snippet.py > registro-investigacion/replicacion/100/tests/90/run-01-stdout.txt 2> registro-investigacion/replicacion/100/tests/90/run-01-stderr.txt; rc=$?; printf '%s\n' "$rc" > registro-investigacion/replicacion/100/tests/90/run-01-exit-code.txt; exit "$rc"
```

## Criterio esperado y observado

Esperado: Cuatro casos indeterminados; controles sintéticos confirman invariancia con misma clave y cambio de clave.

Observado al reproducir: código de salida `0`; stdout y stderr conservados en esta carpeta. La traza por caso se mantiene en el stdout; para #85, además en `trace.json`. No se reclaman resultados de otro sistema o validador.

## Entorno y huellas

Véase [`../../entorno.txt`](../../entorno.txt). Las huellas SHA-256 del script, fixtures y salidas están en [`MANIFEST.sha256`](../../MANIFEST.sha256), generado al final del paquete.
