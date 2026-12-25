# E-05 · recibo entrante propio de W2903799494 · 25-12-2026

Consulta exacta dirigida al ID integrado W2903799494 (SRC-S-0095; DOI del registro `10.22024/UniKent/01.02.69133`), con fecha de corte E-05 `2026-12-12`. Se guardó una respuesta HTTP 200, terminal, con un resultado. No se hicieron consultas para otras identidades.

La respuesta identifica como obra citante W7220791789, “Collaborative conservation governance in multifunctional landscapes: a contextual analysis of two South African Biosphere Reserves in the Boland” (2024, tesis; DOI no informado por este registro). El ID objetivo aparece literalmente en `referenced_works`. La ubicación OpenAlex indica versión `submittedVersion` en el repositorio institucional Nelson Mandela University. No se abrió esa tesis: el recibo demuestra el vínculo del grafo de citas, no una revisión de su bibliografía completa ni elegibilidad para E-05.

| Consulta | HTTP | Filas | Estado | Bytes | SHA-256 de respuesta |
| --- | ---: | ---: | --- | ---: | --- |
| `cites:W2903799494,to_publication_date:2026-12-12`, `per-page=100`, cursor `*` | 200 | 1 | terminal, sin cursor siguiente | 8.839 | `582b3762018b628760569fd88dc1520cc715a74757d736280c47af660a26d300` |

El archivo se guardó a las 11:59:06 CDMX (UTC−06:00) del 25-12-2026. Se usó `Authorization: Bearer`; no se conserva ni muestra el valor de la clave. La captura conserva el cuerpo JSON y la consulta pública sin credenciales; los encabezados de respuesta no se archivaron. OpenAlex refleja internamente el filtro como `referenced_works:W2903799494`.

El recibo eleva el corte de cobertura de 157/164 a 158/164; seis IDs I quedan pendientes. No modifica selección, `piloto.csv`, fuentes ni el dictamen de SRC-S-0095. Las otras identidades P sin W exacto conservan estado no consultado; no se cuentan como ceros.

## Reproducción

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/recibo-w2903799494-20261225/verificar.py --repo .
python3 registro-investigacion/replicacion/fase-1-roles/recibo-w2903799494-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/recibo-w2903799494-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

El verificador exige una única semilla, página, fila y arista dirigidas exactas; comprueba ID citante, ID citado, terminalidad, metadatos, tamaño y huella del JSON. Sus controles negativos rechazan la sustitución de cualquiera de los dos IDs, omisión/duplicación, hash alterado y una falsa continuación. El recibo no adjudica la obra citante ni implica saturación.
