# Recibos propios dirigidos de los W de #338

Esta captura usa solo los 12 W exactos asociados a las nuevas inclusiones de #338, el filtro `cites:WID,to_publication_date:2026-12-12`, cursor inicial `*`, `per-page=100` y campos de identidad, fecha, DOI, ubicación y `referenced_works`. La clave se leyó desde `OPENALEX_API_KEY` y viajó solo en `Authorization: Bearer`; no se escribió en URL, logs ni archivos. No se consultaron los tres SRC sin W exacto.

## Resultado

- 11 de los 12 W tienen respuesta HTTP 200 terminal archivada; las páginas completas contienen 26 pares exactos citante→W destino. Los ceros son terminales solo para el filtro y corte indicados.
- La primera solicitud, para W4381888725, se intentó antes de crear el subdirectorio de respuesta. El guardado falló y no se conservaron ni estado ni cuerpo. No se repitió. No se cuenta como terminal ni como cero.
- Las respuestas archivadas validan el destino exacto dentro de `referenced_works`; no se cribaron ni adjudicaron las obras citantes.
- Partiendo de la cobertura confirmada de 164/193 en #131/8084858774, el corte reproducible queda en 175/193 terminales, con 18 pendientes. La respuesta perdida permanece desconocida y no se acredita.

El ledger registra por página fecha/hora UTC y CDMX, solicitud sin secreto, cursor, HTTP, tamaño, huella, número de filas y aristas exactas. `manifest.json` resume terminales; `SHA256SUMS` permite revisar todas las respuestas. `verificar_recibos.py` vuelve a comprobar las respuestas sin red. `consultar_exactos.py` se detiene si el destino ya contiene evidencia y no reintenta errores.

## Reproducción

Verificación offline:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-relectura-0879-0799-0858-20261225/recibos-w338/verificar_recibos.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-relectura-0879-0799-0858-20261225/recibos-w338/SHA256SUMS
```

No volver a ejecutar la captura para rehacer el primer recibo perdido; queda pendiente hasta que exista autorización/evidencia que permita una nueva consulta específica.
