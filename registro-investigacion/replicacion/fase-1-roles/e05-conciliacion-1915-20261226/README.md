# Conciliación de recuperación E-05 y universo fijo · corte ampliado

Base integrada `aadcb631775b8c3091480d59611680565d700d2e`. El universo histórico de 2.346 se reproduce con los blobs exactos de la disposición del saldo: 1.969 identidades de inventario + 568 filas históricas de piloto, descontadas las cuatro externas, con intersección deducida de la unión. Se compara con las 2.241 apariciones de 22 combinaciones válidas E-05 y sus 1.915 claves de agrupación ya registradas. No son denominadores intercambiables ni demuestran 1.915 manifestaciones distintas.

## Conciliación por procedencia

| Capa | Claves |
|---|---:|
| W/DOI directo a clave o alias exacto del inventario histórico | 917 |
| Alias DOI explícito del motivo del piloto (W4200230695) | 1 |
| DOI con W exacto en cruce previo (W1577370705) | 1 |
| DOI de catálogo con ID de piloto histórico (SRC-0001) | 1 |
| Sin correspondencia del universo en este paso | 995 |
| Total | 1.915 |

Seis rótulos históricos AJENO_TITULO corresponden a I actuales. No se traslada una etiqueta titular a una decisión E1, ni el cruce documental prueba equivalencia editorial. El universo de 2.346 se mantiene congelado y ninguna cifra de selección se modifica.

## Conciliación del bloque de interés

En la primera capa había 157 claves sin correspondencia directa, 83 pertinentes, 72 dudosas y dos mixtas. Dos correspondencias adicionales ya son I previas: (a) DOI 10.1007/11961536_6 → W1577370705, registro exacto de DOI/W en cruce histórico 364 y ficha de catálogo SRC-0172; (b) DOI 10.1016/S0169-023X(00)00023-9 → SRC-0001, DOI y fuente del piloto. No se suman nuevas I. Quedan 155 claves del bloque sin enlace al universo en este paso.

En cinco de esas 155 se identifica una fuente de catálogo, sin inferir pertenencia al universo ni una nueva decisión: SRC-0012/W3003391406 (título, autor, año, sede y URL archivada en R2; también dos apariciones E-05), SRC-0173/W1866502857 (DOI y W archivados en el cruce 364), SRC-0174, SRC-0175 y SRC-0178 (DOI de catálogo, con sus limitaciones y antecedentes; la última conserva exclusión histórica del corpus directo bajo el criterio documentado, no nueva adjudicación E-05). Las otras 150 no tienen identificación de catálogo en esta pasada acotada. Las 840 claves con rótulo AJENO que no tienen cruce se mantienen separadas de este bloque.

Se verificó contra el registro previo de segunda lectura por proveedor, literal normalizado solo en comillas y espacios, página, ordinal e ID de proveedor. Resultan 71 apariciones de 39 claves: 35 propuestas A, tres D y una P, todas **PROPUESTA_NO_FINAL**. La única propuesta P corresponde a DOI 10.1007/11961536_6, W1577370705, otra I ya registrada. No corresponde a SRC-0001. Tras separar esa I, quedan 70 apariciones de 38 claves con propuestas previas de título, no nuevas exclusiones. Las dos mixtas conservan todos sus rótulos.

W3003391406/SRC-0012 es una obra recuperada antes por E-05 y R1/R2; no se encuentra por clave, título o alias acreditado en la unión congelada de 2.346. Su cotejo textual se realiza por separado; cualquier futura I debe conservar esa diferencia.

## Reproducción

Se verificaron dos regeneraciones idénticas, con SHA-256 de los archivos derivados, y se preservan los cuatro negativos del cruce inicial. `conciliar.py` verifica las huellas Git de las cuatro anclas iniciales y reproduce ese corte; `complementar.py` verifica cuatro insumos adicionales del mismo repositorio, reproduce los 1.915 grupos y 71 apariciones, separa los alias y prueba los recuentos. Ambas herramientas admiten el checkout con sus commits congelados, sin red:

```sh
python3 conciliar.py --raiz /ruta/al/checkout --salida /ruta/al/resultado-inicial
python3 complementar.py --raiz /ruta/al/checkout --salida /ruta/al/resultado-ampliado
```

El paquete conserva ambas capas para trazabilidad. Contiene únicamente metadata ya registrada, localizadores de línea/fila y código; no se incorporan los ocho insumos completos, originales, resúmenes o datos de custodia. No se afirma exhaustividad de la conciliación ni saturación del corpus, y no se hicieron nuevas consultas ni decisiones.

## Estado al integrar la conciliación

Seguimiento de E-05 en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). El corte de trabajo conserva los estados de la base histórica declarada; posteriormente W3003391406/SRC-0012 se incorporó por cotejo textual en [#358](https://github.com/xiidigital/PartyRole-Spec/pull/358), fuera de la cohorte fija. #359 y #360 añaden dos comparaciones parciales también externas. En main 05826e63a6933f36a71e823f97a530b94a19a95a hay 730 filas de piloto, 201 I globales, 676/2.346 decisiones definitivas de la cohorte fija y 1.670 pendientes. No se reescriben las matrices de corte ni se suman las correspondencias como decisiones; la fase 1 sigue abierta. Véase asimismo la [conciliación AJENO](../e05-ajeno-840-20261226/README.md).
