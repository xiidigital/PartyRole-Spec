# Conciliación adicional de 840 claves AJENO_TITULO

## Alcance y diferencias de universos

Cotejo offline de la matriz ampliada de 1,915 claves (920 conciliadas al universo histórico fijo; hash SHA-256 `19cc83a3941a6d926a40221d3b60a87ece0db06cb6955f4906016ae8f073ed15`, blob `bc6a8432470a0a9088be10d79f3213ee19069992`) y ocho insumos archivados en el corte `26ddc1c0994ca30b9bcaedaebbaf01202df45b04`. No se cambian decisiones, etiquetas E-05 ni el universo fijo de 2,346.

El conjunto exacto de 840 claves es la diferencia de 937 claves con rótulo exclusivamente AJENO_TITULO menos las 97 ya conciliadas a la cohorte fija. Se excluyen conjuntos mixtos DUDOSO/AJENO; no se asume que todas sean ajenas o que admitan E1. Una comparación alternativa basada en la primera aparición y coincidencias con registros históricos (aunque no estén en la cohorte fija) reproduce 958 AJENO, 118 puentes y 840 sin puente, pero **los dos conjuntos de 840 no son iguales**: tienen 836 claves en común y cuatro diferencias en cada sentido. `diferencias-alcance.csv` preserva los ocho casos. Dos diferencias son claves mixtas de Party Game, dos ya se concilian al universo (W4405775388 y 10.3233/ssw240018), dos DOI remiten a claves W del cruce histórico 364 sin pertenencia fija demostrada y otros dos DOI de respuesta difieren de los esperados de expedientes P. No fusionar ni transferir estados.

## Cotejo de tupla bibliográfica

Se compararon las 840 claves exactas por título normalizado, año y primer autor contra la adjudicación semántica histórica; emergen tres puentes candidatos, todos P/P en el expediente archivado:

- `10.2307/3857210` ↔ SRC-007/W1997077913 con DOI `10.5840/10.2307/3857210`; conflicto de DOI, no fusionar.
- `10.1016/b978-0-12-418673-6.00006-5` ↔ SRC-S-0621/W95480 con DOI terminado en `.00007-7`; conservar capítulos separados mientras no se coteje la edición.
- `10.1177/106591297502800306` ↔ SRC-S-0180, DOI de respuesta coincidente pero DOI esperado `10.2307/447369`; coincidencia de título, año y primer autor no resuelve la relación de DOI/manifestación.

Se encontraron seis agrupaciones de colisiones de tupla, 13 claves con DOI diferentes. Las seis agrupaciones se comprobaron contra los metadatos y documentos primarios ya versionados; no se hallaron originales exactos de tales manifestaciones en el conjunto consultado. DOLCE Ergo SUMO y Extending WordNet with UFO podrían relacionar SSRN y artículo; Nonideal Social Ontology parece distinguir capítulo y libro; On conceptual database modelling registra tres DOI ACM; Ontología sintética muestra dos identificadores distintos; Political parties and the policy process presenta dos DOI de capítulo. Ninguna equivalencia quedó demostrada. No se fusiona ninguna clave.

El archivo de conflictos AJENO/I preserva además ocho apariciones de seis identidades ya P/I en el piloto; no son altas nuevas. Se mantienen los límites de identidad y versión.

## Reproducción

Comprobar `INPUTS.sha256` en el snapshot exacto (los paths son relativos a la raíz del repositorio) y el SHA-256 de la matriz ampliada. Con Python 3, ejecutar:

```sh
PARTYROLE_SNAPSHOT=/ruta/al/checkout_del_corte \
PARTYROLE_CRUCE_1915=/ruta/a/cruce-1915-claves-ampliado.csv \
python verify.py
sha256sum -c SHA256SUMS
```

Dos regeneraciones idénticas de los CSV, ocho hashes de insumos, la matriz exacta y controles negativos por omisión, duplicación y cambio de relación verifican el resultado. No se consultaron servicios externos ni se modifica el snapshot. Esta es una comparación de metadatos estructurados, no lectura individual de 840 resúmenes o textos, no declaración de ausencia de literatura pertinente ni adjudicación científica.

## Seguimiento

La [matriz ampliada de 1.915 claves](../e05-conciliacion-1915-20261226/cruce-1915-claves-ampliado.csv) es la entrada exacta de este cotejo. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) conserva el seguimiento E-05; no se modifica el piloto ni el catálogo y no se declaran nuevas exclusiones, inclusiones o saturación.
