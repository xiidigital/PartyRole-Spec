# Réplica separada: reglas EN 16931 sobre UBL

Esta subcarpeta conserva únicamente el código propio de reproducción, metadatos, resultados y SVRL normalizados de una ejecución del XSLT oficial EN 16931 validation 1.3.17. No contiene el paquete ZIP, sus XML de ejemplo, la hoja XSLT ni un XSD de UBL.

La ejecución leyó los bytes del paquete oficial identificado abajo. Procesó sus 19 XML de ejemplo (18 raíces `Invoice` y una `CreditNote`) y generó ocho mutaciones nuevas a partir de `examples/guide-example2.xml`. Los 19 ejemplos generaron SVRL con cero `failed-assert`. Entre las mutaciones, cinco generaron aserciones fallidas, dos no generaron ninguna y la duplicación del identificador de cuenta terminó con error dinámico `XPTY0004`, sin SVRL. El código se obtiene del diagnóstico nativo observado de Saxon, no de una etiqueta fija ni de la excepción Python. La captura distingue fallos de transformación con código observado de fallos sin código; estos últimos quedan `TRANSFORM_ERROR_UNCLASSIFIED` y no se convierten en una infracción de regla. El control sintético de clasificación sin código no es un caso de entrada adicional. Los resultados por caso están en [`results/results.json`](results/results.json); los 26 SVRL normalizados completos y sin rutas locales están en [`results/svrl/`](results/svrl/).

**La prueba no validó ninguna instancia por XSD.** El intento de acceso ordinario al ZIP oficial OASIS UBL 2.1 respondió HTTP 403; no se usó otro origen. Por tanto, no se debe describir ninguna instancia como “aprobada por XSD”. La selección histórica de 16 XML y los resultados XSD descritos en #102 no se reproducen aquí: este lote es una ejecución nueva sobre los 19 XML del paquete EN y mutaciones reconstruidas.

## Flujo

```mermaid
flowchart LR
  P["Paquete oficial EN 1.3.17<br/>SHA-256 fijado"] --> E["19 ejemplos del paquete<br/>18 Invoice + 1 CreditNote"]
  P --> M["8 mutaciones reconstruidas<br/>de guide-example2.xml"]
  E --> X["XSLT EN 16931<br/>SaxonC-HE 13.1"]
  M --> X
  X --> R["SVRL normalizado<br/>resultados completos por caso"]
  M --> D["Mutación D: error de transformación<br/>código XPTY0004 observado<br/>sin SVRL"]
  O["UBL 2.1 XSD OASIS<br/>HTTP 403"] -.-> N["XSD no ejecutado"]
```

## Procedencia y entorno

- Distribución: [EN 16931 validation 1.3.17](https://github.com/ConnectingEurope/eInvoicing-EN16931/releases/tag/validation-1.3.17), [ZIP oficial](https://github.com/ConnectingEurope/eInvoicing-EN16931/releases/download/validation-1.3.17/en16931-ubl-1.3.17.zip).
- Licencia declarada por la distribución: EUPL-1.2. Se identifican el artefacto y la licencia, pero no se redistribuye el ZIP, la hoja XSLT ni las instancias de ejemplo. Los resultados son salidas de ejecución, no copias del paquete.
- SHA-256 del ZIP: `bf02a0e3f6cbe692a4a28e70be7bdcaded5612b4169b543e13d6cb4f33c29e92`.
- Miembro XSLT `xslt/EN16931-UBL-validation.xslt`; SHA-256: `fc4e6cfa8596bba0c2abd19038a98960c6ee9fc1f44566787c115efd4f4aca7c`.
- Entorno de la ejecución registrada: Python 3.12.14, lxml 6.1.1/libxml2 2.14.6 y SaxonC-HE 13.1 (`saxonche` 13.1.1); Linux x86_64. Dependencias Python fijadas en [`requirements.txt`](requirements.txt).
- La licencia del paquete EN no cubre el XSD de OASIS, que no se obtuvo. El paquete EN tampoco proporciona los XSD de UBL.

`manifest.json` registra versiones, URLs, huellas de entrada/salida y los nombres internos de los 19 XML usados. `SHA256SUMS` permite verificar los archivos publicados. El resumen de la ejecución y el diagnóstico generado están en `results/stdout-summary.json` y `results/processor-stderr.txt`; las rutas temporales se excluyeron o normalizaron. Los archivos de entrada se generan durante la ejecución y no se conservan.

## Reproducción

Recupere el ZIP desde el enlace oficial y colóquelo fuera del repositorio. Cree un entorno con las versiones fijadas y ejecute desde la raíz del proyecto:

```sh
worktmp="$(mktemp -d)"
python3 -m venv "$worktmp/venv"
"$worktmp/venv/bin/pip" install --disable-pip-version-check -r registro-investigacion/replicacion/29-ubl/EN16931/requirements.txt
curl --fail --location 'https://github.com/ConnectingEurope/eInvoicing-EN16931/releases/download/validation-1.3.17/en16931-ubl-1.3.17.zip' -o "$worktmp/en16931-ubl-1.3.17.zip"
"$worktmp/venv/bin/python" registro-investigacion/replicacion/29-ubl/EN16931/run_en16931.py \
  --package "$worktmp/en16931-ubl-1.3.17.zip" \
  --out "$worktmp/results"
```

El programa verifica las huellas del ZIP y del XSLT, la integridad del ZIP y la distribución de raíces. El ZIP se abre desde los mismos bytes en memoria que pasaron la comprobación SHA-256; no vuelve a abrir la ruta del archivo. XML se parsea con DTD, entidades externas y red deshabilitadas; la hoja se revisa para imports, includes, `result-document` y funciones de carga externa. Saxon permite solo acceso local a archivos para transformar las entradas temporales. Los SVRL sustituyen el atributo de documento por un URI sintético estable. La aplicación es una validación de reglas EN 16931 sobre esos bytes; no es validación XSD, prueba de un perfil Peppol/nacional, ni prueba de identidad, titularidad bancaria, cesión, mandato o comportamiento de un servicio.

## Mutaciones

| Caso | Cambio reconstruido | Resultado EN observado |
|---|---|---|
| A | Quitar el único `cac:PayeeParty`. | SVRL; 0 aserciones fallidas. |
| B | Quitar `cac:PartyName` del beneficiario. | 4 aserciones fallidas: BR-17, UBL-SR-19, UBL-SR-20, UBL-SR-21. |
| C | Quitar `cbc:ID` de `cac:PayeeFinancialAccount`. | 3 fallidas: BR-61, BR-50, UBL-SR-59. |
| D | Duplicar `cbc:ID` dentro de `cac:PayeeFinancialAccount`. | Error de transformación; el diagnóstico nativo de Saxon informa `XPTY0004`; no se produjo SVRL. Los valores del fixture se redactan en la traza conservada. |
| E | Clonar `cac:PaymentMeans`, añadir `-SECOND` al ID de la cuenta y conservar un beneficiario. | SVRL; 0 aserciones fallidas. |
| F | Alinear ID, nombre y CompanyID del beneficiario con el proveedor mediante los valores descritos en el script. | 4 fallidas: BR-17, UBL-SR-19, UBL-SR-20, UBL-SR-21. No es una prueba de identidad legal. |
| G | Duplicar el agregado `cac:PayeeParty`. | 1 fallida: UBL-SR-57. |
| H | Mantener `cac:PayeeParty` vacío. | 4 fallidas: BR-17, UBL-SR-19, UBL-SR-20, UBL-SR-21. |

Las mutaciones son una reconstrucción documentada; no se atribuyen al código histórico de #102, que no conserva las operaciones ni una selección exacta de los 16 ejemplos. El resultado XSD histórico de #102 no se volvió a ejecutar. Esta nota registra el subbloque EN separado; la ejecución XSD permanece como dependencia abierta en [instancias](../../../../02-bibliografia/instancias.md#replica-local-reglas-en-16931) y en [PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29).

## Clasificación de errores y repetibilidad

El script captura el `stderr` nativo durante cada transformación. Solo asigna un código si aparece en el diagnóstico observado; en D la nueva corrida registró `XPTY0004`. Si una excepción no expone un código ni el diagnóstico contiene uno reconocido, se registra `TRANSFORM_ERROR_UNCLASSIFIED`, `error_code: null` y `svrl: null`. Esto se diferencia de `EXECUTED` con `failed_assert_count > 0`: ese último caso sí produjo SVRL y representa aserciones de regla fallidas. La suite contiene 27 entradas; D es el único error de transformación y no genera SVRL, así que hay 26 SVRL. El contador de errores de mutaciones se calcula solo sobre las ocho mutaciones; el de ejemplos del paquete se informa por separado.

En `results.json`, `return_code: 1` es el resultado de la transformación individual que lanzó excepción; el proceso completo termina con código 0 cuando registra todas las entradas y escribe los resultados.

`results/results.json` también registra dos controles del clasificador: el diagnóstico real de D debe quedar como `TRANSFORM_ERROR_WITH_CODE / XPTY0004 / sin SVRL`, y un fallo sintético de clasificación sin código debe quedar como `TRANSFORM_ERROR_UNCLASSIFIED / código nulo / sin SVRL`. El segundo control prueba la rama del clasificador, no una transformación de la hoja EN. `results/replication-check.json` compara dos corridas completas de esta revisión: mismo estado y resultados por caso, y hashes iguales para los 26 SVRL. La traza de Saxon conserva código, localización en la hoja y cadena de llamadas; omite valores del fixture y rutas temporales.
