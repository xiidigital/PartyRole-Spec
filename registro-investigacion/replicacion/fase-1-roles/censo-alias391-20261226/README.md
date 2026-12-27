# E-05 · Censo de posibles alias exactos al corte #391

Corte fijo: `f8fe5edabc2987787e81c74a843a035237c96cc7`.

Este censo no emite una nueva decisión definitiva. Reconstruye el saldo histórico de 1.571 identidades pendientes —775 de 2.346 definitivas— a partir de las 1.653 identidades residuales previamente conciliadas, descontando las 82 ya resueltas por coincidencia literal o por identificadores explícitos del inventario. El piloto del corte tiene 843 filas; se indexan sus 826 registros con dictamen definitivo E1, E2, I o D, incluidos los de fuera de la cohorte histórica. No se acreditan D del inventario histórico que carezcan de dictamen formal en el piloto.

## Resultado

Hay tres parejas con al menos una clave exacta compartida:

- SRC-002 / SRC-003: la ubicación OpenAlex del capítulo Cambridge de 2019 incluye el DOI del working paper ECGI de 2018. El último ya tiene I, expresamente limitada a la manifestación ECGI. El DOI propio del capítulo es distinto y no se acredita equivalencia editorial. SRC-002 conserva P.
- SRC-S-0021 / SRC-S-0019 y SRC-S-0872 / SRC-S-0878: son los supervivientes P que enlazan en sentido inverso con duplicados D ya formalizados. No procede una nueva D ni un nuevo cómputo.

**Cero decisiones nuevas y saldo científico intacto.** Esta auditoría se limita a enlaces por DOI o W explícitos entre identidades pendientes y registros ya formalizados. No demuestra saturación bibliográfica ni agotamiento de otras rutas de investigación. No se comparó el contenido de ningún original, ni se hicieron consultas externas.

## Método reproducible

`censo.py` verifica primero las cinco huellas SHA-256 y los recuentos de filas congelados en el código. Reconstruye el saldo por precedencia literal, W y DOI del inventario, después compara DOI normalizados únicamente mediante minúsculas y supresión del prefijo URL DOI, y W literales, solicitados o devueltos. Las ubicaciones alternativas son pistas de correspondencia, no prueba de equivalencia; los enlaces a fuentes se incorporan por referencia explícita al ID del catálogo en el piloto. No se compara la similitud de títulos ni se transfieren decisiones entre manifestaciones. Se documentan los tres casos en `pares-exactos.csv` y los recuentos e insumos en `resumen-censo.json`.

Desde la raíz del repositorio, usando el camino al expediente:

```sh
python ruta/del/expediente/censo.py --verify
```

Por omisión se recuperan los bytes de cada entrada mediante `git show f8fe5edabc2987787e81c74a843a035237c96cc7:<ruta exacta>`, sin acceso a la red. Para reproducir usando una materialización local del mismo corte, en la que las cinco rutas relativas coincidan:

```sh
python ruta/del/expediente/censo.py --base /ruta/a/materializacion --output /ruta/a/salida
python ruta/del/expediente/censo.py --base /ruta/a/materializacion --output /ruta/a/salida --verify
```

La opción `--verify` compara las dos salidas byte a byte y no escribe archivos; ante discrepancia de insumos o salidas la ejecución falla. Si no se pasa `--verify`, genera los dos archivos de resultados. La variante materializada fue ejecutada y verificada con los cinco insumos de las huellas congeladas; el CSV resultante coincide byte a byte con la primera versión del censo. El JSON cambia sólo en los localizadores portables de insumo y la identificación explícita del corte. La variante `git show` requiere acceso local al objeto del commit exacto y no se probó en un checkout Git durante esta preparación.
