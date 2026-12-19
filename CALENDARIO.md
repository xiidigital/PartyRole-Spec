<a id="seguimiento-ops-01"></a>

# Calendario de investigación

[Incidencia OPS-01 · #5](https://github.com/xiidigital/PartyRole-Spec/issues/5) · [Fila del índice](./incidencias/indice.md#ops-01) · [Estado](./STATUS.md#ops-01)

[Importar las revisiones](revisiones.ics) · [Hitos de GitHub](https://github.com/xiidigital/PartyRole-Spec/milestones) · [Seguimiento](incidencias/indice.md)

En [Track](README.md#track) (lectura pública y edición solo para personas autorizadas), consultar la [iteración actual](https://github.com/orgs/xiidigital/projects/1/views/1), la [siguiente](https://github.com/orgs/xiidigital/projects/1/views/2) y la [hoja de ruta de incidencias planificadas](https://github.com/orgs/xiidigital/projects/1/views/4). La [incidencia de seguimiento](https://github.com/xiidigital/PartyRole-Spec/issues/5) documenta la conciliación.

Las fechas son objetivos de revisión en Ciudad de México. El trabajo puede adelantarse según la disponibilidad de evidencia. Responsable de las dos iteraciones, César Benjamín.

| Iteración | Periodo | Trabajo | Decisión al cierre |
|---|---|---|---|
| [I-01](https://github.com/xiidigital/PartyRole-Spec/milestone/1) | 14–18 dic 2026 | PR-02, PR-09, OPS-01 y OPS-02 | Ampliar el cribado si el piloto es reproducible. Cotejar el seguimiento del tablero. |
| [I-02](https://github.com/xiidigital/PartyRole-Spec/milestone/2) | 21 dic 2026–8 ene 2027 | PR-03, PR-04, PR-05, PR-06, PR-07, PR-08 y PR-01 | Verificar fichas y pasajes. Separar pendientes de acceso de discrepancias conceptuales. |

<a id="linea-sin-fecha-programada"></a>

## Línea sin fecha programada

[PR-11 · #119](https://github.com/xiidigital/PartyRole-Spec/issues/119) ya figura en el [Track público, vista de pendientes](https://github.com/orgs/xiidigital/projects/1/views/3), en **Backlog**. Al 2026-12-15 no tiene milestone ni iteración. Se conserva sin fecha planificada: I-01 e I-02 tienen alcances y periodos definidos para otros trabajos, y todavía no hay una decisión de calendario para esta evaluación condicionada. Esto no altera las fechas de las iteraciones ni la situación independiente de [PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29).

```mermaid
flowchart LR
  I[I-01 e I-02: fechas y alcance existentes] --> S[Se mantienen sin cambios]
  B[PR-11/#119: Backlog sin milestone] --> P[Asignar fechas solo con planificación explícita]
```

Cada bloque comienza con una incidencia identificada por PR-NN para investigación u OPS-NN para operación. Las dudas independientes tienen incidencia propia. Al terminar el bloque se documentan las pruebas y se presenta un PR de work a main. Si hay un PR abierto sobre esas ramas, GitHub incorpora los commits a la revisión existente. Al cierre se justifican pendientes y se elige el siguiente bloque según la hoja de ruta.

## Cronología real

La [vista Cronología real](https://github.com/orgs/xiidigital/projects/1/views/7) es pública. Al 13 de diciembre de 2026, el cotejo del tablero y el recuento independiente de [incidencias](https://github.com/xiidigital/PartyRole-Spec/issues?q=is%3Aissue) y [PR](https://github.com/xiidigital/PartyRole-Spec/pulls?q=is%3Apr) hasta el #62 cubren 12 incidencias y 50 PR fusionados. I-01 agrupa #2, #5, #7 y #14. I-02 agrupa #3, #4, #8, #9, #10, #12 y #13. [PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) permanece abierta sin iteración asignada.

<a id="cronologia-real-pr-12"></a>

### Hitos de PR-10 y PR-12: aperturas y fusiones del 17 y 18 de diciembre de 2026

Esta adenda no reemplaza el corte anterior. Las fechas reales vienen de `created_at` y `merged_at` en GitHub; no son revisiones programadas ni asignan una iteración. [Seguimiento PR-12 · #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Vista Cronología real de Track](https://github.com/orgs/xiidigital/projects/1/views/7).

| Evento | Ciudad de México | Instante UTC | Evidencia |
| --- | --- | --- | --- |
| Apertura de [#173](https://github.com/xiidigital/PartyRole-Spec/pull/173) | 2026-12-17 16:35:47 | `2026-12-17T22:35:47Z` | Metadato `created_at` del PR |
| Fusión de [#173](https://github.com/xiidigital/PartyRole-Spec/pull/173), contraste de asignación, autoridad y ejercicio | 2026-12-17 17:12:12 | `2026-12-17T23:12:12Z` | [Commit de fusión](https://github.com/xiidigital/PartyRole-Spec/commit/5d2e7f97b4e5c6d4b3808382a5cff8a54b6d8872) |
| Apertura de [#180](https://github.com/xiidigital/PartyRole-Spec/pull/180) | 2026-12-17 21:58:05 | `2026-12-18T03:58:05Z` | Metadato `created_at` del PR |
| Fusión de [#180](https://github.com/xiidigital/PartyRole-Spec/pull/180), matriz inicial de cobertura parcial E-05 | 2026-12-17 22:35:16 | `2026-12-18T04:35:16Z` | [Commit de fusión](https://github.com/xiidigital/PartyRole-Spec/commit/8b22411c91751cb855e43e23fa7ea2a8efbbd058) |
| Apertura de [#181](https://github.com/xiidigital/PartyRole-Spec/pull/181) | 2026-12-18 00:04:31 | `2026-12-18T06:04:31Z` | Metadato `created_at` del PR |
| Fusión de [#181](https://github.com/xiidigital/PartyRole-Spec/pull/181), primer lote de citas entrantes | 2026-12-18 00:50:09 | `2026-12-18T06:50:09Z` | [Commit de fusión](https://github.com/xiidigital/PartyRole-Spec/commit/12155fd4f7fa385188fa05d01e09eb8a8ab04c5c) |
| Apertura de [#183](https://github.com/xiidigital/PartyRole-Spec/pull/183) | 2026-12-18 03:37:46 | `2026-12-18T09:37:46Z` | Metadato `created_at` del PR |
| Fusión de [#183](https://github.com/xiidigital/PartyRole-Spec/pull/183), variantes de modelado conceptual | 2026-12-18 04:03:22 | `2026-12-18T10:03:22Z` | [Commit de fusión](https://github.com/xiidigital/PartyRole-Spec/commit/525fe2c770ea42ffb46386883edc3d9c81fa900b) |

Verifiqué el 19 de diciembre que los cuatro PR ya estaban agregados en Track. Las columnas **Apertura real** y **Cierre o merge real** quedaron guardadas en ambos casos con el 17 de diciembre para #173 y #180 y el 18 de diciembre para #181 y #183, en fechas de Ciudad de México. Track guarda el día; esta cronología conserva la hora y el evento de origen. [Conciliación en OPS-01](https://github.com/xiidigital/PartyRole-Spec/issues/5#issuecomment-7866907271).

**Evento posterior, PR-03.** [#239](https://github.com/xiidigital/PartyRole-Spec/pull/239) abrió como borrador el **2026-12-19 a las 07:42:50** en Ciudad de México (`2026-12-19T13:42:50Z`, `created_at`). Está en [Cronología real de Track](https://github.com/orgs/xiidigital/projects/1/views/7) con **Apertura real** del 19 de diciembre, comprobada tras recargar. No se registró **Cierre o merge real** porque sigue abierto, ni se le asignó aquí una iteración. El evento no forma parte del corte de cuatro fusiones de arriba.

```mermaid
flowchart LR
  Plan[Calendario e hitos] --> Ruta[Hoja de ruta de Track] --> Revision[Revisión prevista]
  Apertura[Apertura en GitHub] --> Inicio[Inicio real]
  Evento[Cierre o fusión] --> Fin[Fin real]
```

**Planificación.** La tabla fija los intervalos. Los hitos agrupan las incidencias y el [calendario importable](revisiones.ics) conserva los días de revisión sin alarmas. Un cierre anticipado conserva la fecha prevista.

**Ejecución.** Consultar el estado en GitHub y convertir los instantes a `America/Mexico_City`. Usar `created_at` para apertura, `merged_at` para fusión y `closed_at` para incidencias cerradas o PR cerrados sin fusión. Mantener vacío el fin de los abiertos. Ante reapertura, conservar el evento anterior en el historial y retirar el fin vigente.

**Seguimiento.** La incorporación automática recoge nuevas incidencias y PR abiertos. La vigilancia coteja los eventos posteriores. En cada revisión, comparar por repositorio y número, comprobar altas y reaperturas, conciliar discrepancias con el historial y documentar excepciones en [OPS-01](https://github.com/xiidigital/PartyRole-Spec/issues/5). Asignar iteración solo cuando exista planificación explícita.
