# Cotejo saliente de cuatro comparadores · 2026-12-21

Seguimiento en [#222](https://github.com/xiidigital/PartyRole-Spec/pull/222); [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [#207](https://github.com/xiidigital/PartyRole-Spec/issues/207) se enlazan solo como contexto del trabajo sobre fundamentos y citas. No se editaron esos issues ni sus archivos.

## Resultado y límite de evidencia

El checkout conserva notas de lectura, mecanismos y páginas del cuerpo para los cuatro textos. No contiene las copias completas ni sus bibliografías en `ref/pub/pdf`; allí están guardados los PDF de SRC-0012 y SRC-0178, no estos cuatro. Tampoco hay extracción local de sus listas de referencias. Por eso **no pude verificar ninguna arista saliente**. La matriz deja el destino vacío y marca las ubicaciones del cuerpo y de bibliografía como `no cotejado`. Esto significa «sin aristas salientes comprobadas con el material local», no cero citas ni búsqueda exhaustiva.

| Origen | Identidad y versión de lectura | Mecanismo de party/rol registrado | Estado de referencias salientes |
|---|---|---|---|
| W1495712467 | Nick A. M. Tinnemeier (2011), tesis doctoral, Utrecht; versión institucional; sin DOI registrado. | §2.5; §§5.1–5.1.3, pp. 49–58 y 120–125: roles organizacionales, posición/jugador, enactment y semántica operacional. Describe software MAS; no prueba autoridad real ni ejercicio jurídico. | Cita en cuerpo, entrada bibliográfica, DOI/ID destino, coincidencia exacta/familia/tema y página bibliográfica: no cotejados. |
| W2790823473 | Stephanie Balzer (2011), *Rumer*, Diss. ETH 19851, DOI `10.3929/ethz-a-007086593`; tesis institucional. | §3.2.1, pp. 42–44: relaciones instanciadas, participantes tipados e invariantes mult objeto. La relación aporta estructura formal, no autoridad institucional. | Cita en cuerpo, entrada bibliográfica, DOI/ID destino, coincidencia exacta/familia/tema y página bibliográfica: no cotejados. |
| W2399729479 | Baldoni et al. (2008), *Adding Organizations and Roles as Primitives to the JADE Framework*, Dagstuhl Seminar Proceedings 08361, pp. 1–17, DOI `10.4230/dagsemproc.08361.4`. | §§3–4, pp. 3–14: separa agentes de organización, rol y jugador; enlaza AID/tipo/jugador y distingue estados, requisitos y poderes de software. No equipara permisos programados con autoridad o acto real. | Cita en cuerpo, entrada bibliográfica, DOI/ID destino, coincidencia exacta/familia/tema y página bibliográfica: no cotejados. |
| W2189000686 | Michael Pradel (2008), *Roles and Collaborations in Scala*, tesis de diploma, TU Dresden; sin DOI registrado. | §§3.1–3.3, pp. 21–31, y pp. 39–46: rol como vista contextual de objeto, binding/transferencia y colaboración entre objetos rol. Es semántica de software, no mandato. | Cita en cuerpo, entrada bibliográfica, DOI/ID destino, coincidencia exacta/familia/tema y página bibliográfica: no cotejados. |

La única relación de doble registro ya adjudicada en este conjunto es **W1529717444 ↔ W2399729479**: alias bibliográfico de la misma obra JADE con diferencia de metadatos. Se preservan ambos IDs y su procedencia; se cuenta una obra y el alias **no** se trata como cita saliente. No se deduplicó ninguna arista porque no hay aristas verificables que deduplicar.

```mermaid
flowchart LR
  A[Cuatro fuentes leídas] --> B[Notas de cuerpo y mecanismos disponibles]
  A -. copia completa y bibliografía local ausentes .-> C[No se pueden localizar destinos]
  C --> D[0 aristas confirmadas]
  D -. no significa .-> E[0 citas en las obras]
  F[W1529717444] -. alias preservado de .-> G[W2399729479]
```

No se atribuyen coincidencias exactas, por familia ni por tema: las tres categorías requieren leer cada referencia y, cuando corresponda, cotejar el pasaje del cuerpo. Tampoco se afirma bibliografía sola. El CSV conserva una fila por origen y el JSON fija las huellas de las notas usadas; el verificador no accede a red ni modifica capturas.

## Próximos cotejos con archivos ya guardados

Los PDF completos que sí constan en `ref/pub/pdf` son [SRC-0012, *A Foundational View on Roles in Conceptual Modeling* (Toyoshima, 2019)](../../../ref/pub/pdf/SRC-0012_toyoshima-2019.pdf) y [SRC-0178, Friedrichs y Sommer (2025), *Ontological Security Crisis and Role Conception Change*](../../../ref/pub/pdf/SRC-0178_friedrichs-sommer-2025-role-conception-change.pdf). Sus referencias salientes pueden cotejarse localmente en una tanda posterior, sujeto a pertinencia y sin convertir bibliografía en inclusión. Para completar este bloque de los cuatro orígenes hace falta volver a tener sus copias exactas —con bibliografía y paginación— en el checkout. El cotejo saliente ya fijado para cinco altas R4 en [`cotejo-saliente-cinco-altas-r4.md`](adjudicacion-cohorte-15-20261220/cotejo-saliente-cinco-altas-r4.md) permanece como evidencia de esas otras obras; no suple estas cuatro bibliografías.

Esta prueba no añade semillas, no cambia decisión de selección, captura, E-05 ni protocolo y no satisface una ronda de citas. Las cuatro obras siguen siendo comparadores de texto, no semillas formalmente incluidas.

## Reproducción

Desde la raíz del repositorio:

```sh
python registro-investigacion/replicacion/fase-1-roles/verificar_salientes_cuatro_comparadores.py
```

La ejecución reconstruye CSV/JSON deterministas y valida cuatro IDs únicos, estado bloqueado para cada origen, ausencia de destinos y localizadores inventados, y preservación del alias JADE. Los controles negativos prueban omisión, duplicación y destino inventado. La salida vacía de destinos no cuenta obras sin citas.
