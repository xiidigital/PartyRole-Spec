# E-05 · dos textos R6 y una versión retenida en P

Este expediente propone dos inclusiones parciales de etapa 2 sobre la base integrada `9f586410061c27a727b1a25dc70cf8eea3509f52`. W4283322020 y W4414847913 permanecen P en etapa 1; el alcance de sus mecanismos se sustenta en las manifestaciones versionadas descritas abajo. W4398796342 se conserva P/P porque no se pudo fijar la versión de la copia inspeccionada. El seguimiento existente es [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), coordinado en [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).

## Decisiones propuestas

| Identidad histórica | Obra y edición cotejada | Evidencia y mecanismo | Alcance y límite |
| --- | --- | --- | --- |
| W4283322020 | Daniel Swoboda, Till Hofmann, Tarik Viehmann y Gerhard Lakemeyer, “Towards Using Promises for Multi-Agent Cooperation in Goal Reasoning”, preprint arXiv v1, 20-06-2022; DOI 10.48550/arXiv.2206.09864. | §5, PDF pp. 6–7: def. 2 formaliza una promesa como literal y tiempo global; el agente promitente la emite al despachar una meta y el agente receptor puede usarla al evaluar una precondición. | I parcial como mecanismo temporal de compromiso y coordinación entre agentes. La tupla formal no contiene por sí sola identificadores de promisor/receptor; no prueba identidad persistente, tipo de rol, mandato ni autoridad. El PDF privado no se redistribuye. |
| W4398796342 | Eduardo da C. Ramos, Maria Luiza M. Campos y Fernanda Baião, “ABI Approach: Automatic Bias Identification in Decision-Making Under Risk based in an Ontology of Behavioral Economics”; DOI 10.48550/arXiv.2405.14067. | Se inspeccionó una copia de 33 páginas, pero no indica un número `vN`; tampoco hay una huella previa comprobable para fijar esa manifestación. | Se conserva P/P. No se infiere `v1` por fecha o extensión, no se asigna SRC y no se repite la descarga. La lectura previa no se usa para formalizar una decisión reproducible. |
| W4414847913 | Giorgio Audrito, Roberto Casadei, Ferruccio Damiani, Gianluca Torta y Mirko Viroli, “Programming Distributed Collective Processes in the eXchange Calculus”, *Logical Methods in Computer Science* 21(4), 2025, pp. 3:1–3:41; DOI 10.46298/lmcs-21(4:3)2025. Versión publicada. | §4.3, PDF pp. 18–19 (impresas 3:18–3:19), define el dominio e identidad de un proceso colectivo distribuido y su lógica para incorporar o retirar nodos. §6.2.1, PDF pp. 30–31 (impresas 3:30–3:31), modela equipos/ensembles, reclutamiento y participación simultánea de un dispositivo en varios equipos. | I parcial por mecanismos inspeccionables de pertenencia contextual, expansión/terminación y participación múltiple. La unidad es un colectivo computacional de dispositivos; no equivale a una parte jurídica ni acredita mandato, facultad o autoridad. El original lleva CC BY 4.0 expreso en el PDF y se conserva sin cambios en `ref/pub/SRC-0311_audrito-collective-processes-2025.pdf`. |

Las tres identidades aparecen una sola vez en el saldo histórico como `MATRIZ / SIN_FILA_DEFINITIVA / P_PENDIENTE` y no tienen fila previa en `piloto.csv` ni DOI previo en `fuentes.csv`. Solo W4283322020 y W4414847913 se agregan al delta. W4398796342 permanece pendiente por identificación de versión. Ninguna fila se marca E1 o E2. No se agrega texto privado al repositorio.

## Procedencia reproducible

La identidad y el resumen exactos ya archivados en la campaña R6 se cotejan en `campana-metadata-e05-pd-1969-local-20261223`:

| W | Ledger de transporte | Archivo raw y JSONPath de identidad |
| --- | --- | --- |
| W4283322020 | `response-ledger.csv:1163`; `transport-membership.csv:1164` | `responses/raw/OPENALEX-ID-09.json`, `$.results[?(@.id=="https://openalex.org/W4283322020")]` |
| W4398796342 | `response-ledger.csv:1281`; `transport-membership.csv:1282` | `responses/raw/OPENALEX-ID-10.json`, `$.results[?(@.id=="https://openalex.org/W4398796342")]` |
| W4414847913 | `response-ledger.csv:1382`; `transport-membership.csv:1383` | `responses/raw/OPENALEX-ID-11.json`, `$.results[?(@.id=="https://openalex.org/W4414847913")]` |

Los pasajes de texto completo de los dos candidatos se localizaron en las manifestaciones indicadas arriba. W428 se examinó en una copia de investigación privada que no se incorpora. La copia de W439 no permite fijar versión; sus localizadores se registran solo como antecedente, no como evidencia para promover el registro. Para W441, la copia de la versión publicada se verificó con el manifiesto de custodia que acompañaba el archivo: 1.080.409 bytes, SHA-256 `965a06381359953f9a5c959012086883a978d7951635830eec1dfc5a789801ff`; su licencia CC BY 4.0 está declarada en el artículo. El PDF se incorpora sin modificación y la referencia bibliográfica conserva la atribución.

## Reproducción y conteos

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-textos-r6-participacion-20261226/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-textos-r6-participacion-20261226/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-textos-r6-participacion-20261226/SHA256SUMS
git diff --check
```

El constructor preserva byte por byte los prefijos de `piloto.csv`, `fuentes.csv` y `referencias.bib`; solo acepta la base declarada o este candidato exacto. El verificador concilia las tres identidades R6, formaliza dos, mantiene W439 en P/P, y comprueba DOI, raw R6, estados de origen, localizadores, licencia y hash del único original publicado, además de catorce controles negativos sobre omisión, duplicación, sustitución, prefijo, categoría, DOI, bibliografía, corrupción del PDF y promoción/alta accidental de W439 sin versión fijada.

| Métrica | Base integrada | Propuesta si se integra |
| --- | ---: | ---: |
| `piloto.csv` | 725 filas | 727 filas |
| `fuentes.csv` | 293 filas | 295 filas |
| Inclusiones etapa 2 (`I`) | 195 | 197 |
| E2 | 17 | 17 |
| Cohorte histórica definitiva | 673 / 2.346 | 675 / 2.346 |
| Pendientes históricos | 1.673 | 1.671 |
| Recibos propios en el corte base | 176 / 195 | sin consulta nueva en este bloque |

Los dos aumentos son una propuesta y no se cuentan como integrados hasta revisión e incorporación. La fase 1 permanece abierta; este bloque no demuestra saturación ni cierre.
