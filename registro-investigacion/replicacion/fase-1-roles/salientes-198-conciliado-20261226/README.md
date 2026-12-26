# Censo de bibliografías salientes de las 198 inclusiones

Corte de selección congelado: `26ddc1c0994ca30b9bcaedaebbaf01202df45b04`; contraste de las mismas 198 I en `3e471356f3840765fb40b3f8fbabc4f1097e3ae8`. No se consultaron índices ni se obtuvieron otras copias. No se modifica la selección E-05 ni se demuestra la condición de parada.

## Conciliación de cobertura

| Estado de la enumeración bibliográfica | I |
|---|---:|
| Enumeradas previamente | 15 |
| Enumeradas en los nuevos cotejos, pendientes de revisión independiente | 43 |
| Parcial (21 previas y 3 nuevas de alcance limitado) | 24 |
| Notas localizadas, sin inventario bibliográfico | 1 |
| Sin evidencia de enumeración en estos artefactos | 115 |
| **Total** | **198** |

Se contrastaron 49 identidades con originales custodiados: 48 mediante enumeración de bibliografía y una con 61 notas, que no se cuentan como referencias. Los cuatro lotes contenían 2.176 y 419 registros antes de conciliar sus 75 registros comunes de SRC-0311. La segunda comprobación del PDF público exacto de SRC-0311 detectó cuatro etiquetas sufijadas que las expresiones regulares anteriores habían absorbido en otras entradas. El total correcto es **79**, no 75. Se cotejaron sus seis páginas físicas, 36–41, y las 79 etiquetas únicas, incluidas ACD+21a, ACD+21b, Cas23a y Cas23b. En la unión corregida hay **2.524 entradas** de 48 orígenes (2.176 + 419 − 75 + 4), sin sumar el mismo original dos veces. El lote de diez originales exactos en ref/pub totaliza 423 entradas tras la corrección.

De las 2.524, 68 pertenecen a dos bibliografías previamente enumeradas por completo (SRC-0298 y SRC-0300, 34 cada una), y 114 tienen alcance parcial (tesis W127870036, bibliografía selecta W4381888725 y capítulo W4391660785). El acumulado documental es 646 + 2.524 − 68 = **3.102 entradas**, de las cuales 2.988 corresponden a secciones bibliográficas enumeradas completas y 114 a alcances parciales de estos lotes. Esto no implica 3.102 obras únicas, ni cobertura de todas las citas en el cuerpo de cada obra. La revisión de las entradas privadas y sus originales se realiza bajo custodia; el paquete publicable no incluye transcripciones de esas bibliografías, originales, huellas privadas ni localizaciones de custodia.

## Cruce de referencias

- 23 apariciones con DOI literal normalizado coincidente con metadata archivada; 8 enlazan candidatas que ya están I. El DOI no acredita por sí solo la manifestación exacta citada.
- 44 apariciones adicionales cotejadas por título/autoría/edición descrita; 14 enlazan I previas, 22 quedan como candidatas de identidad bibliográfica y **8 coincidencias por subcadena se descartan como enlaces** (no como decisiones de selección). Ejemplos: capítulo versus obra contenedora, artículo versus libro diferente y título de revista.
- Los 23 DOI y 44 controles de título no se duplican por origen y ordinal. Las 22 relaciones bibliográficas hacia I previas apuntan a 14 I actuales distintas. Ninguna es una nueva I ni acredita cita en el cuerpo. W2035527853→W2092140509 ya corresponde a I de #247 (SRC-S-0305). W3024064975→SRC-S-1032 se reconcilia con el alias histórico SRC-0232/W2338556835; no se cuenta como obra nueva.
- En SRC-0311 las siete referencias DOI de #347 se conservan como procedencias repetidas, ahora con etiquetas y ordinales corregidos. Sus siete candidatas permanecen P. El material de #207 continúa como evidencia delimitada, no cobertura previa de las tres bibliografías completas. Las 14 obras de #207 y sus 15 menciones se enlazan ahora a 14 entradas impresas de las semillas (O12 conserva dos menciones y una entrada), sin añadir otro recuento. El seguimiento documental de 37 apariciones sin I distingue dos filas de piloto ya existentes (una E1 y una A), los candidatos históricos con saldo anterior, el catálogo y otras cohortes. No se atribuye una categoría administrativa actual por el solo saldo 1749. No se incrementa el saldo de decisiones.

## Reproducción y límites

`verificar.py` comprueba el censo y cuatro negativos. Con `--raiz /ruta/al/checkout`, usa Git en el corte congelado para contrastar las 198 I, tamaños y SHA-256 de los diez PDF públicos, y vuelve a extraer las 79 etiquetas del PDF SRC-0311. Para reproducir las diez bibliografías a partir de una copia en el corte exacto:

```sh
python extraer_bibliografias_publicas.py --raiz /ruta/al/checkout --salida /ruta/a/salida-local
python verificar.py --raiz /ruta/al/checkout
```

Los textos extraídos por el primer comando quedan en la salida local; no forman parte de este paquete publicable. El verificador no sustituye el cotejo independiente de los originales privados. Los 43 casos aditivos de enumeración son resultados de esta recopilación, no una certificación exhaustiva E-05 ni cambio del piloto. Conservar límites de manifestación, procedencias y revisiones.
