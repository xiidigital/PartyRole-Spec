# E-05 · Vínculos documentales de las 69 inclusiones sin vínculo maestro exacto

Base: `70e2433fe151035ccb880a4fec028c3eb882cd8d` (#290 integrado). Corte documental archivado: `a036045cab1782ec3911da692e2622310029a046`. Esta adenda no modifica piloto, fuentes, selección ni corpus. Reutiliza el universo de 122 I de #290; conserva **53 vínculos maestro exactos** y audita las **69 filas restantes** en el mismo orden, no 69 fuentes nuevas.

## Resultados

- 69/69 tienen un registro histórico que documenta identidad y cotejo textual; la evidencia es una acta, ficha o expediente de selección previo. Esto no acredita disponibilidad actual de cada documento ni relación nueva con el catálogo.
- **51** actas de lectura histórica, **16** grupos instrumentales SRC-S enlazados exactamente por ID de piloto, DOI cuando existe y registro formal de adjudicación I de #247, y **2** fichas públicas preservadas. SRC-S es un grupo instrumental de selección, no una fila del maestro `fuentes.csv`. Las dos fichas públicas tampoco son altas de catálogo: Hulstijn W7138911676 tiene ficha histórica SRC-0191, distinta de SRC-0182/Grossi; Toyoshima W3204449497 tiene ficha W, distinta de SRC-0012/otra edición y de SRC-0003. Se conserva un alias histórico explícito W1529717444→W2399729479 como una sola identidad.
- 0/69 enlaces exactos actuales al maestro por ID, W, DOI, grupo o título normalizado; no se propone fusión por similitud de títulos, DOI de otras manifestaciones ni genealogía.
- Indicadores exclusivos de custodia: 3 copias o derivados públicos versionados (incluido SRC-S-0217 CC BY); 4 custodias privadas históricas no revalidadas; 4 copias íntegras históricas no revalidadas; 6 huellas históricas no revalidadas; 7 casos sin copia conservada según expediente; 44 lecturas históricas sin binario actual acreditado; y 1 impedimento específico de conservación de captura HTML histórica. No equivale a una verificación actual de disponibilidad ni a 69 intentos nuevos. Las reservas de edición y derechos se mantienen.

[Registro individual](matriz-vinculos-69.json) y [anclas](anclas.json). No se extrae contenido operacional ni se republica copia privada. El siguiente paso es revisar cada enlace documentario antes de decidir una eventual alta o vinculación real al maestro, sin duplicar obras y sin considerar saldada la fase.

## Reproducción offline

Desde una copia del repositorio con los commits de los cortes disponibles, ejecutar:

```sh
D=registro-investigacion/replicacion/fase-1-roles/adenda-vinculos-documentales-69I-20261224
python "$D/verificar.py" --repo . --expediente "$D"
python "$D/probar-negativos.py" --repo . --expediente "$D"
```

El verificador usa `git show ref:path` para las anclas históricas; comprueba hashes Git, el subconjunto exacto de 69/122, identidad por fila, los 16 grupos SRC-S en las dos matrices de adjudicación, identidad por literal en todas las celdas de las 217 fuentes, títulos normalizados y prefijos de los seguimientos. Los diez comentarios de #131 están individualmente anclados por ID, última modificación y SHA-256 del cuerpo UTF-8 comprobado al preparar esta adenda. Sin copia de los comentarios, el CLI comprueba la referencia estructural y lo señala; con una captura JSON de las respuestas existentes (lista con campos id, url, updated_at y body) se puede añadir `--comentarios archivo.json` y contrastar físicamente los hashes y W por comentario. No se incorpora el cuerpo ni se consulta red desde el verificador. Una réplica local sin historia puede proporcionar `--replica` (rutas del repositorio y, para refs históricas que no son el corte documental, subruta by-ref/ref/path), `--lista` con la matriz exacta de 122, y `--candidato` con los tres seguimientos añadidos. Las pruebas verifican trazabilidad y consistencia; no reproducen los cotejos conceptuales ni prueban disponibilidad, equivalencia binaria o elegibilidad.

Los criterios y conteos de #290 permanecen: 121/122 recibos terminales por W; 119/122 ediciones inequívocas; 0 revisión saliente exhaustiva; 561 definitivas globales con 122 I; 557 definitivas históricas y 1789 pendientes. No sumar este instrumento como nueva adjudicación, nuevo acceso, cierre de texto ni prueba de saturación.
