# Cotejo de tres comparadores técnicos E-05

23 de diciembre de 2026, Ciudad de México · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

Este bloque toma tres identidades ya recuperadas y propuestas en [la ficha consolidada](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8014506767), preservando el mapeo previo. Se conservan dos copias completas de editor y sus localizadores; el tercer texto se leyó en una copia de autor accesible en web, pero la descarga binaria fue denegada. Se formalizan únicamente las dos inclusiones verificables con copia y se conserva la tercera P. No se reabren solicitudes documentales ni se amplía el corpus.

| ID, lote, fila física | Evidencia | Decisión |
|---|---|---|
| W7155966901, L16, 1573 | [SRC-0187](../../../../02-bibliografia/SRC-0187.md): pp. 109–110 y 114–116 del capítulo editorial, roles contextuales, poder institucional y compromisos que condicionan participación. | I de etapa 2, comparador de síntesis, no sistema original. |
| W2056265290, L06, 663 | [SRC-0188](../../../../02-bibliografia/SRC-0188.md): defs. 2.2.2–2.2.5, 2.3.1 y Fig. 3. Grafos de rol, agente y asignación, composición y reorganización. | I de etapa 2, identidad por título/autores/páginas. |
| W49619584, L15, 1462 | §5.1 defs. 1–2, §5.2, §6: formación de coaliciones, confianza y estabilidad. Lectura de copia de autor; descarga oficial de editor no entregó PDF; descarga pública del autor HTTP 403, sin binario conservado. | P, comparador pertinente sin copia local; no exclusión por acceso. |

## Conciliación bibliográfica

W2056265290 se registró con DOI 10.3724/sp.j.1001.2009.00041 y fecha de índice 2009-04-07. El PDF editorial coincide en título, autores (variante de transliteración), revista, año y paginación, e imprime DOI 10.3724/SP.J.1001.2009.03334 y enero de 2009. La ficha incorpora el DOI de la edición; se conserva la clave y DOI de captura en toda la traza. La fila física del archivo archivado es L06/663; la referencia L04 de la ficha consolidada era errónea. No son identificadores equivalentes por suposición, ni dos obras contadas.

```mermaid
flowchart LR
  A["Rol contextual"] --> B["Institución y poderes"]
  A --> C["Participación / compromisos"]
  D["Rol + agente + asignación"] --> E["Composición organizativa"]
  E --> F["Reglas de transformación"]
  G["Coaliciones y confianza"] -.-> H["P: falta conservación de copia"]
```

## Evidencia conservada y reproducción

[decisiones.json](decisiones.json) conserva identidades, versiones, DOI, fecha, localizadores, huellas y tamaño de las dos copias guardadas en `ref/pub` local. No se redistribuyen binarios. El hash SRC-0187 coincide con el documentado previamente; los nueve anclajes verifican presencia textual en página física, no prueban por sí mismos la interpretación.

```sh
python registro-investigacion/replicacion/fase-1-roles/cotejo-tres-comparadores-20261223/verificar.py --verify-formal
# Con las copias disponibles localmente:
python registro-investigacion/replicacion/fase-1-roles/cotejo-tres-comparadores-20261223/verificar.py --verify-formal --verify-copies
```

El script preserva exactamente los 278844 bytes históricos de las 509 filas (hash de base registrado), verifica identidad y DOI contra líneas/lotes de la campaña, reconstruye el sufijo del piloto y rechaza tres negativos, incluyendo sustitución de DOI, promoción de P sin copia y alteración del prefijo. [Salida estructural](resultado-verificacion.json) y [salida con copias](resultado-copias.txt); `--build` solo regenera la adenda. La rama contiene 511 filas (82 I, 406 E1, 7 E2, 3 D y 13 A), 498 decisiones definitivas proyectadas, 1848 pendientes de 2346. Main sigue en 496 hasta integrar. No se declara una ronda sin nuevas obras elegibles ni cierre de fase 1.
