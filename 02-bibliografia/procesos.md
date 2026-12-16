# Dos compras y una actuación por representación

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Consultas S-0077–S-0082](../registro-investigacion/bitacora-busquedas.csv)

## Fuentes y alcance

Cotejo dirigido del 2026-12-13 para RQ-03–RQ-06. La prueba distingue el modelo de colaboración, sus ejecuciones y las afirmaciones del expediente comercial.

| Fuente y nivel de lectura | Evidencia localizada | Límite |
|---|---|---|
| SRC-0034 · [OMG BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2), publicación formal de enero de 2014. [PDF normativo formal/2013-12-09](https://www.omg.org/spec/BPMN/2.0.2/PDF), portada de diciembre de 2013 | §9.3.1 y tabla 9.2. Participant se sitúa en una Collaboration. Puede referir la entidad concreta (partnerEntityRef) y la función asumida (partnerRoleRef), ambas 0..*. processRef admite 0..1. El Pool puede carecer de proceso visible. | El nombre de un participante o el número de Pools no identifica ejecuciones ni acredita identidad jurídica. |
| SRC-0034 · mismo PDF, p. 124, conversación y correlación, p. 147, tabla 10.2 y pp. 176–177, figura 10.33 | Una conversación agrupa intercambios. Los valores de correlación permiten encaminar mensajes a una instancia de proceso. La tabla distingue estado de instancia. Transaction es un subproceso especializado. | Una compra comercial no obliga a emplear ese subproceso. El vínculo de una compra con una ejecución debe justificarse en el caso. |
| SRC-0024 · [ISO/IEC 14662:2010](https://www.iso.org/standard/55290.html), edición 3, confirmación indicada de 2015, Abstract | El marco de interoperabilidad entre partes Open-edi distingue convenciones, acuerdos, información y reglas del negocio de los aspectos técnicos para ejecutar las transacciones. | La ficha no basta para determinar cómo se asignan roles, se identifica una instancia o se comprueba una facultad. |
| SRC-0040 · [ISO/IEC 15944-4:2015](https://www.iso.org/standard/67199.html), edición 2, confirmación indicada de 2021, Abstract | La ontología de transacciones Open-edi (OeBTO) aborda la perspectiva operacional del negocio, estados, reglas y colaboraciones binarias o mediadas con un tercero. | La presencia de un tercero no permite atribuirle representación. Quedan por comprobar las clases, restricciones y transiciones concretas. |

Las dos fichas ISO indicaban vigencia al corte. La previsualización OBP solicitó JavaScript sin mostrar cláusulas. Solo se leyeron los resúmenes oficiales. Quedan pendientes las definiciones normativas de parte, escenario y rol en 14662 y los diagramas y reglas pertinentes de 15944-4. No se presupone equivalencia ni derivación entre estos modelos.

**Actualización del 15 de diciembre de 2026.** El alcance anterior corresponde al corte inicial. El [cotejo de Open-edi](open-edi.md#evidencia-por-parte) verificó el texto completo de ISO/IEC 15944-4:2015 (SRC-0040) en las cláusulas pertinentes y lo contrastó con la Parte 1 y las demás partes entregadas. El [#110](https://github.com/xiidigital/PartyRole-Spec/issues/110#issuecomment-7760127341) registra el cierre documental. El nivel de lectura de ISO/IEC 14662:2010 no cambia.

## Prueba reproducible

**Premisas sintéticas.** La organización C compra al vendedor V en enero y marzo de 2026. Una segunda parte A interviene por cuenta de C. Se conserva el mismo modelo de colaboración con C como compradora, V como vendedor y A como remitente de la solicitud. La atribución de representación proviene del expediente supuesto. El registro de ejecución de C asocia cada compra a una instancia distinta. Las referencias son locales al ensayo.

| Compra | Instancia de C | Mensajes de A a V | Evidencia adicional en el caso positivo |
|---|---|---|---|
| Enero, pedido E | I1 | Solicitud E y reenvío E | Constancia de representación limitada a E |
| Marzo, pedido M | I2 | Solicitud M | Constancia de representación limitada a M |

1. **Caso positivo.** Agrupar los mensajes por pedido y cotejar cada grupo con el registro E → I1 y M → I2. Resultado manual esperado y observado: tres envíos, dos pedidos, dos instancias de C y una misma compradora según la premisa de identidad. El reenvío conserva su grupo. La correlación por pedido es una elección del ensayo. No se evaluó un motor BPMN.
2. **Contraejemplo de representación.** Retirar la constancia de M sin cambiar el participante, el permiso técnico de envío, los mensajes ni las instancias. El recuento permanece igual. Solo E tiene respaldo documental en el expediente modificado. La facultad para M queda indeterminada. Ni la ejecución ni la falta de constancia resuelven por sí mismas la validez jurídica.
3. **Contraejemplo de continuidad.** Sustituir las dos constancias por una sola cobertura de enero a marzo y mantener la misma traza. Las dos compras siguen siendo distinguibles. Los mensajes no discriminan entre cobertura continua y dos autorizaciones acotadas. Sin el registro E → I1 y M → I2 solo quedan dos grupos documentales, sin prueba independiente de dos ejecuciones.

**Interpretación.** Una función de negocio identifica el papel de C en la colaboración. El permiso de envío habilita una operación técnica de A. La representación requiere evidencia independiente sobre alcance, principal y vigencia. Los identificadores de pedido no son claves maestras de C. La conciliación de partes entre expedientes requiere su propia autoridad de identificación, como en el [contraste documental](episodios.md#función-documental).

## Siguiente contraste

El contraste utiliza NAD D.00A y distingue los identificadores de entidad, función y ubicación.

[PR-10 · Comprador y consignatario en NAD, GLN y LEI](identificacion.md#prueba-manual).

[PR-10 · Contexto y roles en pagos](pagos.md#prueba-manual).

[PR-10 · Identidad, credenciales y mandato](autorizacion.md#prueba-manual).

[PR-10 · CPPA, ebMS y AS4 · SRC-0108–0110](ebxml.md#prueba-manual).
