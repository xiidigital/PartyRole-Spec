# Cotejo reproducible de UN/CCL 16B: Buyer y Payee

[Issue #111](https://github.com/xiidigital/PartyRole-Spec/issues/111) · [PR-10 / #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [commit fuente](https://github.com/xiidigital/PartyRole-Spec/commit/ed9c1c35d428b8dc531f8b988025a2c8df849032)

Este cotejo determina qué prueban las filas Buyer y Payee del libro CCL 16B y cómo se relacionan con los componentes de encabezado de CII D16B. No establece equivalencia ontológica, identidad de organizaciones ni asignaciones persistentes.

```mermaid
flowchart LR
  A[CCL 16B: componentes y asociación contextual] -->|coincidencia de función/contexto| B[CII D16B: BuyerTradeParty / PayeeTradeParty]
  B --> C[TradePartyType compartido]
  A -. sin UID de enlace explícito .-> D[Correspondencia exacta no probada]
  C -. estructura documental solamente .-> E[No prueba identidad, mandato ni continuidad]
```

## Insumos fijados e integridad

Los dos insumos están versionados en el commit `ed9c1c35d428b8dc531f8b988025a2c8df849032`; no se vuelven a incluir ni redistribuir en este registro.

| Archivo | Tamaño | Git blob | SHA-256 |
|---|---:|---|---|
| `ref/src/UN-CCL/CCL16B 13SEP16.xls` | 19 429 376 bytes | `89938958a1666fb9d5aafffa8ae99a9209d6a9dd` | `fa9d304b641f9a2f6db736caf33a8644f8cd3f6f4db9c5ffb0d7a76994df49fe` |
| `ref/src/UN-CCL/CCL16B_ValidationReport.pdf` | 322 232 bytes | `50e1eee8633d7a7c6399c4f55e96b4806adf766f` | `1c31576826516516041ae41e385fdb59c7ffe1b7bd4af6dcfc5097c723343ba9` |

El libro se identifica como Excel OLE2/Excel 97–2003. Sus metadatos visibles incluyen el título de plantilla UN/CEFACT TBG17, tema de armonización de componentes y plantilla versión 3.17; el nombre de archivo indica `CCL16B 13SEP16`. El informe se titula *Third Cycle Validation Report of CCL16B*, fechado 19-09-2016. El informe refiere versiones previas de agosto y septiembre y dice que solo cubre el último documento; no valida las bibliotecas Reference-BIE ni Reference-qDT. Por eso la coincidencia de los totales del libro con el informe corrobora el cotejo, pero el informe no demuestra por sí solo que el nombre del libro sea su identificador formal. El informe registra hallazgos y correcciones; “sin inconsistencia estructural en pases 1–3” no equivale a “sin hallazgos”.

## Lectura y reproducción

Se leyó el XLS con Python `xlrd 2.0.1`, en modo de lectura (`on_demand=True`, `ragged_rows=True`). El lector no recalcula fórmulas, ejecuta macros, actualiza vínculos externos ni convierte o guarda el libro. No se evaluó comportamiento de macros o enlaces del archivo. El script busca los nombres de componente de forma única, extrae únicamente celdas necesarias y comprueba los denominadores agregados contra el informe.

Desde la raíz del commit fijado, con la dependencia opcional del extractor fijada en [`requirements.txt`](requirements.txt):

```sh
sha256sum "ref/src/UN-CCL/CCL16B 13SEP16.xls" ref/src/UN-CCL/CCL16B_ValidationReport.pdf
python3 registro-investigacion/replicacion/111-ccl16b/extraer.py > /tmp/ccl16b-resultados.json
cmp /tmp/ccl16b-resultados.json registro-investigacion/replicacion/111-ccl16b/resultados.json
```

`extraer.py` verifica el SHA-256 del libro al imprimirlo, los siete nombres de hoja y los conteos de componentes indicados abajo; si un conteo o localizador no es único, termina con error. `resultados.json` es la salida completa conservada de la primera ejecución. En esta revisión se ejecutó de nuevo el mismo comando y los bytes de salida coincidieron con `resultados.json` (`cmp` exit status 0). SHA-256 del script: `0b8cbf0d3b5eedfaac1c2ccecde37ad0001d4308d358aaa039b65258c956f1eb`. SHA-256 de la salida guardada y de la réplica: `20b124a4901ba158a2e9bd2d13ca2c302182d47345bf576945f1084d92c2cba3`.

### Denominadores cotejados

| Hoja | Tipos y cantidades extraídas | Total |
|---|---|---:|
| `CC` | ACC 557; BCC 4 774; ASCC 2 158 | 7 489 |
| `Message-BIE` | ABIE 876; BBIE 4 615; ASBIE 2 057 | 7 548 |
| `qDT` | DT 161 | 161 |
| `uDT` | DT 20 | 20 |

El informe, p. 10, declara esos mismos totales para CC, BIE, qDT y uDT. El libro tiene además `Message-qDT`; no se usa su recuento como otra categoría del total de qDT. La hoja `Reference BIE` se inspeccionó para localizar la definición de `CI_ Trade_ Party. Details`, pero el informe dice expresamente que esa biblioteca no se validó.

## Filas observadas

La salida completa, con valores y tipos de celda, está en [`resultados.json`](resultados.json). Los números de fila son los de Excel, con encabezado incluido.

| Hoja/fila y celdas | UID | Entrada y definición resumida | Relación/cardinalidad declarada |
|---|---|---|---|
| `CC` fila 6574; `B6574`, `D6574`, `E6574`, `I6574`, `K6574`, `P6574`, `T6574:U6574` | `UN00002088` | `Trade Agreement. Buyer. Party`: parte compradora del acuerdo comercial | ASCC de `Trade Agreement`, propiedad Buyer, clase asociada `Party`, `0..unbounded` |
| `CC` fila 6830; celdas homólogas | `UN00003169` | `Trade Settlement. Payee. Party`: parte que actúa como beneficiaria de pago/liquidación comercial | ASCC de `Trade Settlement`, propiedad Payee, clase asociada `Party`, `0..unbounded` |
| `Message-BIE` fila 2053; `B2053`, `D2053`, `E2053`, `H2053`, `I2053`, `K2053`, `P2053`, `S2053:U2053`, `BM2053`, `BZ2053` | `UN01005880` | Buyer para el acuerdo comercial de una cadena CII | ASBIE bajo `CIIH_ Supply Chain`; asociado a `CI_Trade_ Party`, secuencia 2, `0..1`; `Ref Component UN ID` vacío |
| `Message-BIE` fila 2106; celdas homólogas | `UN01005918` | Payee para la liquidación comercial de una cadena CII | ASBIE bajo `CIIH_ Supply Chain`; asociado a `CI_Trade_ Party`, secuencia 3, `0..1`; `Ref Component UN ID` vacío |
| `Message-BIE` fila 3372 y `Reference BIE` fila 3833 | `UN01005756` | `CI_ Trade_ Party. Details`: individuo, grupo u organismo que tiene un rol en una función de negocio CII | ABIE de parte reutilizada; la fila de Reference BIE pertenece a biblioteca que el informe no cubre |

Los registros de CCL incluyen fuente de publicación D08A/D08B/D09A y versiones de componente 1.0/1.1; no se tratan como número de edición del conjunto CCL. Los UIDs distintos identifican componentes, no organizaciones ni episodios de asignación.

## Cotejo con CII D16B

La referencia local [`facturas.md`](../../../02-bibliografia/facturas.md#artefactos-y-alcance) fija el subconjunto SCRDM de CII D16B distribuido por ConnectingEurope en revisión `d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3`. La huella del XSD agregado es `2474ee34e3a2072b1fefa8361156c01170c9ef7f5e5f949d18b98513bc2383f1`. La estructura se puede revisar en el [XSD agregado fijado](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schema/D16B%20SCRDM%20%28Subset%29/coupled%20clm/CII/uncefact/data/standard/CrossIndustryInvoice_ReusableAggregateBusinessInformationEntity_100pD16B.xsd): `HeaderTradeAgreementType` contiene `BuyerTradeParty` (líneas 311–316), opcional `0..1`; `HeaderTradeSettlementType` contiene `PayeeTradeParty` (líneas 361–384), opcional `0..1`. Ambos usan `TradePartyType` (definición línea 1029). En la rama de acuerdo, el Buyer figura dentro del acuerdo; en la liquidación, el Payee figura en la rama de settlement. El XSD también tiene un `PayeeTradeParty` bajo `TradePriceType` (línea 1078) con otro contexto y cardinalidad; no se confunde con el Payee de cabecera.

| Resultado | Qué queda respaldado | Qué no se prueba |
|---|---|---|
| Correspondencia contextual | Las entradas `Message-BIE` CCL sitúan Buyer en `Trade Agreement` y Payee en `Trade Settlement`; CII D16B ubica `BuyerTradeParty` y `PayeeTradeParty` bajo agregados homólogos y ambos admiten `TradePartyType`. | No se encontró crosswalk explícito CCL–XSD ni UID común; el campo `Ref Component UN ID` está vacío en ambas asociaciones del libro. No se establece `exactMatch` ni equivalencia formal. |
| Estructura de parte | Ambos campos CII usan el mismo tipo XSD; en CCL ambos agregan `CI_Trade_Party`. | El tipo común no implica que sean la misma parte en una instancia, ni que una función pueda sustituirse por la otra. |
| Cardinalidad | CCL genérico: Buyer/Payee `0..unbounded`; asociación CII contextual: `0..1`. CII D16B de cabecera: Buyer y Payee cada uno `0..1`. | No se infiere unicidad global, persistencia, historial, vigencia, mandato, autorización o continuidad entre documentos. |

**Decisión para #111:** sí hay evidencia suficiente para identificar y localizar las entradas Buyer y Payee de CCL 16B, cotejar cardinalidad contextual y establecer una correspondencia funcional acotada con CII D16B. No alcanza para una equivalencia exacta entre conceptos/identificadores, ni para unir partes o asignaciones. El criterio documental del reclamo queda cubierto; la pregunta más amplia de #29 sigue abierta a sus demás familias y criterios.

El código, la salida derivada y esta documentación se integran como paquete propio bajo `registro-investigacion/replicacion/111-ccl16b/`; las dos fuentes de entrada permanecen en `ref/src/UN-CCL/` y no se copian aquí. `SHA256SUMS` permite verificar los archivos del paquete salvo el manifiesto. El cotejo de entrada se reproduce contra `main` observado en `523d22f1da2ef3d444486a645cdbd3b7331ea386`; el origen documental del XLS y del informe sigue fijado al commit `ed9c1c35d428b8dc531f8b988025a2c8df849032`.

## QA realizado y límites

- SHA-256 de ambos archivos comparado con los bytes del commit fijado; Git blob IDs verificados.
- Tipo de archivo y metadatos identificativos comprobados; PDF extraído para lectura por página, sin republicarlo.
- El script comprobó los nombres de hoja, filas únicas, recuentos y campos de Buyer/Payee; salida de réplica byte a byte idéntica.
- Los enlaces a #111, #29 y al artefacto CII están fijados; el enlace local a `facturas.md` es relativo a este archivo.
- Inspección estructural del XLS y lectura del informe no equivalen a certificación independiente del CCL, a revisión de Reference-BIE/qDT, ni a prueba de comportamiento de una plataforma.
- No se deduce mandato, autorización, titularidad, identidad persistente ni continuidad temporal de los componentes documentales.
