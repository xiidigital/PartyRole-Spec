# Ronda 2 de citas entrantes: semillas de #3

**Estado:** cribado de metadatos parcial. Este paquete no constituye selección formal de fase 1, no afirma inclusión final ni demuestra saturación.

## Alcance y fuentes incluidas

Este lote conserva los pares semilla→obra citante recuperados para las tres semillas de origen de #3, junto con el manifiesto sanitizado, el cruce de obras con la primera tanda integrada en [PR #181](https://github.com/xiidigital/PartyRole-Spec/pull/181), y las decisiones iniciales por título/metadatos. No consulta APIs durante la reproducción. `seed_cites_manifest.json` registra filtros, corte, páginas, recuentos y huellas de respuesta; los valores de cursor y credenciales no se conservaron (`opaque_cursor_values_persisted: false`). `citing_pairs.jsonl` contiene metadatos bibliográficos de las obras y la procedencia de cada par; no contiene resúmenes ni texto completo.

No se incluyen PDF, documentos de fuentes, exportaciones de otros lotes, respuestas crudas con valores opacos ni archivos de las tareas de participación previamente bloqueadas.

## Denominadores reconciliados

| Unidad | Cantidad | Tratamiento |
|---|---:|---|
| Pares semilla→citante de R2 | 467 | 459 desde SRC-0001, 0 desde SRC-0002 y 8 desde SRC-0003. |
| Obras únicas por ID OpenAlex en R2 | 467 | Una obra por par en esta tanda. |
| Obras comunes con R1 (#181) | 43 | Coincidencias por ID de obra, verificadas en `crosswalk-181.csv`; se mantienen ambos pares y sus procedencias. |
| B1, prioridades por título/metadatos | 30 | Subconjunto priorizado independiente; no se suma al cribado ordinal ni se presenta como decisión final. |
| B2–B8, cribado ordinal consecutivo | 394 | Ordinales 1–394, disjuntos de las 43 coincidencias y de B1. |
| R1 + R2, pares acumulados | 634 | 167 + 467; pares dirigidos, no obras. |
| R1 + R2, obras únicas acumuladas | 587 | 163 + 467 − 43 IDs comunes. |

En los 394 ordinales, el conteo de etapa 1 es **P=182, A=204, E1=7, D=1**. Son etiquetas iniciales por título/metadatos. Todas las filas tienen `formal_inclusion = not decided`. B1 mantiene su propio campo y estado; no se mezcla con esas cifras. La coincidencia de una obra entre tandas no borra la relación semilla→obra ni hereda automáticamente decisiones anteriores.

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
  D --> E["P 182 · A 204 · E1 7 · D 1"]
  E --> F["Resumen o texto por revisar"]
  F -. no implica .-> G["Inclusión formal"]
```

## Límites y continuación

El rastreo es parcial y sigue sujeto al protocolo vigente: la tanda no demuestra agotamiento de rondas, cobertura exhaustiva ni saturación. B1 solo prioriza metadatos; B2–B8 solo clasifican títulos/metadatos. Las P no son inclusión y las A siguen sin decidirse. El D es una decisión provisional de etapa 1 y no elimina la relación de procedencia. No se reabrieron consultas, no se modificó E-05 y no se ratificó E-06/E-08. El siguiente paso es continuar la aplicación del protocolo a las entradas pertinentes, con lectura de resumen/texto y decisión documentada por obra; no repetir consultas ya registradas.

Seguimiento: [issue #131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [primera tanda #181](https://github.com/xiidigital/PartyRole-Spec/pull/181).
