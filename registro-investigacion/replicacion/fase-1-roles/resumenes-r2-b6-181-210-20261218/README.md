# R2 B6: ordinales 181–210

Este paquete registra un tramo consecutivo de 30 filas de la cohorte batch-05 (181–240) de #184. Preserva las 30 decisiones P y `formal_inclusion=not decided`. No reescribe la recuperación ni E-05/E-06/E-08, no presenta estas filas como inclusión formal, agotamiento o saturación.

## Identidad, duplicados y alcance

Fuente fijada: #184, head `465404299015010c2c24b6c63ab327fb311614a5`; archivo batch-05 blob `1bda246b89e0cc440745881443870afec27c5ff2`. `prior-keys.jsonl` (blob del paquete `0dcd030ab42ab76ac2e90b02155c093f2a6a7895`) se conserva sin cambios: sus 180 claves corresponden a B1 (30) y a R2, ordinales 1–150, de #193–#197 (150). Corrige la descripción previa que atribuía a esa lista B5. El archivo adicional `b5-prior-keys.jsonl` contiene las 30 claves de B5, ordinales 151–180, extraídas de #198 `source-rows.jsonl` (head `f9267dda34f71a9b90761365c6e39bd278f52978`, blob `7fc971b8607bd470293d03d276ce998b99e6ddac`). Así, la comparación acumulada tiene 210 claves: B1 30 + R2 ordinales 1–180. Los títulos no identifican duplicados; se comparan ID OpenAlex exacto y DOI normalizado.

El resultado calculado en memoria para B6 contra las 210 claves es 0 intersecciones por ID OpenAlex y 0 por DOI normalizado. La verificación Python actualizada no se ejecutó en este cambio; este resultado aún requiere reproducirse con el comando de abajo.

## Nivel de lectura

Se cotejó el resumen editorial de la obra 193; la ficha editorial de la 206 solo confirma metadatos; y el resumen institucional de la 209. Las otras 27 se mantienen en nivel título/metadatos preservados. Las 30 conservan P: no se transforma pertinencia plausible o duda en descarte, y una ficha/resumen no equivale a lectura completa.

## Enlaces de los controles de fuente

`source-controls.json` mantiene tres controles y `control-links.json` los enlaza a cuatro filas: 150, 178, 146 y 126. Cada vínculo conserva ordinal, ID, DOI cuando consta, nivel de revisión, procedencia y localizador. El ordinal 150 no tenía DOI en su registro, por lo que no se le atribuye el DOI de 178. Los dos ordinales permanecen separados y no comparten evidencia. Los controles no modifican estados ni decisiones de fila.

## Ejecución y trazas

`run-1.json` y `run-2.json` se preservan byte por byte como trazas históricas de la versión anterior del verificador. No acreditan los controles nuevos. El verificador actualizado ahora incluye dos negativos: rechazar la omisión de una clave B5 y rechazar la permuta de los enlaces 126/146 aun conservando el número de vínculos. No se ejecutó el verificador actualizado en este cambio debido al bloqueo previo por falta de espacio; no se afirma que esos negativos hayan corrido.

## Reproducir

Desde el directorio de este paquete en un clon:

```sh
python3 verify_package.py
sha256sum -c SHA256SUMS
```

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
