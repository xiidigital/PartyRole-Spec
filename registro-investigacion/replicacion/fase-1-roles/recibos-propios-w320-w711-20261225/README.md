# Recibos propios W3205241569 y W7115949444 · 25-12-2026

## Alcance

Tras integrar #332 en `main` (`2344b27ecc1fef6fa880806d3d183e95458b6aa2`), se consultaron exclusivamente los dos IDs OpenAlex exactos de las nuevas inclusiones de etapa 2. W3205241569 corresponde al registro SRC-0279, versión arXiv `2110.15390v1`; el DOI consignado identifica la edición relacionada, sin afirmar equivalencia de versión. W7115949444 corresponde a SRC-S-0772/SRC-0280, DOI `10.65643/nazariyat.11.2.m0257en`.

## Resultados

Cada consulta usó `cites:WID,to_publication_date:2026-12-12`, `per-page=100`, cursor inicial `*` y selección de identidad, DOI, título, fecha, autorías, referencias, ubicaciones y tipo. Ambas respuestas fueron HTTP 200 y terminales en una sola página. W3205241569 devolvió 48 resultados; los 48 tienen IDs citantes distintos y cada `referenced_works` contiene literalmente el W objetivo. W7115949444 devolvió un resultado; su `referenced_works` contiene el W objetivo. Se verificaron 49 aristas dirigidas en total; no se leyó ni se adjudicó ninguna obra citante.

El cero terminal no aparece en este lote. La terminalidad solo describe cada filtro y corte de OpenAlex, no ausencia universal de citas. No se guardaron encabezados de respuesta ni el valor de la credencial. Los cuerpos JSON, filtros, horas CDMX, tamaños y hashes están en `raw/` y `ledger.json`.

## Cobertura

Antes de integrar las dos I, el corte era 162/169. La integración amplió el denominador a 171: antes de estas consultas quedaba 162/171; las dos respuestas terminales elevan el recuento a 164/171. Quedan siete sin recibo terminal registrado. No se consultó ninguna otra identidad y no se infirieron ceros para IDs ausentes.

El corte de recibos de #332 conserva 676 filas y 171 I; el saldo integrado es 623 decisiones definitivas de 2.346 y 1.723 pendientes. Este paquete de recibos no cambia esos dictámenes. Un bloque E1 separado, documentado en `e05-e1-raw-24-20261225`, propone 24 nuevas decisiones de etapa 1 con preservación de las filas históricas.

## Verificación

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/recibos-propios-w320-w711-20261225/verificar.py --repo .
python3 registro-investigacion/replicacion/fase-1-roles/recibos-propios-w320-w711-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/recibos-propios-w320-w711-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

El verificador reconstruye las aristas desde las respuestas, comprueba el ID de destino literal, el filtro y corte en el ledger y en `meta.x_query.oqo.filter_rows`, la terminalidad, el mapeo W/DOI/edición, la identidad en el piloto base, los conteos, el manifiesto y los hashes. Los controles negativos son offline y no realizan solicitudes de red. No se publican textos completos ni material privado. La fase 1 sigue abierta.
