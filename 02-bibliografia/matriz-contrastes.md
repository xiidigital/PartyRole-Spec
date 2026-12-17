# Qué se puede defender con los contrastes de PR-10

[Incidencia #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Mapa](estandares.md#pruebas-comparativas) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Hoja de ruta](../ROADMAP.md) · [Matriz direccional y reproducción PR #160](../registro-investigacion/replicacion/29-partyrole-traduccion-direccional/README.md)

**Corte de extracción original: 13 de diciembre de 2026.** Esta matriz conserva la selección dirigida inicial de los PR #31–#48 y su revisión `0a4904d5e1f4cb823156b0e5a3485df4cdf14018`; no recalcula aquel corte. La actualización posterior integra evidencia publicada en #121–#124, como se registra en la [auditoría de #29](https://github.com/xiidigital/PartyRole-Spec/issues/29#issuecomment-7756228837). No estima prevalencias ni establece consenso. Las filas comparan preguntas concretas y no presuponen equivalencia entre asignación, vínculo bilateral, actividad y mensaje.

**Cómo leer la evidencia.** Modelo indica una declaración en el artefacto. Guía recoge comportamiento documentado. Esquema designa restricciones estructurales. Regla expresa una condición de validación o política. Ejecución identifica exactamente qué herramienta produjo un resultado. Una prueba manual indica una deducción del proyecto. Ningún ensayo aquí observa la persistencia de un servicio empresarial. Una cuestión sin comprobar queda abierta.

## Corrección del inicio

**RQ-03 y RQ-06.** Mantener partes y función. Cambiar el inicio del segundo episodio del 1 al 2 de marzo. ¿Qué identificador se conserva?

| Unidad y evidencia | Nivel y resultado | Límite de la afirmación |
|---|---|---|
| [ARTS ODM, repositorio 7.3, SRC-0111–0112](asignaciones.md#clave-declarada-en-arts) | Modelo. En PartyRoleAssignment la clave primaria es PartyRoleAssignmentID. Modificar solo EffectiveDate deja intacta la clave. | Se distingue el tipo de la asignación. Una clave estable no revela si se guarda la fecha anterior. |
| [OFBiz 24.09.09, E10.1–3](SRC-0010.md#evidencia-declarativa) | Modelo. En PartyRelationship el inicio integra la clave junto con los extremos y sus roles. La rectificación cambia esa tupla. | PartyRole solo identifica el par parte y tipo. El cambio de clave de la relación no demuestra una nueva relación económica. |
| [TMF632 y TMF669 5.0.0, SRC-0044–0045](asignaciones.md#ensayo-sin-conexión) | Esquema y ejecución parcial. La organización P y el recurso B se distinguen. La lista rectificada conservó B por construcción. El cuerpo de modificación pasó con @type. | También pasaron dos entradas con el mismo id. Un destino PATCH estable no demuestra unicidad, aceptación del cambio ni historial. |
| [Oracle Fusion F77850-20](fusion.md#cinco-controles) | Claves e índices simulados. Modificar el inicio deja intactas las tuplas de unicidad. | No se ejecutó una actualización. El identificador de fila y el de relación tienen alcances distintos. |
| [Oracle TCA 12.1 e IBM MDM 14.0.0, SRC-0019 y 0047](renovaciones.md#evidencia-y-límites) | Guías. TCA documenta edición de fechas y sustitución al cambiar la expresión. IBM exige PartyMacroRoleId y LastUpdateDate para actualizar. | Editar una fecha y aportar un identificador de entrada son observaciones distintas. Ninguna demuestra qué clave devuelve una lectura posterior. |

**Resultado comparativo.** Solo las dos primeras filas permiten decidir por inspección si cambia la clave declarada. Para demostrar continuidad histórica habría que cotejar el registro anterior y posterior y la traza de rectificación en la misma instalación.

## Dos episodios

**RQ-05 y RQ-06.** Conservar la actividad de enero y marzo. ¿Qué dato distingue una interrupción en febrero de una relación continua?

| Unidad y evidencia | Nivel y resultado | Límite o contraejemplo |
|---|---|---|
| [W3C ORG 2014, §5.3.4](episodios.md#membresía) y [PROV-O 2013, §§3.1 y 4](episodios.md#participación) | Modelos y prueba manual. Dos Membership con intervalos distinguen periodos declarados. Dos asociaciones de actividad con el mismo agente y rol distinguen participaciones. | La participación en enero y marzo se mantiene aunque el contrato siga vigente en febrero. Para excluir una tercera membresía se necesita cobertura completa. |
| [Oracle Fusion F77850-20](fusion.md#edición-y-restricciones) | Dos relaciones con ID distintos no colisionan ni separadas ni solapadas en los controles. | Repetir relación, sentido y contexto colisiona incluso en meses separados. Quedan por comprobar las reglas del producto. |
| [Oracle TCA 12.1 y SAP S/4HANA Cloud 2608](renovaciones.md#evidencia-y-límites) | Guía y extracto de vista, respectivamente. TCA admite relaciones separadas sin solapamiento para las mismas partes y expresión. La vista SAP describe consulta de periodos. | El propósito de la vista no confirma que se puedan crear dos filas para la misma pareja. No se equipara su evidencia a la guía de TCA. |
| [OWL-Time y SHACL, recomendaciones W3C de 2017](tiempo.md#ensayo-ejecutado) | Ejecución de formas locales. Intervalos separados y contiguos pasan ambas formas. Sin fin declarado, A falla y B pasa. | La comparación de fechas es independiente del resultado de validación. Un dato ausente deja indeterminada la separación aunque B sea conforme. |
| [Odoo 18.0 y ERPNext 15.129.0](empresa.md#prueba-manual) | Código y modelo leídos estáticamente. Los incrementos previstos y el enlace contable se mantienen al variar la vigencia de la función proveedora. | Con las mismas compras, febrero sin operaciones es compatible con ambas historias. El contraste se limita a los campos examinados. |
| [ORG §5.3.6 y Popolo 1.0.1](relevo.md#resultados) | Inferencia OWL RL y esquemas draft-03. holds y heldBy son inversas. Popolo enlaza por post_id las dos ocupaciones fechadas al mismo puesto. | Eliminar post_id conserva la aceptación estructural y pierde el vínculo. La vacancia exige cobertura. [Errata técnica 1](relevo.md#procedencia-de-la-errata). Restituir las dos subpropiedades de las tablas añade el tipo Organization al cargo del control OWL RL. |
| [vCard RDF, RFC 6350 y RFC 9553](tarjetas.md#un-contacto-y-dos-historias) | Control de representaciones. Un reingreso y una permanencia producen el mismo enlace RDF y el mismo conjunto de miembros JSContact. | Repetir MEMBER o vincular un título a una organización no aporta fechas de ejercicio. |
| [OneRoster 1.2 y CSV 1.2.1](oneroster.md#dos-episodios) | Modelo y control local de fechas. Dos matrículas con ID distintos y fin exclusivo dan un intervalo sin matrícula en la clase. | Las mismas filas de matrícula son compatibles en el control con un rol organizativo continuo o interrumpido. |
| [HL7 FHIR R5 5.0.0](fhir.md#dos-ubicaciones) | StructureDefinition, cotejo estático. PractitionerRole y OrganizationAffiliation admiten varias ubicaciones con un solo periodo. Separar recursos conserva los pares sede–periodo. | Intercambiar meses entre sedes deja idéntica la agregación. El orden de las fechas no detecta esa pérdida. |
| [ISO 19152-1:2024 y -2:2025](ladm.md#dos-episodios) | Modelo UML armonizado. Un derecho con timeSpec recurrente explica dos usos. También caben dos RRR diferenciados para la misma parte y unidad según las asociaciones examinadas. | Ni los usos ni las versiones cuentan por sí solos derechos sucesivos. La pertenencia al grupo titular tampoco acredita titularidad individual. |
| [buildingSMART IFC 4.3.2.0, SRC-0114](ifc.md#ensayo-reproducible) | Modelo y ejecución de reglas. Las mismas dos tareas admitieron una relación conjunta o dos con GlobalId distintos. Repetir el identificador activó UR1. | La identidad propia de la relación no fija el número de encargos. Corregir una fecha prevista de la tarea no equivale a rectificar la vigencia del rol. |

**Resultado comparativo.** Registrar fechas permite distinguir intervalos cuando corresponden a la relación investigada. Fechar únicamente las actividades deja abierta la duración de la relación. Incluso con dos intervalos explícitos hay que separar la cobertura de los datos de las restricciones elegidas para validarlos.

## Documento y relación

```mermaid
flowchart LR
  A[Dos mensajes con la misma terna] --> B[Número de asignaciones indeterminado]
```

**RQ-03 y RQ-05.** Mantener el contenido observado. ¿Qué se puede contar sin resolver previamente la identidad de las partes o de la operación?

| Unidad y evidencia | Nivel y resultado | Límite o contraejemplo |
|---|---|---|
| [DDEX ERN y guías 4.3.x](ddex.md#cuatro-controles-locales) | Texto y XML local. El instrumento bajo Role identifica la función a la que se atribuye. | La referencia puede repetirse entre mensajes. El crédito no acredita facultades de explotación. XSD pendiente. |
| [FIX 4.4 EP311 · SRC-0135](fix.md#control-local) | Anotación del grupo y control local. Dos ternas iguales producen una repetición juntas y cero en mensajes separados. | La recurrencia documental admite tanto un vínculo continuo como dos episodios. |
| [GS1 EPCIS 2.0.1 / CBV 2.0.0, reconstrucción #123](epcis.md#validación-json) | Reconstrucción con siete fixtures: XSD 6/7 y JSON Schema 5/7. | No reproduce los bytes ni las trazas históricas de #104. El SHACL original falla al cargar; el fragmento diagnóstico es experimental y no evalúa las formas originales. La validación estructural no prueba titularidad, custodia efectiva ni continuidad entre eventos. |
| [BSP v22A, CII D16B y UN/CCL 16B, #122](bsp.md#ocho-identificadores) | El cotejo de Buyer/Payee documenta una correspondencia contextual entre componentes. | No establece `exactMatch`, identidad del titular ni una asignación Party–Role persistente. La procedencia con CCL no basta para inferir equivalencia semántica. |
| [OCDS 1.1.5 y Location v1.1.5](proveedor.md#seis-controles) | JSON Schema draft-04. Dos partidas con destinos distintos conservan un proveedor. Solo el esquema ampliado rechaza una lista en deliveryAddress. | Ambos aceptan referencias con cero o dos coincidencias. Contar destinos no identifica sociedades. |
| [CII D16B y UBL 2.1 en EN 16931 v1.3.17](facturas.md#prueba-manual) | Esquema CII y lectura de reglas. El mismo valor 77 bajo A y B produce dos pares esquema–valor. | Una correspondencia externa puede vincular ambos a P o el segundo a Q. La cuenta y el contacto comunes no deciden entre esas posibilidades. |
| [CII D16B, ejemplos 01 y 02, SRC-0106–0107](instancias.md#resultados) | Ejecución XSD y reglas europeas v1.3.17. Ambos ejemplos pasaron. El primero contiene dos instrucciones con un solo valor de IBAN. El segundo omite PayeeTradeParty. | Contar instrucciones no cuenta cuentas distintas. La aceptación técnica no acredita titularidad ni existencia de una cesión. |
| [UBL 2.1 XSD, #121](instancias.md#validación-xsd-ubl-21-2026-12-14) | El paquete de validación compiló 65/65 raíces y coincidió con 39/39 expectativas en cada una de dos corridas. El registro anterior de 18 facturas y 8 controles conserva su denominador histórico. | Es evidencia estructural del conjunto aportado, no verificación del ZIP OASIS íntegro ni validación EN 16931. No prueba identidad, mandato o persistencia. |
| [EN 16931 UBL 1.3.17, #109](https://github.com/xiidigital/PartyRole-Spec/pull/109) | Ejecución de reglas sobre 27 casos (19 ejemplos y 8 mutaciones), con 26 resultados SVRL; una mutación terminó en `XPTY0004` sin SVRL. | Este denominador y esta capa de reglas no se suman a las 65 raíces XSD ni a las 39 expectativas de #121. No es validación XSD ni prueba de derechos sobre las partes. |
| [CPPA 3.0 CS01 y ebMS 3.0, §5.2.2.10](ebxml.md#prueba-manual) | Modelo y prueba manual. Tres mensajes con el valor 7 se agrupan en dos conversaciones al resolver los acuerdos A y B. | El mismo tercer mensaje puede corresponder a un pedido nuevo o al reenvío comercial del primero. Hace falta correlación de negocio. |

**Resultado comparativo.** El ámbito del identificador forma parte del criterio de recuento. Omitirlo puede fusionar conversaciones diferentes. Contar cada instrucción por separado puede multiplicar una misma cuenta. Ninguna operación determina por sí sola cuántas relaciones subsisten.

## Permiso y mandato

**RQ-04 y RQ-05.** Mantener la solicitud y cambiar solo la regla o solo la constancia. ¿Qué conclusión cambia?

| Unidad y evidencia | Nivel y resultado | Límite o contraejemplo |
|---|---|---|
| [PROV-O y PROV-DM de 2013](delegacion.md#control-de-contexto) | Cierre OWL RL. Una o dos delegaciones cualificadas entre los mismos agentes producen la misma relación directa. | Dos registros no cuentan mandatos. Con un único mandato supuesto, cambiar su alcance cambia la cobertura sin alterar el grafo. |
| [SCIM RFC 7643 y NIST SP 800-162, actualización de 2019](autorizacion.md#prueba-manual) | Políticas sintéticas, prueba manual. Con la misma constancia y grupo, cambiar la condición de ámbito cambia Permit por Deny. Conservar la política y limitar la constancia a cotizaciones conserva Permit. | El primer resultado no demuestra revocación del mandato. En el segundo falta respaldo para consultar el expediente. No se ejecutó un motor. |
| [ODRL 2.2, SRC-0042 y 0069](tramite.md#prueba-manual) | Modelo de política y prueba manual. Al retirar la constancia sigue documentada la lectura de X para P. Al conceder grantUse a C no aparece automáticamente una regla de lectura para P. | Presentar por C, leer X y conceder uso a terceros son acciones distintas. La falta de constancia deja la representación indeterminada. |
| [AS4 1.0, §2.1.3.1 y ebMS 3.0, PartyInfo](ebxml.md#evidencia-directa) | Perfil técnico. Se exige soporte de parámetros de parte y rol. La cabecera expresa una función en el intercambio. | Con iguales cabeceras pueden cambiar los encargos de quien actúa. Falta la evidencia independiente de sus facultades. |

**Resultado comparativo.** Los dos cambios independientes en las políticas sintéticas permiten separar decisión de acceso y respaldo documental. La matriz no determina validez jurídica.

## Posición, norma y ejercicio

**Síntesis conceptual de #105.** [La matriz dedicada](posicion-obligacion-ejercicio.md#matriz-de-afirmaciones) separa ocupación de una posición, sujeción normativa, obligación, mandato legal, permiso técnico, expectativa de evento, participación y ejercicio documentado. La ocupación permite localizar una condición; las normas permiten delimitar una expectativa; ninguna de las dos sustituye el registro de participación. Atribuir ejercicio exige además un enlace explícito entre posición, actuación pertinente y vigencia.

**Contraste con unificación.** De acuerdo con [#84](https://github.com/xiidigital/PartyRole-Spec/issues/84), la traducción no puede completar una obligación o un vínculo ausente. De acuerdo con [#85](https://github.com/xiidigital/PartyRole-Spec/issues/85), compartir un identificador no enlaza por sí solo afirmaciones de documentos, eventos y asignaciones. Estas reglas se aplican sin repetir los casos de esos reclamos.

<a id="traduccion-direccional-partyrole"></a>
## Dependencias de prueba

| Pregunta abierta | Evidencia disponible | Pendiente o límite |
|---|---|---|
| [Identidad después de escribir y SID](asignaciones.md#ensayo-sin-conexión) | El cotejo de GB922-72 SID v26.0.0 en [#115](https://github.com/xiidigital/PartyRole-Spec/issues/115) documenta propiedades de PartyRole para una sola edición; v25.5.0 se retiró en [#114](https://github.com/xiidigital/PartyRole-Spec/issues/114). | No hubo cotejo de v25.5.0 ni comparación longitudinal. El modelo no demuestra persistencia operacional ni estabilidad del ID tras correcciones. |
| [Factura UBL 2.1](instancias.md#validación-xsd-ubl-21-2026-12-14) | El paquete #121 compiló 65/65 raíces y coincidió con 39/39 expectativas en cada una de dos corridas; la corrida histórica de 18 facturas y 8 controles mantiene su propio denominador. | Evidencia estructural del conjunto aportado, no verificación del ZIP OASIS íntegro. EN 16931 se informa por separado arriba; perfiles nacionales y Peppol quedan fuera. |
| [ISO 20022 pain.001.001.11 y pain.001.001.12, #112–#113](pagos.md#mensaje-y-grado-de-comprobación) | El XSD `pain.001.001.11` y el MDR aprobado con XSD `pain.001.001.12` se cotejaron como ediciones separadas; los fixtures .12 son sintéticos. | El MDR de .12 no acredita requisitos de .11. La estructura de mensaje no demuestra mandato, titularidad ni autorización jurídica. Los 403 anteriores permanecen como antecedente histórico de acceso, no como resultado de las validaciones posteriores. |

Para reutilizar una fila se debe conservar su unidad, versión, nivel, condición y límite junto con el localizador. Las filas que reutilizan un ensayo constituyen una sola base de evidencia. Esta matriz no sustituye la [lectura de semillas](semillas.md#matriz-rq-03-rq-06) ni modifica los criterios de avance.
