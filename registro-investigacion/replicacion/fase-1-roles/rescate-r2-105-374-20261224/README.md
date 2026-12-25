# Rescate documental R2 · ordinales 105 y 374

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Responsable: César Benjamín. Fecha: 24 de diciembre de 2026 (Ciudad de México).

Este expediente conserva evidencia de dos manifestaciones exactas previamente versionadas en ramas de investigación. No se realizó una nueva descarga editorial ni nueva búsqueda o ronda de citas. No modifica las 570 filas del piloto ni las 215 fuentes, ni la selección, el alcance o el denominador de E-05. Base de selección exacta tras integrar #282: `45848885118c9fdc60ef25aca403d022a635e02e`. La recuperación parte de GitHub por blob y commit fijados, no de una edición posterior supuesta.

| Ordinal / identidad | Fuente de rama exacta | Nivel y límite |
|---|---|---|
| 105, W2277366276, [DOI 10.4230/LIPIcs.SNAPL.2015.294](https://doi.org/10.4230/LIPIcs.SNAPL.2015.294), Steimann (2015) | [#196](https://github.com/xiidigital/PartyRole-Spec/pull/196), head `c6245349e2386e6020ebcd43b8fefa95b91f149b` | Recuperación documental de una fuente histórica P, sin reevaluación del contenido ni promoción a I/E. [Derivado](../../../../ref/pub/pdf/R2-105-W2277366276_steimann-2015-derivado.pdf), [atribución y límites](../../../../ref/pub/pdf/R2-105-W2277366276_steimann-2015-derivado.md). |
| 374, W7138911676, [DOI 10.1007/978-981-96-5290-7_8](https://doi.org/10.1007/978-981-96-5290-7_8), Hulstijn (2026) | [#200](https://github.com/xiidigital/PartyRole-Spec/pull/200), head `e62e187b0ee9f09b2861c3df70ce52cee1dc33bd` | Ya I formal en piloto. Conservación de evidencia de los localizadores §§8.1, 8.3–8.4 y 8.6; no añade decisión, mandato, parte jurídica ni acto observado. SRC-0191 es identificador de la rama, no alta de catálogo. [Derivado](../../../../ref/pub/pdf/SRC-0191_hulstijn-2026-derivado.pdf), [atribución y límites](../../../../ref/pub/pdf/SRC-0191_hulstijn-2026-derivado.md). |

## Custodia y transformaciones

Cada copia original se verificó por tamaño, SHA-256 y Git blob contra la nota de atribución de la rama. Los originales íntegros no se incorporan a este expediente. Las ediciones derivadas conservan autoría, licencia expresa CC BY 3.0/4.0, DOI, texto académico y paginación; se depuraron contactos y pictogramas. En Hulstijn se omitió, además, la imagen de la figura 8.1, atribuida a terceros; se conserva su crédito y leyenda original, sin reconstruir la imagen ni afirmar equivalencia con el PDF binario de edición. Las figuras propias de los apartados de contraste permanecen inspeccionables. Ver [manifiesto](manifiesto.json) y fichas enlazadas.

La transformación se ejecutó dos veces por fuente con PyMuPDF 1.26.6, produjo bytes idénticos y se inspeccionó visualmente. Las diferencias de píxel quedaron dentro de las regiones de omisión documentadas; 14/15 páginas de Steimann y 13/16 de Hulstijn son pixel a pixel idénticas y el texto permanece intacto salvo el contacto. Se comprobó la eliminación de enlaces/alternativas de contacto y ORCID y que los derivados no contienen los valores de correo detectados. Esta comprobación es local y reproducible, no una declaración de licencia sobre otras manifestaciones.

## Verificación

En el checkout exacto que incorpora este expediente:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/rescate-r2-105-374-20261224/verificar.py
```

La salida reproduce [resultado-verificacion.json](resultado-verificacion.json). Comprueba los cuatro archivos, los prefijos de cinco registros de seguimiento y los blobs del piloto y fuentes intactos. La [traza de reproducción](resultado-reproduccion.json) conserva el resultado por página, no datos de contacto ni contenidos omitidos. El verificador no descarga originales ni afirma reproducir la transformación sólo por validar la traza.

Para contrastar los derivados con las copias originales legítimas ya custodiadas, prepárese un directorio local privado con los dos originales bajo los nombres `steimann.pdf` y `hulstijn.pdf`. No hace falta consultar los editores: las referencias exactas de las ramas, blobs, bytes y huellas constan en el manifiesto. No reutilizar otra edición. Con Python 3, PyMuPDF 1.26.6 y NumPy:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/rescate-r2-105-374-20261224/reproducir_derivados.py --originales /ruta/local/de/custodia/autorizada
```

La receta valida las huellas originales, ejecuta las dos transformaciones en archivos temporales y compara el derivado resultante byte a byte con el versionado; sólo emite métricas de verificación. No escribe en el repositorio ni muestra el contacto omitido.

## Límites y pendientes de revisión

Dos conservaciones documentales, cero decisiones nuevas y cero nuevos cierres administrativos de texto. #196 conserva el impedimento general de otras fichas/resúmenes públicos (P1 [4984346448](https://github.com/xiidigital/PartyRole-Spec/pull/196#discussion_r4984346448)). #200 conserva el impedimento de versión/permiso de la fuente 383 (P1 [4983933301](https://github.com/xiidigital/PartyRole-Spec/pull/200#discussion_r4983933301)). No se resuelven esos P1 por conservar las dos fuentes; no se cierran los PR ni la fase. No se conservan ni redistribuyen otros textos históricos de acceso restringido. Siguiente acción: comprobar los resultados con la revisión del paquete y documentar sin reintento los impedimentos residuales.
