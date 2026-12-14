# Prueba #97: protocolo de reproducción

**Tipo:** réplica local del bloque de código conservado · **Entrada:** literales incluidos en el script · **Dependencias:** Python estándar; ninguna externa.

## Procedencia y alcance

Fuente de trabajo: borrador local `02-bibliografia/borrador-pr10-reclamo-97.md`, no incluido en esta publicación. Referencia remota: [issue #97](https://github.com/xiidigital/PartyRole-Spec/issues/97) y [PR-10/#29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Este paquete no contiene fuentes de terceros. Código ejecutado: `source-snippet.py (bloque original copiado sin cambios)`. Código extraído íntegro del bloque Python del borrador #97; no es validador FHIR ni transformación de servicio real.

## Comando exacto

Desde la raíz del checkout, con Python 3.12.14:

```sh
python3 registro-investigacion/replicacion/100/tests/97/source-snippet.py > registro-investigacion/replicacion/100/tests/97/run-01-stdout.txt 2> registro-investigacion/replicacion/100/tests/97/run-01-stderr.txt; rc=$?; printf '%s\n' "$rc" > registro-investigacion/replicacion/100/tests/97/run-01-exit-code.txt; exit "$rc"
```

## Criterio esperado y observado

Esperado: 7 entradas: 3 activas, 3 inactivas, 1 desconocida; OWL-Time/FHIR quedan indeterminados.

Observado al reproducir: código de salida `0`; stdout y stderr conservados en esta carpeta. La traza por caso se mantiene en el stdout; para #85, además en `trace.json`. No se reclaman resultados de otro sistema o validador.

## Entorno y huellas

Véase [`../../entorno.txt`](../../entorno.txt). Las huellas SHA-256 del script, fixtures y salidas están en [`MANIFEST.sha256`](../../MANIFEST.sha256), generado al final del paquete.
