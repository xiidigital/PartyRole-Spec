# Bibliografías salientes de tres comparadores posteriores al corte

**Corte:** #362 integrado en `824e17c273d4f46af911e11d7c2f78f6459c8319`. Apéndice de localizadores y claves bibliográficas, separado del censo congelado de 198. Los originales aportados permanecen privados; no incluye PDF, texto de referencias ni extractos.

## Alcance y método

Se cotejaron los bytes exactos de tres originales ya aportados en `PartyRole-textos.zip`, sin volver a descargar ni abrir fuentes externas:

| Origen | Identidad de control | Páginas del PDF | Entradas impresas | SHA-256 del PDF |
| --- | --- | ---: | ---: | --- |
| SRC-0011, Steimann 2007 | W2098162728 | 15 | 21 | `39f55a472bf289247f825eb42c4f60cf36442afd531bc011181e9b381a0510bd` |
| SRC-0013, Almeida et al. 2009 | W2166117557 | 39 | 36 | `47b10d596741d683d84f388626de891167e83ceb19358b579e3ce817218c33ac` |
| SRC-0014, Toyoshima 2018 | W3003503245 | 12 | 44 | `64cf9e8085fbaffe7db82b8a8cfb7b847056fd2ad7805c69fea8572bde3ddfc5` |

El ZIP privado de origen tuvo SHA-256 `46e168a292c67a824ad7a0e09cf38bf8d5076257c499dd0b50d773ad4ee031b5`. El extractor lee los tres PDF desde ese ZIP en un directorio temporal, verifica las tres huellas y el número de páginas, extrae ordinal y página física y borra los temporales al salir. No conserva ni emite la cita completa. La columna DOI conserva solo el token visible reconstruido cuando la extracción dividió un DOI al final de línea.

El cotejo se limita a coincidencia exacta de DOI, ID W explícito o tupla completa título + primer apellido de autor + año contra `02-bibliografia/fuentes.csv`; los DOI de la referencia se cruzan además con el inventario PD-1969 y `cruce-364.csv`. No se acepta título aislado como identidad. El inventario PD-1969 no trae autor/año y, por tanto, por sí solo no basta para convertir un parecido de título en coincidencia. Los tres insumos de cruce quedan fijados por huella en `reproducir.py`:

- `fuentes.csv` (blob post-#362 `5e1935689e6f4aacbee51956f0818a9514056ee4`): `d5403c7d8f29cd473818f85781b0ce31503a1ccd6379756074aaefec3270eb20`
- `inventario-pd-1969.csv`: `e47017a95adc46ee23f5954470a4f54efb2a1d0e2aa43d23cd07a35e251a0ded`
- `cruce-364.csv`: `b1f14b0125cc7f53463a336bfff76b0d855a1f19c7863e85fa3bcbe7a400490b`

## Resultado comprobado

`apariciones.csv` enumera **101** entradas: 21 + 36 + 44. Hay **9 apariciones con coincidencia exacta** contra catálogo/cruce:

| Origen y locator | Coincidencia | Base |
| --- | --- | --- |
| SRC-0011, p. 15, ref. 16 | SRC-0002 | Tupla completa |
| SRC-0011, p. 15, ref. 18 | SRC-0001 | Tupla completa |
| SRC-0013, p. 37, ref. 5 | SRC-0172 / W1577370705 | Tupla y puente DOI de catálogo |
| SRC-0013, p. 38, ref. 13 | SRC-0314 (Guizzardi) | Tupla completa del catálogo post-#362 |
| SRC-0013, p. 39, ref. 32 | SRC-0001 | Tupla completa |
| SRC-0014, p. 11, ref. 2 | SRC-0001 | Tupla completa |
| SRC-0014, p. 11, ref. 6 | SRC-0002 | Tupla completa |
| SRC-0014, p. 12, ref. 21 | SRC-0145 / W50216991 | Tupla de catálogo y DOI exacto `10.3233/978-1-58603-923-3-121` en cruce-364 |
| SRC-0014, p. 12, ref. 24 | SRC-0144 | Tupla completa |

Se observó un DOI literal en SRC-0014, p. 12, ref. 36 (`10.1007/s11229-018-1763-2`); no tuvo correspondencia exacta en los tres insumos de cruce. Las demás entradas sin coincidencia se dejan como `SIN_COINCIDENCIA_EXACTA_EN_CAMPOS_DISPONIBLES`, no como exclusiones ni como cero citas pertinentes.

W2098162728, W2166117557 y W3003503245 se conservan como identidades de **origen** de los tres documentos. No se crean aristas autorreferenciales ni se los registra como destinos de estas 101 listas: la búsqueda exacta no halló una entrada bibliográfica que los identificara como destinos. No fusionar W3003503245 con W3135634956 ni con otra edición de Toyoshima.

El destino W50216991 consta en cruce-364 como clave histórica B1, sin una decisión piloto en esa fila; la identidad SRC-0145 también existe en el catálogo como candidata dirigida. No hay evidencia aquí para etiquetarlo P actual ni para añadirlo al universo congelado. W1577370705 ya es I. SRC-0314 corresponde a la tesis incorporada en #362 (SRC-029/W2108234081). Las demás coincidencias son identidades ya presentes en el catálogo. **No se acreditó una nueva P de la cohorte congelada** en este lote.

Estas son bibliografías impresas, no prueba de mención en el cuerpo. El paquete no adjudica elegibilidad, inclusión, exclusión, pertinencia temática ni estado E-05; tampoco constituye una ronda completa de citas salientes. Los 101 localizadores no se suman al censo histórico 198.

La tesis de Guizzardi 2005 (SRC-029 / W2108234081) no forma parte de estas tres listas fuente. Su bibliografía queda **pendiente de enumeración legítima**, no registrada como una bibliografía vacía ni como cero referencias. No se reabrió ni almacenó su texto.

## Reproducción

Requisitos: Python 3, `pdftotext`, `pdfinfo`; no usa paquetes Python externos. Proporcionar por ruta el ZIP privado original y los tres CSV de cotejo:

```bash
python reproducir.py \
  --source-zip /ruta/PartyRole-textos.zip \
  --repo-root /ruta/PartyRole-Spec \
  --inventario /ruta/inventario-pd-1969.csv \
  --cruce364 /ruta/cruce-364.csv \
  --out /ruta/apariciones.csv
python verificar.py /ruta/apariciones.csv
```

El verificador valida cardinalidad, cobertura y unicidad de ordinales, DOI, las nueve coincidencias congeladas y ausencia de campos de referencia extensa. Ejecuta negativos en memoria para omisión, duplicación y alteración de identidad/correspondencia. No modifica sus insumos.
