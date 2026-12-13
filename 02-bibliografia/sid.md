# Qué edición de SID respalda cada afirmación sobre PartyRole

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#partes-y-relaciones-empresariales) · [Matriz](matriz-contrastes.md#dependencias-de-prueba) · [Fuentes](fuentes.csv) · [S-0214–0219](../registro-investigacion/bitacora-busquedas.csv)

## Evidencia de clase

Cotejo estático del contenido público indexado de TM Forum el 13 de diciembre de 2026. Se distinguen las fichas de clase de los catálogos de distribución.

| Edición y localizador | Evidencia directa | Alcance |
| --- | --- | --- |
| [SRC-0124 · R20.0](https://www.tmforum.org/Browsable_HTML_SID_R20.0/content/_3E3F0EC000E93C2319BC02EE-content.html), Common Domain → Party ABE → Class PartyRole, Attributes y propiedades por nombre cualificado | La asociación HasPartyRoles presenta _party de tipo Party con límites 1 y 1. ID (String), status (String) y validFor (TimePeriod) figuran como obligatorios, con límites 1 y 1. La descripción de ID le atribuye identificación única de PartyRoles. | Se observa identidad conceptual propia. La nota de status ilustra etapas del ciclo de vida con clientes. No se verificó una lista cerrada ni transiciones. La unicidad se atribuye por la descripción de ID, sin deducir una clave física de la bandera UML Is Unique. |
| [SRC-0125 · v22.0](https://www.tmforum.org/Browsable_HTML_SID_v22.0/html/EARoot/EA2/EA9/EA1/EA3325.htm), PartyRole, EA3325, UUID 8443FBED-7972-4402-A242-59B4C5B541A7, Attribute → status y validFor | Ambos atributos llevan la marca required y muestran IsID falso. Los tipos son String y TimePeriod respectivamente. | Se corrobora la distinción entre estado y vigencia. El UUID identifica el elemento del modelo. No se comprobó dónde se declara o hereda la identidad de cada instancia en esta edición. El estado de elaboración de la ficha tampoco es el estado de un titular. |

**Aplicación al [caso de renovación](renovaciones.md#caso).** En R20.0 se pueden distinguir en el papel dos instancias con ID diferentes, la misma parte y periodos separados. La obligatoriedad de un valor TimePeriod no especifica por sí sola qué extremos son obligatorios. Las propiedades examinadas no deciden si reanudar obliga a crear otra instancia o si rectificar el inicio conserva el ID. Tampoco prueban persistencia ni historial.

## Procedencia de los informes

- [SRC-0126 · suite v25.5](https://www.tmforum.org/resources/collection/gb922-standards-addenda-for-information-framework-suite-v25-5/) y [SRC-0127 · suite v26.0](https://www.tmforum.org/resources/collection/gb922-standards-addenda-for-information-framework-suite-v26-0/), tablas de componentes. Distinguen los informes Excel 25.5.0 (23 de enero de 2026) y 26.0.0 (29 de mayo de 2026). Ambas enumeran GB922 Common v23.0.0. El número de la colección no fija la versión de todos sus componentes ni basta para asignar a Party el contenido de Common. Las filas del modelo MODA en HTML muestran acceso para miembros. No se verificó una descarga anónima del modelo.
- [SRC-0028 · GB922-16](https://www.tmforum.org/resources/reference/information-framework-sid-excel-format-v26-0-gb922/), descripción y General Information. La referencia figura como versión 26.0.0, publicada el 2 de junio de 2026, pero se describe como anexo de Release 25.5. Es un informe de referencia. El acceso directo devolvió 403 al establecer la conexión. No se obtuvo el libro ni se determinó si la diferencia obedece a texto heredado o al modelo de origen.
- La [página de PartyRole en master](https://datamodel.tmforum.org/en/master/EngagedParty/PartyRole/) y los [contratos TMF632 y TMF669](asignaciones.md#contratos-fijados) carecen en este cotejo de una correspondencia demostrada con esas dos entregas de SID. No se trasladan sus campos al modelo.

**Prueba pendiente.** Para adjudicar una regla a 25.5 o 26.0 hace falta una exportación autorizada o un informe de conformidad que identifique la versión del modelo fuente y muestre PartyRole, sus bases, identificadores, restricciones temporales y estados. Para resolver la discrepancia del informe hace falta además la identificación de origen dentro de GB922-16 o una aclaración oficial. No se encontró un pasaje público de esas ediciones que dirima la renovación.
