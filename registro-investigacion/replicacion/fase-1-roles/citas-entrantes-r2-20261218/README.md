# Ronda 2 de citas entrantes: semillas de #3

**Estado:** cribado de metadatos parcial. Este paquete no constituye selección formal de fase 1, no afirma inclusión final ni demuestra saturación.

## Alcance y fuentes incluidas

Este lote conserva los pares semilla→obra citante recuperados para las tres semillas de origen de #3, junto con el manifiesto sanitizado, el cruce de obras con la primera tanda integrada en [PR #181](https://github.com/xiidigital/PartyRole-Spec/pull/181), y las decisiones iniciales por título/metadatos. No consulta APIs durante la reproducción. `seed_cites_manifest.json` registra filtros, corte, páginas, recuentos y huellas de respuesta; los valores de cursor y credenciales no se conservaron (`opaque_cursor_values_persisted: false`). `citing_pairs.jsonl` contiene metadatos bibliográficos de las obras y la procedencia de cada par; no contiene resúmenes ni texto completo.

No se incluyen PDF, documentos de fuentes, exportaciones de otros lotes, respuestas crudas con valores opacos ni archivos de las tareas de participación previamente bloqueadas.

## Corrección de estados de etapa 1

En la versión previa, `A` se usó para 204 filas cuya duda era de pertinencia, aunque su `text_level` indicaba que solo se habían revisado título y metadatos. El protocolo reserva `A` para acceso pendiente y define `P` como pasa a la siguiente etapa cuando existe pertinencia plausible o duda. Se conserva la incertidumbre en los motivos y el nivel de lectura; no se inventa una categoría ni se modifica el protocolo. El único E1 de B8 revisado por resumen fue reclasificado a P porque el resumen describe un mecanismo ontológico BFO, pero no permite decidir su transferencia a parties y roles.

## Denominadores reconciliados

| Unidad | Cantidad | Tratamiento |
|---|---:|---|
| Pares semilla→citante de R2 | 467 | 459 desde SRC-0001, 0 desde SRC-0002 y 8 desde SRC-0003. |
| Obras únicas por ID OpenAlex en R2 | 467 | Una obra por par en esta tanda. |
| Obras comunes con R1 (#181) | 43 | Coincidencias por ID de obra, verificadas en `crosswalk-181.csv`; se mantienen ambos pares y sus procedencias. |
| B1, prioridades por título/metadatos | 30 | Subconjunto priorizado independiente; no se suma al cribado ordinal ni se presenta como decisión final. |
| B2–B8, cribado ordinal consecutivo | 394 | Ordinales 1–394, disjuntos de las 43 coincidencias y de B1. |
| R1 + R2, pares acumulados | 634 | 167 + 467; pares dirigidos, no obras. |
| R1 + R2, IDs OpenAlex distintos de citantes | 587 | 163 + 467 − 43 IDs comunes; no adjudica equivalencias entre obras o ediciones. |

En los 394 ordinales, el conteo de etapa 1 es **P=391, A=0, E1=3, D=0**. Son etiquetas iniciales por título/metadatos. Todas las filas tienen `formal_inclusion = not decided`. Los ordinales 60, 310 y 379 permanecen P: título/metadatos dejan abierta una duda sobre el sentido técnico de “role” o posibles roles de participantes en arquitecturas RSS/pub-sub; no se revisaron sus resúmenes. Los ordinales 150/178 también permanecen P: comparten título/autores/año, pero su equivalencia de versión todavía no está cotejada; no se fusionan procedencias ni se transfiere evidencia. Los otros tres E1 (93, 256 y 369) tienen objetos claramente distintos por el título; para el ordinal 93, la ficha editorial confirma bases de datos biológicas de artrópodos. No se afirma lectura integral de los cinco textos restantes. B1 mantiene su propio campo y estado; no se mezcla con esas cifras. La coincidencia de una obra entre tandas no borra la relación semilla→obra ni hereda automáticamente decisiones anteriores.

## Reproducción desde un clon Git

La verificación es local y no realiza llamadas de red una vez que el árbol está disponible:

```sh
git clone https://github.com/xiidigital/PartyRole-Spec.git
cd PartyRole-Spec
git fetch origin pr-12-citas-entrantes-r2-20261218
git checkout --detach FETCH_HEAD
cd registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218
sha256sum -c SHA256SUMS
python3 verify_package.py
```

El verificador comprueba los hashes versionados, la integridad y partición de pares/IDs, los rangos consecutivos de B2–B8, las categorías, el cruce de 43 obras y la aritmética acumulada. No reconstruye las respuestas del proveedor ni automatiza el juicio humano de cribado. Los motivos y la incertidumbre se conservan en cada fila.

## Flujo de datos

```mermaid
flowchart LR
  A["Metadatos de citas: 467 pares"] --> B["43 IDs coinciden con R1"]
  A --> C["30 prioridades B1, separadas"]
  A --> D["394 ordinales B2–B8"]
  D --> E["P 391 · A 0 · E1 3 · D 0"]
  E --> F["Resumen o texto por revisar"]
  F -. no implica .-> G["Inclusión formal"]
```

## Límites y continuación

El rastreo es parcial y sigue sujeto al protocolo vigente: la tanda no demuestra agotamiento de rondas, cobertura exhaustiva ni saturación. B1 solo prioriza metadatos; B2–B8 solo clasifican títulos/metadatos. Las P pasan a la siguiente etapa de cribado y no son inclusión final. A se reserva para un acceso pendiente; no se intentó acceso para las entradas B2–B8 y por eso el conteo A es cero. La incertidumbre de pertinencia se conserva como P y los límites de lectura siguen descritos en `text_level` y `uncertainty_or_next_step`. No hay D en esta revisión: la posible duplicidad de los ordinales 150/178 sigue como P hasta cotejar la versión; ambas procedencias permanecen visibles. Los P por duda de pertinencia siguen pendientes de resumen/texto y no son inclusiones formales. No se reabrieron consultas, no se modificó E-05 y no se ratificó E-06/E-08. La corrección conserva las 394 filas y sus motivos, y cambia únicamente la etiqueta de etapa 1 cuando A se había usado para una duda de pertinencia. El caso de “A Path to Loving” (ordinal 393; DOI 10.2139/ssrn.5370895) se mantiene P: el [resumen oficial de SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5370895) sí informa una caracterización ontológica BFO de sensación, evaluación/juicio y relación causal, pero no acredita transferencia a parties y roles. No se leyó el manuscrito. El siguiente paso es continuar la aplicación del protocolo por obra, registrando separado el nivel de acceso/lectura; no repetir consultas ya registradas.

Seguimiento: [issue #131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [primera tanda #181](https://github.com/xiidigital/PartyRole-Spec/pull/181).
