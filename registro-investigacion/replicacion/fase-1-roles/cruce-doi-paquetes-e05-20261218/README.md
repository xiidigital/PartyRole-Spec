# PR-12 · Cruce de DOI en dos paquetes E-05 integrados

[Seguimiento #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7852664853) · [Paquete conceptual #183](https://github.com/xiidigital/PartyRole-Spec/pull/183). Corte del árbol: `525fe2c770ea42ffb46386883edc3d9c81fa900b`. Fecha: 18 de diciembre de 2026 (Ciudad de México).

**Resultado.** Las 300 filas iniciales contienen 267 DOI informados y 263 DOI distintos. Las 600 filas de variantes conceptuales contienen 532 DOI informados y 349 DOI distintos. No aparece un DOI exacto común entre esos dos paquetes; su unión tiene **612 DOI distintos**, no 612 trabajos elegibles ni 612 obras cuya identidad bibliográfica se haya comprobado por todos los campos.

```mermaid
flowchart LR
  A["Lote inicial: 300 filas"] --> D["263 DOI distintos"]
  B["Variantes conceptuales: 600 filas"] --> E["349 DOI distintos"]
  D --> F["0 DOI comunes; 612 en la unión"]
  E --> F
  F -.-> G["No decide identidad sin DOI ni elegibilidad"]
```

El script verifica los cuatro blobs Git fijados y lee CSV con campos entrecomillados. Normaliza solo espacios, mayúsculas/minúsculas y el prefijo de URL DOI; omite valores vacíos. Las 101 filas sin DOI conservan su procedencia y quedan fuera del cruce. Un cruce vacío no descarta otras coincidencias por título, edición o ID ni demuestra saturación. No se altera la selección ni se consulta ningún proveedor.

## Control separado por ID de OpenAlex

OpenAlex tiene **200 IDs distintos en cada paquete y 0 IDs compartidos entre paquetes**. De las 101 filas que no traen DOI, las 101 sí traen un ID de OpenAlex en este corte: 33 filas con 33 IDs en el inicial y 68 filas con 34 IDs en las dos variantes conceptuales. Los 34 no se cuentan dos veces por aparecer en variantes distintas. Esto mide solapamiento exacto de IDs de un proveedor, no equivalencia de ediciones ni identidad de obra entre proveedores. El lanzador verifica también una mutación en memoria, después de comprobar los blobs de origen: sustituye un ID de la página 2 por uno del segundo paquete, exige detectar la única coincidencia y comprueba que no cambien los denominadores. La mutación no escribe ni se aplica al cruce de referencia.

## Reproducción sin red

Desde la raíz de una copia que contenga el commit de este paquete:

```sh
p=registro-investigacion/replicacion/fase-1-roles/cruce-doi-paquetes-e05-20261218
node "$p/verificar.mjs" > /tmp/cruce-e05.json
cmp /tmp/cruce-e05.json "$p/traza-esperada.json"
```

La comprobación inicial en memoria se complementó ejecutando el lanzador Node v24.24.0 dos veces, sin red, en una copia aislada con las rutas y los cuatro CSV exactos recuperados por blob desde GitHub. Ambas salidas coincidieron byte a byte con la traza: SHA-256 `c778284425cc87414c6d5b36d6329af55e54f37412bb71c958d59f80e63bccb3`. La mutación de ID detectó una única coincidencia y mantuvo los denominadores; al añadir un salto al CSV de prueba, el lanzador rechazó el blob antes del cruce. No se modificaron los insumos versionados ni se ejecutó en un checkout completo.
