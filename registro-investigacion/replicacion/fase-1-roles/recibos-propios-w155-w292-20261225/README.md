# E-05 · recibos propios W1551910683 y W2927031970 · 25-12-2026

## Alcance

Tras integrar #330 en `main` (`6be4bffb1749156d9ad641a1cd0a48e172cc0e7a`), se consultaron solamente los dos W exactos de las nuevas I que sí tienen identificador OpenAlex: W1551910683 (identidad histórica SRC-S-0808, DOI no informado en el registro) y W2927031970 (DOI 10.1016/j.eswa.2019.04.001). No se consultó ni asignó W a Müller. No se añadieron decisiones de selección y no se leyó el texto de ninguna obra citante.

## Resultado reproducible

Ambas consultas usaron el filtro exacto `cites:WID,to_publication_date:2026-12-12`, cursor inicial `*`, `per-page=100` y selección de ID, DOI, título, fecha/año, autorías, referencias, ubicaciones y tipo. Cada una terminó con HTTP 200 en una página, sin cursor siguiente. La cabecera de autorización usó la clave configurada; su valor no se guardó ni se mostró.

| W objetivo | Respuestas terminales | Resultados declarados y recibidos | Aristas dirigidas verificadas |
| --- | ---: | ---: | ---: |
| W1551910683 | 1 | 0 | 0 |
| W2927031970 | 1 | 49 | 49 |

Para las 49 aristas, cada resultado incluye literalmente `https://openalex.org/W2927031970` en `referenced_works`; los 49 IDs citantes son distintos. El cero de W1551910683 es terminal únicamente bajo ese filtro y corte de OpenAlex; no prueba ausencia universal de citas. Ninguna obra citante se promovió, excluyó o evaluó por elegibilidad.

## Cobertura y límites

El corte tras #330 era 160/169 recibos terminales. Estas dos consultas elevan el recuento a 162/169; quedan siete sin resolver. La tercera I, Müller, carece de W exacto y no fue consultada ni contada como cero. Los resultados de citas no modifican piloto, fuentes ni el saldo de decisiones: 621/2.346 definitivas y 1.725 pendientes.

Se conservan los dos JSON públicos, ledger, filas dirigidas, anclas de identidad, huellas, cursores y horas CDMX. No se guardaron encabezados HTTP, credenciales, fuentes privadas ni textos completos. El paquete distingue un recibo terminal sin resultados de una consulta no realizada o fallida.

## Verificación

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/recibos-propios-w155-w292-20261225/verificar.py --repo .
python3 registro-investigacion/replicacion/fase-1-roles/recibos-propios-w155-w292-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/recibos-propios-w155-w292-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

El verificador reconstruye cada arista desde el JSON y comprueba IDs, DOI objetivo, filtros del ledger y de
`meta.x_query.oqo.filter_rows`, corte, cursor, terminalidad, conteos, cobertura, prefijos y hashes. Sus 11
controles negativos rechazan sustitución de semilla/objetivo, origen, DOI, consulta, filtro de identidad
en la respuesta (incluso para el cero, con hashes y tamaños recalculados), hash, cursor, omisión,
duplicación y balance de cobertura.
