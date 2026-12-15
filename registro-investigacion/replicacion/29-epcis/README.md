# Reconstrucción reproducible de EPCIS 2.0.1 y CBV 2.0.0

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Solicitud XSD · #116](https://github.com/xiidigital/PartyRole-Spec/issues/116) · [Solicitud SHACL · #117](https://github.com/xiidigital/PartyRole-Spec/issues/117) · [Reclamo original · #103](https://github.com/xiidigital/PartyRole-Spec/issues/103) · [PR con la corrida anterior · #104](https://github.com/xiidigital/PartyRole-Spec/pull/104) · [fuentes fijadas](https://github.com/xiidigital/PartyRole-Spec/tree/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS)

Este paquete ejecuta una **reconstrucción local nueva**, no reproduce trazas históricas de #104: ese PR publicó cinco resultados resumidos, pero no sus instancias XML, mutaciones ni comandos. Los datos creados aquí son enteramente sintéticos y no son registros de cadena de suministro.

```mermaid
flowchart LR
  S["XSD EPCIS: estructura XML"] --> X["7 escenarios reconstruidos"]
  J["JSON Schema Draft-07"] --> Y["6 escenarios JSON, incluida URI vacía"]
  C["Contexto EPCIS local"] --> R["Expansión JSON-LD sin red"]
  H["SHACL oficial, hash fijado"] --> E["Motor la rechaza al cargar: NodeShape con sh:path"]
  X -.-> N["Estructura no prueba continuidad ni titularidad"]
  Y -.-> N
  R -.-> N
```

## Revisión de los artefactos en el commit

Snapshot fuente exacto: [`de739ec91e37f54a3e4d8901e4e73cf47242dce6`](https://github.com/xiidigital/PartyRole-Spec/commit/de739ec91e37f54a3e4d8901e4e73cf47242dce6). El censo contiene 22 archivos en `ref/src/EPICS/`. [`manifest.json`](manifest.json) registra para cada uno la ruta, tamaño, Git blob SHA-1 y SHA-256 de los bytes del snapshot; [`SHA256SUMS`](SHA256SUMS) contiene las 22 huellas completas. Antes de validar, el programa comprueba que ese snapshot sea ancestro del checkout y que cada tamaño, hash y Git blob concuerde tanto con el snapshot fuente como con los archivos presentes. Así se conserva la identidad de las entradas al repetir en un `main` posterior sin afirmar que la punta del repositorio sea la misma edición. [`PAQUETE-SHA256SUMS`](PAQUETE-SHA256SUMS) fija, a su vez, los hashes de los archivos propios de este paquete; no incluye copias de los artefactos normativos.

| Artefacto | Identificación leída | SHA-256 de los bytes del commit |
|---|---|---|
| [PDF EPCIS](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/EPCIS_Standard_2.0.1.pdf) | Portada y resumen: *EPCIS Standard*, Release 2.0, ratificado, junio de 2022; 229 páginas; metadato Subject `EPCIS`. | `6c9b2b51b41cd2cf169f6723001cac56a31c574e9c79ec8d4d52d2bf505f8eaa` |
| [PDF CBV](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/CBV_standard_2.0.0.pdf) | Portada y resumen: *Core Business Vocabulary (CBV) Standard*, Release 2.0, ratificado, junio de 2022; 124 páginas. | `e7003e4ef71096e91cd366775f5efb2158fc72c3229d5d513b41d7499229586e` |
| [XSD EPCIS](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/epcglobal-epcis-2_0.xsd.xml#L1-L18) | La cabecera XML declara `version="2.0"`, el namespace EPCIS 2 y los imports GS1 del artefacto 2.0.1. | `95739038ff1bd9fa608f0878df753814bddf109c9cfaf0b1fc8e5bec8dcb8453` |
| [JSON Schema EPCIS](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/epcis-json-schema.json#L1-L4) | `$id` fija la ruta 2.0.1; `$schema` declara Draft-07. | `0f46ff694efffd8d8ce840a33dfde84228add11b516b8b258f3200740ae210af` |
| [Contexto JSON-LD EPCIS](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/epcis-context.jsonld.jsonld) | Contexto versionado en el mismo commit; se usó en línea a partir de sus bytes locales, sin resolver la URL declarada. | `5056c65f991425b1d3a35e35edf4f7d0c7ff56cf688c2912b930f93494713737` |
| [SHACL EPCIS](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/epcis-shacl.ttl.ttl) | Shape TTL presente y legible; hash idéntico al completo del artefacto informado en el comentario de #103 sobre #104. | `7db2547a7a55e7d6e6f19c0ad472d1f0987ef19f3d04a43b195bca55c0cc7f42` |
| [Ontología TTL de CBV](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/cbv-ontology.ttl.ttl) | Definiciones de los Source/Destination Types `owning_party`, `possessing_party` y `location`. | `9d41ff84c2b298ca0247ac72a26dc4ad92ca30efc5d34e3f67c65a13a72ca289` |

Los PDFs dicen Release 2.0 y el XSD declara `version="2.0"`, aunque los nombres de archivo/rutas del repositorio identifican EPCIS 2.0.1 y CBV 2.0.0, y el JSON Schema `$id` sí contiene EPCIS 2.0.1. Se conserva esa diferencia de rótulos, sin concluir por los nombres que se trata de bytes idénticos a una publicación GS1 descargada.

No hubo comparación byte a byte con los servidores de GS1. Las huellas acreditan integridad de estos bytes en el commit, no autenticidad criptográfica de la fuente. Hay además una discrepancia material con el registro publicado de #104: allí el XSD se reportó con el hash abreviado `5c91229c…ed2b`, mientras el archivo de este commit calcula `95739038…b8453`. No se atribuye causa ni se presume que sea la misma versión binaria. En cambio, el SHA-256 del SHACL coincide con el completo registrado en #104. El hash canónico del JSON Schema, ordenando claves y serializando UTF-8 sin espacios, reproduce `6eb3cae6c2fc162782063f21a6ead9e270e48bd8eef19cef7e0caf2657f2f102`, el valor ya anotado para la lectura normalizada anterior; esto no equivale a comparar bytes servidos por GS1.

## Dependencias y aislamiento

Se valida solo `epcglobal-epcis-2_0.xsd.xml` para el elemento `EPCISDocument`. Su imports/includes quedan encerrados en siete recursos locales del mismo directorio: `epcglobal.xsd.xml`, `StandardBusinessDocumentHeader.xsd.xml`, `DocumentIdentification.xsd.xml`, `Partner.xsd.xml`, `Manifest.xsd.xml`, `BusinessScope.xsd.xml` y `BasicTypes.xsd.xml`. El [`resolver`](run_epcis.py) permite exclusivamente las siete URI exactas bajo el prefijo oficial de EPCIS 2.0.1, remapeadas sin reescribir los archivos. Una URI distinta hace fallar el proceso. `lxml` se ejecuta con `no_network=True`, entidades externas desactivadas y sin DTD. El documento JSON Schema solo contiene referencias internas `#/`; el programa rechaza cualquier `$ref` externo. Para JSON-LD, el contexto local se inyecta en una copia en memoria del fixture, sin cambiar los bytes del contexto fuente ni activar un `documentLoader`. Turtle se parsea desde los dos archivos locales; `owl:imports` no se sigue. PySHACL recibe `do_owl_imports=False` e inferencia `none`.

## Casos y resultados

Los archivos de entrada se generan de forma determinista bajo [`fixtures/`](fixtures/). Cada salida completa está en [`results/results.json`](results/results.json), con hashes por fixture, respuestas de XSD/JSON Schema y número de triples RDF. Las siete variantes no son datos de instancias GS1 reales.

| Caso | Mutación aislada | XSD | JSON Schema Draft-07 | SHACL/RDF |
|---|---|---:|---:|---|
| `base` | Dos `ObjectEvent` ficticios; propiedad A→A, posesión A→B y ubicación N→S; luego A→C, B→B y S→S. | Acepta | Acepta | No evaluado; se bloquea al cargar shapes |
| `sin_owning_party_en_destino` | Omite solo la entrada de propietario en el destino del primer evento; mantiene posesión y ubicación. | Acepta | Acepta | No evaluado |
| `desfase_posesion_b_a_d` | Cambia la posesión declarada como origen del segundo evento de B a D. | Acepta | Acepta | No evaluado |
| `uri_destino_vacia` | Conserva la entrada y el tipo `owning_party`, pero deja el identificador vacío. | Acepta como `xs:anyURI` vacío | Rechaza con el `FormatChecker`: `'' is not a 'uri'` | No evaluado |
| `type_ausente` | Conserva el valor de destino, elimina el atributo/campo `type`. | Rechaza: atributo XML requerido | Rechaza: propiedad JSON requerida | No evaluado |
| `mismo_valor_tipo_location` | Deja el mismo URI `party:A`, cambia solo `type` de `owning_party` a `location`. | Acepta | Acepta | No evaluado |
| `tipo_iri_personalizado` | Usa un IRI sintético fuera de la enumeración CBV local. | Acepta como URI | Acepta por la rama de vocabulario externo | No evaluado |

La ejecución de SHACL **se intentó** con PySHACL 0.30.1 y se detuvo antes de inspeccionar los datos. El motor lanza `ShapeLoadError`: “A shape defined as a NodeShape cannot be the subject of a 'sh:path' predicate.” El primer localizador está en la forma [`SourceListShape` / `DestinationListShape`](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/epcis-shacl.ttl.ttl#L634-L647): ambas se declaran `sh:NodeShape` y tienen `sh:path`. El original no se corrigió y no se sustituyó por formas locales. La expansión JSON-LD sí llegó a producir grafos locales sintéticos (51–54 triples según la variante), pero no se informa conformidad SHACL.

El XSD y JSON Schema permiten que la posesión declarada al final de un evento no coincida con el comienzo del siguiente. Comparar B y D aquí es una observación local sobre los valores escritos, no prueba de una interrupción física ni de continuidad real. `owning_party`, `possessing_party` y `location` son valores distintos del vocabulario CBV: propietario (o previsto), parte con posesión física (o prevista) y ubicación física. El artefacto CBV distingue esos significados; los validadores estructurales no demuestran que el registro corresponda al mundo. Tampoco se deriva autorización, mandato, título legal o persistencia de una asignación Party–Role.

## Reproducción

Entorno de la corrida: Python 3.12.14; `lxml` 6.1.1 con libxml2 2.14.6; `jsonschema` 4.26.0; `rdflib` 7.6.0; PySHACL 0.30.1; `owlrl` 7.6.2; `rfc3986-validator` 0.1.1; `rfc3339-validator` 0.1.4. Las dependencias completas están fijadas en [`requirements.txt`](requirements.txt).

Desde la raíz del repositorio en un checkout descendiente del snapshot fuente, con las dependencias de [`requirements.txt`](requirements.txt) instaladas:

```sh
python3 -m venv .venv-epcis
.venv-epcis/bin/python -m pip install -r registro-investigacion/replicacion/29-epcis/requirements.txt
.venv-epcis/bin/python registro-investigacion/replicacion/29-epcis/run_epcis.py > /tmp/epcis-run-1.json
cp /tmp/epcis-run-1.json registro-investigacion/replicacion/29-epcis/results/run-1.json
.venv-epcis/bin/python registro-investigacion/replicacion/29-epcis/run_epcis.py > /tmp/epcis-run-2.json
cmp -s /tmp/epcis-run-1.json /tmp/epcis-run-2.json
```

El `cmp` determina si las dos salidas normalizadas son idénticas; el código de salida y hashes se documentan en [`QA.txt`](results/QA.txt). El programa también escribe `results/results.json` y fixtures, y aborta si el snapshot fuente no es ancestro, cambia tamaño/hash/Git blob de un insumo o el nombre/dialecto del JSON Schema, o si una dependencia externa intenta resolverse. No ejecuta los PDFs, XSD, TTL o JSON Schema como código; solo los analiza con sus respectivos parsers/validadores. Los archivos de norma originales no se copian dentro de este paquete.

### Revalidación de integración

Se repitieron los dos puntos de entrada en el árbol limpio basado en `main` `523d22f1da2ef3d444486a645cdbd3b7331ea386`. El snapshot fuente `de739ec91e37f54a3e4d8901e4e73cf47242dce6` es ancestro de esa base; los 22 blobs, tamaños y SHA-256 coinciden entre el snapshot de origen y el árbol actual. Los resultados de las dos corridas fueron idénticos byte por byte: 7 fixtures, XSD 6 aceptados/1 rechazado, JSON Schema Draft-07 5 aceptados/2 rechazados, y SHACL original bloqueado al cargar las formas antes de evaluar instancias. Los JSON completos se conservan en [`revalidation-main-523d-run-1.json`](results/revalidation-main-523d-run-1.json) y [`revalidation-main-523d-run-2.json`](results/revalidation-main-523d-run-2.json), con SHA-256 `5341b5ef9c2a2364e662889533a4ccb89cdac182eed6b03524643274bd21176d` cada uno. La repetición de la lectura de SHACL/XML produjo [`revalidation-main-523d.json`](diagnostics/revalidation-main-523d.json), SHA-256 `9f15e608f6b069fa2d4ecb92bc0fd3e0aa054d1d5a693118cf89957fd801e101`.

Los datos sintéticos y el fragmento SHACL derivado se mantienen separados del grafo oficial. La revalidación de integración no resuelve la discrepancia de hash entre el XSD local y el valor registrado en #104 ni convierte el fragmento experimental en validación del SHACL original.

## Determinación de las solicitudes de insumo

**#116 — no recomiendo cerrarla aún.** El conjunto local tiene EPCISDocument XSD, sus siete imports/includes necesarios, metadatos, hashes y siete escenarios reconstruidos (seis mutaciones) con trazas XML/JSON Schema. Falta resolver la diferencia entre el hash del XSD reportado por #104 y el archivo que llegó a este commit, y no hubo comparación de bytes contra el servidor GS1. El código actual sí se validó, pero no debe rotularse como el binario exacto usado en #104 ni como autenticado contra la publicación en vivo.

**#117 — no recomiendo cerrarla aún como validación concluida.** El archivo SHACL está íntegro en este commit y su hash coincide con el informado para #104; el contexto JSON-LD local se usó sin acceso de red. Sin embargo, el motor oficial genérico de validación PySHACL no pudo cargar el grafo de formas debido a `NodeShape` con `sh:path`, así que no hubo resultados SHACL por fixture. El paso que falta es obtener una forma oficial corregida o una aclaración/versionado normativo que permita resolver el rechazo sin editar ni sustituir el artefacto.

Ambas conclusiones son independientes. Este paquete no cierra #29; solo añade evidencia acotada sobre la estructura declarativa de EPCIS/CBV y sus límites.

## Conciliación del hash XSD y diagnóstico SHACL

Esta comprobación complementa las corridas anteriores; no cambia sus fixtures ni reescribe los artefactos de `ref/src/EPICS/`.

### Identidad del XSD reportado en #104

El cuerpo de [PR #104](https://github.com/xiidigital/PartyRole-Spec/pull/104) identifica `epcglobal-epcis-2_0.xsd`, dice que se descargó directamente de GS1 y publica SHA-256 completo `5c91229c5a5af02d54fcad61dc34656ec578076011f0a7808b6be5f3b615ed2b`. No documenta normalización de bytes. En el commit fijado, el nombre local es `epcglobal-epcis-2_0.xsd.xml`; sus bytes Git son 42.227, blob `6d61b4244feb2e30705b18ea972ef91c779f0e03`, SHA-256 `95739038ff1bd9fa608f0878df753814bddf109c9cfaf0b1fc8e5bec8dcb8453`. El XML está bien formado, declara `version="2.0"` y `targetNamespace="urn:epcglobal:epcis:xsd:2"`; importa directamente dos esquemas GS1 y la corrida del resolver local alcanzó siete nombres de esquemas de la clausura de imports/includes.

Se calcularon huellas en memoria para los bytes crudos, retirada de BOM, CRLF→LF, LF→CRLF, con/sin salto final y XML C14N. Ninguna coincide con el SHA de #104; los bytes no llevan BOM ni CRLF y no terminan en salto de línea. C14N produce `82afc2be4dacc63b9d44858db02082b8338d9615af9ec3c698b758fbc884fb38`, también distinto. No se determinó la causa ni se cotejaron bytes contra un servidor GS1. Por tanto el archivo actual es un XSD XML íntegro del namespace/versionado EPCIS 2 local, pero no se puede afirmar que sea el mismo binario de #104 ni autenticar su procedencia exacta por la huella.

### Revisión normativa y ejecución SHACL

La [Recomendación W3C SHACL de 2017](https://www.w3.org/TR/2017/REC-shacl-20170720/) ya citada como SRC-0061 define en §2.2 que una NodeShape es una forma que **no** tiene `sh:path` como predicado y que una instancia de `sh:NodeShape` no puede tener valor para `sh:path`. §2.3 define la PropertyShape por su `sh:path`. §3.4.2 indica que si el grafo de formas contiene nodos mal formados, el resultado del proceso de validación es indefinido y el procesador **SHOULD** producir un fallo. Por eso el `ShapeLoadError` de PySHACL no se clasifica como simple incompatibilidad del motor: concuerda con las restricciones de forma de esa Recomendación.

En los bytes fijados de `epcis-shacl.ttl.ttl`, líneas 634–647, aparecen exactamente estos pares conflictivos: `SourceListShape a sh:NodeShape` con `sh:path epcis:sourceList`, y `DestinationListShape a sh:NodeShape` con `sh:path epcis:destinationList`. La lectura y el `meta_shacl=True` del grafo completo encontraron 21 nodos tipados NodeShape con `sh:path` y 32 hallazgos MetaSHACL en total (incluye también usos de `sh:minCount`/`sh:maxCount` fuera de su alcance permitido). Una variante que solo cambia el tipo de los 21 nodos a PropertyShape conserva 32 hallazgos MetaSHACL; cambiar únicamente dos tipos de lista no basta para hacer ejecutable el grafo completo. El código y los detalles por hallazgo están en [`diagnostics/diagnosis-results.json`](diagnostics/diagnosis-results.json).

Los cuatro triples exactos en Turtle/RDF (prefijos del mismo artefacto: `epcis:` = `https://ref.gs1.org/epcis/`; `sh:` = `http://www.w3.org/ns/shacl#`) son:

```turtle
epcis:SourceListShape rdf:type sh:NodeShape .
epcis:SourceListShape sh:path epcis:sourceList .
epcis:DestinationListShape rdf:type sh:NodeShape .
epcis:DestinationListShape sh:path epcis:destinationList .
```

Se ejecutó además un **fragmento derivado de diagnóstico**, sin alterar los bytes originales. Copia las cinco formas directamente pertinentes a origen/destino/tipo, convierte en memoria las dos formas de lista en PropertyShape y crea una forma padre marcada `DiagnosticPartyRoleEventShape` que las adjunta con `sh:property`. El fragmento de 38 triples sí pasa MetaSHACL. En siete grafos RDF sintéticos explícitos, los resultados fueron: base conforme; omisión de la entrada de propietario conforme; posesión discontinua conforme; identificador vacío rechazado con dos resultados (`sh:nodeKind` y patrón); tipo ausente rechazado con un resultado; cambio de `owning_party` a `location` conservando el mismo IRI conforme; tipo IRI personalizado conforme. Las reglas extraídas exigen IRI y patrón, no enumeración CBV cerrada ni continuidad entre eventos. Estos fixtures RDF se construyen directamente y no prueban la expansión de los JSON-LD del paquete. Esto es una lectura experimental de un subgrafo derivado, **no** conformidad del SHACL GS1 original ni corrección oficial.

| Mutación comparable por intención | XSD (fixture XML) | JSON Schema (fixture JSON) | SHACL derivado (fixture RDF manual) |
|---|---|---|---|
| Base | Conforme | Conforme | Conforme |
| Omitir la entrada `owning_party` del destino | Conforme | Conforme | Conforme |
| Posesión B→D entre eventos | Conforme | Conforme | Conforme |
| Identificador destino vacío | Conforme (`xs:anyURI`) | No conforme (formato `uri`) | No conforme (literal no es IRI y no satisface patrón) |
| Campo/atributo `type` ausente | No conforme | No conforme | No conforme (`sourceOrDestinationType` mínimo 1) |
| Mantener identificador, cambiar rol a `location` | Conforme | Conforme | Conforme |
| Tipo IRI personalizado | Conforme | Conforme | Conforme (no hay enumeración cerrada en el fragmento) |

La tabla compara mutaciones sintéticas con la misma intención, no el mismo grafo serializado. En particular, el identificador vacío de SHACL se construyó como literal RDF vacío directamente; no se afirma que la expansión JSON-LD de la cadena vacía produzca ese mismo término RDF.

```mermaid
flowchart TD
  O["SHACL GS1 original: hash fijado"] --> M["21 NodeShape con sh:path; MetaSHACL reporta 32 hallazgos"]
  M --> B["Validación original falla antes de evaluar fixtures"]
  O --> D["Fragmento derivado: dos tipos de lista + padre diagnóstico"]
  D --> C["7 grafos RDF sintéticos; 5 conformes, 2 no conformes"]
  C -.-> L["No valida el grafo oficial ni prueba contexto JSON-LD"]
```

Para repetir la conciliación y el diagnóstico con las dependencias fijadas:

```sh
.venv-epcis/bin/python registro-investigacion/replicacion/29-epcis/diagnostics/shacl_xsd_diagnosis.py > /tmp/epcis-diagnosis.json
```

El comando escribe [`diagnostics/diagnosis-results.json`](diagnostics/diagnosis-results.json). Las huellas crudas completas de XSD, SHACL y contexto JSON-LD quedan registradas allí junto con sus Git blobs y la verificación antes/después de que los dos artefactos originales SHACL/contexto no cambiaron. El resumen de QA está en [`QA.txt`](results/QA.txt).

**Determinación revisada.** #116 sigue pendiente por la discrepancia de huella XSD: no se encontró transformación de bytes que la explique, y ruta/namespace/version no sustituyen identidad binaria. #117 sigue sin una validación del grafo oficial: la Recomendación W3C respalda que la forma es mal formada y el fragmento derivado permite entender parte del diseño previsto, pero no determina qué corrección GS1 quiso publicar ni permite llamar conforme al original. Se necesita artefacto SHACL corregido o una aclaración de edición del publicador; no se cambió la forma suministrada.
