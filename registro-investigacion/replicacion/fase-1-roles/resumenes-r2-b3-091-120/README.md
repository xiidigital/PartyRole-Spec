# R2 · cribado por resumen · ordinales 91–120

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184), head fuente `465404299015010c2c24b6c63ab327fb311614a5`. La fuente es `screening-batch-03.csv`, blob Git `e68a5b090d35e386323f92e6262194a6fd887164`, cuya cohorte incluye los ordinales 61–120. Este paquete toma solamente el segmento canónico **91–120** de esa cohorte.

## Alcance y resultado

- 30 obras, ordinales consecutivos 91–120, preservados en el orden del archivo fuente.
- 25 resúmenes o fichas editoriales/institucionales de la obra cotejados a nivel de resumen; 5 quedan pendientes de evidencia de contenido (97, 102, 108, 111 y 113).
- Estados de etapa 1 intactos: P=29, E1=1 (ordinal 93); inclusión formal: no decidida en las 30 filas.
- No se convierte un resumen en lectura completa ni en inclusión. No se cambian decisiones, exportaciones, E-05, E-06, E-08 ni el protocolo.
- Cuando un resumen permite una distinción técnica, el registro consigna el mecanismo y su límite: por ejemplo, patrones conceptuales (91), rol social en una institución de MAS (92), identidad/temporalidad de roles entre enfoques fundacionales (96), dependencias contextuales de roles (109), roles organizacionales propuestos con horizonte temporal (112) y roles relacionales OWL (118). Estas son capacidades o descripciones de modelos, no actos observados de una organización.
- Se conservan dos cautelas bibliográficas: la ficha de Twente normaliza la autoría de la obra RM-ODP de la fila 101 sin reescribir el CSV; el ordinal 113 mantiene una discrepancia de DOI (5106381 en la fila fuente frente a una ficha editorial localizada con 5106382). La fila 111 es otra obra distinta y permanece sin resumen cotejado.
- No se incluyeron PDF, manuscritos ni contenido sustancial. Los registros contienen solo paráfrasis breves y enlaces a fuentes primarias públicas; los cinco pendientes no se tratan como exclusiones.

`source-rows.jsonl` preserva exactamente los campos fuente de las 30 filas. `records.jsonl` añade URL, edición/nivel, resumen propio, mecanismo potencial y límites sin cambiar la decisión original. Las fuentes y versiones se identifican por fila. En las 90 filas anteriores de #193–#195 no se encontró coincidencia exacta por OpenAlex ID o DOI, y los rangos ordinales 1–90 no se solapan con este corte.

## Reproducir

`access_date` registra la fecha del [bloque de cotejo documentado](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7845898136) en los 25 registros revisados. No es la fecha de publicación ni una comprobación independiente de la hora por URL.

Desde una copia limpia de esta carpeta:

```sh
sha256sum -c SHA256SUMS
python3 verify_package.py
```

La validación es offline. Comprueba hashes, inventario, rango exacto, preservación campo por campo del origen, denominadores, estados, niveles y que ambas salidas versionadas coincidan byte a byte con la salida calculada. No consulta proveedores ni decide pertinencia automáticamente.

```mermaid
flowchart LR
  A["#184 · screening-batch-03.csv · filas fuente 61–120"] --> B["corte de este paquete: 91–120 · 30 obras"]
  B --> C["25 resúmenes/fichas cotejados"]
  B --> D["5 pendientes de evidencia de contenido"]
  C --> E["P=29 · E1=1 preservados"]
  D --> E
  E --> F["inclusión formal: 0 decididas"]
```

El siguiente segmento es 121–150, recortado por ordinal canónico; se debe volver a verificar su límite de archivo antes de nombrar sus fuentes. Este paquete no completa R2, no demuestra saturación ni cierra fase 1.


## Revalidación de procedencia y custodia (24-12-2026)

Se cotejan los 690 valores (23 campos × 30) con la captura congelada, sin discrepancias. Se verifica directamente el blob Git de #184 presente en el repositorio. Los hashes y trazas no reproducen el contenido de fichas externas. El ordinal 105 tiene PDF editorial y nota de atribución ya versionados fuera del paquete, en `ref/pub/DOI-10.4230_LIPIcs.SNAPL.2015.294_steimann.pdf`; el antecedente de revisión documenta SHA-256 y licencia CC BY 3.0. Las demás 24 fichas cotejadas carecen de custodia acreditada. El P1 de conservación sigue abierto; no se altera etapa 1 ni inclusión formal.
