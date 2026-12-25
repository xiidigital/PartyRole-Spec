# Registro general de cambios

Cambios relevantes del proyecto, ordenados de forma cronológica inversa. Las discusiones, decisiones y avances detallados viven en los issues enlazados; este archivo resume resultados consolidados.

## 2026-12-25

- #332 se integró tras revisión limpia exacta. Añadió dos I parciales de etapa 2 con etapa 1 P; el piloto quedó en 676 filas y 171 I. El paquete de recibos propios W3205241569/W7115949444 conserva 49 pares terminales por ID exacto, con cobertura 164/171. No se adjudicaron obras citantes ni se declaró cerrada la fase 1. [#332](https://github.com/xiidigital/PartyRole-Spec/pull/332) · [paquete](registro-investigacion/replicacion/fase-1-roles/recibos-propios-w320-w711-20261225/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
- Se prepara un bloque de 24 E1 de etapa 1, doblemente cotejadas con resúmenes raw versionados y las revisiones independientes [#131/8077959048](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077959048) y [#131/8077972035](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077972035). El candidato conserva las 676 filas históricas byte por byte, mantiene cinco propuestas potencialmente pertinentes o ambiguas en P y proyecta 647/2.346 decisiones definitivas. El verificador incluye 11 negativos; pendiente de revisión exacta.

## 2026-12-17

Se completó el alcance fundacional PR-04/#8 tras la revisión e integración de [PR #178](https://github.com/xiidigital/PartyRole-Spec/pull/178) ([commit en main](https://github.com/xiidigital/PartyRole-Spec/commit/9aef69249623f756aa7ef22131394b7c43fc5f1e)). La síntesis conserva límites de BFO E6, gUFO E7 y DnS E8; F-0001 y su rastreo provisional continúan bajo [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). El cierre no completa fase 1 ni ratifica E-08.

## 2026-12-16

Se cerró la fase 0 de consolidación y protocolo tras [verificar el árbol integrado](registro-investigacion/salida-fase-0.md#verificación-final-y-relevo-a-fase-1). El control incluye diez registros nuevos del piloto, conciliación de sus decisiones, fuentes Open-edi y precisión de F-0001: la ausencia de titular declarado en DnS no demuestra vacancia. Se inicia el estado del arte bajo E-05, sin declarar completa la revisión.

La continuación de [PR-12 · #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) recuperó OpenAlex p. 2 con el cursor original y encabezado autenticado: 0/100 pertinentes; E-05 detuvo por rendimiento. Con 200/270 registros, la búsqueda queda parcial y no agotada. La [bitácora de cribado](registro-investigacion/replicacion/fase-1-roles/README.md) conserva títulos, decisiones, DOI, límites y reproducción.

Se abrió la [ruta independiente de fase 1 a `main` · PR #141](https://github.com/xiidigital/PartyRole-Spec/pull/141): página 2 de OpenAlex y cruce S-0268. Excluye el análisis de compromisos SRC-0175, su PDF y el material dependiente de PR-13. #139/#138 se mantienen como cadena original; no deben integrarse junto a #141 sin retirar solapamientos. S-0269/#140 queda separado por su P1 de revisión abierto.

Se documentó S-0270 (#142) como contraste dirigido de teoría internacional: SRC-0178, versión publicada CC BY 4.0, separa concepción/expectativas del ejercicio del rol; se registran límites y discrepancia terminológica del artículo. E-05 permanece detenido.

## 2026-12-15

Se delimitó [PR-11 · #119](https://github.com/xiidigital/PartyRole-Spec/issues/119) como evaluación separada y condicionada de la necesidad de una especificación abierta y de eventuales vías institucionales. La documentación fija una hipótesis falsable, un resultado negativo admisible y puertas de decisión; no afirma un vacío ni idoneidad de CNCF. No modifica RQ-01–RQ-09, el piloto, E-05/E-06 ni PR-10 · #29. El issue ya estaba en Track en Backlog, sin milestone ni iteración; no se añadieron fechas.

```mermaid
flowchart LR
  H[Hipótesis sobre una brecha] --> D{¿Evidencia suficiente?}
  D -->|No| N[Resultado negativo o indeterminado]
  D -->|Sí| G[Evaluar gobernanza institucional]
```

## 2026-12-14

En curso: [PR-04](https://github.com/xiidigital/PartyRole-Spec/issues/8) incorpora a `ref/pub/` los archivos OWL de DOLCE-Lite y ExtendedDnS (SRC-0142/SRC-0143), descargados de las URL citadas y verificados por SHA-256, a petición expresa del 2026-12-14; sin licencia declarada en cabecera.

En curso: [PR-01](https://github.com/xiidigital/PartyRole-Spec/issues/4) inventaría las ocho atribuciones de marzo–noviembre que siguen con respaldo retrospectivo y propone el criterio de cierre por cotejo con originales o por decisión explícita de consolidación.

- Se cotejó DnS con [F-0001](08-vacios-investigacion/registro-hallazgos.md#seguimiento-pr-03) entre [PR-03](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [PR-04](https://github.com/xiidigital/PartyRole-Spec/issues/8). DnS añade el rol como concepto definido por una descripción y la posición vacante sin índice temporal propio; el hallazgo sigue provisional.

## 2026-12-13

En curso: [PR-04](https://github.com/xiidigital/PartyRole-Spec/issues/8) incorpora [DOLCE-Lite/DnS](02-bibliografia/dolce.md) como tercer contraste fundacional; el rol como concepto definido por una descripción se suma al rol particular de BFO y al tipo antirrígido de gUFO.

[OPS-01](https://github.com/xiidigital/PartyRole-Spec/issues/5) distingue [planificación y cronología](CALENDARIO.md#cronología-real). Las plantillas incorporan la [pauta visual](README.md#diagramas-de-investigación).

```mermaid
flowchart LR
  Evidencia[Evidencia enlazada] --> Diagrama[Mermaid versionado]
```

## 2026-12-12
- Se verificaron las rutas canónicas y los enlaces internos en [PR-09](https://github.com/xiidigital/PartyRole-Spec/issues/14).
- Se compararon cinco variaciones de la clave de relación en [Apache OFBiz](02-bibliografia/SRC-0010.md).
- Se contrastaron una vacante y una fecha de salida desconocida en [Popolo](02-bibliografia/SRC-0009.md).
- Se comprobaron cinco [casos de identidad entre procesos](02-bibliografia/SRC-0008.md) con referencias locales válidas.
- Se verificaron cuatro casos de [referencias de partes en OCDS](02-bibliografia/SRC-0008.md).
- Se distinguieron tipo compartido y rol particular en el [contraste de gUFO y BFO](02-bibliografia/SRC-0007.md).
- Se documentó la distinción entre participación y realización en [BFO 2020](02-bibliografia/SRC-0006.md).

- Se fijó el [protocolo 1.0](01-protocolo-investigacion/protocolo-investigacion.md) y se registraron las primeras decisiones del piloto ([#2](https://github.com/xiidigital/PartyRole-Spec/issues/2)).

- Se consolidaron los antecedentes recuperables de PR-01, distinguiendo decisiones metodológicas vigentes de propuestas exploratorias anteriores y documentando la procedencia secundaria y los vacíos de recuperación.
- Se restauraron los nombres convencionales en inglés `README.md`, `STATUS.md`, `ROADMAP.md` y `CHANGELOG.md`. El contenido sigue redactándose en español; la excepción quedó explícita en `AGENTS.md`.
- Se actualizó la documentación para apuntar a los nombres canónicos. La discusión específica queda registrada como PR-09, con vínculo remoto pendiente.

## Cambios en curso

- Piloto literal de índices ejecutado en [PR-02](https://github.com/xiidigital/PartyRole-Spec/issues/2) (S-0016 y S-0017) con enmienda de recuperación E-05; resúmenes contrastados, relectura asentada, SRC-0004 cotejada y enmienda E-06 formulada. El 2026-12-13 se leyeron e incluyeron 4 pases y SRC-0001–SRC-0003 con pasajes; pendientes SRC-0005, Fales, Trubina, Natanson y Witt.

- Cotejados Donnelly (2005) y Bird (2016) para [PR-03](https://github.com/xiidigital/PartyRole-Spec/issues/3); Turner (2011) en acceso pendiente y F-0001 reforzado sin cerrarse.

- Cotejadas las salientes prioritarias de [PR-03](https://github.com/xiidigital/PartyRole-Spec/issues/3): Vieu et al. (2008) y Barton et al. (2018) en texto completo; Mizoguchi et al. (2015) en acceso pendiente; F-0001 precisado sin cerrarse.

- Establecida la estructura inicial de investigación, el protocolo borrador y los registros de evidencia.
- Definida la organización de referencias públicas (`ref/pub/`) y restringidas (`ref/priv/`, ignorada por Git).
- Adoptado el flujo de issues de GitHub para discusiones de trabajo por tema, con comentarios como bitácora y este changelog como resumen general.
- Vinculadas las líneas activas de `STATUS.md` a borradores locales de issue e incorporado un índice maestro para mantener referencias remotas, estado y siguiente acción.

## Convenciones de registro

Cada entrada debe describir cambios ya realizados y, cuando exista, enlazar el issue. Evitar registrar tareas futuras como si estuvieran completadas.


## 2026-12-21

- PR-12/#222: se agregó adjudicación E-05 por título de 66 propuestas E1 (60 E1 de etapa 1, seis P ante duda), priorización técnica de 37 mecanismos y cierre del balance de recibos entrantes (30/30 I con recibo; la ronda completa sigue abierta). Ver [`citas-entrantes-r5-20261221`](registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221/README.md).

## 2026-12-23

- #258: se cotejó la versión editorial exacta de Grossi, Royakkers y Dignum (2007) y se documentó como SRC-0182; se añadió una propuesta de inclusión en etapa 2 al piloto de la rama de avance, preservando las filas existentes.
