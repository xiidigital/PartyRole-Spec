# Instrumento citado y firma en una presentación EDGAR

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7824987393) · [control sintético de autoridad y acto, PR #173](https://github.com/xiidigital/PartyRole-Spec/pull/173).

## Unidad y localizadores

Caso público de SEC EDGAR: accession `0001104659-25-120704`. [Índice de la presentación](https://www.sec.gov/Archives/edgar/data/1918102/000110465925120704/0001104659-25-120704-index.htm) enumera Form 4 como secuencia 1 (`tm2531523-5_4seq1.xml`) y Exhibit 24 como secuencia 2 (`tm2531523d5_ex24.htm`). El [Form 4 XML, secuencia 1](https://www.sec.gov/Archives/edgar/data/1918102/000110465925120704/tm2531523-5_4seq1.xml) en `ownershipDocument/remarks` menciona Exhibit 24; `ownerSignature/signatureName` registra a Jon Gordon firmando como Attorney-in-Fact for Elizabeth Muller y `signatureDate` `2025-12-12`. El [Exhibit 24, secuencia 2](https://www.sec.gov/Archives/edgar/data/1918102/000110465925120704/tm2531523d5_ex24.htm), fechado `2025-12-11`, nombra a Gordon y Mark Schmitz como personas autorizadas para firmar/presentar Forms 3/4/5. En la secuencia 1 observada, Schmitz no aparece como firmante. `periodOfReport` `2025-12-09` es el periodo reportado, distinto de las fechas del instrumento y la firma.

La correspondencia verificable es accession + secuencia en el índice, y la mención “Exhibit 24” en el Form 4. No es un identificador universal de la asignación. Los bytes originales no se versionan; el manifiesto conserva hashes de las respuestas oficiales (cuerpo HTTP comprimido y entidad descomprimida por separado), URL y fecha de cotejo. Solo se versionan las afirmaciones mínimas necesarias; no direcciones, datos patrimoniales ni copias completas.

## Prueba y alcance

La reproducción utiliza datos mínimos transcritos manualmente de esos localizadores; el código no descarga ni extrae los originales. El control exige que la referencia del Form 4 resuelva a la secuencia 2 de tipo Exhibit 24. Al quitar la referencia, la firma permanece, pero deja de establecerse ese vínculo. Otro control muestra que estar nombrado como beneficiario del instrumento no basta para contar como firmante de este Form 4: Gordon aparece como ambos; Schmitz solo está en el instrumento.

Esto prueba el registro documental público de una firma vinculada textualmente a un instrumento nombrado; no prueba quién transmitió materialmente el formulario, revocación/irrevocabilidad, validez jurídica, autoridad legal efectiva fuera de lo que declara el documento, ni una identidad global de la asignación. Tampoco convierte la fecha de reporte en fecha del acto.

```mermaid
flowchart LR
  I["Índice EDGAR<br/>accession 0001104659-25-120704"] --> F["seq 1 · Form 4"]
  I --> E["seq 2 · Exhibit 24"]
  F -- "remarks: Exhibit 24" --> E
  E -- "nombra Gordon y Schmitz" --> A["Personas incluidas en instrumento"]
  F -- "ownerSignature · 12 dic 2025" --> G["Gordon firma por Muller"]
  A -. "ser beneficiario no equivale a firmante" .-> S["Schmitz no aparece como firmante del acto observado"]
  F -. "periodOfReport: 9 dic" .-> L["Fecha distinta; no fecha del poder ni de firma"]
```

## Reproducir

Desde la raíz del repositorio, con Python 3 estándar y sin red:

```sh
python3 registro-investigacion/replicacion/29-edgar-apoderado-firma/verificar.py > /tmp/edgar-run-1.json
cmp /tmp/edgar-run-1.json registro-investigacion/replicacion/29-edgar-apoderado-firma/resultado.json
python3 registro-investigacion/replicacion/29-edgar-apoderado-firma/verificar.py > /tmp/edgar-run-2.json
cmp /tmp/edgar-run-2.json registro-investigacion/replicacion/29-edgar-apoderado-firma/repeticion.json
cmp /tmp/edgar-run-1.json /tmp/edgar-run-2.json
sha256sum -c registro-investigacion/replicacion/29-edgar-apoderado-firma/SHA256SUMS
```
