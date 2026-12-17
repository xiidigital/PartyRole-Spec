# Recuperación por procedencia tras una proyección UBL

**Ensayo sintético · PR-10 / [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [issue específico #165](https://github.com/xiidigital/PartyRole-Spec/issues/165).** Reutiliza C1 integrado en [#160](https://github.com/xiidigital/PartyRole-Spec/pull/160), fijado en el árbol `037bbc6cf0e3b515747e9fe2cd64cea7999cce5a`, y las asignaciones sintéticas `PR-A` y `PR-B`. El reclamo de este bloque está en [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7798396456). No cambia la matriz; solo añade referencias de seguimiento a la fila PR-10 de STATUS y del índice.

## Pregunta y alcance

El caso C1 de #160 demuestra que dos asignaciones TMF669 distintas pueden producir el mismo fragmento sintético `Invoice/AccountingSupplierParty`; al invertir solo el mensaje no se recuperan `PartyRole.id`, el contexto ni el intervalo de una asignación. #95 ya comprobó que omitir procedencia altera una consulta de auditoría. Este microcontrol prueba la distinción adicional: qué conjunto de registros puede recuperarse desde una **tabla externa de correspondencia versionada y con clave exacta**, y qué queda irresoluble si solo se conserva el mensaje o se consulta una clave ambigua.

Todo dato del paquete es sintético. La tabla v1.0.0 no es un campo de UBL, TMF669, ORG ni ARTS, ni un requisito de esos estándares; simula una anotación de procedencia ajena a los mensajes.

## Casos

1. **Positivo, clave exacta:** la fila de procedencia identifica la versión de tabla, el documento, la ruta, la huella SHA-256 del fragmento y el conjunto de IDs fuente registrado. El verificador resuelve `PR-A` y `PR-B` en el inventario sintético y devuelve esos registros como el conjunto que la tabla declara asociado a la proyección.
2. **Negativo, mensaje solo:** el fragmento no contiene los IDs de asignación ni la tabla externa. La salida no recupera ningún registro fuente ni afirma que no existan candidatos.
3. **Negativo, identificador ambiguo:** buscar solo por parte `P-17` y etiqueta `Supplier` coincide con ambos registros. La salida enumera esos candidatos, pero no declara recuperado un vínculo exacto al documento.
4. **Control de mutación:** se cambia `P-17` por `P-18` en una copia del fragmento y se conserva intacta la tabla. El XML sigue siendo parseable, pero su huella de bytes difiere y la clave compuesta no encuentra la fila anterior.

El positivo recupera el conjunto declarado por la tabla, no una asignación “usada” o “participante”. El inventario contiene intervalos sintéticos que se muestran como datos de los registros; el control no decide vigencia efectiva. Ningún caso permite inferir ejercicio, autoridad, mandato, cumplimiento ni identidad legal.

```mermaid
flowchart LR
  U[Fragmento UBL sintético<br/>INV-2026-42 / AccountingSupplierParty] --> K{¿Hay correspondencia externa?}
  K -->|Clave compuesta exacta + v1.0.0| P[Recuperar IDs registrados<br/>PR-A y PR-B]
  K -->|Solo mensaje| M[No se recupera un ID fuente]
  K -->|Parte + etiqueta ambiguas| A[Dos candidatos<br/>sin enlace exacto al documento]
  K -->|Fragmento cambia; tabla fija| X[Huella distinta<br/>cero coincidencias]
  P --> L[Límite: conjunto registrado<br/>no prueba cuál actuó]
```

## Reproducción

Requiere Python 3 estándar; no consulta red, servicios ni fuentes externas. Desde este directorio:

```sh
python3 verificar.py entrada.json > /tmp/partyrole-provenance-run-1.json
python3 verificar.py entrada.json > /tmp/partyrole-provenance-run-2.json
cmp /tmp/partyrole-provenance-run-1.json /tmp/partyrole-provenance-run-2.json
cmp /tmp/partyrole-provenance-run-1.json traza-1.json
cmp /tmp/partyrole-provenance-run-2.json traza-2.json
sha256sum -c SHA256SUMS
```

La repetición comprueba consistencia interna del fixture sintético. N1 inspecciona los valores de identificador del XML parseado y comprueba que no estén presentes los IDs fuente. El control de mutación solo verifica que un cambio de bytes invalida la huella exacta de la tabla fija; no evalúa equivalencia XML ni valida XSD, conformidad con TMF, conservación real de una bitácora o conducta de una implementación.

## Resultado e interpretación

La prueba cambia la decisión de evidencia solo en este punto: una transformación no inyectiva puede recuperar el conjunto de IDs que una tabla de procedencia externa conserva bajo una clave compuesta verificable; sin la tabla no hay recuperación, y con clave no única el resultado es ambiguo. Preservar IDs fuente y procedencia permite localizar registros, pero no convertirlos en evidencia de cuál fue seleccionado o intervino en la factura. El control no modifica el resultado de la proyección ni añade semántica a las ontologías cotejadas. El control de mutación prueba igualdad de bytes por SHA-256, no equivalencia semántica entre documentos XML.

Antecedentes: [#95, control de omisión de procedencia en auditoría](https://github.com/xiidigital/PartyRole-Spec/issues/95#issuecomment-7712225581) · [#158, distinción org:Role/TMF669 PartyRole](https://github.com/xiidigital/PartyRole-Spec/pull/158) · [#160 y matriz direccional integrada](https://github.com/xiidigital/PartyRole-Spec/blob/037bbc6cf0e3b515747e9fe2cd64cea7999cce5a/registro-investigacion/replicacion/29-partyrole-traduccion-direccional/README.md#casos-sintéticos-y-pérdida-de-ida-y-vuelta) . La [bitácora del ensayo](bitacora.md) registra la procedencia, las dos corridas y sus límites. El PR también agrega dos enlaces de seguimiento a la fila PR-10 en [STATUS](../../../STATUS.md#pr-10) y el [índice](../../../incidencias/indice.md#pr-10); no cambia otros registros maestros ni la bitácora general.
