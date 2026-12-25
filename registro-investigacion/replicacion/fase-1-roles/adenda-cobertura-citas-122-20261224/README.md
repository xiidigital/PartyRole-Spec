# E-05 · Cobertura de citas de las 122 inclusiones

Base integrada a036045cab1782ec3911da692e2622310029a046 (#289), universo histórico 2.346, instrumento vigente 574 filas y 122 I globales. La [matriz de cobertura](matriz-cobertura-122.json) fija una fila por inclusión exacta, en orden del piloto. Se conserva el corte histórico de 109 I de 4bb370ffece134e3f41a2782be86ae29fcbb1829, sin mezclar sus categorías y denominadores con los 13 incrementos posteriores.

## Entrantes al corte 2026-12-12

73 series previas, 39 de la ronda 40, 5 de #279, 2 de #284 y 2 de #287: **121/122 series terminales por W, 119/122 ediciones inequívocas**. No se ampliaron ni repitieron consultas. Las tres excepciones se consignan como gestiones/esperas de cobertura cerradas administrativamente con límite, no como exclusión científica, cierre textual ni cero citas:

- SRC-003 / SRC-0222 (ECGI 2018, DOI 10.67929/ecgi-law-387-2018): resolución previa devuelve capítulo Cambridge 2019 W4236438084 con DOI primario distinto. La edición ECGI sólo figura como ubicación submittedVersion; no W exacto independiente, no petición de citas, total nulo. Sigue I documental.
- W2056265290 / SRC-0188: recibo terminal 1/1 por W; DOI archivado .00041 y DOI editorial impreso .03334 discordantes. No acreditar equivalencia de edición.
- W7152552949 / SRC-0229: recibo terminal 1/1 por W, arXiv v1 única documentada; DOI base y filtro W, no precisión de citación por versión. 120/122 sólo bajo criterio explícito de correspondencia documental, no prueba de edición citada. Conservamos 119/122 estricto.

La unión indexada sigue 1.943 pares y 1.920 W. No incorporar aquí las salientes documentales. Los ceros de series terminales son valores del índice al corte, no ausencia absoluta de citas.

## Salientes: clases exclusivas, no exhaustividad

| Clase | Corte109 anterior | 122 antes de nuevos inventarios | 122 después |
|---|---:|---:|---:|
| B documental acotada | 31 | 40 | 50 |
| A arista incidental del índice | 59 | 63 | 54 |
| Negativa acotada | 1 | 2 | 2 |
| Ø sin evidencia demostrable | 16 | 15 | 14 |
| Ambigüedad de edición | — | 2 | 2 |
| D rastreo delimitado (categoría histórica) | 2 | — | — |

D de las dos semillas se precisa mediante #207: SRC-0001 negativo limitado al pasaje (remisión interna §2), SRC-0002 una referencia documental M01; SRC-0003 conserva M02–M15 y la traza de #241, sin convertir localizadores no hallados en citas exactas. F-0001/Muse continúa en su frente separado. Cuatro A anteriores tenían trazas documentadas de corte anterior no conciliadas; se incorporan sin reabrir textos. Un Ø anterior cuenta con arista incidental comprobada y una A histórica tiene discrepancia de edición. En las 13 I incorporadas después del corte109: 8 A, 4 B, 1 ambigüedad antes de inventarios. Las aristas incidentales son dirección citante→semilla únicamente, no inventario bibliográfico. 53 vínculos exactos al maestro de fuentes, 69 sin vínculo exacto; no inferir altas nuevas de SRC.

## Inventarios impresos y cotejos acotados

Se enumeraron **478 posiciones de bibliografía impresa en diez ediciones exactas**, no 478 identidades conciliadas ni adjudicadas:

- [Dos ediciones](inventario-dos-ediciones.json): 23 + 27 = 50 entradas con metadatos impresos mínimos, ninguna DOI/W impresa. [Cruce](cruce-50-titulos.json) 0 títulos normalizados exactos en 217 fuentes e inventario1969; este último carece de autor/año. No inferir identidad ni novedad.
- [Lote A](inventario-A-4-ediciones.json): 58 + 30 + 59 + 35 = 182 posiciones, 67 DOI impresos, 84 tripletas literales, 19 metadatos insuficientes y 12 sensibles ordinal-only. Cero coincidencias exactas en subconjunto cotejado.
- [Lote B](inventario-B-4-ediciones.json): 145 + 27 + 12 + 62 = 246 posiciones, 71 DOI distintos, 81 metadatos mínimos, 35 sensibles y 58 reservas técnicas sólo ordinal/localizador, una referencia abreviada no resuelta. Cuatro DOI tienen coincidencias exactas en los conjuntos cotejados (dos P de inventario, una I ya registrada y un citante previo R7); se preservan, no nuevas selecciones. Los 67 sin coincidencia no constituyen novedades globales.
- [Dos cotejos acotados](inventario-2-acotado.json) de W7138911676 y W3204449497: 14 + 26 = 40 referencias pertinentes seleccionadas de 33 y 53 entradas visibles, no una enumeración íntegra de ambas bibliografías; 11 DOI impresos, 29 sin DOI/W. [Cruce exacto](cruce-11-doi.json): una coincidencia conocida SRC-0001, diez DOI sin match exacto en cortes revisados; cinco trazas documentales previas preservadas y 35 entradas no adjudicadas. No sumar estas 40 a las 478 como si fueran inventario íntegro ni sumar a pares del índice.

Las 478 posiciones incluyen 47 sensibles con ordinal solamente, 58 reservas técnicas, 19 insuficientes y una referencia abreviada irresuelta. Los límites de custodia, manifestación y cotejo se conservan; ninguna copia PDF ni contenido operativo se republica. Los metadatos sin identificador se conservan como tales; no se resuelven por semejanza.

**0/122 adjudicaciones exhaustivas de referencias demostradas.** Inventario impreso completo por ordinal no equivale a revisar todas menciones del cuerpo, acreditar identidad de cada obra, leer originales citados, ni cerrar la ronda sin nuevas elegibles. Mantener las I científicas, las 217 fuentes, el piloto y el denominador histórico intactos; no sumar las tres gestiones de cobertura a cierres de texto.

## Verificación offline

Desde la raíz del repositorio que contiene el commit del corte109:

```sh
D=registro-investigacion/replicacion/fase-1-roles/adenda-cobertura-citas-122-20261224
python "$D/verificar.py" --repo . --expediente "$D"
```

Para una copia sin historia, añadir `--piloto-corte109` con la copia exacta del piloto histórico (blob f6e05139b3dc915a8b44165dd20a357813f99e81). El verificador fija los instrumentos, las 122 identidades exactas, los manifiestos entrantes, los blobs físicos de la evidencia previa y de los cruces, las clases y los conteos de inventarios, incluidos los ordinales reservados; no consulta red. Las pruebas de extracción y cruce parciales se conservan en sus matrices. La verificación de anclas y registros no reproduce la lectura conceptual ni adjudica referencias.


### Vínculo verificable del cruce de 11 DOI

El insumo publicado [inventario-2-acotado.json](inventario-2-acotado.json) tiene SHA-256 `6c654592ab4fcea230dc203238e380c8089461d2acb8e7badc382fc0eb4e27fc`. El cruce se hizo sobre la captura anterior de SHA-256 `559985413b7c5d1d347c7da65e762c23e379cc85af4cf68be35168d73c8b29b2`, preservada mediante transformación reversible: se renombró `refs` a `references`, se añadió `entry=n` a cada fila y se incorporaron tres campos de vinculación al piloto. No se modificaron metadatos bibliográficos. El verificador comprueba ambos hashes, reconstruye de forma determinista los bytes de la captura previa (JSON UTF-8, indentación 2, sin escape ASCII, LF final) y confronta cada uno de los 11 DOI y las 29 referencias sin identificadores por fuente, ordinal y campos impresos. La salida conserva los mismos conteos científicos; cinco pruebas negativas adicionales comprueban las huellas y la correspondencia uno a uno, aun si se recalcula la huella del archivo alterado.
