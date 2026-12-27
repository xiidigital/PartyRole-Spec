# E-05 · Diez listas de referencias impresas

Fecha de corte: 27 de diciembre de 2026. Base documental: `2679a9af8016ebfc7043cd96bec7af5c5638cd90` (#437). [Seguimiento PR-12, #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8129617555).

## Inventario y límites

Se registraron 903 entradas impresas en diez listas de referencias correspondientes a obras ya cotejadas en #435 y #436. La clave es (obra W, ordinal local de la entrada impresa); el ordinal local no necesariamente reproduce una etiqueta numérica impresa. No corresponde al ordinal de una respuesta de un índice. Se conservaron diez listas de 10, 84, 42, 51, 70, 30, 95, 240, 166 y 115 entradas, respectivamente. El bloque de 94 entradas contenía además dos controles de recibos entrantes, excluidos del inventario. Los otros bloques contienen 288 y 521 entradas. Se normalizaron las claves, localizadores disponibles y estados de cotejo, sin reproducir textos, títulos o autorías de las referencias ni divulgar materiales de custodia.

La clasificación del registro es evidencia descriptiva del cotejo previo de cada ítem, no nueva adjudicación. Los localizadores ausentes se dejan vacíos; no se completan por inferencia. No se equiparan manifestaciones, ni se convierten referencias impresas en listas propias indexadas. En particular, el estado sin coincidencia exacta alude solo al subconjunto consultado, no a todo el índice. Los controles de entrada y salida se mantienen separados. La ausencia de un recibo terminal comprobado no implica cero citas.

## Contraste con las capturas archivadas

- Siete observaciones dirigidas históricas están verificadas en los archivos de R6 y G3. El archivo `pares-historicos.csv` relaciona la entrada impresa con la dirección citante → citado, el localizador de captura, la página y el ordinal **del índice**. No se recuentan, ni se acreditan nuevas aristas.
- Cuatro destinos candidatos son verificables por W y DOI en el cruce de identidades de R6, pero sus cuatro pares dirigidos no aparecen en las 1.497 filas de esa captura. Se conservan como coincidencias de metadatos; ello no demuestra correspondencia con el registro impreso, novedad ni inexistencia en otros conjuntos.
- Las restantes 892 entradas no acreditan una arista nueva. En JaCaMo+ se retienen las diferencias entre coincidencias de DOI/W, variante de título, vínculo DOI no establecido y ambigüedad entre dos W. Se conservan las reservas y coincidencias ambiguas/parciales de los otros bloques, sin deducir identidad o crédito.

La base permanece inalterada: 808/2.346 decisiones definitivas (34,44 %), 1.538 P/A, 302 inclusiones globales y 413 registros de catálogo, sin cambios por esta adenda. No se modifica piloto, fuentes, listas indexadas ni recibos terminales. E-05 vigente; E-06/E-08 no se ratifican; no se declara saturación ni cierre de fase 1.

## Reproducción

`listas-impresas.csv` contiene las 903 claves únicas. `cobertura.csv` separa las diez listas impresas de los controles de cobertura indexada. `candidatos-metadatos.csv` y `pares-historicos.csv` delimitan el contraste. El verificador usa los archivos ya versionados de R6/G3 y comprueba cardinalidades, ordinales, identidad de los destinos de los cuatro candidatos, observaciones dirigidas exactas y huellas de los archivos de esta adenda. No busca en red ni requiere activar Git LFS.

Ejecutar desde un árbol de trabajo que contenga esta base histórica:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-referencias-impresas-diez-20261227/verificar.py
```

Las huellas de los archivos versionados que se contrastan se comprueban como blobs Git; la ausencia de coincidencias está limitada a R6. El código no verifica originales restringidos que no forman parte del repositorio ni pretende reemplazar su cotejo.
