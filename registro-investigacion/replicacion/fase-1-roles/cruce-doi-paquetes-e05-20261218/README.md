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

## Reproducción sin red

Desde la raíz de una copia que contenga el commit de este paquete:

```sh
p=registro-investigacion/replicacion/fase-1-roles/cruce-doi-paquetes-e05-20261218
node "$p/verificar.mjs" > /tmp/cruce-e05.json
cmp /tmp/cruce-e05.json "$p/traza-esperada.json"
```

El resultado esperado se obtuvo ejecutando dos veces la función de cruce sobre los textos recuperados por blob; ambas salidas coincidieron. En este cotejo no se ejecutó el lanzador Node que lee archivos, por lo que la comprobación de ese comando en un checkout queda para revisión.
