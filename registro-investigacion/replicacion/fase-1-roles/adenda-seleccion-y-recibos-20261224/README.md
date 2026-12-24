# Adenda de selección E-05 y recibos · 24 de diciembre de 2026

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Cotejo de alcance](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8015412314) · [Cotejo textual](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8019663622) · [Custodia y localizadores](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8020637738). Base: `85da858aa6b230a8967a14ed66f3b49d49360d0b`, que integra #265 y #221.

## Selección

Reconstruí el corte de 192 P a partir de las capturas versionadas: resumen asignable, sin solapamiento con las 320 propuestas anteriores ni con el piloto, categorías de aplicación técnica (130), modelado de dominio (52), aplicación de dominio (7) y campo político-electoral (3). Son 13 JSON exactos; [dictámenes](dictamenes.csv) conserva ID, DOI, título, localizador físico y huellas, con 5 E1 por objeto explícito y 187 P. Los motivos P conservan la evaluación individualizada versionada; no representan exclusiones nuevas. Se perdieron las copias temporales del paquete anterior al reinicio de la nube: la matriz y sus razones se reconstruyeron desde el archivo publicado y el comentario de conciliación. No afirmo identidad byte a byte con el archivo previo de SHA-256 `57332ca1b5a1835d136d7833c01ae45dbabb8907c6c125ef1aa8342ab73a7992`.

De las seis [prioridades cotejadas](seis-prioridades.csv), AMOD v1 se incluye en etapa 2 (SRC-0189), con P histórico de etapa 1. JaCaMo+, OBAA++, Erriquez permanecen P, sin reintentos de los 503; Sahel permanece P contextual; Kim/Zolotoy-Kim tiene DOI y resumen exactos de R6, pero falta texto completo y edición primaria. Las huellas de las dos copias se registraron al cotejo anterior; el entorno temporal se perdió y no están actualmente disponibles. No se afirman custodias ni nuevas validaciones físicas; no se redistribuyen ni se descargan de nuevo. No se incorporan binarios.

## Recibos y balance

Las 30 semillas históricas y 43 recibos R6 cubren 73 inclusiones. Las 10 inclusiones restantes aparecen como citantes en capturas R6; no tienen recibo propio. [Localizadores exactos](recibos-incidentales.csv) fija ID, DOI, semilla, página, ordinal y huella. No se realizaron consultas nuevas ni se demuestra saturación.

| Instrumento | Main base | Adenda |
|---|---:|---:|
| Filas | 511 | 517 |
| I | 82 | 83 |
| E1 | 406 | 411 |
| E2 | 7 | 7 |
| D formal | 3 | 3 |
| A | 13 | 13 |
| Definitivas / 2.346 | 498 | 504 |
| Pendientes | 1.848 | 1.842 |
| Recibos propios | 73/82 | 73/83 |

```mermaid
flowchart LR
 A["192 P: evidencia exacta"] --> B["5 E1"]
 A --> C["187 P preservadas"]
 D["6 textos prioritarios"] --> E["1 I etapa 2: AMOD v1"]
 D --> F["5 P preservadas"]
 B --> G["Piloto candidato: 517"]
 E --> G
 G --> H["73 recibos propios; 10 incidentales"]
```

## Reproducción

`python registro-investigacion/replicacion/fase-1-roles/adenda-seleccion-y-recibos-20261224/verificar.py` verifica los JSON archivados, las huellas de resumen, el prefijo de 511 filas, los 192 dictámenes, la adenda de 6 decisiones y las aristas incidentales, recalculando la huella canónica de la página R6 a partir de sus resultados. Los cinco controles negativos se reproducen con `python registro-investigacion/replicacion/fase-1-roles/adenda-seleccion-y-recibos-20261224/probar_negativos.py` en checkout aislado; restauran los bytes originales. El modo normal es solo lectura; no usa red ni copia física del PDF. [Resultado](resultado-verificacion.json). El modo `--build` debe ejecutarse únicamente en checkout aislado con el corte base exacto; no se recomienda ejecutarlo sobre un piloto posterior. Fase 1 abierta.
