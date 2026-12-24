# Vínculo EDGAR entre poder y firma registrada

PR-10 / [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7824987393) · antecedente metodológico [#173](https://github.com/xiidigital/PartyRole-Spec/pull/173) · cotejo previo [#174](https://github.com/xiidigital/PartyRole-Spec/pull/174).

## Fuentes primarias y comprobación

Se cotejaron en línea las URL oficiales de SEC EDGAR: [índice del accession](https://www.sec.gov/Archives/edgar/data/1918102/000110465925120704/0001104659-25-120704-index.htm), [Form 4 secuencia 1](https://www.sec.gov/Archives/edgar/data/1918102/000110465925120704/tm2531523-5_4seq1.xml) y [Exhibit 24 secuencia 2](https://www.sec.gov/Archives/edgar/data/1918102/000110465925120704/tm2531523d5_ex24.htm), accession `0001104659-25-120704`. El índice enumera seq1 como documento de ownership tipo Form 4 y seq2 como EXHIBIT 24. En Form 4, `ownershipDocument/remarks` dice “Exhibit 24”; `ownerSignature` registra `/s/ Jon Gordon, as Attorney-in-Fact for Elizabeth Muller`, fecha `2025-12-12`. Exhibit 24 tiene fecha `2025-12-11` y nombra a Gordon y Mark Schmitz. En ese Form 4 observado, Schmitz no figura como firmante. El periodo de reporte `2025-12-09` es distinto.

Los hashes en `evidencia-minima.json` distinguen el cuerpo HTTP recibido con `Content-Encoding: gzip` de la entidad descomprimida. Se calcularon directamente de las tres respuestas oficiales. Los bytes fuente no se guardaron ni se versionan; el paquete contiene únicamente la transcripción mínima, localizadores y resultados. No se reproducen domicilios, datos patrimoniales ni documentos íntegros.

## Resultado y límites

El vínculo en la fuente es explícito en el texto de Remarks: el Form 4 nombra Exhibit 24. El índice resuelve ese nombre a la secuencia 2 del mismo accession. En los controles, quitar la referencia deja intacto el hecho de que la firma está registrada, pero ya no se puede derivar el vínculo con ese instrumento. El contraejemplo de Schmitz muestra que estar nombrado en el instrumento no implica que haya firmado el acto del Form 4. Esto es evidencia documental de que el filing registró una firma y citó un instrumento; no identifica quién transmitió el formulario, no establece revocación o validez jurídica, y no asigna un identificador universal a la autorización.

El script prueba condiciones sobre una transcripción manual mínima. No extrae, descarga ni verifica de nuevo los documentos; no prueba hechos fuera de lo expresado en las fuentes, ni similitud de personas, facultad jurídica efectiva o cumplimiento de otras reglas.

```mermaid
flowchart LR
  I["Índice: accession + secuencia"] --> F["Form 4 · seq1"]
  I --> E["Exhibit 24 · seq2"]
  F -- "Remarks: Exhibit 24" --> E
  E --> G["Gordon y Schmitz nombrados"]
  F -- "ownerSignature · 12 dic" --> GS["Gordon firma por Muller"]
  G -. "ser nombrado no implica firmar" .-> S["Schmitz no es firmante de este Form 4"]
```

## Reproducción

Python 3 estándar, sin red y sin dependencias. Desde raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/29-edgar-apoderado-firma/verificar.py > /tmp/edgar-run-1.json
cmp /tmp/edgar-run-1.json registro-investigacion/replicacion/29-edgar-apoderado-firma/resultado.json
python3 registro-investigacion/replicacion/29-edgar-apoderado-firma/verificar.py > /tmp/edgar-run-2.json
cmp /tmp/edgar-run-2.json registro-investigacion/replicacion/29-edgar-apoderado-firma/repeticion.json
cmp /tmp/edgar-run-1.json /tmp/edgar-run-2.json
python3 registro-investigacion/replicacion/29-edgar-apoderado-firma/verificar.py --check >/dev/null
sha256sum -c registro-investigacion/replicacion/29-edgar-apoderado-firma/SHA256SUMS
```

## Límite de conservación · 2026-12-24

La política general de acceso y reutilización de filings públicos EDGAR se registró en la [discusión de #175](https://github.com/xiidigital/PartyRole-Spec/pull/175#issuecomment-7826677001). No se presume una autorización de redistribución íntegra de datos fuera del objetivo del contraste. Los bytes de los tres originales no están custodiados; las huellas registradas no permiten recuperarlos ni verificar de nuevo los pasajes sin las fuentes. El requisito de resguardo de AGENTS.md sigue pendiente (P1 abierto). En esta conciliación no se reabrió ninguna ruta externa; únicamente se reprodujeron los controles del conjunto transcrito y se recalcularon los hashes de los archivos del paquete.
