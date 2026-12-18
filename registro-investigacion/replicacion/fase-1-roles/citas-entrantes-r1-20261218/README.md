# Rastreo entrante OpenAlex: primera tanda y cribado inicial

**Estado:** contenido del PR #181, listo para revisión; no es una decisión de inclusión final ni cierre de rastreo. **Alcance:** primera tanda de `cites` para cuatro fuentes del piloto con P/I documentado, seguida de cribado inicial del lote por título y metadatos. No se repitieron consultas para este cribado. No se consultaron resúmenes ni textos completos de las 163 obras citantes.

## Semillas y ejecución ya registrada

Los cuatro IDs de semilla se cotejaron por ID, título, autor inicial, año y DOI contra los registros versionados y los metadatos HTTP 200 recuperados en el bloque de consulta previo. En `piloto.csv` y `piloto-cierre-fase-0.csv` figuran P/I. No se conserva credencial ni cursor; las URL archivadas no contienen secretos. Las cuatro consultas registradas fueron de una página cada una, con `cites:<ID>`, `to_publication_date:2026-12-12`, `per_page=100`, HTTP 200. No se vuelve a consultar OpenAlex en la reproducción local.

| Semilla | HTTP | Total declarado | Filas de la p. 1 |
|---|---:|---:|---:|
| W2121939662 | 200 | 87 | 87 |
| W2099405401 | 200 | 68 | 68 |
| W2760571717 | 200 | 11 | 11 |
| W2804814898 | 200 | 1 | 1 |
| **Total** | **4/4** | **167 pares** | **167 pares** |

## Reconciliación antes del cribado

Los 167 pares semilla→citante corresponden a 163 IDs OpenAlex de obras. Cuatro IDs citan dos semillas (Loebe y Boella): W1522799395, W1796076224, W2276825710 y W2998269553. Se mantienen como ocho relaciones semilla→obra y cuatro obras, no se colapsa la procedencia por par. El inventario único contiene 115 DOI normalizados distintos y 48 claves distintas sin DOI; en este lote no hay colisiones internas en las claves de deduplicación.

Cuatro de las 163 obras ya tenían un registro cotejable y se marcan D, sin borrar sus pares:

- **Dos coincidencias con lotes previos:** W1522799395 aparece por DOI en Crossref E-05 del 16 dic., p. 1, fila 96; W3208105654 aparece por ID en OpenAlex E-05 del 12 dic., p. 1, fila 46.
- **Dos coincidencias con registros existentes:** W2195035250 corresponde por DOI a SRC-0144, que permanece como candidata dirigida con texto completo pendiente; W3135634956 corresponde por DOI a SRC-0003, semilla ya registrada.

No se encontraron otras coincidencias exactas por DOI o ID con los cinco lotes E-05 consultados. Esta comparación es con esos archivos versionados, no certifica que las 163 obras sean nuevas frente a un corpus exhaustivo.

## Cribado inicial de las 163 obras

Se aplicaron exclusivamente las etiquetas de etapa 1 del protocolo vigente: **D** para duplicado exacto con enlace al registro, **E1** para título/metadatos inequívocamente fuera de tema, y **P** cuando el título propone un constructo técnicamente plausible o hay duda. No se asignó E2 usando títulos, ni A/L porque no se intentó acceso a texto o traducción. Los dudosos pasan a texto; P significa «pasa de etapa 1», no «incluido».

| Decisión por obra única | Cantidad | Tratamiento |
|---|---:|---|
| D | 4 | Registro existente o lote previo identificado; se conserva cada par y procedencia. |
| E1 | 12 | Títulos de dominios claramente alejados de parties y roles; motivo individual en CSV, siempre provisional a nivel de metadatos. |
| P | 147 | Conserva para revisión posterior; motivo individual en CSV. Sin resumen/texto cotejado ni inclusión final. |
| **Total** | **163** | Las 167 relaciones semilla→obra permanecen en `pares-semilla-citante.csv`. |

La lista E1 se limita a títulos inequívocos de semántica de caracteres, biología, medicina, materiales, agrosistemas, numerales, percepción de color, desarrollo IoT/manufactura, biología/biomedicina, organismos marinos o ECG, numerales, y un texto centrado en una persona. Se mantienen en P los títulos de espacios habitables extremos y el cotejo de ontología lingüística por ambigüedad contextual/técnica. Un título con términos como ciudad, contexto, función, ontología, agentes o roles, o cuya pertinencia sea dudosa, se deja en P. No se pretende que una lectura de título sustituya la etapa de texto completo.

### Prioridades de lectura, no conclusiones

Siete P se priorizan porque sus títulos apuntan directamente a cuestiones del modelo. No se afirma que el texto sostenga esos mecanismos:

- W2652434462: teoría, método y evidencia para representar roles; posible aporte a RQ-03/RQ-04.
- W1895539387: familia de metamodelos de roles; posible identidad/tipo y representación.
- W2793643377: enactment de roles de protocolo y compromisos; posible distinción entre función, compromiso y acto.
- W2033588051: asignación de roles multiagente; posible mecanismo de asignación y contexto.
- W1949805628: marco general de modelado de roles; posibles unidades e identidad.
- W4312790423: poderes y sujeción jurídica; posible contraste entre facultad, rol y acción.
- W7163952518: patrones conductuales de roles en datos de eventos; posible contraste entre asignación y actividad observada.

En cada caso falta leer el resumen/texto, fijar pasajes, versión, derechos y pertinencia frente a las preguntas vigentes. El CSV no convierte prioridad en elegibilidad final.

## Coincidencias de título no fusionadas

`posibles-variantes-sin-fusionar.csv` deja tres pares separados: los dos registros Goyer de *An Ontology for Healthcare Systems*; dos títulos/registro de capítulo para Guarino *Artefactual Systems, Missing Components and Replaceability*; y Toyoshima 2018 *Three Facets of Roles in Foundational Ontologies* frente a la obra SRC-0003 de 2021. Las señales de título/autor no prueban que sean una misma edición u obra. Permanecen separadas; las dos filas Goyer y Guarino están P, y la obra Toyoshima 2021 conserva D hacia SRC-0003 mientras la variante 2018 queda P. No se fusionan las variantes por semejanza de título.

## Trubina y Witt

No son resultados de esta tanda: las consultas se limitaron a cuatro IDs confirmados. Sus registros históricos muestran A en el primer pase y P/I en el cierre del piloto, con lecturas dirigidas documentadas para Trubina (pp. 112–114) y Witt 2023 (pp. 12–16, 40–44 y 119–122; #79/#81). El estado histórico de acceso, la lectura dirigida y su pertinencia/posición en el rastreo actual son dimensiones distintas. No se cambiaron las fichas ni se afirma inclusión final.

## Control reproducible

Desde cualquier directorio dentro de un clon limpio del repositorio:

```sh
repo_root="$(git rev-parse --show-toplevel)"
package_dir="$repo_root/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218"
cd "$package_dir"
sha256sum -c SHA256SUMS
python3 verificar_paquete.py --repo "$repo_root"
```

El comando usa el directorio versionado del paquete y la raíz del clon detectada por Git; no depende de una ruta de trabajo externa.

El control es offline: reconcilia las cuatro semillas con los registros locales, vuelve a contar pares/obras, aplica los cotejos exactos de duplicados, y comprueba que las 163 obras tienen decisión y razón, que no se fusionan las tres variantes dudosas y que las siete prioridades siguen P y sin lectura. No reconstruye las respuestas del proveedor ni certifica consultas nuevas.

```mermaid
flowchart LR
  S[4 semillas piloto P/I] --> Q[4 consultas cites ya registradas]
  Q --> P[167 pares preservados]
  P --> U[163 IDs de obra]
  U --> D[4 D enlazados]
  U --> E[12 E1 motivados]
  U --> R[147 P; sin resumen/texto leído]
  R --> T[lectura de texto pendiente]
  T -. no equivale .-> I[inclusión final]
```

## Límites y siguiente bloque

Esta tanda no es el rastreo entrante completo: solo cubre cuatro semillas, primera página por semilla. El protocolo exige seguir las obras que queden elegibles y repetir sobre incorporaciones hasta una ronda completa sin nuevas obras elegibles; las cuatro P/I del piloto aún no convierten esa cadena en cobertura exhaustiva. Trubina/Witt requieren una decisión explícita y documentada de posición para el rastreo, sin alterar sus estados históricos. Las decisiones E-08 no están ratificadas; no se ejecutó E-08 ni se reanudaron búsquedas E-05. Las 13 filas/10 obras del cruce piloto documentado para el corte E-08 anterior no se heredan ni se tratan como inclusiones en este lote de citas.
