# Cribado R6 por título: 1.467 identidades

Expediente reproducible de un corte ya capturado. Fuente `cruce-identidades-entrantes.csv`, blob Git `a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc`, SHA-256 `19b472aba718fd17760ee7ba91c3ed1fb3a295a4a38604ab1a6d4630323bb2a1`. La captura contiene ID OpenAlex, DOI cuando existe, título, autor y año; no contiene resumen ni texto completo.

## Conciliación y decisión provisional

- 1.467 identidades: 136 coincidencias históricas y 1.331 nuevas. Las 14 coincidencias adicionales con R1–R5 se conservan con su estado previo y no se suman como decisiones nuevas.
- Se conserva el conjunto original de 145 candidatas y sus 76 motivos/disposiciones iniciales en `propuestas-iniciales-145.csv`.
- Las 76 propuestas E1 iniciales fueron revisadas una por una contra su título exacto. Resultado revisado: 51 propuestas E1 de etapa 1 con objeto ajeno identificado en su propio título; 25 vuelven a P por ambigüedad estructural o porque el título no basta para justificar objeto ajeno. Las otras 69 candidatas ya estaban P: en las 145 candidatas hay 51 E1 y 94 P (69 originales + 25 revisadas). En el corte: 136 históricas preservadas, 51 E1 propuestas y 1.280 P; entre las 1.331 nuevas, 51 E1 y 1.280 P.
- W7204453864 / `10.5281/zenodo.21599370`, “Knowledge-Graph-gestützte … SHACL-validiertes Metamodell …”, queda P: el título identifica grafo de conocimiento, metamodelo validado por SHACL y recorrido de grafo; la señal formal hace insuficiente excluirlo solo por su uso educativo o por no coincidir con una expresión regular.

Las E1 son propuestas, no decisiones formales ni altas del piloto. Cada motivo revisado identifica el objeto ajeno expresamente mencionado en el título. Los casos con aplicación, sistema, asignación, ontología, identidad, persistencia, grafo, control o función de objeto insuficientemente delimitados se conservan como P. No se leyó resumen ni texto y no se infirió elegibilidad por citas.

## Archivos y reproducción

- `propuestas-iniciales-145.csv`: historial íntegro de las 145 propuestas y sus motivos originales.
- `revision-titular-76.csv`: revisión manual, por línea física, ID, DOI y título, de cada E1 inicial. No hay clasificación automática por regex.
- `cribado-1467.csv`: saldo consolidado de las 1.467 identidades.
- `coincidencias-adicionales-14.csv`: coincidencias exactas adicionales, sin decisión nueva.
- `fuente-cruce-a4.csv` y `cruce-ampliado-1467.csv`: insumos conservados.

Desde la raíz del repositorio, sin red:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222/verificar.py
(cd registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222 && sha256sum -c SHA256SUMS)
```

El verificador exige igualdad exacta de la lista de 145 candidatas y de las 76 revisiones con la fuente; coteja ID/DOI/título/línea física y objeto ajeno específico para cada E1. Incluye catorce controles negativos de sustitución/omisión/duplicación, cambio de categoría, sustitución de candidata, saldo de 25 frente a 94, E1 sin objeto específico y los casos compuestos `Knowledge-Graph`, `SHACL` y `Metamodell` de W7204453864.

## Límites

La captura conserva diez discontinuidades de cursor opaco reportadas antes; el expediente no certifica la continuidad de esos diez cursores ni vuelve a consultar proveedores. No declara cobertura completa, saturación o cierre de fase 1. No modifica `piloto.csv`; las 51 E1 y 1.280 P permanecen propuestas/pendientes.
