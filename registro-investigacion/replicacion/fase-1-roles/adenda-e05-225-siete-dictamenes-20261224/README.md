# Adenda E-05: 225 cotejos y siete dictámenes

225 cotejos dirigidos; cinco I, dos E2 y 218 P conservadas. Los 61 pasajes son subconjunto de los 205 históricos, sin doble conteo. Base #273: 557 filas, 544 definitivas. Resultado: 564 filas, 551 definitivas de 2346, 114 I, 421 E1, 13 E2, 3 D, 13 A y 1795 pendientes. Fase 1 abierta. Sin nuevas consultas ni recibos de citas.

[Cinco I](01-fichas-inclusion.md) y [dos E2](02-dictamenes-e2.md). Cuatro matrices de 41 y dos matrices históricas de 30 y 31; motivos individuales P. `adenda-piloto.csv` y `adenda-fuentes.csv` son extensiones literales sin cabecera. Sólo SRC-S-0300 CC BY 4.0 se reproduce con atribución; el resto de PDFs privados no se distribuyen. [Resultado de prevalidación](resultado-prevalidacion.json). El expediente mantiene el contraste científico sin equiparar actor/rol a personería o mandato.

## Reproducción offline

Desde raíz del checkout con base local disponible:

```sh
D=registro-investigacion/replicacion/fase-1-roles/adenda-e05-225-siete-dictamenes-20261224
BASE=d9bbcdb6ff223133bad6ba8cf638d0eba3da54f7
T=$(mktemp -d)
git show "$BASE:registro-investigacion/piloto.csv" > "$T/piloto.csv"
git show "$BASE:02-bibliografia/fuentes.csv" > "$T/fuentes.csv"
python "$D/verificar.py" --repo . --matrix "$D/matriz-164-1.json" "$D/matriz-164-2.json" "$D/matriz-164-3.json" "$D/matriz-164-4.json" --matrix-pasaje30 "$D/matriz-pasaje30.json" --matrix-pasaje31 "$D/matriz-pasaje31.json" --adjudicacion-final registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/adjudicacion-final.csv --data "$D/datos.json" --base-pilot "$T/piloto.csv" --base-fuentes "$T/fuentes.csv" --base-pilot-blob 93e768816e1ce9537588b252c8760bf9b291aaaa --base-fuentes-blob a7d437fb6eea61fd208430f379870b5f0ee1aa1e --candidate-pilot registro-investigacion/piloto.csv --candidate-fuentes 02-bibliografia/fuentes.csv --adenda-piloto "$D/adenda-piloto.csv" --adenda-fuentes "$D/adenda-fuentes.csv" --public-pdf ref/pub/SRC-S-0300_delano-2025-rol-social-otorrinolaringologia.pdf
```

No realiza consultas ni escribe registros. Dos pases internos y cinco negativos, además de prefijos y PDF exactos. Se reprodujo el fallo de esquema DOI en el HEAD original; el comando anterior se ejecutó dos veces completas con el verificador corregido y los archivos exactos del HEAD, con salida idéntica y código 0. El DOI histórico de los pasajes se conserva y no se descarta el DOI primario de la matriz 164. Véase el resultado de verificación.
