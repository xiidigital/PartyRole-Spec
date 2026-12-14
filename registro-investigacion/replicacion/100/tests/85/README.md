# Prueba #85: protocolo de reproducción

**Tipo:** REPLICA reconstruida · **Entrada:** fixtures.json (datos sintéticos) · **Dependencias:** Python estándar; ninguna externa.

## Procedencia y alcance

Fuente de trabajo: borrador local `02-bibliografia/borrador-pr10-reclamo-85.md`, no incluido en esta publicación. Referencia remota: [issue #85](https://github.com/xiidigital/PartyRole-Spec/issues/85) y [PR-10/#29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Este paquete no contiene fuentes de terceros. Código ejecutado: `replica.py (reconstruido)`. El runner se reconstruyó de la tabla/prosa del borrador #85; no existió código original. No prueba interoperabilidad ni documentos reales.

## Comando exacto

Desde la raíz del checkout, con Python 3.12.14:

```sh
python3 registro-investigacion/replicacion/100/tests/85/replica.py > registro-investigacion/replicacion/100/tests/85/run-01-stdout.txt 2> registro-investigacion/replicacion/100/tests/85/run-01-stderr.txt; rc=$?; printf '%s\n' "$rc" > registro-investigacion/replicacion/100/tests/85/run-01-exit-code.txt; exit "$rc"
```

## Criterio esperado y observado

Esperado: A sustentado en fixture; B ambiguo; C enlace falso rechazado.

Observado al reproducir: código de salida `0`; stdout y stderr conservados en esta carpeta. La traza por caso se mantiene en el stdout; para #85, además en `trace.json`. No se reclaman resultados de otro sistema o validador.

## Entorno y huellas

Véase [`../../entorno.txt`](../../entorno.txt). Las huellas SHA-256 del script, fixtures y salidas están en [`MANIFEST.sha256`](../../MANIFEST.sha256), generado al final del paquete.
