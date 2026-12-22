# Conciliación finita de E1 de etapa 1 · R4 y R5

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241) · [#243](https://github.com/xiidigital/PartyRole-Spec/pull/243) · [#244](https://github.com/xiidigital/PartyRole-Spec/pull/244). **Base documental:** blobs Git de `main` `972e4dc55ff833672e90890c32ce9b83bddc5788` (el verificador usa `git show` con ese SHA para cada CSV de entrada; no depende del checkout actual). La matriz no modifica `piloto.csv`, cribados ni decisiones históricas y no toca el head de #244.

## Alcance cerrado

El control toma dos conjuntos ya cribados: las **23** filas E1 de `cribado-aditivo-resumen-r4.csv` y las **60** filas `E1_ETAPA1_ADJUDICADA_E05` de `adjudicacion-e1-titular-e05-r5.csv`. El resultado tiene **83 filas** con IDs, DOIs, título, autor inicial, año, localizador R4/R5, evidencia admitida y razón E1 copiada literalmente de la fuente correspondiente.

La elegibilidad de etapa 1 se contrasta con E-05, `protocolo-investigacion.md`, sección «Decisiones y control», §§89–100: cuando el título/metadatos identifican inequívocamente otro objeto y no exponen mecanismo de actor/party/identidad/rol/relación/participación, se puede registrar E1 sin releer un texto inaccesible. R4 aporta título y, según la fila, resumen con recibo/hash; R5 aplica la decisión aditiva de etapa 1 ya documentada, no una nueva lectura. El motivo exacto por obra permanece en la matriz. Una fuente ambigua no se fuerza a E1: los seis P R5 no entran en este conjunto.

## Conciliación de identidades y alcance

| Cruce exacto | Resultado |
|---|---:|
| R4 E1 histórico | 23 |
| R5 E1 etapa 1 propuesto | 60 |
| IDs exactos repetidos R4↔R5 | 0 |
| Coincidencias exactas con `piloto.csv` de la base #244 | 0 |
| Coincidencias exactas con las 35 disposiciones de R4-P | 0 |
| DOI duplicado normalizado dentro o entre los dos conjuntos | 0 |
| E1 de R4 reutilizada en R5 fuera de las 60 | 1: W7130622159 |

W7130622159 conserva una E1 histórica de R4 en el cruce editorial R5; se cuenta una vez y queda fuera del grupo de 60 nuevas propuestas E1. No se fusionan filas por familia, tema o semejanza de título. Los 83 IDs no se encuentran en la selección vigente de `main` ni en las 35 disposiciones fuente que llegaron a #244; por tanto, no hay una contradicción exacta con el instrumento vigente. La formalización de etapa 1 es viable para estos 83 con los motivos registrados, pero no se aplicó aquí: #244 continúa pendiente y este PR conserva un control/documento independiente, no cambia el maestro.

Esto no resuelve R5 completo: siguen fuera los seis P del conjunto de 66 propuestas E1, los 29 P titulares, los 277 ambiguos, el saldo D externo y los demás estados de acceso. E1 no equivale a cierre global ni a una ronda E-05 completa.

## Reconciliación de referencias salientes y papeles de los IDs

Las capas versionadas disponibles tienen denominadores distintos. El registro de #207 conserva **15 menciones / 14 obras citadas** en pasajes delimitados de tres semillas; #241 conserva **38 pares dirigidos / 12 destinos** en sus capas. Ninguno es un censo de bibliografías completas, y no sumo sus conteos como una cohorte nueva.

En el relevo del 22-12-2026 se recuperó la lista declarada de **17 IDs**: W1598846611, W4250862576, W2170657691, W1570349344, W1836283670, W2108234081, W3096270339, W2162312314, W745808366, W2595799331, W2162150048, W4296437970, W2252710622, W7242598674, W4312367825, W4285187782 y W3208680605 (alias W7135479442). El archivo privado de origen no está en este checkout; no se validó su hash. El cruce con tablas versionadas encuentra cero de esos IDs en el piloto de la base, W4250862576 entre las 35 disposiciones de R4-P (#244), cero en la matriz E1 de este PR y cero en los destinos de las 38 aristas de #241. Los estados/localizadores que sí existen en R2–R5 y #240 se distinguen de los 21 localizadores de la lista anterior en [#131, comentario 7943073177](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7943073177).

El corte de 21 apariciones/localizadores no está completamente soportado por el material presente. El relevo da tres localizadores de W2108234081 y afirma dos apariciones de W4296437970; solo una aparición/localizador de W429 está en la tabla R5 actual. No pude cotejar en los archivos locales los tres localizadores suministrados para W210 ni obtener los localizadores completos de los restantes IDs. El original y su hash quedan sin verificación; no asigno el localizador faltante por inferencia. #207, además de ser otro corte, conserva dos localizadores finos propios pendientes.

La priorización posible sin nuevas consultas es por los IDs/DOI ya registrados: primero las P de R5 con localizador exacto W1598846611 (resumen público disponible), W2252710622, W2595799331, W2162312314, W745808366 y W4296437970 (resolver el segundo localizador antes de contarlo como dos); después los P de R2 W3096270339, W2162150048, W2170657691, W1570349344 y W2108234081. Se mantienen duplicados/disposiciones previas W1836283670, W4312367825 y W4285187782, así como el alias W3208680605/W7135479442. W4250862576 permanece en #244 como I propuesta, y W7242598674 sigue como propuesta no final de #240.

Las bibliografías delimitadas de #210/#211 ya tienen un cruce offline de **12 referencias adicionales**: una coincide con una fila recuperada por DOI (Poletaeva et al. 2017, preservada `AJENO_TITULO`), tres solo aparecen anidadas en respuestas de Crossref y ocho no coinciden literalmente en los archivos cotejados. Para priorizar sin ampliar búsquedas, preservar los localizadores DOI de Castelfranchi 1998 (`10.1016/S0004-3702(98)00056-3`), McBurney y Parsons 2002 (`10.1023/A:1015586128739`) y Malone y Crowston 1994 (`10.1145/174666.174668`); Allen 1983 y Bresciani et al. 2004 también tienen DOI, pero solo como entradas anidadas. Los otros títulos sin coincidencia exacta (Schank y Abelson, Goffman, Wooldridge, Partsakoulakis y Vouros, Bringuente et al.) requieren localizador de edición antes de comparar. Esto es una cola de menciones delimitadas, no una enumeración completa de esas bibliografías.

## Segunda lectura documentada en #240

El registro versionado de E-05 contiene 1.131 filas en 20 celdas con datos; dos celdas no tenían casos aplicables. La unión cubre exactamente 1.012 filas marcadas como D y 223 ordinales décimos, con 104 filas en ambos grupos. Todas las filas permanecen `PROPUESTA_NO_FINAL`. Por tanto, la cobertura de la selección de segunda lectura ya está documentada; el saldo es resolver/ratificar esas propuestas bajo E-05, no repetir las 1.131 filas. Los casos listados W2108234081 (dos variantes en p1#29) y W7242598674 (OpenAlex-07 p1#1) siguen en estado no final, según el registro y comentarios de #240.

Dos identidades mencionadas para conciliación saliente sí tienen trazabilidad inequívoca:

* **W4250862576** es destino bibliográfico de la ref. 16 en el cotejo saliente de Baldoni et al. (2018), documentado en [#131, comentario 7865367642](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7865367642). La edición de destino es FSEN 2007, DOI `10.1007/978-3-540-75698-9_32`, pp. 440–448. La decisión de R4-P la conserva como I comparativa: §§2–4, figs. 3–5, separa estado global del vínculo de instancias de rol en los extremos. En el instrumento de #244 queda `etapa1=P`, `etapa2=I`; esta concordancia de identidad no prueba que la bibliografía sea completa.
* **W1598846611** no aparece como destino en los 38 pares de #241. En R5 es una obra citante: `W1577370705 → W1598846611`, R5 p.1 ordinal 6, DOI `10.1007/11811220_5`; el cruce corregido marca `SIN_COINCIDENCIA` exacta previa. Su resumen editorial público de KSEM 2006 (pp. 42–54, LNCS/LNAI 4092) describe roles como affordances que condicionan operaciones/estado de interacción. Es un comparador posible pendiente de texto completo, no inclusión formal ni destino saliente por ese único hecho. El cotejo y sus límites están en [#131, comentario 7942062674](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7942062674).

## Reproducción

Desde la raíz del repositorio, con Python 3 y solo biblioteca estándar:

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/conciliacion-e1-r4-r5-20261222/generar_y_verificar.py
sha256sum registro-investigacion/replicacion/fase-1-roles/conciliacion-e1-r4-r5-20261222/matriz-e1-r4-r5.csv
```

El verificador reconstruye las 83 filas desde blobs Git fijados por SHA (`git show 972e4dc55ff833672e90890c32ce9b83bddc5788:<ruta>`) y exige igualdad exacta del CSV, razones, orden, unicidad de ID y ausencia de cruce exacto con el `piloto.csv` de base o las 35 filas de R4-P. Los cambios posteriores en la rama que ejecuta el control no alteran sus insumos históricos. Incluye controles negativos de ID sustituido, razón alterada y omisión. No realiza consultas de red. La salida esperada es:

```json
{"resultado":{"filas":83,"R4_E1_historico":23,"R5_E1_propuesto":60,"interseccion_ids_R4_R5":0,"interseccion_con_piloto_main":0,"interseccion_con_35_R4P":0,"duplicados_DOI_o_fallback":0},"repeticion":true,"negativo_id":true,"negativo_razon":true,"negativo_omision":true}
```
