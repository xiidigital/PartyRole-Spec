# R2 B6: ordinales 181–210

Este paquete registra un tramo consecutivo de 30 filas de la cohorte batch-05 (181–240) de #184. Preserva las 30 decisiones P y `formal_inclusion=not decided`. No reescribe la recuperación ni E-05/E-06/E-08, no presenta estas filas como inclusión formal, agotamiento o saturación.

## Identidad, duplicados y alcance

Fuente fijada: #184, head `465404299015010c2c24b6c63ab327fb311614a5`; archivo batch-05 blob `1bda246b89e0cc440745881443870afec27c5ff2`. `prior-keys.jsonl` (blob del paquete `0dcd030ab42ab76ac2e90b02155c093f2a6a7895`) se conserva sin cambios: sus 180 claves corresponden a B1 (30) y a R2, ordinales 1–150, de #193–#197 (150). Corrige la descripción previa que atribuía a esa lista B5. El archivo adicional `b5-prior-keys.jsonl` contiene las 30 claves de B5, ordinales 151–180, extraídas de #198 `source-rows.jsonl` (head `f9267dda34f71a9b90761365c6e39bd278f52978`, blob `7fc971b8607bd470293d03d276ce998b99e6ddac`). Así, la comparación acumulada tiene 210 claves: B1 30 + R2 ordinales 1–180. Los títulos no identifican duplicados; se comparan ID OpenAlex exacto y DOI normalizado.

El resultado calculado en memoria para B6 contra las 210 claves es 0 intersecciones por ID OpenAlex y 0 por DOI normalizado. La verificación Python posterior confirmó ese resultado; véase la comprobación fijada al commit más abajo.

## Nivel de lectura

Se cotejó el resumen editorial de la obra 193; la ficha editorial de la 206 solo confirma metadatos; y el resumen institucional de la 209. Las otras 27 se mantienen en nivel título/metadatos preservados. Las 30 conservan P: no se transforma pertinencia plausible o duda en descarte, y una ficha/resumen no equivale a lectura completa.

## Enlaces de los controles de fuente

`source-controls.json` mantiene tres controles y `control-links.json` los enlaza a cuatro filas: 150, 178, 146 y 126. Cada vínculo conserva ordinal, ID, DOI cuando consta, nivel de revisión, procedencia y localizador. El ordinal 150 no tenía DOI en su registro, por lo que no se le atribuye el DOI de 178. Los dos ordinales permanecen separados y no comparten evidencia. Los controles no modifican estados ni decisiones de fila.

## Ejecución y trazas

`run-1.json` y `run-2.json` se preservan byte por byte como trazas históricas de la versión anterior del verificador. No acreditan los controles nuevos. El verificador incluye tres negativos: omitir una clave B5, permutar los enlaces de 126/146 conservando el número de vínculos y permutar las filas de SC-126/SC-146 en `source-controls.json` dejando los enlaces intactos. Para el head anterior `eb091317ea2283f76ba67c6bf2012d358c130c77`, el usuario reportó dos corridas con Python 3.12.16, 12/12 huellas correctas y SHA-256 de salida `510fa3a89d0a6cd3305f32b1ffeb43a4a10c530dd94a285f8ae6931815178285`; esas corridas preceden al negativo nuevo. El primer intento de ejecutar el verificador actualizado se interrumpió por `ENOSPC` antes de arrancar Python. Las corridas posteriores están documentadas abajo con nombres distintos; los archivos `run-1.json` y `run-2.json` quedan intactos como trazas históricas.

## Reproducir

Desde el directorio de este paquete en un clon:

```sh
python3 verify_package.py > run-3.json
python3 verify_package.py > run-4.json
cmp run-3.json run-4.json
sha256sum -c SHA256SUMS
```

Los archivos `run-3.json` y `run-4.json` son salidas previstas, aún no creadas para este head; al generarlos deben añadirse también a `SHA256SUMS`.

El verificador coteja el intervalo B6, las decisiones conservadas, las 180 claves históricas más las 30 claves B5, la comparación exacta de ID/DOI y los cuatro vínculos de control. No consulta índices ni sustituye lectura o selección metodológica.

```mermaid
flowchart LR
  A[B1 30 + R2 1–150<br/>180 históricas] --> C[210 claves previas]
  B[#198 B5<br/>151–180, 30] --> C
  D[#184 B6<br/>181–210, 30 P] --> E[Comparación exacta ID/DOI]
  C --> E
  E --> F[0 cruces<br/>resultado en memoria; falta ejecutar verificador]
  G[3 controles] --> H[4 vínculos por ordinal<br/>126 · 146 · 150 · 178]
  H -. no transfiere evidencia .-> E
```

### Ejecución del control acumulado

Con Python 3.12.16 ejecuté dos veces `python3 verify_package.py` desde una copia aislada del paquete en el commit [`0af19f0`](https://github.com/xiidigital/PartyRole-Spec/commit/0af19f0aed8d84429cc5f87f21cc5cb08f9e9356), redirigiendo las salidas fuera del directorio. `cmp` confirmó igualdad byte a byte; la huella SHA-256 de ambas es `95a9baf7e9f47ce203ce86c4fd7dfcb7f6307067b7094b71701a6d286c498efb`. Las salidas están en [primera corrida](traza-b6-210-1.json) y [segunda corrida](traza-b6-210-2.json); las trazas históricas se conservan intactas. Las dos ejecuciones compararon 210 claves previas con las 30 filas B6 y confirmaron cero cruces por ID o DOI normalizado. Fallan los tres controles negativos: omitir una clave B5, permutar los vínculos 126/146 y permutar las filas declaradas por esos dos controles sin cambiar los vínculos. No se decidió inclusión formal ni se verificó saturación.

**Comprobación independiente adicional (19 de diciembre de 2026).** En un checkout parcial limpio del head [`9959890`](https://github.com/xiidigital/PartyRole-Spec/commit/9959890aada7645d9f442bbc11ddb61ea623f27d) ejecuté dos veces el lanzador con Python 3.12.16. Ambas salidas coincidieron entre sí y con las dos trazas versionadas, SHA-256 `95a9baf7e9f47ce203ce86c4fd7dfcb7f6307067b7094b71701a6d286c498efb`. Las 14 huellas del paquete de ese head verificaron. Los tres negativos fueron rechazados; se conservaron las 210 claves previas (30 B1 + 150 R2 + 30 B5), las 30 filas de B6 y cero coincidencias exactas por ID o DOI. Esta corrección documental no altera el verificador, los datos ni las corridas históricas. El seguimiento en STATUS y bitácora sigue pendiente de revisión.

### Validación de procedencia del lote original

Desde la carpeta del paquete, `python3 verificar_procedencia.py` coteja el blob Git del CSV fuente y 9 campos de 30 filas (270 comparaciones), rechaza una identidad alterada en memoria y no consulta proveedores. El resultado se conserva en `procedencia-verificada.json`. Esta prueba verifica los registros de procedencia, no el contenido de las fuentes consultadas ni su licencia de conservación.
