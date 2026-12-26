# Conciliación por identidad del saldo histórico de Fase 1

Corte exacto: [#376, `5a6b06234ae5295d138d98449c507531161d44f2`](https://github.com/xiidigital/PartyRole-Spec/commit/5a6b06234ae5295d138d98449c507531161d44f2).

Se parte del saldo histórico de **1.749** claves (2.346 − 597). Se retiran de ese saldo 96 mediante enlace con una fila definitiva en piloto: 90 literales, cuatro por W exacto y dos por DOI exacto del inventario. Las 96 filas enlazadas son distintas entre sí (61 I, 25 E1, 10 E2), no son nuevas decisiones de este expediente. El saldo restante es **1.653** (693/2.346 = 29,54 % definitivas). No se modifica el piloto, catálogo, cobertura ni saturación.

| Categoría documental histórica | Saldo |
|---|---:|
| MATRIZ | 814 |
| NO_ASIGNABLE | 306 |
| ADMIN | 322 |
| OTRAS | 152 |
| ASIGNABLE_SIN_MATRIZ | 48 |
| A | 11 |
| Total | 1.653 |

## Archivos y lectura

- `saldo-1653.csv`: una fila por identidad residual; incluye registro CSV de origen, filas del piloto (11 con A; 1.642 sin fila definitiva), disposición histórica (1.653), categoría semántica histórica (1.407), inventario (1.642) y cierre de gestión cuando existe (385, sin duplicación entre 322 + 56 + 7).
- `conciliacion-96.csv`: claves retiradas del saldo histórico y enlace exacto con piloto. Los cuatro W y dos DOI no se introducen por coincidencia de título. Las categorías históricas se mantienen para permitir comparación con el corte anterior.
- `manifest.json`: fuentes y blob Git exactos del corte, tamaño por registros, conteos y reglas.
- `verificar.py`: desde un checkout del repositorio, ejecutar `python3 registro-investigacion/replicacion/fase-1-roles/conciliacion-saldo1653-20261226/verificar.py` desde la raíz. Lee los blobs históricos exactos con Git (no consulta red, no escribe), reconstruye los dos CSV y comprueba coincidencia íntegra.

`registro_*` es el número ordinal de registro CSV contando la cabecera como 1, no una línea física si contiene saltos de línea. Campo vacío indica que no se encontró esa fila directa, no que el documento no exista. No implica ni autoriza equivalencia editorial. Para las acciones administrativas, el límite de cierre de ruta prevalece sobre cualquier antigua sugerencia de nueva consulta; no reconsultar la misma ruta sin evidencia exacta nueva. La acción heredada como siguiente acción documental no es un permiso de recolección ni una decisión científica: depende de la existencia de pruebas legítimas, respeta cierres y conserva la incertidumbre.

**Límites:** 246 no tienen fila semántica directa; todas sí tienen disposición histórica. El destino de cada clave sigue siendo pendiente de decisión formal, con A separado. Las 385 gestiones cerradas pertenecen al saldo, no son 385 exclusiones. Que el saldo tenga una traza referenciada no acredita que contenga evidencia suficiente para un dictamen, ni demuestra saturación. Se mantienen abiertos la selección E-05 y el seguimiento de referencias/citas. No convertir el porcentaje del universo fijo en porcentaje de cumplimiento de Fase 1.
