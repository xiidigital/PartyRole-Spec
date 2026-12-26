# Cruce de 75 localizadores salientes

## Alcance

Cruce offline de los 31 localizadores de W7157077791 (manifestación `arXiv:2604.23090v1`) y 44 de W4315491621 añadidos en #373, frente a la cohorte histórica fija de 2.346 claves y los archivos vigentes de catálogo/piloto del main `8b32e5469558a36e2c0423b3f31625da3ea7b07e`. No incluye originales ni transcripciones de contenido; conserva metadatos bibliográficos breves.

## Resultado

| Estado del destino | Apariciones |
|---|---:|
| DOI/arXiv exacto sin clave en el universo fijo, catálogo ni piloto; fuera para ese identificador exacto | 37 |
| Coincidencia inequívoca dentro del universo fijo | 2 |
| Identidad de destino no resuelta con claves archivadas suficientes | 36 |
| **Total** | **75** |

Las dos coincidencias son W4315491621, referencia 29, DOI `10.1017/s0269888905000317`, y W7157077791, referencia 22, UFO/W4200230695, DOI co-registrado `10.3233/ao-210256`. Ambas apuntan a identidades con etapa 1 `P`, etapa 2 `I`; son referencias a decisiones de etapa 2, no nuevas semillas I. La primera tiene DOI literal embebido; la segunda se enlaza por el título, autoría y datos de revista/año/páginas junto con la clave DOI/W archivada. El registro bibliográfico dice año de volumen 2022, mientras el registro R4 de metadatos usa 2021; se conserva esa diferencia de fecha/indexación. No se fusiona ninguna otra edición.

W431 ref. 29 trata de organización multiagente, roles y autoridad; W715 ref. 22 es una obra fundacional. La salida de los cuatro expedientes salientes anteriores no contiene una arista con W4315491621 ni W7157077791 como origen. No se cambia ninguna decisión. Los propios orígenes W7157077791 y W4315491621 son las dos I parciales documentadas por #373; no se cuentan como destinos ni se convierten sus referencias E2 en semillas.

En W431, 34 referencias con DOI no tienen clave exacta en la cohorte, catálogo o piloto; nueve no imprimen DOI y quedan sin resolver. En W715, tres referencias llevan DOI/arXiv exacto sin clave del universo (#17, #24 y #30), 24 tienen metadatos bibliográficos sin identificador de destino suficiente y tres incluyen una URL/CorpusID sin crosswalk archivado (#21, #23 y #25). No se equipara por título solo. Las 31 referencias se extrajeron del PDF exacto; el raw OpenAlex de la fuente tiene `referenced_works` vacío, lo que no se trata como bibliografía vacía. Revisé los 19 JSON de metadatos archivados junto al inventario y no encontré los DOI de W431 allí; esa comprobación no convierte el resto en un censo completo de referencias.

No se confirma ninguna duplicación de DOI dentro de los 44 registros W431. No se promovieron referencias por título ni por una palabra temática. No hay una nueva inclusión o decisión editorial propuesta. Las dos referencias enlazadas apuntan a identidades ya incluidas en etapa 2; ninguna añade una semilla I nueva.

## Procedimiento reproducible

```bash
python3 verificar.py
```

El verificador es de solo lectura. Comprueba que los 75 pares fuente/ordinal/página coincidan con los dos CSV integrados, la ausencia de locators duplicados, la unicidad de los DOI de W431, los dos enlaces de destino, los identificadores externos sin match y el tamaño canónico del universo. `claves-cruce.csv` contiene solo claves DOI/W/ID y estados (sin abstracts, texto ni PDFs) de los cuatro insumos exactos. `referencias-w715-metadata.csv` conserva únicamente metadatos bibliográficos cortos por ordinal y página.

## Anclas exactas de entrada

Todos los blobs se leyeron con ref `8b32e5469558a36e2c0423b3f31625da3ea7b07e`:

| Insumo | GitHub blob SHA |
|---|---|
| `salientes-arxiv-localizadores.csv` | `dc3da669ff6eacd62cf11ad8cd35475f4bd8cbb4` |
| `salientes-satelite-localizadores.csv` | `f8f140cb8f5e262291dca09eefbf857159f2950a` |
| `piloto-base-379-snapshot.csv` | `4b1f4e06e9bf4c76b010d68db78035dd2f310d50` |
| `inventario-pd-1969.csv` | `f281d75879a8c94e7334468c3f952f7e4f6a0953` |
| `registro-investigacion/piloto.csv` | `6bce0f0ea6260aca02a59896deda0a10df5db472` |
| `02-bibliografia/fuentes.csv` | `62ba6762474daf0672bb557071fdbe94aeaa3b24` |

La unión de 1.969 claves del inventario y 379 del snapshot tiene 2.346 identidades canónicas: dos coincidencias exactas por ID W, y DOI como clave de respaldo cuando el inventario no tiene W. El PDF local W4315491621 coincide con SHA-256 `134593c8700578fd35dd1e500643a600e466604ef4fce0f00769f50175bc71af`, según el manifiesto de #373; no se copia al paquete. De su bibliografía física pp. 16–18 se verificaron 44 ordinales y 35 enlaces DOI. El PDF exacto de W7157077791, arXiv v1, SHA-256 `2ed6143e5bc306cb93a32cae842fa557a36c6f1d57d382ac244e767ef9613091`, se recuperó de custodia privada; se contrastaron los 31 ordinales y metadatos de pp. 19–20. No se incluye el binario. El cotejo independiente de los 35 DOI de W431 comprobó correspondencia exacta de DOI y ordinal en las anotaciones de enlace del PDF fuente.

Se contrastó la presencia del origen en cuatro matrices locales anteriores: `salientes-inventario-20261221.csv` (SHA-256 `d80c508ccc55627e4398b7f05e87882fb017db4653c4d8b2a49434c30f9ef425`), `salientes-43-nuevas-20261222/pares-salientes-unicos.csv` (`c8700d1fe7ec4c204c0aa6533371533a82ebb71b03d48abaf65bb7de8bae604f`), `salientes-cuatro-comparadores-20261221.csv` (`6aa2b796ff0c1810f1f7598dad527358a6ed2f3f8b28b20f11654fa7dde8c2e8`) y `cotejo-salientes-4I-20261224/salientes.json` (`d9ab6a7e485cdba807b1f47119cd34ceb3137aa43a2ef7e62351915b2747fd56`). Ninguno contiene una arista dirigida cuyo origen sea W4315491621 o W7157077791.

## Límites

Este es un cotejo bibliográfico parcial. Los 37 identificadores exactos sin clave se buscaron además literalmente en los cuatro insumos CSV fijados y no aparecieron; no se infiere ausencia de manifestaciones alternativas ni se amplía el corpus automáticamente. No establece cita en el cuerpo, elegibilidad E-05, saturación ni cierre de fase. `matriz-75.csv` conserva la procedencia y el estado por localizador; no sustituye las filas históricas ni altera decisiones.

Para reproducir los localizadores de originales ya obtenidos legítimamente, puede ejecutarse `python3 verificar-originales.py /ruta/W715.pdf /ruta/W431.pdf` con PyMuPDF y Poppler disponibles; este control no requiere publicar ni recuperar los originales de fuentes externas.
