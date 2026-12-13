# IFC 4.3 ADD2 y el alcance temporal de una asignación

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#procesos-y-servicios-profesionales) · [Matriz](matriz-contrastes.md#dos-episodios) · [SRC-0114](fuentes.csv) · [S-0164–0169](../registro-investigacion/bitacora-busquedas.csv)

## Edición y evidencia

Corte del 13 de diciembre de 2026. Intercambio de modelos de información de construcción (BIM). Se fijó la publicación IFC 4.3.2.0 del repositorio de buildingSMART, ruta IFC/RELEASE/IFC4_3/HTML, revisión 610ee3f95db9d0380b1eb8de4dc6e17833531518. El [EXPRESS publicado](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L1) declara IFC4X3_ADD2. SHA-256 del archivo descargado: `f67c8762b13a099c28082061e6f16b9ef1284ceec34069792afc702725675860`. Se excluyeron las páginas de desarrollo.

| Pregunta | Declaración y localizador | Alcance |
|---|---|---|
| ¿Quién participa? | [IfcOrganization §8.1.3.3](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/lexical/IfcOrganization.htm) tiene nombre obligatorio, identificación opcional y lista opcional de roles. [IfcActor](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L3755-L3762) exige TheActor. El [selector](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L3294-L3298) admite la organización. | El actor del modelo hereda GlobalId por IfcObject e IfcObjectDefinition. La organización referenciada no hereda esa clave. El identificador del actor no acredita identidad jurídica. |
| ¿Qué función se expresa? | [IfcActorRole §8.1.3.1](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/lexical/IfcActorRole.htm) describe la función y carece de GlobalId propio. [WR1](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L3764-L3774) exige UserDefinedRole al elegir USERDEFINED. [IfcRelAssignsToActor §5.1.3.22](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelAssignsToActor.htm) da prioridad a ActingRole, si existe, sobre el rol general. | La organización puede figurar como consultora y el actor como contratista para las tareas del caso. No se requiere cambiar el rol general. |
| ¿Qué se identifica por separado? | [IfcRelAssigns y su subtipo](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L9567-L9586) enlazan un conjunto de uno o más objetos con un actor y un rol opcional. La relación hereda de [IfcRelationship](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L9976-L9985) y [IfcRoot](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L10173-L10184) un GlobalId obligatorio con unicidad UR1. | La relación tiene identidad propia. Una sola puede abarcar varias tareas. Los números de línea STEP, como #9, son referencias locales. |
| ¿Qué se fecha? | [IfcTask y su tiempo](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L11434-L11468) distinguen fechas previstas y reales. [IfcOwnerHistory §8.21.3.2](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/lexical/IfcOwnerHistory.htm) registra creación y última modificación. [IfcDocumentInformation §8.6.3.3](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/lexical/IfcDocumentInformation.htm) sí tiene [ValidFrom y ValidUntil](https://github.com/buildingSMART/Standards-builds/blob/610ee3f95db9d0380b1eb8de4dc6e17833531518/IFC/RELEASE/IFC4_3/HTML/IFC4X3_ADD2.exp#L5896-L5912) opcionales. | Son fechas de tarea, registro o documento, respectivamente. En la cadena de atributos examinada de IfcRelAssignsToActor y en IfcActorRole no figura un intervalo propio de vigencia. La vigencia de un documento vinculado requeriría además una regla explícita para aplicarla al encargo. |

## Ensayo reproducible

Datos sintéticos propios. La organización O tiene el rol general CONSULTANT. El actor #3 participa como CONTRACTOR en dos tareas programadas en enero y marzo. El signo $ indica ausencia de valor.

```text
#1=IFCACTORROLE(.CONSULTANT.,$,$);
#2=IFCORGANIZATION('O','Ejemplo',$,(#1),$);
#3=IFCACTOR('0000000000000000000001',$,$,$,$,#2);
#4=IFCACTORROLE(.CONTRACTOR.,$,$);
#5=IFCTASKTIME($,$,$,$,$,'2026-01-01T00:00:00','2026-02-01T00:00:00',$,$,$,$,$,$,$,$,$,$,$,$,$);
#6=IFCTASK('0000000000000000000002',$,'T1',$,$,$,$,$,$,.F.,$,#5,$);
#7=IFCTASKTIME($,$,$,$,$,'2026-03-01T00:00:00','2026-04-01T00:00:00',$,$,$,$,$,$,$,$,$,$,$,$,$);
#8=IFCTASK('0000000000000000000003',$,'T2',$,$,$,$,$,$,.F.,$,#7,$);
#9=IFCRELASSIGNSTOACTOR('0000000000000000000004',$,$,$,(#6),$,#3,#4);
#10=IFCRELASSIGNSTOACTOR('0000000000000000000005',$,$,$,(#8),$,#3,#4);
```

Se usó Python 3.12, IfcOpenShell 0.9.0.post1, pytest 9.2.0 y lark 1.3.1. Para repetir, crear un archivo vacío con `ifcopenshell.file(schema="IFC4X3_ADD2")`, insertar las diez líneas después de DATA; en la salida de to_string y leer con file.from_string. Aplicar `ifcopenshell.validate.validate` con json_logger y express_rules=True. Contar las instancias de IfcRelAssignsToActor y las entradas de statements. Reiniciar cada variante desde la base. Se cotejaron las declaraciones anteriores con el EXPRESS oficial y se ejecutaron las reglas incorporadas en la herramienta para el mismo nombre de esquema. No se recompiló el archivo descargado.

| Variante independiente | Relaciones | Diagnóstico esperado y observado |
|---|---:|---|
| Base | 2 | Ninguno |
| Mover ScheduleStart de #7 al 2 de marzo, sin cambiar GlobalId | 2 | Ninguno |
| Omitir ActingRole en #10, sustituyendo el último #4 por $ | 2 | Ninguno |
| En #9 usar (#6,#8) y retirar #10 | 1 | Ninguno |
| En #10 sustituir (#8) por (#3) | 2 | IfcRelAssignsToActor.NoSelfReference |
| Copiar el GlobalId de #9 en #10 | 2 | IfcRoot.UR1 |
| En #4 usar USERDEFINED sin nombre específico | 2 | IfcActorRole.WR1 |

Los resultados coincidieron al crear los objetos en memoria y al releer los datos STEP. Los diagnósticos comprueban reglas concretas. La precedencia del rol procede del texto publicado. No se probó cómo la aplica un programa BIM ni se certificó un proyecto completo.

**Contraejemplo.** Mantener las dos tareas, sus fechas y los dos GlobalId de relación. Tanto un contrato continuo con febrero sin tareas como dos encargos independientes producen los mismos datos observados. Agrupar las tareas reduce el recuento de relaciones sin cambiar el calendario. Para distinguir las historias hace falta conocer qué encargo cubre cada tarea y sus fechas efectivas. El modelo mostrado tampoco acredita representación ni autorización para contratar.
