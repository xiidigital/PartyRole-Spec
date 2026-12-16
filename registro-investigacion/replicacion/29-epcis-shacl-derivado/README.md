# Derivación experimental del grafo SHACL EPCIS

[PR-10 · issue #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [reclamo EPCIS #103](https://github.com/xiidigital/PartyRole-Spec/issues/103) · [solicitud XSD #116](https://github.com/xiidigital/PartyRole-Spec/issues/116) · [solicitud SHACL #117](https://github.com/xiidigital/PartyRole-Spec/issues/117) · [corrida histórica reportada #104](https://github.com/xiidigital/PartyRole-Spec/pull/104)

## Resultado y alcance

Este paquete toma el grafo SHACL versionado en [`de739ec`](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/epcis-shacl.ttl.ttl), que coincide con la huella informada para SHACL en #104, y lo deriva **solo en memoria** mediante operaciones explícitas. El checkout aislado está en `cd58934aa536df7abbda3aeb18cc1b563fbc3d7f`; se comprobó que `ref/src/EPICS/` y el paquete `29-epcis/` no difieren entre ese árbol y `main` `a0d1a8d65c37ee26547626f9656778f4fe6689bb`. No cambia, reemplaza ni autentica el archivo de GS1. La entrada tiene SHA-256 `7db2547a7a55e7d6e6f19c0ad472d1f0987ef19f3d04a43b195bca55c0cc7f42`; el contexto JSON-LD de la misma entrega tiene SHA-256 `5056c65f991425b1d3a35e35edf4f7d0c7ff56cf688c2912b930f93494713737`. Ambas huellas se vuelven a comprobar antes y después de la corrida. Los archivos y sus Git blobs están identificados por el [`manifiesto de 22 artefactos`](../29-epcis/manifest.json) y por [`README del cotejo anterior`](../29-epcis/README.md). Las huellas de esta nota y sus resultados se enumeran en [`SHA256SUMS`](SHA256SUMS).

La ficha oficial consultada enumera EPCIS 2.0.1 y sus artefactos de esquema: [GS1 EPCIS / CBV 2.0.1, artefactos](https://ref.gs1.org/standards/epcis/2.0.1/artefacts/). No se encontró en esa ficha una errata o forma corregida enlazada; eso no demuestra que no exista otra aclaración GS1. Tras identificar las URL directas allí enlazadas, se intentó una vez por HTTPS ordinario cada archivo: [XSD oficial](https://ref.gs1.org/standards/epcis/2.0.1/epcglobal-epcis-2_0.xsd) y [SHACL oficial](https://ref.gs1.org/standards/epcis/2.0.1/epcis-shacl.ttl). Ambos intentos devolvieron `curl: (56) CONNECT tunnel failed, response 403`, HTTP `000`, cero bytes y ninguna redirección seguida. El fallo no se elude ni se reintenta. La evidencia de respuesta y comandos está en [`acceso-gs1.txt`](acceso-gs1.txt). Por tanto, los bytes versionados no se comparan con el servidor vivo y no se afirma que el endpoint haya entregado la versión autorizada.

La [Recomendación W3C SHACL](https://www.w3.org/TR/2017/REC-shacl-20170720/) establece en §§2.2–2.3 la distinción entre `NodeShape` y `PropertyShape`, incluida la ubicación de `sh:path`; §3.4.2 describe el procesamiento de grafos de formas mal formados. El paquete previo documenta el error original de carga y sus localizadores (#123, luego integrado): `NodeShape` con `sh:path` y 32 hallazgos MetaSHACL. Este derivado responde: *¿puede expresarse una lectura estructuralmente válida sin eliminar las restricciones visibles?* No responde cuál corrección quiso publicar GS1 ni demuestra equivalencia semántica completa con una forma normativa corregida.

## Qué cambia el derivado

El diagnóstico del original, reejecutado con PySHACL 0.30.1, da 32 hallazgos: 20 `MaxCountConstraintComponent @ sh:path`, 1 `MinCountConstraintComponent @ sh:path`, 9 `MaxCountConstraintComponent @ sh:maxCount` y 2 `MaxCountConstraintComponent @ sh:minCount`. El archivo también declara 21 sujetos `NodeShape` con `sh:path`. Dos de esos sujetos (`SensorMetadataShape` y `SensorReportShape`) no aparecen como foco de hallazgo MetaSHACL, pues se usan como valores de `sh:property`; aun así su combinación declarada `NodeShape` + `sh:path` se normaliza a `PropertyShape`. Además, una forma ya tipada `PropertyShape` (`CertificationInfoShape`) se usaba como objeto de `sh:node`; y `SpecifySetOrUnsetShape`, que no tiene camino y representa una disyunción de nodo, se usaba como objeto de `sh:property`.

El script ejecuta 80 sustituciones registradas íntegramente en [`transformaciones.json`](transformaciones.json):

- 21 declaraciones de tipo `NodeShape` → `PropertyShape` para cada forma con `sh:path`;
- 58 usos `sh:node` → `sh:property` cuando el objeto declara `sh:path` (incluye la forma `CertificationInfoShape` ya tipada como propiedad);
- 1 uso `sh:property` → `sh:node` para `SpecifySetOrUnsetShape`, sin inventarle un camino.

Se quitan 80 triples estructurales y se agregan sus 80 sustitutos. Los 586 triples con predicados no estructurales —incluidos todos los caminos, cardinalidades, patrones, restricciones `sh:class`/`sh:nodeKind`, disyunciones y mensajes— se comparan exactamente y permanecen iguales. El script falla si aparece cualquier otro delta. El grafo derivado conserva 887 triples antes de validarlo; su hash canónico N-Triples es `cd3285f2da4fe23517456ae8aa39e8579a82563bc25833b7952222d9d631fbae`. El registro de operaciones contiene triples anteriores y sustitutos para revisar el parche sin redistribuir una copia completa del grafo GS1.

Esta transformación **no es una reparación oficial**. Cambiar `sh:node` por `sh:property` expresa una lectura composicional del camino declarado, y cambiar la referencia a `SpecifySetOrUnsetShape` preserva una disyunción evaluada en el nodo de disposición. El grafo inválido no permite demostrar que esas fueran las intenciones editoriales de GS1. Por eso “no se eliminaron restricciones declaradas” no significa “se demostró equivalencia semántica”.

## Ejecución y controles

Entrada principal: [`derivar_validar.py`](derivar_validar.py). El código no realiza solicitudes de red, sigue `owl:imports` ni modifica el directorio de artefactos original. Lee los siete JSON sintéticos existentes; para las entradas `sourceList`/`destinationList` aplica explícitamente el mapeo contextual `type` → `epcis:sourceOrDestinationType` que declara el contexto local (§/bloques de contexto en [`epcis-context.jsonld.jsonld`](https://github.com/xiidigital/PartyRole-Spec/blob/de739ec91e37f54a3e4d8901e4e73cf47242dce6/ref/src/EPICS/epcis-context.jsonld.jsonld#L150-L184)). Esta proyección local se usa para probar las formas; no es una prueba de conformidad del procesador JSON-LD ni una corrección del contexto.

Para reproducir desde la raíz de un checkout que incluya el snapshot:

```sh
python3 registro-investigacion/replicacion/29-epcis-shacl-derivado/derivar_validar.py
```

Instala el archivo de dependencias indicado antes de ejecutar. Versiones de la primera corrida: Python 3.12.14, PySHACL 0.30.1, RDFLib 7.6.0, lxml 6.1.1 y libxml2 2.14.6; las dependencias están fijadas en [`requirements.txt` del paquete EPCIS](../29-epcis/requirements.txt). El script también importa en memoria el runner XSD ya versionado y revalida los siete XML generados, con resolución cerrada a sus siete imports locales. No escribe fixtures ni resultados en ese paquete previo. El bloque XSD observa 6 aceptados/1 rechazado y conserva un error de `type_ausente`; repite la comprobación estructural de la línea base de #116, independientemente del archivo histórico de #104. Para SHACL, el programa verifica las huellas de entrada, clasifica los 32 errores del original, deriva, comprueba el diff exacto, ejecuta MetaSHACL en una copia y valida cada grafo sintético en una copia independiente de las formas. No guarda una instancia normativa ni una copia del grafo completo. Los resultados por caso, hallazgos normalizados, referencias de entrada, conteos, versiones y huellas están en [`resultados.json`](resultados.json); la réplica de salida se conserva en [`QA.txt`](QA.txt).

| Caso | Resultado observado | Alcance del control |
|---|---|---|
| Siete fixtures existentes: base; omisión de `owning_party`; discontinuidad B→D; destino vacío; tipo ausente; mismo valor con tipo `location`; tipo IRI personalizado | 6 conformes, 1 no conforme (`type_ausente`); el destino vacío queda sin expectativa semántica determinada | Reejecución de los fixtures sobre el grafo derivado; el tipo ausente genera `MinCount`. La conformidad del caso de destino vacío no prueba que el grafo contenga un extremo vacío. La discontinuidad entre eventos y la omisión de `owning_party` no son rechazadas. |
| Control nuevo: falta `sourceOrDestinationType` en RDF | No conforme, `MinCount` | Comprueba que la restricción de tipo sigue aplicada en el grafo directo. |
| Control nuevo: falta `sourceOrDestination` | No conforme, `MinCount` | Conserva el requisito de extremo presente. |
| Control nuevo: extremo representado por literal vacío | No conforme, `NodeKind` y patrón | Es un RDF sintético explícito, distinto del JSON con cadena vacía. |
| Control nuevo: dos valores de tipo | No conforme, `MaxCount` | Conserva la cardinalidad singular del tipo. |
| Control nuevo: `persistentDisposition` sin `set` ni `unset` | No conforme, restricción de nodo/disyunción | Confirma que la forma `SpecifySetOrUnsetShape` continúa aplicada. |
| Control nuevo: `persistentDisposition` con `set` | Conforme | Control positivo de una rama de la disyunción. |

En total, 13 casos: 7 conformes y 6 no conformes; las 12 expectativas determinadas se cumplieron y 1 expectativa se deja indeterminada. Son controles sintéticos, no datos de comercio real. Los resultados muestran que esta derivación retiene límites de cardinalidad y tipo para el grafo materializado, pero no prueba titularidad, custodia efectiva, continuidad entre eventos, identidad legal, mandato ni autorización.

El informe anterior registraba 889 triples tras la secuencia que usó para diagnosticar el original; esta corrida observa 887 al parsear los bytes fijados. MetaSHACL añade dos triples de vocabulario a la copia de validación cuando tiene éxito; el script los registra en `resultados.json` y nunca mezcla esa copia con el grafo derivado ni con la fuente. La diferencia con el conteo anterior queda documentada, no explicada retroactivamente como si se conociera su secuencia exacta.

## Cómo leerlo junto con XSD y JSON Schema

La reejecución actual reporta 7 fixtures XML: XSD 6 conformes/1 no conforme. #123 registra 7 fixtures JSON: JSON Schema Draft-07 5 conformes/2 no conformes; aquí no se repite JSON Schema. El SHACL original no llegó a evaluar instancias por el error al cargar; el resultado SHACL nuevo es 6 conformes/1 no conforme para las siete proyecciones RDF existentes, más seis controles directos de RDF (cinco no conformes y uno conforme). La cadena vacía en JSON no produce evidencia suficiente sobre un término RDF vacío; el control literal vacío nuevo sí detecta dos violaciones. Las cifras y casos no son equivalentes por formato, no son un benchmark de interoperabilidad ni una medición de datos reales.

```mermaid
flowchart TD
    A[TTL GS1 fijado por SHA-256] --> B[32 hallazgos MetaSHACL del original]
    B --> C[Parche declarativo de 80 sustituciones]
    C --> D[MetaSHACL conforme sobre grafo derivado]
    C --> E[13 grafos sintéticos]
    E --> F[7 conformes · 6 no conformes]
    D --> G[Interpretación estructural, no corrección GS1]
    F --> G
    G --> H[#117: evidencia nueva, conformidad normativa aún no demostrada]
    I[XSD/JSON Schema previos] -. resultados separados .-> J[No equiparar aceptación]
    K[XSD de la entrega fijado por SHA-256] --> L[#116: línea base estructural cotejada]
```

## Determinación por solicitud

- **#117:** nueva evidencia técnica reproducible: un grafo derivado de todos los 887 triples pasa MetaSHACL y conserva las restricciones explícitas, y los controles negativos detectan los fallos prefijados. Esto permite revisar una interpretación de cómo reestructurar los shapes, no afirmar conformidad del SHACL GS1 ni cerrar la discrepancia normativa. Para afirmar corrección normativa aún hace falta una revisión/edición de GS1 o una aclaración oficial sobre estas relaciones.
- **#116:** la reejecución técnica local confirma que el XSD entregado en `de739ec` compila con sus siete dependencias cerradas y acepta 6/7 XML sintéticos; el SHA-256 `95739038…b8453` no coincide con el `5c91229c…ed2b` registrado para #104. No están conservados los cinco XML históricos. El catálogo oficial confirma que se ofrece EPCIS 2.0.1, pero la descarga ordinaria de la URL XSD exacta devolvió 403/HTTP 000 y no comparó bytes. El [cierre de #116](https://github.com/xiidigital/PartyRole-Spec/issues/116#issuecomment-7757861900) fija esta copia como línea base reproducible. La procedencia binaria frente a GS1 y la huella de #104 se conservan como límites históricos, no como requisitos del nuevo ensayo.

**Conclusión para #29:** EPCIS muestra que las funciones de origen/destino (`owning_party`, `possessing_party`, `location`) describen tipos contextuales dentro de eventos y pueden ser comprobadas estructuralmente cuando se materializan como los caminos del grafo; eso no crea una asignación persistente Party–Role ni enlaza por sí solo acontecimientos, títulos o autoridad. La evidencia añade un límite de calidad del artefacto SHACL, pero no altera la cautela de no unificar identidad de parte, tipo de función, evento contextual y evidencia externa.
