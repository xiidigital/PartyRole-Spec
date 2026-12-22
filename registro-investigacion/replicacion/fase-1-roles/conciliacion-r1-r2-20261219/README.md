# Conciliación reproducible del rastreo entrante R1/R2

Paquete aislado para reproducir los denominadores comentados en [#131, comentario 7860776593](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7860776593). Reutiliza los artefactos fijados de [R1 integrado](https://github.com/xiidigital/PartyRole-Spec/tree/12155fd4f7fa385188fa05d01e09eb8a8ab04c5c/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218) y [R2 integrado por #184 (insumo fijado)](https://github.com/xiidigital/PartyRole-Spec/tree/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218). No copia filas, consulta índices ni altera los paquetes fuente.

## Alcance y unidades

- Un par dirigido documenta una obra que cita a una semilla. Aquí la relación se escribe semilla → citante como orden de recorrido, no como dirección de la cita. Se cuentan IDs OpenAlex distintos, no obras bibliográficamente adjudicadas.
- R1 usa la primera página de cuatro semillas del piloto. R2 parte de tres semillas originales de #3; sus 467 pares provienen de SRC-0001 (459) y SRC-0003 (8), mientras SRC-0002 produjo 0.
- En R2, B1 (30 prioridades) y B2–B8 (ordinales 1–394) suman 424 filas de cribado. El crosswalk separa otras 43 obras ya presentes en R1; esas 43 conservan su par de R2, pero no se vuelven a contar como filas nuevas del cribado.
- Los conteos de DOI usan solo valores no vacíos, recortados, en minúsculas y sin prefijo http(s)://doi.org/. DOI no sustituye el denominador por ID.
- Esto no combina las 22 combinaciones consulta–proveedor ni las referencias salientes de #3. No constituye inclusión final, exhaustividad, saturación ni cambia el estado de los issues.

## Fuentes fijadas

El verificador ejecuta git show sobre estos commits inmutables y rechaza cualquier contenido cuyo Git blob SHA no coincida.

| Archivo | Ref | Blob esperado |
| --- | --- | --- |
| R1 pares | 12155fd4f7fa385188fa05d01e09eb8a8ab04c5c | 56891540a6363417d72965901e9e8146c31ee3ca |
| R1 obras únicas | 12155fd4f7fa385188fa05d01e09eb8a8ab04c5c | bd9857fd3bd5982139e0fce1cce32973b531ee01 |
| R1 semillas verificadas | 12155fd4f7fa385188fa05d01e09eb8a8ab04c5c | 268848e7707ac03fb5771af6cfc7e5fc1d29eabe |
| R2 pares | 465404299015010c2c24b6c63ab327fb311614a5 | 79875855b25c73aecfe463475dea9e38cecc441e |
| R2 crosswalk-181 | 465404299015010c2c24b6c63ab327fb311614a5 | 57aa38bc42354ffa011df8b70361ffb7bfe75396 |
| R2 manifiesto | 465404299015010c2c24b6c63ab327fb311614a5 | f493dcbf3acab964097aa2d16c6150d5a24c4ef6 |
| R2 screening batches 01–08 | 465404299015010c2c24b6c63ab327fb311614a5 | fijados individualmente por el script |

Los ocho archivos de cribado completan la comprobación de B1+ordinales: no se copian al paquete. El manifiesto se lee solo para validar número de semillas, páginas, conteos y banderas de integridad; el verificador no imprime campos opacos.

## Reproducción desde un clon

Desde la raíz de una copia de `main` que incluya [la integración de #184](https://github.com/xiidigital/PartyRole-Spec/commit/ae8c44824aafbe6e9e3bb2115f5ee18156ec0059) y tenga disponibles los commits fijados, ejecuta el verificador con Python 3 estándar. No hace falta descargar la referencia del PR #184:

    python3 registro-investigacion/replicacion/fase-1-roles/conciliacion-r1-r2-20261219/verificar_conciliacion.py

El programa lee blobs con git show y hace las mutaciones negativas solo en memoria. No escribe artefactos ni modifica ramas.

## Reproducción usando solo las entradas de `main`

El 19 de diciembre de 2026 (Ciudad de México), en un repositorio Git nuevo descargué únicamente `refs/heads/main`, comprobé que los dos commits fijados eran ancestros de `origin/main` y ejecuté dos veces el verificador exacto de `9203c0d` con Python 3.12.16. Las dos salidas coincidieron, SHA-256 `de3c40c67abc5c35471b87035fe88140507bb494360646062dd891ccdf3ccd0a`. Se reprodujeron 634 pares dirigidos, 587 IDs OpenAlex distintos y 425 DOI normalizados distintos no vacíos y los tres controles negativos. El verificador conserva los objetos originales fijados: no se consultaron proveedores ni se alteraron los insumos. El resultado no acredita una ronda completa sin obras nuevas elegibles, inclusión o saturación.

## Traza observada del corte anterior

Dos corridas con Python 3.12.16 desde un repositorio limpio, con los commits de entrada fijados, produjeron exactamente los mismos bytes de salida. SHA-256 de la salida: `0ac98d8c772efee5eb90972365052d059159fb31318cdac1f8578dbd0c162e75`. SHA-256 del script ejecutado: `d8fff4cbb5f4d4eba2187db857232102d2924feb9400e7a5d24454b024ac5c5c`.

El [primer head del PR](https://github.com/xiidigital/PartyRole-Spec/commit/576a85fdf371404f836f54ac2ba34a60150a6ce1) falló al comparar las filas R2 con el manifiesto: SRC-0002 tenía cero citas y no aparecía en el contador de pares. El [ajuste](https://github.com/xiidigital/PartyRole-Spec/commit/1374311df203da6d00da5057ef5e5748aa1c2ee3) inicia cada semilla en cero sin descartar fuentes inesperadas. También comprueba que ninguna de las 30 filas de B1 tenga decisión formal de inclusión. Los datos fuente no cambiaron.

    Mutación rechazada: ID del crosswalk reemplazado en memoria
    Mutación rechazada: enlace semilla→citante alterado en memoria
    R1: pares=167; IDs=163; DOI no vacíos distintos=115
    R2: pares=467; IDs=467; DOI no vacíos distintos=338
    Crosswalk: IDs comunes=43; DOI comunes=28; ID+DOI exactos=28; solo ID=15 (DOI ausente en ambos); DOI-only=0
    R2 cribado: B1=30; ordinales=394; filas=424; B2-B8 P=391; E1=3; inclusiones formales=0
    Unión: pares dirigidos=634; IDs distintos=587; DOI no vacíos distintos=425

## Separación de R2

    R2 IDs (467) = crosswalk R1/R2 (43) ∪ cribado B1–B8 (424)
    crosswalk ∩ cribado = ∅
    cribado ordinal B2–B8 = 1…394, sin huecos ni repetición
    pares R1/R2 = 167 + 467 = 634
    IDs distintos = 163 + 467 − 43 = 587
    DOI distintos = 115 + 338 − 28 = 425

El crosswalk clasifica 28 filas como ID+DOI exactos y 15 como ID exacto con DOI ausente en ambos lotes. Los 43 cruces son por ID; el paquete no fusiona registros por título ni afirma equivalencia de ediciones.

## Controles negativos

El programa altera copias en memoria: sustituye un ID del crosswalk por un valor sintético ajeno a las fuentes y luego sustituye el ID de semilla en un par R1. Debe rechazar ambos casos mediante condiciones explícitas de pertenencia al cruce y al conjunto de semillas verificadas. No modifica los datos originales.

## Control adicional: par dirigido duplicado con los mismos agregados

Sobre el [verificador corregido](https://github.com/xiidigital/PartyRole-Spec/commit/ec633e9376671d086ffd349075a9a233fb2f58bf) ejecuté nuevamente el comando anterior dos veces con Python 3.12.16 y las mismas entradas Git. Las salidas coincidieron byte por byte; SHA-256 `de3c40c67abc5c35471b87035fe88140507bb494360646062dd891ccdf3ccd0a`. SHA-256 del script `2b3bf89db0446eb4d1908f17b1116c76ab5c3aacd73d8f409254f74783977d47`. La traza anterior se conserva como histórica.

El nuevo control exige que cada par (semilla, citante) sea único. Los destinos `W1522799395`, `W1796076224`, `W2276825710` y `W2998269553` están ligados cada uno a `W2099405401` y `W2121939662`. En la copia en memoria se cambia solo la semilla de la fila citante `W1796076224`, de `W2099405401` a `W2121939662`. Conserva las 167 filas, el conjunto de cuatro semillas y la multiplicidad exacta de los 163 citantes. Las entradas versionadas no se editan. En un ensayo comparativo inyecté la misma fila mutada **después** de leer y comprobar el blob fijado: el verificador anterior aceptó los agregados; el corregido rechazó la entrada por un par duplicado.

    Mutación rechazada: par semilla→citante duplicado con agregados intactos
    R1, destino compartido W1522799395: W2099405401, W2121939662
    R1, destino compartido W1796076224: W2099405401, W2121939662
    R1, destino compartido W2276825710: W2099405401, W2121939662
    R1, destino compartido W2998269553: W2099405401, W2121939662
    Unión: pares dirigidos=634; IDs distintos=587; DOI no vacíos distintos=425

Este control no altera denominadores, reglas de selección ni el cierre de la ronda. Véase el [hallazgo de revisión](https://github.com/xiidigital/PartyRole-Spec/pull/215#issuecomment-7867587648) y su [reclamo](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7867630140).

## Diagrama de unidades

```mermaid
flowchart LR
  R1["R1: 4 semillas piloto<br/>167 pares / 163 IDs"] --> U["Unión por ID"]
  R2["R2: 3 semillas originales<br/>459 + 0 + 8 = 467 pares / 467 IDs"] --> U
  R2 --> X["Crosswalk: 43 IDs<br/>28 DOI exactos + 15 sin DOI en ambos"]
  R2 --> S["B1 30 + B2–B8 394<br/>424 filas de cribado"]
  X --> U
  S --> U
  U --> T["634 pares / 587 IDs / 425 DOI no vacíos"]
```

## Trazabilidad y límites

El resultado de partida es [#131, comentario 7860776593](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7860776593), dentro del reclamo de segunda tanda ya registrado en [#76, comentario 7839931169](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7839931169). R2 sigue en borrador #184; el paquete no lo integra, no decide selección y no modifica CSV, maestros, #184, #198, #206 ni el protocolo.
