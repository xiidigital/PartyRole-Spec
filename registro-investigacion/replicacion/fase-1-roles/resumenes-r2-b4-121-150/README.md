# R2 B4 · ordinales canónicos 121–150

Este paquete añade una revisión documental por obra a las 30 filas consecutivas 121–150 de la cohorte B4. La fuente es #184, head `465404299015010c2c24b6c63ab327fb311614a5`; el archivo completo `screening-batch-04.csv` tiene blob Git `b31df62a4bf27acb0f64be1fcd2a60465ff2d73b` y cubre 121–180. El paquete conserva solo la rebanada 121–150 en `source-rows.jsonl`; no altera el CSV de fuente.

## Cruces y decisiones preservadas

La rebanada contiene 30 IDs OpenAlex distintos; 25 filas tienen DOI (25 DOI distintos) y cinco no tienen DOI. Todas tenían decisión de etapa 1 `P` y `formal_inclusion=not decided`. Esas decisiones originales se copian sin cambio. La lectura de resúmenes/textos se anota en un campo separado y no produce inclusión formal.

La comparación exacta por ID OpenAlex o DOI contra B1 y los paquetes #193–#196 se hizo con sus blobs remotos indicados en el manifiesto: 150 filas previas comprobadas, cero coincidencias. No se compararon títulos normalizados como si probaran identidad.

**Ordinales 150/178:** ambos registros remiten al capítulo Springer DOI 10.1007/978-3-642-16129-2_5. Para 150, la URL fuente es la ruta PDF de ese DOI; para 178, el DOI aparece directamente. La ficha Springer coincide en título, autores y año. La identidad editorial probable no acredita equivalencia de registros/versiones ni igualdad binaria. Por eso se preservan ambos ordinales/procedencias, no se marca duplicado, no se fusionan y no se transfiere lectura.

## Niveles de evidencia

Se cotejaron resúmenes o registros primarios para 23 obras; se leyeron de forma dirigida los textos en actas de Colman–Han (142) y Kozaki et al. (143). Siete fichas permanecen pendientes de contenido primario verificable (121, 131, 137, 139, 146, 149 y 150). Los niveles, fecha de acceso (2026-12-18), versiones, localizadores, mecanismo técnico posible y límite por obra constan en `records.jsonl`. La ficha editorial de 147 lista dos coautores adicionales frente a la fila de metadatos fuente; se registra como discrepancia sin corregir el dato histórico. Un resumen o diseño técnico no acredita por sí mismo una asignación real, autoridad o ejercicio.

El resultado mantiene el estado original P en las 30 y ninguna inclusión formal decidida. No es selección final, no modifica E-05/E-06/E-08, no completa una ronda ni demuestra saturación. No incluye PDF, resumen completo, cursor ni datos privados.

## Reproducir

Con Python 3.10 o posterior, desde un clon del repositorio:

```sh
cd registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b4-121-150
python3 verify_package.py
sha256sum -c SHA256SUMS
```

El verificador lee únicamente archivos versionados en esta carpeta. No hace consultas de red ni reescribe salidas. Las salidas esperadas `run-1.json` y `run-2.json` son iguales byte a byte. El manifiesto registra el corte fuente y los blobs comparados para la auditoría de solapamiento.


### Validación de procedencia del lote original

Desde la carpeta del paquete, `python3 verificar_procedencia.py` coteja el blob Git del CSV fuente y 9 campos de 30 filas (270 comparaciones), rechaza una identidad alterada en memoria y no consulta proveedores. El resultado se conserva en `procedencia-verificada.json`. Esta prueba verifica los registros de procedencia, no el contenido de las fuentes consultadas ni su licencia de conservación.

## Custodia privada acotada (24-12-2026)

Se recuperaron las mismas rutas de archivo público previamente leídas de los ordinales 142 (AAAI FS-05-08, 2005, 8 pp.) y 143 (CEUR vol. 179, EON 2006, 8 pp.). Se cotejaron portada, autoría, páginas y términos de los pasajes previamente señalados y se comprobaron bytes y SHA-256 en depósito privado duradero. [Manifiesto de custodia](custodia-privada.json) conserva identidad, URL, hora CDMX, estado HTTP y huella. No se afirma igualdad binaria con una consulta histórica no archivada. CEUR permite copia privada/científica; en AAAI la descarga individual públicamente ofrecida no acredita permiso de republicación. No se redistribuyen los dos PDF ni se exponen rutas privadas. Quien tenga acceso autorizado al depósito puede ejecutar `python3 verificar_custodia.py DIRECTORIO_PRIVADO` para verificar ambos archivos sin escribir ni publicar nada. No cambia el cribado histórico ni el nivel de evidencia; dos recuperaciones dirigidas, cero búsquedas nuevas.
