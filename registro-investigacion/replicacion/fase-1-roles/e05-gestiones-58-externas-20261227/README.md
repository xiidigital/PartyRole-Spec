# Gestión documental de 58 prioridades A externas — corte #411

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [#275](https://github.com/xiidigital/PartyRole-Spec/issues/275#issuecomment-8110384578). Meta documental, sin ampliación del universo fijo de 2.346. Corte congelado main `6b6a2e6f7b7183a3edce35e2a68bd455bee1c2fe`, [#411](https://github.com/xiidigital/PartyRole-Spec/pull/411) cabeza revisada `958ebe5c3bbbb37ee32f63106ba72eb55b77db82`, integrada. Los cuatro bloques históricos quedan diferenciados: abstract223 (16 A), primer tramo de 200 filas de abstract490 (18 A), abstract155 (15 A) y abstract90 (9 A). Los tres primeros proceden de los antecedentes integrados #409/#410 y el último de #411. No se reabren, no se convierten en una muestra exhaustiva.

## Balance documental

| Estado | Destinos |
|---|---:|
| Edición editorial identificada | 6 |
| Copia autorial/institucional con reserva de manifestación | 18 |
| Variante reservada | 2 |
| Ruta HTTP terminal | 17 |
| Sin original ni ruta íntegra acreditada | 15 |
| **Total** | **58** |

Los 58 W/DOI son distintos en este conjunto. Las 26 copias recuperadas tienen SHA-256, bytes y páginas físicas en la tabla. Se comprobaron los bytes en paquetes rematerializados privados; este expediente **no incorpora los originales, rutas privadas, identificadores de almacenamiento ni textos completos**. El verificador público valida la tabla y sus anclas bibliográficas, no reclama relectura de bytes privados. Acceso abierto no equivale a permiso de redistribución ni a identidad VOR. No se transfieren derechos, dictámenes ni equivalencias entre versiones. Las dos variantes permanecen separadas; las rutas HTTP terminales no se reintentan ni se convierten en exclusiones. Las 15 sin ruta íntegra no significan ausencia definitiva de texto.

## Selección e integración

[#411](https://github.com/xiidigital/PartyRole-Spec/pull/411) integra seis I globales externas parciales, cinco pertenecientes a A58:

- W2171156193, W2106390965, W2032470582, W2148223342 y W3040098638.
- W4386508424 es la sexta I externa de #411, **fuera del conjunto A58**.
- W326827024 es la otra edición editorial identificada en A58 y candidata ratificada por doble cotejo, aún no I formal en este corte.

No se contabiliza cada original recuperado como I, ni cada inclusión externa como avance del universo fijo. Los maestros se leen solo para comprobar el estado integrado: 868 filas piloto, 393 catalogadas, 288 I globales; fijo **794/2.346 definitivas y 1.552 pendientes**. Este expediente no modifica los maestros, el protocolo o la selección.

`prioridad-275.csv` conserva cinco solicitudes documentales prioritarias del [comentario 8110384578 de #275](https://github.com/xiidigital/PartyRole-Spec/issues/275#issuecomment-8110384578) para eventual aportación de la edición exacta si el investigador ya dispone de ella. No contactar, pagar ni reintentar. Los estados no acreditan saturación.

## Verificación offline

Desde un checkout con el commit exacto disponible:

```sh
python3 /ruta/al/expediente/verificar.py
```

O con una materialización exacta del snapshot:

```sh
python3 /ruta/al/expediente/verificar.py --base /ruta/al/snapshot
sha256sum -c SHA256SUMS
```

El manifiesto fija los cuatro archivos de criba, dos proyecciones de metadatos y ledger #411 por ruta relativa, Git blob y SHA-256; también los dos maestros de solo lectura. El verificador comprueba 58 A disjuntas por ordinal, W, DOI, título, publicación y huella del índice de resumen, 26 huellas de custodia documental, seis I globales del ledger y cinco en A58, candidata no formalizada y delta fijo cero. La tabla de disposiciones contiene metadatos y referencias a los registros de custodia, no los expedientes privados ni las copias protegidas. No consulta proveedores.
