# Réplica complementaria de #99

El directorio hermano [`../../99/`](../../99/) es una copia íntegra del paquete anterior, con controles y corridas originales 01–04 intactos. La presente corrida #100 vuelve a ejecutar el mismo `control.py`; sus archivos `run-01-*` son nuevos y no reemplazan los anteriores.

- Entrada ejecutada: [`../../99/control.py`](../../99/control.py), copiada del paquete previo.
- Fuente descriptiva local: borrador `02-bibliografia/borrador-pr10-reclamo-99.md` (no incluido en esta publicación); issue [#99](https://github.com/xiidigital/PartyRole-Spec/issues/99); seguimiento [#100](https://github.com/xiidigital/PartyRole-Spec/issues/100).
- Comando exacto desde la raíz: `python3 registro-investigacion/replicacion/100/99/control.py`.
- Resultado: cinco casos aprobados; salida separada en `run-01-stdout.txt`, error estándar vacío y código de salida 0.
- Entorno y criterios originales: [`../../99/README.md`](../../99/README.md).

No es un razonador completo ni una prueba de identidad de asignaciones. Las tres corridas originales fallidas siguen conservadas en `../../99/`; no se reescribieron.

## Traza por caso

El archivo [`trace.json`](trace.json) registra resultado esperado/observado por caso o pareja. Para #95 contiene los 32 pares del diseño factorial; para #97, T1/F1 son controles documentales y no salidas de un validador.
