# R6 · formalización de 51 E1 y consulta dirigida de 13 IDs

Corte: 2026-12-23. Paquete local preparado sobre el árbol de #251, integrado en `main` mediante squash `7fc5126b2cb8f7c900c5b690cd2dafafbf678a50`. Se actualizará a la base vigente antes de abrir un único PR de avance. El PR nuevo no se fusionará sin autorización específica. Este trabajo no cierra fase 1 ni acredita saturación.

## Decisiones de etapa 1

Las 51 filas de `formalizacion-e1-etapa1-51.csv` se proponen E1 solo porque el título exacto identifica explícitamente un objeto fuera del alcance. Cada fila conserva ID OpenAlex, DOI cuando existe, título, motivo específico y línea física; `verificar.py` vuelve a cotejar la fila contra la revisión titular y captura versionadas. No se atribuye contenido no leído a las 1.331 capturas R6.

El snapshot propio `piloto-propuesto-377.csv` conserva las 326 filas históricas como prefijo byte por byte y añade 51 E1: 377 filas. Las 73 I históricas permanecen sin cambio. El instrumento compartido puede contener lotes posteriores: el verificador solo exige que empiece con este snapshot exacto, sin imponer un total global. Ningún script de este paquete escribe `registro-investigacion/piloto.csv`. R6 queda en 51 E1 y 1.280 P; de #247, ocho E1 de etapa 2 ya formalizadas por #250 dejan 689 P/D. El cruce exacto R6-P / #247-PD residual es cero. Las 13 A del piloto permanecen fuera de esos denominadores. No se suman universos solapados.

## Consultas dirigidas autorizadas

Se hicieron una sola vez trece GET por los IDs OpenAlex exactos enumerados en `consulta-dirigida-futura-13.csv`. La autorización no incluyó otros IDs, búsquedas temáticas, citas ni Scopus. `consultas-dirigidas-openalex-13-20261223/` conserva las respuestas JSON crudas, captura tabular, ledger, manifiesto y dictámenes. Se registraron fecha y hora America/Mexico_City, HTTP, identidad/DOI, cero reintentos, hash SHA-256 de cada respuesta y hash SHA-256 UTF-8 de cada resumen reconstruido. Se comprobó presencia de la variable API, sin almacenar ni imprimir su valor.

Resultado: 13/13 HTTP 200, ID de respuesta exacto en las 13, DOI concordante cuando el registro declara DOI, siete resúmenes y seis respuestas sin resumen. Las trece permanecen P. Los siete resúmenes describen mecanismos que merecen lectura de texto (organización contractual por compromisos; evolución y asignación de roles; autoridad/competencia/acceso; coordinación organizativa; adopción dinámica de roles; estructuras normativas con derechos/deberes; transiciones de organizaciones por capacidades). Un resumen no reemplaza cotejo de edición, texto y localizador, por lo que ninguno se formaliza E1 o I aquí. Los seis sin resumen siguen P por texto/resumen insuficiente; no se reintentó ningún acceso.

## Evidencia contextual y límites

`prioridades-20.csv` preserva 20 casos focales. Cinco comparadores permanecen P contextual: SRC-S-0672, 0687, 0707, 0774 y 0779. La identidad de eventos/sortales no establece por sí sola identidad de parte, asignación, autoridad o mandato. SRC-S-0704 y 0894 siguen con impedimentos documentales sin reintento. No se modificaron dictámenes históricos de esos casos.

Colas separadas: 1.280 P de R6; 689 P/D de #247; 13 A del piloto. La consulta de 13 IDs no reduce ninguna de ellas. Diez discontinuidades de cursor opaco siguen sin cadena de continuidad verificable. No se afirma cobertura exhaustiva, saturación ni cierre.

## Reproducción

Desde este directorio, en el checkout sparse:

```sh
python construir.py
python verificar.py
sha256sum -c SHA256SUMS
```

`construir.py` reconstruye el archivo propio `piloto-propuesto-377.csv` desde el snapshot histórico y el lote de 51; no escribe el instrumento compartido. Si el snapshot existe, exige coincidencia byte por byte antes de continuar. Calcula el saldo de las 13 consultas ya conservadas sin volver a contactar servicios. `verificar.py` exige el conjunto exacto de 51 E1 y 13 respuestas; coteja identidad, DOI, título, HTTP, resúmenes, hashes, etapas, líneas físicas, conteos, snapshot, prefijo del piloto compartido y no duplicados. Incluye controles negativos para sustitución de IDs/DOI/hash de resumen, promoción E1 de una respuesta-resumen, cambio de etapa, omisión/duplicación, línea desplazada, pérdida/sustitución/truncado del prefijo y sufijo, y duplicación del sufijo. `SHA256SUMS` incluye archivos raíz del paquete y artefactos de las 13 consultas.

### Secuencia histórica no destructiva

La reproducción antigua de #247 escribe su propio `formalizacion-e05-247-20261222/piloto-propuesto-326.csv`, no `registro-investigacion/piloto.csv`; conserva 108 + 210 + 8 filas. Este paquete #252 escribe su snapshot propio de 377. El instrumento compartido vigente debe conservar ambos segmentos como prefijo, pero puede incluir lotes revisados posteriores; hoy contiene 379 filas. Ejecutar los generadores en cualquier orden no modifica el instrumento compartido.

En un worktree sparse limpio, incluya los paquetes #247, #252 y #253; `consolidado-907-propuestas-20261222/`, `cribado-r6-local-20261222/`, `salientes-43-nuevas-20261222/`, `02-bibliografia/`, `incidencias/indice.md`, `piloto.csv`, `STATUS.md` y `registro-investigacion/bitacora-sesiones.md`. Ejecute desde la raíz:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/formalizacion-r6-51-e1-etapa1-20261223/verificar-secuencia.py
```

El verificador corre dos ciclos en orden histórico #247→#252 y dos en orden inverso #252→#247; tras cada generador ejecuta su verificador y comprueba que los bytes del instrumento compartido no cambien. Incluye negativos de pérdida del prefijo de 326, truncado/duplicación/sustitución del sufijo de 51, sustitución de ID, prefijo compartido inválido y extensión posterior legítima. Los verificadores individuales también rechazan truncado/sustitución de las 210 formalizaciones o las ocho filas históricas. Los snapshots distintos quedan en sus carpetas y sus respectivos manifiestos.
