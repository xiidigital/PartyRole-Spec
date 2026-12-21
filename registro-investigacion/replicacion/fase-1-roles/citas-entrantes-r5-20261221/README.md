# Citas entrantes R5 · quince IDs autorizados

**Seguimiento:** [#76, reclamo 7913585701](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7913585701) · [mapa #222](../mapa-dependencias-cierre-20261219.md) · corte de publicación `2026-12-12`.

## Alcance y recuperación

Consulté únicamente las quince semillas autorizadas, por separado, con OpenAlex `/works`, `filter=cites:<ID>,to_publication_date:2026-12-12`, `per_page=100`, cursor inicial `*`. Los recibos registran parámetros saneados, hora CDMX, total declarado, página, estado HTTP, campos guardados y hash del contenido saneado. La clave se envió solo en el encabezado Bearer; no se conserva en el paquete. Las 15 primeras páginas respondieron HTTP 200. Trece consultas se agotaron en la primera página; W2130485792 y W4400020954 requirieron la segunda, ambas HTTP 200, y se agotaron allí. No se guardan cursores opacos. El corte terminó en **17 páginas, 464 apariciones** (464 totales declarados sumados); no hubo error confundido con cero.

| Semilla | Total declarado | Apariciones | Páginas | Estado y parada |
|---|---:|---:|---:|---|
| W1577370705 | 31 | 31 | 1 | HTTP 200, agotada |
| W2213201536 | 6 | 6 | 1 | HTTP 200, agotada |
| W2019546779 | 1 | 1 | 1 | HTTP 200, agotada |
| W2130485792 | 137 | 137 | 2 | HTTP 200, agotada |
| W2171475148 | 26 | 26 | 1 | HTTP 200, agotada |
| W4387492937 | 31 | 31 | 1 | HTTP 200, agotada |
| W4400020954 | 112 | 112 | 2 | HTTP 200, agotada |
| W4385073874 | 54 | 54 | 1 | HTTP 200, agotada |
| W4311858218 | 3 | 3 | 1 | HTTP 200, agotada |
| W4405376743 | 7 | 7 | 1 | HTTP 200, agotada |
| W7140189198 | 6 | 6 | 1 | HTTP 200, agotada |
| W4319881075 | 7 | 7 | 1 | HTTP 200, agotada |
| W3199651620 | 21 | 21 | 1 | HTTP 200, agotada |
| W2145906432 | 21 | 21 | 1 | HTTP 200, agotada |
| W2160536524 | 1 | 1 | 1 | HTTP 200, agotada |

La etapa de citas entrantes de E-05 exige completar la consulta por cada semilla y repetirla sobre nuevas incorporaciones hasta una ronda completa sin nuevas obras elegibles. Por ello no se aplicó a estas listas la regla de rendimiento de las páginas de búsquedas temáticas. Este paquete cubre exactamente el bloque autorizado de quince IDs; **no prueba una ronda global sin nuevas obras, saturación ni cierre de fase 1**.

## Cribado y deduplicación

`cribado-r5.csv` conserva una fila por arista semilla→citante, incluida página y ordinal. D indica ID OpenAlex exacto presente en R1–R4 y conserva la nueva arista sin volver a sumar la obra. Las otras filas se mantienen P provisional porque el rastreo de citas no hereda la regla de parada de una búsqueda temática y el título por sí solo no basta para excluir ni confirmar elegibilidad. No se adjudicaron E1 por un cribado automático de palabras. P no concede inclusión; resúmenes y textos siguen pendientes de lectura editorial. No se revisó texto completo en este bloque.

| Unidad | Conteo |
|---|---:|
| Apariciones / pares dirigidos | 464 |
| IDs citantes únicos | 445 |
| D: IDs citantes exactos ya presentes en R1–R4 | 67 apariciones |
| P provisional: restantes apariciones sin exclusión por título adjudicada | 397 / 383 IDs |
| E1 formal por título | 0 |
| Elegibles confirmados por texto | 0 |

Las 19 apariciones que exceden los 445 IDs únicos conservan su procedencia por semilla. El [cruce por ID y DOI](cruce-r5-r1-r4.csv) compara cada arista con R1–R4 y mantiene las procedencias; registra 67 apariciones con ID previo, 57 con DOI previo (algunas coinciden con el match por ID) y 395 sin match por esos campos. Ninguna coincidencia por DOI con ID diferente se fusiona; queda como variante a revisar. El CSV mantiene pares repetidos entre semillas. El verificador exige 17 páginas, 464 filas, 15 IDs de semilla, suma de páginas igual al total declarado por semilla y claves semilla/página/ordinal únicas. Controles negativos en copias temporales detectaron omisión de fila, duplicación de una fila y alteración de etiqueta; el manifiesto de huellas también fija la clasificación reproducida. Los P quedan pendientes de evidencia de resumen/texto; el corte no modifica la selección oficial.

## Reproducción

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221
(cd "$p" && sha256sum -c SHA256SUMS)
python3 -B "$p/cruce_r5.py"
python3 -B "$p/cribar_r5.py"
python3 -B "$p/verificar_r5.py"
```

Las capturas contienen solo ID, DOI, título, año y autorías; la clave y el cursor de continuación no se versionan.


## Disposición editorial por obra citante

`disposicion-editorial-r5.csv` deduplica las 397 apariciones P provisionales a **383 IDs** conservando todas las semillas y locators. Distingue ocho prioridades de contraste técnico entre los IDs nuevos por el mecanismo explícito de su título, variantes de DOI por cotejar sin fusión y casos cuyo título no permite decidir y requieren resumen/texto. No formaliza exclusiones ni inclusiones. Los títulos de roles sociales/socioculturales sin mecanismo formal transferible permanecen fuera de cualquier propuesta de inclusión; cuando el título no lo permite, se exige texto antes de disponer. No se realizaron nuevas consultas.
