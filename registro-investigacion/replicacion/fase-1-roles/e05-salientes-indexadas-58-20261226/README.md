# E-05 · Salientes indexadas de las 58 I posteriores al censo #380

**Seguimiento:** [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Corte de inclusión [#394, b53d558](https://github.com/xiidigital/PartyRole-Spec/commit/b53d5588f8b1ff6db6f89f65f99cc2ea47156aa6); cruce actualizado [#397, 12bcb17](https://github.com/xiidigital/PartyRole-Spec/commit/12bcb17bc62a86b36b8c3f4afd27f86570d311ca). Se trata de la **representación indexada del propio trabajo identificado por W**, no de bibliografía impresa verificada, consulta entrante propia, nuevo candidato elegible automático ni nueva adjudicación. No se repite el censo de las 198 I de #363.

## Universo y procedimiento

La resta literal de las 220 claves del [censo #380](../e05-censo-recibos-220-20261226/README.md) de las 278 I en el piloto #394 produce 58 claves; los 58 W controlados proceden de identificadores literales o alias exactos anclados en el dictamen de inclusión. Se cotejaron en GitHub de solo lectura 17 objetos de respuesta de la campaña de metadatos R6 (que contienen 53 objetos W exactos), dos JSON de consultas conceptuales previas del 18 de diciembre (que contienen dos W exactos de interés en cada respuesta), y dos JSON de trabajos individuales de la consulta dirigida del 23 de diciembre. Para el último caso se localizó una fila de metadatos CSV en el recibo de una búsqueda del 19 de diciembre, que no conserva un objeto JSON individual con lista.

Se conservaron hashes SHA-256 recalculados de las cadenas UTF-8 de los blobs consultados; las huellas de los 17 raws R6 coinciden con las registradas en la tabla semántica, y las de las dos consultas conceptuales coinciden con los hashes de #363. [manifest.json](manifest.json) fija los blobs y tamaños de los 22 archivos de evidencia raw/recibo, más entradas independientes de cruce y piloto. No se reproducen en esta carpeta los JSON, abstracts, textos íntegros ni archivos locales privados. Los [59 registros](registros-raw-59.csv) identifican los resultados exactos dentro de cada blob por W y ordinal 0, o raíz de objeto para respuesta individual.

## Resultado del censo

| Estado del campo referenced_works | Claves |
|---|---:|
| Lista explícita no vacía | 1 |
| Lista explícita vacía | 1 |
| Campo ausente en objeto raw exacto | 55 |
| Solo metadatos CSV de búsqueda y recibo sin objeto individual | 1 |
| Total | 58 |

El [censo por clave](censo-salientes-58.csv) distingue 57 W con objeto exacto y un W registrado solo como fila CSV. Los 59 registros corresponden a **dos testimonios de las mismas listas** de SRC-022 y SRC-025 y a 55 objetos sin campo, no 59 trabajos. En particular:

* **SRC-022 / W4322019054**, DOI arXiv 10.48550/arxiv.2302.09863, ordinal 0 = 19 en las dos respuestas de búsqueda conceptual 18-dic: lista explícita vacía en ambas. La identidad es del W arXiv, no del capítulo EKAW relacionado. Una lista vacía del índice no prueba cero referencias impresas ni cero citas entrantes.
* **SRC-025 / W2123694583**, DOI de índice 10.1109/dbis.2006.1678468, ordinal 0 = 23 en las mismas dos respuestas: cuatro W en el mismo orden. La inclusión de etapa 2 se apoya en un manuscrito autorial NEMO vinculado a la publicación; no se equipara la versión a VOR binaria ni se atribuyen esas cuatro referencias al manuscrito o a una bibliografía editorial leída. Se registra una sola lista de índice, con dos testimonios iguales.
* **W1564001577** y **W1496126757**: respuestas individuales exactas de la consulta dirigida del 23-dic, sin el campo. No se atribuye una lista a partir del DOI, título o de documentos relacionados.
* **SRC-S-0780 / W2803977648**, DOI 10.7282/t3xw4p07: metadatos de la página 1 ordinal 27 del CSV de 19-dic y recibo que declara campos conservados de metadatos, no referencias. No se recuperó un objeto raw individual que contenga lista. No se interpreta como campo vacío o ausente en la respuesta íntegra del proveedor.

Todos los demás W se identifican en los raws con selección de campos que no incorpora referenced_works. Su ausencia local no es un resultado negativo bibliográfico ni un cero.

## Destinos y exposiciones previas

La lista única no vacía tiene cuatro W distintos, sin doble conteo por búsquedas repetidas. El [cruce de cuatro aristas](aristas-salientes-4.csv) usa el universo histórico de 2.346 (unión literal de 1.969 inventario y 568 claves congeladas, intersección 191), IDs y alias exactos de respuesta semántica y los pilotos #394/#397. Se cotejaron los resultados de exposición de #363 y #367:

| Destino W | Enlace fijo | Estado #394/#397 | Exposición precedente |
|---|---|---|---|
| W1546306355 | Sin enlace exacto acreditado | Sin enlace exacto acreditado | No localizado como destino exacto en la tabla #363 ni par dirigido #367 |
| W2021851523 | Sin enlace exacto acreditado | Sin enlace exacto acreditado | Igual límite |
| W2108234081 | SRC-029 | I / I | #363 registraba el destino P en ese corte (4 apariciones desde otros orígenes); #367 ya registró el par dirigido W2123694583 → W2108234081 (semilla W2108234081, citante W2123694583, este último entonces P). No es una arista nueva respecto del expediente #367. |
| W2144898452 | Sin enlace exacto acreditado | Sin enlace exacto acreditado | No localizado como destino exacto ni par dirigido en esas tablas |

Por tanto, una clave de cohorte I y tres W sin enlace exacto acreditado. No se etiqueta a estos últimos como ajenos, innecesarios, nuevos globales o elegibles automáticamente. Un par que aparece en un recibo de otra semilla no convierte al trabajo citante en semilla con recibo entrante propio. No altera el saldo de consultas entrantes ni suma nuevos pares al corte #367.

## Reproducción limitada y verificación

Con los objetos congelados de #394 y #397 presentes en un clon local autorizado, sin red:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-salientes-indexadas-58-20261226/verificar.py --repo . --self-test
```

El verificador usa exclusivamente git show de los commits fijados, valida tamaños, SHA-256 y blobs de los insumos, recompone los 59 registros y verifica presencia/ausencia del campo y los ordinales, la resta de 58 identidades, el cruce de cohorte y las exposiciones. Si falta un objeto local, falla sin consultarlo por red. También admite --base, apuntando a una base materializada de archivos exactos organizada como <ref>/<path> según manifest.json, sin necesidad de Git ni red; esta modalidad permite separar las dos revisiones del mismo path. El modo --package-only verifica consistencia interna de las tablas, no los raws.

La extracción y los hashes fueron cotejados contra objetos versionados recuperados por el conector GitHub de solo lectura, sin nuevas consultas a proveedores. Las 33 entradas se materializaron como bytes exactos fuera del paquete (9 ya disponibles localmente, 24 recuperadas como base64 del conector y decodificadas); se comprobó cada tamaño, SHA-256 y blob Git. Se ejecutó dos veces el verificador integral en modo --base y --self-test, con salida idéntica [verificacion.json](verificacion.json), y se rechazaron tres mutaciones de identidad, presencia del campo y destino. El árbol materializado no forma parte del expediente publicable. No hay fuentes no versionadas utilizadas como prueba en este paquete.

La capa indexada complementa el censo saliente histórico sin reescribirlo ni convertir búsquedas parciales en bibliografías completas. Fase 1 abierta; no se acredita saturación.
