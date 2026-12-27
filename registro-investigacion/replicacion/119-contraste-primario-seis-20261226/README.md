# PR-11 / #119 · Contraste primario documental de seis candidatos (corrección P1)

**Consulta histórica: 26 diciembre 2026, Ciudad de México (27 UTC para el complemento).** Esta corrección sustituye las afirmaciones anteriores no respaldadas por copia exacta cuya licencia esté acreditada. No realizó ejecución, instalación, prueba de producto, nuevo escenario H-11, diseño de especificación, implementación ni candidatura. No es una modificación del piloto académico ni de PR-10/#29.

## Cobertura real de este corte

**Tres comparadores tienen evidencia documental reproducible** mediante archivos de fuente conservados, no por ejecución de implementaciones:

| Comparador | Referencia fijada y fuente reproducible | Alcance |
|---|---|---|
| CloudEvents | [SRC-0393 · core v1.0.2, spec.md](../../../ref/pub/SRC-0393_cloudevents-spec-v1.0.2/cloudevents/spec.md), commit fc1f6f31f5f011a72183f1bcea20c987cb683ade | Formato de evento, identificación y metadatos de contexto; no autenticación de parte ni prueba de ejercicio. |
| OpenFeature | SRC-0394 · spec v0.9.0, commit d5b0a734d8cb9b42bf89be2a97c627f58208e811: [evaluación](../../../ref/pub/SRC-0394_openfeature-spec-v0.9.0/specification/sections/01-flag-evaluation.md), [contexto](../../../ref/pub/SRC-0394_openfeature-spec-v0.9.0/specification/sections/03-evaluation-context.md), [tracking](../../../ref/pub/SRC-0394_openfeature-spec-v0.9.0/specification/sections/06-tracking.md) | Evaluación/contexto y tracking, con niveles normativos y estabilidad diferenciados; no ejecución de proveedor/SDK ni permiso jurídico. |
| OpenFGA | [SRC-0395 · server v1.23.1, go.mod L33](../../../ref/pub/SRC-0395_openfga-server-v1.23.1/go.mod#L33), commit 2f3bd388f00604caa20addd228f0014c8519a8d9, fija SRC-0396 API (commit f153694bfc20f7be303e33cabe72b668596c5a06): [contrato](../../../ref/pub/SRC-0396_openfga-api-f153694bfc20/openfga/v1/openfga_service.proto), [modelo](../../../ref/pub/SRC-0396_openfga-api-f153694bfc20/openfga/v1/authzmodel.proto), [tuplas](../../../ref/pub/SRC-0396_openfga-api-f153694bfc20/openfga/v1/openfga.proto) | Estructura técnica de objeto/usuario, relación, contexto, resultado de consulta y cambio de tupla; no se afirma comportamiento del servidor, efimeridad o precedencia, semántica de rol/asignación institucional ni acto/mandato. |

**Los otros tres comparadores: ND documental.** Se localizaron históricamente referencias a OPA v1.23.3, SPIRE v1.17.0 y Keycloak 26.8.4. No hay copia exacta de la documentación efectivamente leída ni licencia/atribución de esa manifestación acreditada, por lo que no se asigna ninguna capacidad a esos releases ni a guías vivas/anteriores. Las 18 filas del [complemento corregido](matriz-opa-spiffe-keycloak.md) son ND. Identificar versiones no confirma disponibilidad, edición del texto ni conformidad. Las anteriores guías web y registros de releases se mantienen **solo como antecedente fechado no reproducible**: no son sustento de una afirmación evaluable, ni se recuperaron retrospectivamente como si fueran la consulta anterior.

## Artefactos y derechos

- [Fuentes primarias CE/OF/FGA](fuentes-primarias.csv): 20 entradas, de las cuales 13 apuntan a copias exactas y 7 son antecedentes web no archivados. En las copias se fija commit completo, blob Git, SHA-256 y ruta.
- [Manifiesto de copias aptas](manifest-copias-aptas.csv): 8 archivos sustantivos ya consultados, 4 archivos LICENSE Apache-2.0 y el NOTICE.txt original de OpenFGA API, copyright 2022 Okta, Inc. Los 13 se conservan en el árbol ref/pub bajo SRC-0393–0396. No se alteraron los bytes ni los avisos de fuente. Se mantienen licencias, atribución y NOTICE junto a los originales; no se copian fuentes dinámicas, dependencias externas ni emplean licencias de software para autorizar otra manifestación. No se afirma que las fuentes sean la última edición a una fecha distinta de la consulta.
- La [lectura corregida CE/OF/FGA](lectura-ce-of-fga.md) delimita el material y su lectura; [matriz documental CE/OF/FGA](matriz-documental.csv), [observaciones no copiadas CE/OF/FGA](observaciones-ce-of-fga-no-copiadas.csv).
- [Matriz complementaria revisada OPA/SPIRE/Keycloak](matriz-opa-spiffe-keycloak-revision.csv), [observaciones no copiadas](observaciones-opa-spiffe-keycloak-no-copiadas.csv), [manifiesto vacío de copias aptas del complemento](manifest-copias-aptas-opa-spiffe-keycloak.csv).
- [Cuatro filas de catálogo propuestas](catalogo-propuesto.csv) reservan SRC-0393–0396 solamente como fuentes documentales complementarias de PR-11. No son decisiones I ni entradas del piloto y no entran en E-05/E-06 o en conteos RQ60. La incorporación al catálogo maestro es una operación independiente de conciliación.

## Síntesis de estados documentales

C señala representación acotada y documentada en la fuente exacta; NA indica función ajena al propósito de ese artefacto, no incapacidad de una composición; ND significa evidencia insuficiente, no inexistencia o brecha. L exigiría una pérdida local bajo una transformación especificada; no se asigna sin prueba.

| Distinción | CloudEvents | OpenFeature | OpenFGA | OPA | SPIFFE/SPIRE | Keycloak |
|---|---|---|---|---|---|---|
| Identidad técnica | C | C | C | ND | ND | ND |
| Contexto y temporalidad | C | C | C | ND | ND | ND |
| Permiso | NA | NA | C | ND | ND | ND |
| Asignación / rol | ND | ND | ND | ND | ND | ND |
| Responsabilidad / mandato | ND | ND | ND | ND | ND | ND |
| Acto / ejercicio | C (representación) | C (tracking, experimental) | ND | ND | ND | ND |

**18 filas CE/OF/FGA: 9 C acotados, 7 ND, 2 NA, 0 L.** Más 18 filas ND del complemento; total 36 filas: 9 C, 25 ND, 2 NA, 0 L. Todos los resultados H-11 son ND, no una evaluación de interoperabilidad ni una suma de pruebas independientes. Los C sobre actos solo representan la ocurrencia descrita o tracking declarativo con límites de soporte, no demuestran actuación por parte identificada ni ejercicio de rol vigente.

## H-11 y puertas

H-11 indeterminada: cero nuevos escenarios reproducidos. No es evidencia de brecha, necesidad ni elegibilidad. La puerta 1 sigue abierta: se requieren fuentes exactas legítimas para los tres pendientes, delimitación de los ámbitos IAM/OIDC/RBAC/ABAC/ReBAC/delegación y comparación de composiciones en escenarios reproducibles; la puerta 2 permanece abierta y condicionada a dos escenarios independientes y evaluación de alternativas; puerta 3 abierta y condicionada a justificar la necesidad antes de cualquier evaluación institucional. No se solicita candidatura CNCF, no se realiza implementación, no se atribuyen resultados de #29 al nuevo contraste ni se suma a la selección de Fase 1.

## Verificar este expediente sin red

Desde este directorio (dentro de un checkout completo o del candidato local):

    python3 verificar.py
    sha256sum -c SHA256SUMS

El verificador coteja hashes Git/SHA-256 originales, commits, rutas, avisos, catálogo propuesto, localizadores de líneas, referencias Markdown internas y correspondencia de los estados. No ejecuta productos, no solicita red, no valida conformidad normativa ni reproduce consultas web históricas. El resultado y manifiesto local son [verificacion.json](verificacion.json) y [SHA256SUMS](SHA256SUMS). Corresponden solamente a este expediente.
