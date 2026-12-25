# E-05 · dos recibos propios de #321 · 25-12-2026

## Alcance

Se consultaron únicamente las identidades OpenAlex **W111219300** (DOI `10.1007/978-3-642-40972-1_30`, fuente `SRC-0261`) y **W1594773397** (DOI `10.1007/978-3-319-11245-9_14`, fuente `SRC-0262`), ambas I etapa 2 integradas por #321. La consulta fue pública y no autenticada; no se usó una clave del titular ni se consultó ninguna otra identidad.

Se usó el mismo filtro y corte que el expediente #321: `cites:<ID>,to_publication_date:2026-12-12`, `per_page=100`, cursor inicial `*`, campos `id,doi,title,publication_year,authorships`. Ambas respuestas fueron HTTP 200, con una sola página terminal: W111219300 devolvió 3/3 y W1594773397 devolvió 13/13; no hubo cursor siguiente. Las respuestas crudas exactas, URL sin credenciales, horas CDMX, tamaños y SHA-256 están en `ledger.json`.

## Resultado

Las respuestas contienen **16 pares dirigidos** y **16 IDs citantes distintos**; no se repite ningún ID citante entre las dos listas. El archivo `pares-entrantes.csv` conserva cada par y los metadatos que devolvió el índice. Una cita indexada no acredita que la referencia aparezca en la bibliografía impresa ni determina la elegibilidad de la obra citante.

El corte de #321 tenía 151/154 recibos terminales, con ECGI, W111219300 y W1594773397 pendientes. Estas dos respuestas elevan la proyección a **153/154**, y queda ECGI como pendiente. No se modificó `piloto.csv`; este paquete solo documenta recibos. No se declara agotamiento ni saturación.

## Reproducción

```bash
python registro-investigacion/replicacion/fase-1-roles/recibos-111219300-1594773397-20261225/verificar.py --repo .
python registro-investigacion/replicacion/fase-1-roles/recibos-111219300-1594773397-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/recibos-111219300-1594773397-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

El verificador coteja IDs/DOI/SRC contra el piloto y catálogo ya integrados, cada JSON bruto contra el ledger y el manifiesto, el terminal/cuenta exacta y el conjunto de pares reconstruido desde las respuestas. Sus controles negativos cambian el destino de una cita, omiten un par o duplican un par.
