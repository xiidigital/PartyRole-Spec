# Citas entrantes de cuatro candidatas con P de texto

**Seguimiento:** [issue #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240). **Estado:** corte completo para las cuatro semillas de esta tanda; no es saturación global ni inclusión formal. Fecha de recuperación: 2026-12-20, CDMX.

## Alcance y ejecución

Se consultó OpenAlex una vez por cada ID exacto con P de etapa 2 registrado para contraste en #131: `W7138911676` (Hulstijn), `W4404868183` (Weigand et al.), `W7241990778` (Oruç y Aßmann) y `W7134900205` (Grote). E-CARGO (`W4213032647`) sigue A por versión y no se usó como semilla. La identidad se cotejó con título, DOI, autor inicial y año en `citas-entrantes-r2-20261218/screening-batch-08.csv` antes de ejecutar.

Cada consulta usó `filter=cites:<ID>,to_publication_date:2026-12-12`, `per_page=100`, cursor inicial `*` y `select=id,doi,title,publication_year,authorships`. La clave viajó únicamente en el encabezado `Authorization: Bearer`; no se registró ni imprimió su valor. El capturador ejecuta solo una página por invocación y no guarda cursores opacos. Cada respuesta se guardó antes de cribarse.

| Semilla | HTTP | Total declarado | Filas devueltas | Resultado de recuperación |
|---|---:|---:|---:|---|
| W7138911676 | 200 | 0 | 0 | Cero real; no hay página adicional. |
| W4404868183 | 200 | 2 | 2 | Página completa; no hay página adicional. |
| W7241990778 | 200 | 0 | 0 | Cero real; no hay página adicional. |
| W7134900205 | 200 | 0 | 0 | Cero real; no hay página adicional. |
| **Total** | **4/4** | **2** | **2 pares / 2 IDs** | **Sin páginas pendientes en estas cuatro consultas.** |

Los resultados cero son respuestas HTTP 200 con `meta.count=0`, no errores. La consulta de Weigand declaró dos filas y devolvió ambas; no se recibió cursor de continuación. Esto concluye las respuestas de estas cuatro semillas, no las citas entrantes de toda la fase 1.

## Cribado y decisión de etapa 2

El único registro que avanzó desde etapa 1 P fue W7166826703. La identidad no aparece por ID o DOI normalizado en los lotes R1, R2 o las 22 celdas E-05 cotejadas. Se verificó la ficha primaria de ACL Anthology y se leyeron el resumen y las secciones 3, 3.1 y 7 del texto editorial. El artículo formaliza un conjunto de políticas allowlist/denylist en lenguaje natural y evalúa si chatbots organizacionales las cumplen. Su mecanismo concierne a evaluación de seguridad de LLM; no representa parties, identidad de una party, asignación o ejercicio de rol, ni participación. La decisión de etapa 2 es **E1 por alcance**; la etiqueta P de etapa 1 permanece preservada. La fuente editorial identifica el DOI `10.18653/v1/2026.acl-long.2139`, la edición ACL 2026 y licencia CC BY 4.0. [Registro y texto de ACL Anthology](https://aclanthology.org/2026.acl-long.2139/).

W7118111458 queda **E1 de etapa 1**: el título trata del impacto de investigación bibliotecológica sobre documentos de política y no indica modelado de parties, identidades, roles, relaciones o participación. No se leyó su resumen ni texto. No hubo inclusión formal.

| Etapa | Decisión | Apariciones | Obras/IDs | Tratamiento |
|---|---|---:|---:|---|
| Título/metadatos | P | 1 | 1 | W7166826703 avanza a texto. |
| Título/metadatos | E1 | 1 | 1 | W7118111458; motivo individual en `cribado-r3.csv`. |
| Texto completo | E1 | 1 | 1 | W7166826703; decisión motivada arriba. |
| Inclusión formal | — | 0 | 0 | Ninguna obra se incluye en el corpus. |

El resultado del pequeño conjunto de semillas es cero nuevas obras elegibles después de la etapa 2. No se declara saturación para el corpus: permanecen otras decisiones del conjunto de fase 1, y cualquier nueva obra elegible requeriría revisar sus citas entrantes antes de valorar una ronda completa sin altas.

## Artefactos y reproducción offline

- `datos/W<ID>-p1.json`: recibo saneado y filas bibliográficas permitidas por semilla. Incluye estado HTTP, fecha CDMX, total declarado, recuento, URL sin credenciales, parámetros, campos, hash del bloque de filas y bandera de continuación. No contiene el valor de la clave ni un cursor opaco.
- `cribado-r3.csv`: decisiones por fila de proveedor, motivo, etapa y estado de inclusión.
- `capturar_una_pagina.py`: consulta una sola página por ejecución, bloquea la sobrescritura y no paginación automática.
- `verificar_paquete.py`: valida offline las cuatro semillas, HTTP, totales, páginas, locators y decisiones.
- `SHA256SUMS`: huellas de los artefactos versionados.

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r3-20261220
(cd "$p" && sha256sum -c SHA256SUMS)
python3 -B "$p/verificar_paquete.py"
```

No se vuelven a consultar los proveedores para reproducir el cribado.

```mermaid
flowchart LR
  S[4 P de texto usadas como semillas] --> Q[4 consultas cites]
  Q --> Z[3 ceros reales]
  Q --> W[2 citantes de Weigand]
  W --> P[1 P titular]
  W --> E[1 E1 titular]
  P --> T[Texto completo de COMPASS]
  T --> X[E1 por alcance]
  X --> N[0 nuevas elegibles en esta tanda]
  N -. no demuestra .-> G[Saturación global de fase 1]
```
