# Cribado por resumen R2, ordinales 1–30

**Seguimiento:** #131. **Fuente de datos:** PR #184, rama `pr-12-citas-entrantes-r2-20261218`, head `465404299015010c2c24b6c63ab327fb311614a5`. **Corte:** 18 de diciembre de 2026.

Registro aditivo de las primeras 30 obras por ordinal de `screening-batch-02.csv`; no modifica la exportación histórica. Preserva identificadores, DOI, título, autoría, fecha y posición de procedencia, junto con enlace, estado de resumen, paráfrasis de mecanismo/límite y decisión provisional. No incluye respuestas crudas, resumen completo, artículos ni PDFs.

## Resultado provisional

- Rango consecutivo: ordinales 1–30 de B2, fuera de B1.
- Resumen: 20 consultados en página editorial/institucional o repositorio de autor; cuatro localizados en copia cuya equivalencia editorial no se acreditó; seis sin resumen exacto verificable en esta comprobación acotada.
- Decisión: **P=21, A=6, E1=3**. P conserva pertinencia plausible o duda; A indica falta de resumen verificable, no irrelevancia; E1 se limita a mecanismos claramente de software/ecología. Inclusión formal: cero.
- Los resúmenes no son lectura completa ni inclusión final. No cambia E-05/E-06/E-08.

Los resúmenes de CERIF (14) y ensembles (13) sugieren mecanismos de relación temporal basada en roles y comportamiento dinámico en colaboración; requieren cotejo de texto. También se registraron contextos sXAI (2) y autoridad en teamwork humano–robot (16), sin equipararlos a cargos de parties. Boella (22) enlaza a la lectura existente en #134 y no se relee. Obras LKIF y UFO de IDs/DOIs distintos permanecen separadas.

E1: ordinal 8 (secuencias de llamadas de métodos en objetos de software), 24 (redes Bayesianas ecológicas) y 27 (features/aspects en líneas de software). Se usó el mecanismo de resumen, no la palabra del título. El libro sobre dataficación educativa (15) permanece P por duda; el resumen no basta para excluir. El ordinal 30 sigue P: menciona comunicación, confianza y consulta entre actores, sin formalizar asignación.

## Reproducción

Desde la raíz del repo:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b2-001-030/verify.py
(cd registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b2-001-030 && sha256sum -c SHA256SUMS)
```

El verificador coteja cada fila con el extracto `source-rows.jsonl` de la fuente fijada: ordinal, ID OpenAlex, DOI, semilla SRC, ID OpenAlex de la semilla y posición de origen. Incluye mutaciones negativas independientes para esos seis campos, además de comprobar rango, unicidad, estados y ausencia de inclusión adjudicada. No consulta internet ni altera el CSV.

El verificador localiza la exportación `screening-batch-02.csv` de #184 dentro del repositorio, calcula su hash de objeto Git y exige el blob fijado `b5f34d77cda6bc168dfb9415ef74b47d7548929c`. Después coteja cada fila con la fuente, no solo con constantes o con el extracto incluido: son 30/30 filas en los seis campos de procedencia. También verifica que `source-rows.jsonl` reproduce esos mismos seis campos. En la copia aislada de este PR, dos ejecuciones del verificador produjeron salidas idénticas; el control de huellas pasa. Se probaron mutaciones independientes de los seis campos por fila (180 rechazos en memoria) y una mutación de posición en una copia temporal del CSV, rechazada con código de salida 1. El archivo fuente se leyó sin modificarlo.

La salida versionada de las dos ejecuciones nuevas refleja el cotejo con el blob real de #184. `SHA256SUMS` se comprueba desde el directorio del paquete, como indican los comandos reproducibles. La fuente permanece fijada al head de #184 y no se cambia su estado ni su revisión.

```mermaid
flowchart LR
 R["R2 B2–B8: 394"] --> T["B2 ordinales 1–30"]
 T -->|plausible o duda| P["P: 21"]
 T -->|resumen no verificable| A["A: 6"]
 T -->|mecanismo ajeno al alcance| E["E1: 3"]
 P -. "no es inclusión" .-> F["Selección formal pendiente"]
 A -. "no es exclusión" .-> F
```

Fuentes representativas: [Springer sXAI](https://link.springer.com/book/10.1007/978-981-96-5290-7), [Inderscience CERIF](https://www.inderscience.com/info/inarticle.php?artid=59142), [Springer teamwork](https://link.springer.com/chapter/10.1007/978-3-032-40108-3_18), [ASCE AEC](https://ascelibrary.org/doi/abs/10.1061/%28ASCE%29CP.1943-5487.0000130). El paquete no completa el rastreo entrante ni demuestra saturación.
