# Cotejo exacto de recibos y cohortes · 26 de diciembre de 2026

Este bloque concilia las 26 aristas archivadas por #340 y la única respuesta terminal obtenida para el W de `SRC-S-0799`, W7167065144. Solo cruza identidades y DOI normalizados exactos con el piloto vigente, el saldo histórico congelado, el catálogo de fuentes y el inventario de metadata versionado. No adjudica las obras citantes ni amplía la cohorte.

## Resultado del cruce

El archivo `cruce-27.csv` tiene una fila por arista de cita: las 26 de #340 y una nueva para W7167065144. Cinco obras citantes encuentran una identidad exacta en los registros revisados: W7166551830 ya tiene E1 en el piloto; W2592577169, W41333509 y W7147015376 permanecen P en MATRIZ; W4403793624 permanece P en NO_ASIGNABLE. Las otras 22 no encuentran una clave W ni DOI exacta en el índice examinado. No se les asignó una identidad por título o parecido semántico.

Las cuatro filas pendientes siguen pendientes. W2592577169, W41333509 y W7147015376 ya tenían resúmenes en la campaña 1708 y una decisión semántica P; el cruce de citas no agrega evidencia y no reabre esas decisiones. W4403793624 no tenía resumen asignable y también permanece P. El recibo de cita solo prueba una referencia bibliográfica; no sustenta una decisión E-05. Las 26 aristas tampoco son 26 nuevos candidatos ni decisiones de selección.

## Recibo nuevo

Se consultó una sola vez `cites:W7167065144,to_publication_date:2026-12-12`, con `per-page=100`, cursor inicial `*` y la lista de campos fijada en el ledger. La respuesta fue HTTP 200 terminal, una obra citante y una arista exacta cuyo `referenced_works` contiene W7167065144. El archivo y su huella completa están en `../e05-relectura-0879-0799-0858-20261225/recibos-w340/`; la clave se envió únicamente en `Authorization: Bearer` y no se guardó.

El recibo de W7167065144 actualiza el conteo desde el corte de #338: 176 respuestas terminales de 195 inclusiones, con 19 aún sin recibo terminal. De esas 19, una es `SRC-S-0879`, que no tiene un W exacto que consultar; las 18 restantes son el saldo previo. El intento no archivado de W4381888725 sigue desconocido y no se reemitió.

## Selección y saldo

Tras integrar #340, la cohorte fija queda en 673/2.346 decisiones definitivas y 1.673 pendientes. El saldo confirmado antes de #340 era 832 MATRIZ, 307 NO_ASIGNABLE, 322 ADMIN, 152 OTRAS, 50 ASIGNABLE y 12 A. #340 resolvió como I dos identidades MATRIZ (`SRC-S-0879` y `SRC-S-0799`), por lo que el saldo posterior es 830 MATRIZ, 307 NO_ASIGNABLE, 322 ADMIN, 152 OTRAS, 50 ASIGNABLE y 12 A. La suma es 1.673. ADMIN y A se informan por separado y no se convierten en exclusiones científicas.

## Reproducción

Desde el directorio raíz del repositorio, con este expediente disponible en el árbol (base de datos `47a46112fb83a69926b4ab4a33c37c4164ad053c`):

```bash
python3 registro-investigacion/replicacion/fase-1-roles/cruce-recibos-26-y-w7167065144-20261226/construir_cruce.py
python3 registro-investigacion/replicacion/fase-1-roles/cruce-recibos-26-y-w7167065144-20261226/verificar_cruce.py
python3 -m unittest registro-investigacion/replicacion/fase-1-roles/cruce-recibos-26-y-w7167065144-20261226/test_cruce.py
(cd registro-investigacion/replicacion/fase-1-roles/cruce-recibos-26-y-w7167065144-20261226 && sha256sum -c SHA256SUMS)
```

El constructor no accede a la red. Lee únicamente las respuestas archivadas, sus manifiestos y las tablas fijadas. Los negativos sintéticos distinguen identidad exacta, DOI normalizado único, DOI ambiguo y ausencia de match. La fase 1 sigue abierta.
