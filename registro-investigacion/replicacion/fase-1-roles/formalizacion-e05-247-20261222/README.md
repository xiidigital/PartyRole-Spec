# Formalización del lote adjudicado E-05 de #247

Fecha: 2026-12-22. Rama de trabajo creada desde `main` en `bc05cc6923ed158e99926b29ee9fcccab87487d9`. Este paquete incorpora al instrumento `piloto.csv` únicamente las 210 identidades con dictamen adjudicado para formalización en la segunda lectura de #247. Las otras 697 identidades del corte —656 P y 41 D— permanecen fuera de esta alta y siguen pendientes; no se convierten en exclusiones definitivas por falta de texto.

## Saldo y alcance

| Decisión formal de este lote | Filas | Etapa 1 | Etapa 2 |
|---|---:|---|---|
| E1 | 188 | E1 | — |
| E2 | 6 | P | E2 |
| I | 16 | P | I |
| Total | 210 | 188 E1 / 22 P | 6 E2 / 16 I |

Las 210 filas representan 221 apariciones en la matriz de identidad; las apariciones no son citas. La decisión formal de I no cuenta por sí sola mecanismos independientes ni recibos de cita/semilla. El CSV conserva por identidad el dictamen y regla de adjudicación, la fuente y su localizador, el nivel de evidencia, versiones y huellas distinguiendo `sha256_archivo` de `sha256_resumen_utf8`, y el estado de copia/derechos disponible. No se añade ni publica PDF protegido ni copia privada.

## Identidad y conservación

La validación usa grupo de identidad exacta del corte fuente y compara ID de proveedor, DOI (cuando existe), título, cohorte, apariciones, decisión, localizador y metadatos de evidencia con `consolidado-907-propuestas-20261222/adjudicacion-final.csv`. No une por título. Se encontraron cero colisiones exactas de ID o DOI con las 108 filas del piloto base y cero duplicados exactos dentro de las 210 nuevas. Los seis registros sin DOI se mantienen identificados por su ID exacto de proveedor.

`piloto.csv` se genera partiendo del blob fijado en `main` (`bc05cc6…`), SHA-256 `fb942b2d36b1a078a9d2ba85a10047f328525f99ff97789bfe2ae1b5ae10099f`; el prefijo de 108 filas se preserva byte por byte y se añaden 210 registros. El prefijo formalizado de #247 suma 318 filas. Tras la integración posterior de #250, el archivo propuesto tiene 326: el prefijo de 318 se conserva byte por byte y se anexan ocho E1 de etapa 2 verificadas por el expediente de #250. No se reescriben las 108 decisiones históricas de #244, #246 y bloques previos.

## Reproducción

Desde la raíz del repositorio, con Python 3 y sin llamadas de red:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/formalizacion-e05-247-20261222/formalizar.py
python3 registro-investigacion/replicacion/fase-1-roles/formalizacion-e05-247-20261222/verificar_formalizacion.py --controles-negativos
(cd registro-investigacion/replicacion/fase-1-roles/formalizacion-e05-247-20261222 && sha256sum -c SHA256SUMS)
```

El primer comando reconstruye las 210 filas de #247 desde la adjudicación fijada, coteja el prefijo de 318 con el snapshot de #250 y conserva el sufijo posterior de ocho E1 etapa 2 para producir el piloto propuesto de 326 filas; el segundo comprueba fuente, identidad, conteos, etapas, evidencia, derechos, conservación del prefijo del piloto y congruencia de altas. Los negativos deben rechazar: cambio de categoría que simula inclusión injustificada, sustitución de ID, duplicación, omisión, DOI sustituido, apariciones incorrectas y sustitución de `sha256_resumen_utf8` por un hash hexadecimal plausible. Para repetición limpia se crea otro worktree en el mismo commit base y se ejecutan los tres comandos allí; el CSV formal y el piloto resultante deben coincidir por bytes.

La validación está acotada a la adjudicación ya versionada. No reabre búsquedas, no valida por título, no adjudica de nuevo P/D y no declara completa la selección, saturación ni el cierre de fase 1. El nuevo PR requiere revisión del head exacto. No autoriza fusión.
