# PartyRelationship en OFBiz 24.09.09: cotejo estático

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [SRC-0010](../../../02-bibliografia/SRC-0010.md) · [Apache OFBiz, release24.09.09](https://github.com/apache/ofbiz-framework/tree/71067f24d15fb567b00af4dedba5b6a626d2051b).

## Revisión fijada y reproducción

La etiqueta oficial `release24.09.09` resuelve al commit `71067f24d15fb567b00af4dedba5b6a626d2051b`. La lectura se limita a código fuente oficial público; no se copió código fuente ni se ejecutó la aplicación.

Para reproducir la inspección en un checkout temporal del repositorio Apache:

```sh
git clone --filter=blob:none --no-checkout https://github.com/apache/ofbiz-framework.git ofbiz-audit
cd ofbiz-audit
git fetch --depth=1 origin 71067f24d15fb567b00af4dedba5b6a626d2051b
test "$(git rev-parse FETCH_HEAD^{commit})" = 71067f24d15fb567b00af4dedba5b6a626d2051b
```

Abrir los siguientes rangos fijados al commit (los enlaces llevan al mismo objeto):

| Ruta y líneas | Elemento que se revisa |
|---|---|
| [`services.xml` 379–450](https://github.com/apache/ofbiz-framework/blob/71067f24d15fb567b00af4dedba5b6a626d2051b/applications/party/servicedef/services.xml#L379-L450) | Nombres de servicio de alta, actualización y baja; autorización y permisos declarados. |
| [`PartyServicesScript.groovy` 431–483](https://github.com/apache/ofbiz-framework/blob/71067f24d15fb567b00af4dedba5b6a626d2051b/applications/party/src/main/groovy/org/apache/ofbiz/party/party/PartyServicesScript.groovy#L431-L483) | Implementaciones `createPartyRelationship`, `updatePartyRelationship` y `deletePartyRelationship`. |
| [`PartyRelationshipServices.java` 51–100](https://github.com/apache/ofbiz-framework/blob/71067f24d15fb567b00af4dedba5b6a626d2051b/applications/party/src/main/java/org/apache/ofbiz/party/party/PartyRelationshipServices.java#L51-L100) | Servicio distinto que cierra una relación activa y crea otra para mantener episodios. |
| [`party-entitymodel.xml` 2301–2344](https://github.com/apache/ofbiz-framework/blob/71067f24d15fb567b00af4dedba5b6a626d2051b/applications/datamodel/entitydef/party-entitymodel.xml#L2301-L2344) | Campos y clave primaria compuesta de `PartyRelationship`. |
| [`entitymodel.xsd` 163–168](https://github.com/apache/ofbiz-framework/blob/71067f24d15fb567b00af4dedba5b6a626d2051b/framework/entity/dtd/entitymodel.xsd#L163-L168) | El valor por defecto de `enable-audit-log` es falso. |
| [`GenericDelegator.java` 2544–2608](https://github.com/apache/ofbiz-framework/blob/71067f24d15fb567b00af4dedba5b6a626d2051b/framework/entity/src/main/java/org/apache/ofbiz/entity/GenericDelegator.java#L2544-L2608) | `EntityAuditLog` se genera para campos cuyo modelo activa esa opción. |
| [`controller.xml` 643–671](https://github.com/apache/ofbiz-framework/blob/71067f24d15fb567b00af4dedba5b6a626d2051b/applications/party/webapp/partymgr/WEB-INF/controller.xml#L643-L671) | Rutas de interfaz Partymgr hacia los servicios. |

Para volver a mostrar un rango localmente: `git show 71067f24d15fb567b00af4dedba5b6a626d2051b:RUTA | nl -ba | sed -n 'INICIO,FINp'`, sustituyendo `RUTA`, `INICIO` y `FIN` por una fila de la tabla.

## Lectura del modelo y servicios

`PartyRelationship` identifica una fila por la clave compuesta `partyIdFrom`, `partyIdTo`, `roleTypeIdFrom`, `roleTypeIdTo` y `fromDate`. `thruDate` no forma parte de la clave.

| Operación | Servicio | Consecuencia que describe el código fijado |
|---|---|---|
| Alta | `createPartyRelationship` | Si falta `fromDate`, asigna el momento actual; valores omitidos de los tipos de rol usan `_NA_`. Consulta relaciones vigentes con los mismos extremos y tipos y solo crea si no encuentra una. |
| Actualización | `updatePartyRelationship` | Recupera la fila por parámetros de identificación y guarda campos no pertenecientes a la clave. `thruDate` puede cambiar; `fromDate`, como parte de la clave, no se modifica mediante este servicio. |
| Baja | `deletePartyRelationship` | Llama a `remove()` sobre la fila. El código describe borrado de esa fila, no su cierre mediante `thruDate`. |
| Cierre y alta | `createUpdatePartyRelationshipAndRoles` | Ruta separada: obtiene relación activa, le asigna `thruDate` y crea una relación nueva; registra episodios, no un historial de cambios por `EntityAuditLog`. |

La definición `PartyRelationship` no marca campos con `enable-audit-log="true"` y el XSD da valor por defecto falso. El `GenericDelegator` recorre los campos y solo registra los que tienen la opción activa. Por tanto, el cotejo estático no espera entradas de auditoría para esos campos en este modelo; no se verificó una corrida ni el contenido persistido de `EntityAuditLog`.

## Límite de la evidencia

Es una lectura de código del commit fijado. No hubo instalación, llamadas a servicios, transacciones, consulta de base de datos, snapshots antes/después ni medición de auditoría. Las consecuencias dinámicas, validaciones adicionales y configuración de una instalación quedan sin comprobar; no se presenta código como conducta observada.
