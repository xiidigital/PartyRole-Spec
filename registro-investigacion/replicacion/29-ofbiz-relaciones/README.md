# PartyRelationship en OFBiz 24.09.09: cotejo estático reproducible

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · seguimiento de revisión de [#163](https://github.com/xiidigital/PartyRole-Spec/pull/163) · [SRC-0010](../../../02-bibliografia/SRC-0010.md).

## Edición y resguardo

Se verificó la etiqueta oficial `release24.09.09` en `71067f24d15fb567b00af4dedba5b6a626d2051b`. Los insumos de texto utilizados están preservados sin transformación en [`ref/pub/SRC-0010_ofbiz-71067f24_manifest.json`](../../../ref/pub/SRC-0010_ofbiz-71067f24_manifest.json): seis archivos de código/configuración, además del modelo `party-entitymodel.xml`, `LICENSE` y `NOTICE` que ya existían. Para estos tres últimos, blob Git y SHA-256 coinciden exactamente con la revisión indicada; no se agregó una segunda copia. Cada archivo de código conserva su encabezado ASF y la licencia Apache 2.0. No se incluyen binarios, PDFs ni dependencias.

El manifiesto registra ruta original, blob Git, SHA-256, tamaño, ruta archivada y condición de reutilización. [`SHA256SUMS`](../../../ref/pub/SRC-0010_ofbiz-71067f24_SHA256SUMS) verifica las copias y los tres elementos reutilizados. La verificación descarga solo el objeto Git y los blobs de texto indicados; no usa el visor web para decidir qué líneas contiene el objeto.

Las copias son exactas, por lo que conservan cuatro líneas con espacios finales que ya están en los blobs oficiales (`entitymodel.xsd` tres, `services.xml` una). No se normalizan: `git diff --check` se ejecuta sobre la documentación y el manifiesto, excluyendo las instantáneas de referencia.

## Reproducción desde un checkout limpio

Requiere Git y Python 3 estándar. Desde la raíz de un checkout limpio del repositorio PartyRole-Spec, ejecutar dos veces:

```sh
python3 registro-investigacion/replicacion/29-ofbiz-relaciones/verificar_archivo.py
python3 registro-investigacion/replicacion/29-ofbiz-relaciones/verificar_archivo.py
```

Cada ejecución crea un directorio temporal nuevo y obtiene solo `release24.09.09` del repositorio oficial Apache con `--filter=blob:none --depth=1`. El verificador confirma la etiqueta/commit, los IDs de blob de `git rev-parse <commit>:<ruta>`, la salida binaria de `git show <commit>:<ruta>`, la copia local byte por byte, los SHA-256 y los anclajes de símbolo y líneas. No imprime el código fuente.

Para inspeccionar una sola localización manualmente, primero comprobar su blob y después emitir únicamente el rango requerido:

```sh
tmp=$(mktemp -d)
git init --bare -q "$tmp/ofbiz.git"
git -C "$tmp/ofbiz.git" remote add origin https://github.com/apache/ofbiz-framework.git
git -C "$tmp/ofbiz.git" fetch --filter=blob:none --depth=1 origin refs/tags/release24.09.09:refs/tags/release24.09.09
commit=$(git -C "$tmp/ofbiz.git" rev-parse 'refs/tags/release24.09.09^{commit}')
test "$commit" = 71067f24d15fb567b00af4dedba5b6a626d2051b
path=applications/party/src/main/groovy/org/apache/ofbiz/party/party/PartyServicesScript.groovy
git -C "$tmp/ofbiz.git" rev-parse "$commit:$path"
git -C "$tmp/ofbiz.git" show "$commit:$path" | nl -ba | sed -n '431,450p'
rm -rf "$tmp"
```

## Anclajes verificables del objeto fijado

| Ruta original | Símbolo o elemento | Líneas impresas con `nl -ba` | Conclusión estática examinada |
|---|---|---:|---|
| `applications/party/servicedef/services.xml` | Servicios `createPartyRelationship`, `updatePartyRelationship`, `deletePartyRelationship`; servicio separado `createUpdatePartyRelationshipAndRoles` | 380–381; 393–394; 408–409; 439–440 | Motor, método enlazado y autorización declarada. |
| `applications/party/src/main/groovy/org/apache/ofbiz/party/party/PartyServicesScript.groovy` | `createPartyRelationship`; `updatePartyRelationship`; `deletePartyRelationship` | 431–450; 455–466; 472–482 | Alta consulta relaciones vigentes; actualización guarda campos no PK; baja llama `remove()`. |
| `applications/party/src/main/java/org/apache/ofbiz/party/party/PartyRelationshipServices.java` | `createUpdatePartyRelationshipAndRoles` | 57–118; en particular `thruDate`/`store()` 94–96 y alta 99–100 | Servicio especial que cierra una relación activa y luego intenta crear otra. |
| `applications/datamodel/entitydef/party-entitymodel.xml` | Entidad `PartyRelationship`, campos y clave compuesta | 2301–2344 | `fromDate` forma parte de la clave; `thruDate` no. Archivo existente reutilizado byte por byte. |
| `framework/entity/dtd/entitymodel.xsd` | atributo `enable-audit-log` | 163–168 | El valor predeterminado declarado es `false`. |
| `framework/entity/src/main/java/org/apache/ofbiz/entity/GenericDelegator.java` | `createEntityAuditLogAll`; `createEntityAuditLogSingle` | 2544–2551; 2562–2623 | El código recorre campos y crea auditoría solo cuando `getEnableAuditLog()` es verdadero. |
| `applications/party/webapp/partymgr/WEB-INF/controller.xml` | rutas de alta, actualización y baja | 643–669 | Enlaces de la interfaz a los servicios declarados. |

Los siete objetos fuente tienen sus blob IDs y huellas individuales en el manifiesto. Los IDs de los dos archivos que motivaron las observaciones de revisión son `78528f9de37554b711e5c5ae1700c2ebf563d8fe` (`PartyServicesScript.groovy`) y `ea2e46438d0e62a2cff97eff63886e473cc29e38` (`GenericDelegator.java`). En esos objetos fijados, los métodos comienzan en las líneas 431, 455, 472, 2544 y 2562, respectivamente; `createEntityAuditLogSingle` termina en la línea 2623, después de la línea 2577. La inspección local confirma las ubicaciones sin depender de los comentarios del visor web.

## Lectura y límites

`PartyRelationship` identifica la fila mediante `partyIdFrom`, `partyIdTo`, `roleTypeIdFrom`, `roleTypeIdTo` y `fromDate`. `thruDate` queda fuera de la clave. El servicio ordinario de actualización no modifica campos PK; el de baja elimina la fila. El servicio especial cierra por `thruDate` y crea una fila nueva. La declaración de `PartyRelationship` no activa `enable-audit-log` en sus campos, y el esquema fija `false` por defecto; el código Java condiciona la generación a esa opción.

Esto es evidencia del código fuente fijado y sus declaraciones, no comportamiento ejecutado. No se instaló OFBiz ni se observaron transacciones, base de datos, respuestas de servicio o registros persistidos de `EntityAuditLog`. Tampoco se infiere conducta real, autoridad, ejercicio o vigencia legal. La prueba repetida valida identidad de objetos, archivo y localizadores; no ejecuta los servicios.
