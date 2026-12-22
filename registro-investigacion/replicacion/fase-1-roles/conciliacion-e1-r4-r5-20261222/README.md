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

Las capas versionadas disponibles tienen denominadores distintos. El registro de #207 conserva **15 menciones / 14 obras citadas** en pasajes delimitados de tres semillas; el cotejo de #241 contiene **38 pares dirigidos / 12 destinos** en sus propias capas. No sumo ambas cifras ni las convierto en un conjunto de 17/21: el manifiesto exacto de esa cohorte de 17 destinos y 21 apariciones indicado en la continuación no está entre los archivos identificados de #207/#241 o del checkout, y esos dos conteos no la reproducen. La discrepancia queda como bloqueo localizado en #131 hasta recuperar el archivo o comentario que fija esa lista.

Dos identidades mencionadas para conciliación sí tienen trazabilidad inequívoca:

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
