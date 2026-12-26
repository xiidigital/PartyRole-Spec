# Estándares, modelos empresariales e implementaciones

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Fuentes](registro-fuentes.md) · [Consultas](../registro-investigacion/bitacora-busquedas.csv)

## Cobertura

Corte del 2026-12-13. Exploración dirigida para RQ-01 y RQ-03–RQ-06, independiente del piloto académico. Los [antecedentes](../00-proyecto/discusiones-previas.md) motivan ARTS, SID, IBM, Oracle, Open-edi, CCTS, UBL e ISO 20022. Se amplía el alcance a SAP, W3C y referentes adyacentes. El número de páginas consultadas no mide el número de estándares existentes.

La columna de evidencia recoge la lectura parcial de páginas oficiales o extractos indexados. Las fichas de catálogo solo acreditan localización. La última columna es interpretación o tarea pendiente. Ninguna versión se presume la última por defecto. Queda pendiente verificar licencia, edición vigente y cláusulas normativas antes de afirmar conformidad. No se redistribuyen documentos.

## Partes y relaciones empresariales

| Fuente | Localizador | Evidencia | Límite o comprobación |
|---|---|---|---|
| [SRC-0015 · OMG · Logical 07000 - Core Customer Entities](https://www.omg.org/retail-depository/arts-odm-73/logical_07000.htm) | ARTS ODM, vista 7.0/7.1 en repositorio 7.3 · Subject Area Concepts | Party representa persona u organización. PartyRole caracteriza su interacción con el minorista. | No generalizar el punto de vista del minorista a toda relación. |
| [SRC-0027 · OMG · Commons Ontology Library](https://www.omg.org/spec/Commons) | 1.3 · Normative Machine Readable Documents | Enumera PartiesAndSituations en RDF y TTL. | [Prueba de situaciones](commons.md#prueba-reproducible). |
| [SRC-0016 · TM Forum · Party ABE](https://www.tmforum.org/Browsable_HTML_SID_R20.0/content/_3E3F0EC000E93D812BC602C5-content.html) | SID R20.0 · Common Domain, Party ABE | Incluye individuo, organización y unidad organizativa. Considera roles directos e indirectos respecto de la empresa. | El cotejo de GB922-72 v26.0.0 identifica `PartyRole`; no establece equivalencia ni continuidad con Party ABE R20.0. |
| [SRC-0028 · TM Forum · Information Framework (SID) Excel Format v26.0 (GB922)](https://www.tmforum.org/resources/reference/information-framework-sid-excel-format-v26-0-gb922/) | Descripción del activo | La ficha rotula v26.0 y describe un anexo de Release 25.5. | [XMI de GB922-72 v26.0.0 cotejado; no se comparó con v25.5.0](sid.md#sid-v26-0). |
| [SRC-0017 · TM Forum · Open API Directory](https://www.tmforum.org/open-digital-architecture/open-apis) | Directorio · TMF632 y TMF669 | El catálogo distingue gestión de partes y de roles, con v4 y v5. | Solo catálogo. Las cardinalidades requieren cotejar los contratos de API. |
| [SRC-0018 · IBM · Party roles](https://www.ibm.com/docs/en/imdm/14.0.0?topic=domain-party-roles) | InfoSphere MDM 14.0.0 · Party roles | Distingue roles en contratos, reclamaciones y macrorroles. Permite asociar datos a la vista de un macrorrol. | Un correo contextual no demuestra una identidad separada. |
| [SRC-0019 · Oracle · Oracle Trading Community Architecture User Guide](https://docs.oracle.com/cd/E18727-01/doc.121/e13570/T172155T172159.htm) | TCA 12.1 · Relationship Manager Overview | El gestor vincula partes existentes y permite operar con personas y organizaciones. | Límite de la herramienta. No extrapolarlo a todo el registro. |
| [SRC-0020 · Oracle · HZ_RELATIONSHIPS](https://docs.oracle.com/en/cloud/saas/sales/oedms/hzrelationships-4679.html) | Fusion Cloud Sales · descripción de tabla | SUBJECT_ID y OBJECT_ID identifican los extremos. La relación admite tipo e inicio y fin. | [F77850-20 · Clave e índices](fusion.md#edición-y-restricciones). Pendiente validar reglas de negocio de solapamiento. |
| [SRC-0021 · SAP · Business Partner Assignment to Role](https://help.sap.com/docs/SAP_S4HANA_CLOUD/c0c54048d35849128be8e872df5bea6d/cba85c3872fa44298af77110dd11ac73.html) | S/4HANA Cloud 2608 · I_BusinessPartnerToBPRole, Purpose | La vista expone la asignación de rol a un interlocutor y sus periodos de vigencia. | No permite inferir la clave física ni la política de renovaciones. |

## Documentos, mensajes y transacciones

| Fuente | Localizador | Evidencia | Límite o comprobación |
|---|---|---|---|
| [SRC-0022 · OASIS · Universal Business Language Version 2.4](https://docs.oasis-open.org/ubl/UBL-2.4.html) | UBL 2.4 · Customer Party, Accounting Customer | Distingue al responsable de liquidación y su referencia en pedido y respuesta. | La obligación documental no determina la duración del rol en datos maestros. |
| [SRC-0037 · OpenPeppol · Peppol BIS Billing 3.0](https://docs.peppol.eu/poacc/billing/3.0/2026-Q4/syntax/ubl-creditnote/cac-AccountingSupplierParty/cac-Party/cbc-EndpointID/) | 2026-Q4 · UBL CreditNote, AccountingSupplierParty/Party/EndpointID | La dirección electrónica del vendedor tiene cardinalidad 1..1. | No extender al UBL base ni usarla como identidad legal. |
| [SRC-0036 · UNECE · UN/EDIFACT Segment: NAD](https://service.unece.org/trade/untdid/d00a/trsd/trsdnad.htm) | D.00A · NAD 010 | El calificador 3035 de función es obligatorio en el segmento. | Edición histórica. Revisar el directorio aplicable al mensaje. |
| [SRC-0039 · OASIS · AS4 Profile of ebMS 3.0 Version 1.0](https://docs.oasis-open.org/ebxml-msg/ebms/v3.0/profiles/AS4-profile/v1.0/cos01/AS4-profile-v1.0-cos01.html) | cos01 · perfiles de conformidad | Localizado el perfil de mensajería. | [PartyInfo y AS4 aprobado](ebxml.md#evidencia-directa). |
| [SRC-0024 · ISO/IEC · Information technology — Open-edi reference model](https://www.iso.org/standard/55290.html) | ISO/IEC 14662:2010 · Abstract | El catálogo identifica el marco de interoperabilidad Open-edi bajo ISO/IEC. | Corregir la atribución histórica a OASIS al citar la norma. ISO/IEC 14662:2010 queda a nivel de ficha; el [cotejo dirigido de la serie 15944](open-edi.md#evidencia-por-parte) es evidencia separada. |
| [SRC-0025 · UN/CEFACT · Core Components Technical Specification](https://unece.org/trade/documents/2009/09/uncefact-core-components-technical-specification-version-30) | CCTS 3.0 · ficha UNECE | Se identificó la especificación de componentes semánticos. | [Contexto de BIE](pagos.md#componente-y-contexto). El [cotejo UN/CCL 16B de Buyer y Payee](../registro-investigacion/replicacion/111-ccl16b/README.md#cotejo-con-cii-d16b), #122, acota la correspondencia funcional con CII D16B, sin equivalencia exacta ni cobertura de toda la biblioteca. |
| [SRC-0040 · ISO/IEC · Business transaction scenarios — Accounting and economic ontology](https://www.iso.org/standard/67199.html) | 15944-4:2015 · ed. 2, texto completo con lectura dirigida | La ficha inicial se complementó con el [cotejo de cláusulas y figuras](open-edi.md#evidencia-por-parte), #128; se distingue participación bilateral y mediada. | No presumir equivalencia con REA ni trasladar el estado de una transacción a mandato o permiso. |
| [SRC-0026 · ISO 20022 · Catalogue of messages](https://www.iso20022.org/catalogue-messages) | Catálogo · What is catalogue of messages | El catálogo ofrece versiones de definiciones de mensajes aprobadas. | [Contraste de `pain.001.001.11` y `.12`](pagos.md#mensaje-y-grado-de-comprobación): XSD `.11` cotejado (#112), MDR aprobado y XSD `.12` cotejados (#124). Sigue faltando el MDR aprobado de `.11` para atribuirle esas definiciones normativas. |

## Organización, procedencia y políticas

| Fuente | Localizador | Evidencia | Límite o comprobación |
|---|---|---|---|
| [SRC-0023 · W3C · The Organization Ontology](https://www.w3.org/TR/vocab-org/) | ORG · Property: memberDuring y registro de cambios | La propiedad permite expresar el periodo de pertenencia. El intervalo temporal sugerido no es un rango obligatorio. | Una pertenencia sin periodo no acredita continuidad. |
| [SRC-0029 · W3C · PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/) | Association, hadRole | Vincula la responsabilidad de un agente con una actividad. | Una intervención puntual no prueba un cargo permanente. [Delegación y alcance, SRC-0029 y SRC-0133](delegacion.md#control-de-contexto). |
| [SRC-0043 · W3C · vCard Ontology - for describing People and Organizations](https://www.w3.org/TR/vcard-rdf/) | hasMember | Vocabulario de contacto con una propiedad de pertenencia. | [vCard 4.0 y JSContact, SRC-0130 y SRC-0131](tarjetas.md#un-contacto-y-dos-historias). Repetir el contacto no fecha la pertenencia. |
| [SRC-0042 · W3C · ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/) | Party · assigner y assignee | Distingue funciones de las partes en una política. | [Regla y activo](tramite.md#política-y-alcance). |
| [SRC-0035 · SEMIC · Core Public Organisation Vocabulary](https://semiceu.github.io/CPOV/releases/2.00/) | 2.00 · Organizational Unit | Orienta el intercambio de información sobre organizaciones públicas. | [Unidad y matriz](tramite.md#entidades-y-relaciones). Competencias pendientes. |
| [SRC-0032 · GLEIF · Download the Concatenated Files](https://www.gleif.org/en/lei-data/gleif-concatenated-file/download-the-concatenated-file) | Level 2 · RR-CDF y excepciones | Distingue matriz directa y última por consolidación contable y registra excepciones. | La falta de enlace no basta para negar una matriz. |

## Identificación, cuentas y credenciales

| Fuente | Localizador | Evidencia | Límite o comprobación |
|---|---|---|---|
| [SRC-0030 · W3C · Verifiable Credentials Data Model v2.0](https://www.w3.org/TR/vc-data-model-2.0/) | Ecosystem overview · holder | Quien posee la credencial puede diferir del sujeto. | Separar posesión y representación autorizada. |
| [SRC-0041 · W3C · Decentralized Identifiers (DIDs) v1.0](https://www.w3.org/TR/did-core/) | DID controller | El modelo distingue sujeto y controlador. | No inferir representación jurídica del control. |
| [SRC-0038 · IETF · System for Cross-domain Identity Management: Core Schema](https://www.rfc-editor.org/info/rfc7643/) | RFC 7643 · User, groups y roles | El esquema distingue grupos y roles del usuario. | Contrastar cuenta con actor de negocio. |
| [SRC-0121–0123 · GS1 EPCIS y CBV](epcis.md#pasajes-y-alcance) | EPCIS 2.0.1 y CBV 2.0.0 | Extremos de transferencia por tipo. | [Titularidad y posesión física](epcis.md#contraste-sintético) · [SRC-0137 y cuatro controles](epcis.md#validación-json) · [derivado experimental SHACL y límite frente al original](../registro-investigacion/replicacion/29-epcis-shacl-derivado/README.md#resultado-y-alcance), #126. |
| [SRC-0031 · GS1 · gs1:partyGLN](https://ref.gs1.org/voc/partyGLN) | GS1 Web Vocabulary · partyGLN | El GLN puede identificar entidad legal o función. | Verificar el tipo antes de conciliar identificadores. |

## Procesos y servicios profesionales

| Fuente | Localizador | Evidencia | Límite o comprobación |
|---|---|---|---|
| [SRC-0128 y SRC-0129 · OneRoster](oneroster.md#dos-niveles-de-participación) | Rostering 1.2 y CSV 1.2.1 | Usuario, rol en la organización y matrícula en clase. | [Interrupción por nivel](oneroster.md#dos-episodios). |
| [SRC-0033 · HL7 · PractitionerRole](https://www.hl7.org/fhir/practitionerrole.html) | FHIR R5 5.0.0 · §8.5, Trial Use | Contextualiza actividad profesional por organización, servicios, lugares y periodo. | [Periodos por ubicación y contraste con OrganizationAffiliation](fhir.md#dos-ubicaciones), SRC-0117–0119. |
| [SRC-0034 · OMG · Business Process Model and Notation](https://www.omg.org/spec/BPMN/) | 2.0.2 · Specification Documents | §9.3.1 y tabla 9.2 cotejados. | [Distinguir participante e instancia](procesos.md#prueba-reproducible). |
| [SRC-0115 y SRC-0116 · LADM](ladm.md#evidencia-y-edición) | ISO 19152-1 y -2, XMI Edition 1 | Parte, RRR y unidad. | [Recurrencia y versiones](ladm.md#dos-episodios). |
| [SRC-0114 · buildingSMART IFC 4.3 ADD2](ifc.md#edición-y-evidencia) | §5.1.3.22 y EXPRESS | ActingRole contextual y GlobalId por relación. | [Dos tareas no determinan dos encargos](ifc.md#ensayo-reproducible). |

## Pruebas comparativas

[DDEX ERN 4.3.2 · referencia de parte y alcance del instrumento](ddex.md#edición-y-evidencia).

[UBL 2.1 · validación XSD y controles de beneficiario y cuenta](instancias.md#validación-xsd-ubl-21-2026-12-14).

[TMF669 y OpenAPI 3.0.1 · obligación heredada de @type](asignaciones.md#control-de-herencia) y [tipo de referencia frente a tipo referido](asignaciones.md#tipo-de-referencia-y-tipo-referido).

[FIX 4.4 EP311 · SRC-0135](fix.md#control-local) · Funciones de partes en mensajes financieros.

```mermaid
flowchart LR
  A[Mensaje] --> B[Grupo Parties]
```

[Matriz transversal](matriz-contrastes.md) · [Corrección](matriz-contrastes.md#corrección-del-inicio) · [Episodios](matriz-contrastes.md#dos-episodios) · [Documentos](matriz-contrastes.md#documento-y-relación) · [Mandato](matriz-contrastes.md#permiso-y-mandato).

1. **Renovación.** Una organización contrata dos veces a la misma persona en el mismo papel tras una interrupción. [OFBiz E10.1–3](SRC-0010.md#evidencia-declarativa) incluye el inicio en la clave de PartyRelationship y carece de fechas en PartyRole. SRC-0020 fecha el vínculo y SRC-0021 expone vigencia de la asignación. Por ello hay que probar por separado si se conservan dos episodios al repetir el rol y qué ocurre al corregir la fecha inicial. Véanse también los [controles de unicidad de Fusion](fusion.md#cinco-controles).
2. **Relevo.** [Popolo E9.1–3](SRC-0009.md#evidencia) admite cargo sin titular. SRC-0023 permite fechar la membresía. [Control de Post, holds y heldBy frente a los esquemas Popolo](relevo.md#resultados). La vacancia exige justificar cobertura.
3. **Proveedor.** [OCDS](SRC-0008.md) distingue referencias y partes. SRC-0022 contextualiza funciones documentales y SRC-0037 exige un destino electrónico en el perfil consultado. [SRC-0120 · Dos destinos por partidas y controles de referencia](proveedor.md#seis-controles).

## Cobertura pendiente

- GB922-72 v26.0.0 ya está cotejado; v25.5.0 no se comparó. Sigue pendiente comprobar claves y renovaciones en productos, sin inferirlas de la definición UML.
- Completar los cotejos parciales de UML, ArchiMate y REA y delimitar la cobertura restante de ebXML, UN/CEFACT CCL y Cross Industry Invoice, ISO 20022 por mensaje y UN/EDIFACT por directorio. Para UBL 2.1, [#121](../registro-investigacion/replicacion/29-ubl/UBL21-XSD/README.md#réplica-xsd) ya compiló las 65 raíces del árbol aportado y verificó 39/39 expectativas por corrida (36 ejemplos, tres mutaciones), sin autenticar el ZIP OASIS íntegro ni acreditar conformidad integral. Para CCL y pagos, se conservan los recortes de #122 y #124 descritos arriba. Distinguir versiones históricas de ediciones vigentes.
- Ampliar la comparación semántica con W3C OWL más allá de los casos dirigidos ya examinados. Examinar Arches como plataforma.
- Para cada familia registrar emisor, versión, estatus, unidad de análisis, evidencia localizada y contraejemplo. Marcar exclusiones razonadas, restricciones de acceso y solapamientos. Mantener abierto el mapa mientras queden familias sin decisión. La selección de un referente preferente queda fuera de este bloque.

**Conciliación de cortes históricos.** El [README de versiones #124](../registro-investigacion/replicacion/29-versiones-110-117/README.md#resultado-por-solicitud) conserva su fecha y los pendientes de aquel corte. Los resultados posteriores de [#128](open-edi.md#evidencia-por-parte) y [#126](../registro-investigacion/replicacion/29-epcis-shacl-derivado/README.md#determinación-por-solicitud) actualizan únicamente esos estados: Parte 4:2015 cotejada (#110), Parte 7 base y Amd 2 a nivel de ficha; original SHACL sin evaluación de instancias y derivado experimental separado (#117 cerrado por el cotejo del derivado, no por conformidad del original). No se modifican aquellos artefactos ni sus resultados. #29 permanece abierto: la cobertura descriptiva no acredita escritura, persistencia, identidad histórica ni ejercicio.

[PR-10 · Dos episodios en ORG, PROV-O, UBL y Peppol](episodios.md#caso-y-criterio).

[PR-10 · Renovación y corrección del inicio en modelos empresariales](renovaciones.md#evidencia-y-límites).

[PR-10 · OMG Commons 1.3 y la identidad de una situación](commons.md).

[PR-10 · BPMN, Open-edi y representación en dos compras](procesos.md#fuentes-y-alcance).

[PR-10 · Comprador y consignatario en NAD, GLN y LEI](identificacion.md#prueba-manual).

[PR-10 · Intervalos y validación con OWL-Time y SHACL](tiempo.md#ensayo-ejecutado).

[PR-10 · Identidad, credenciales y mandato](autorizacion.md#prueba-manual).

[PR-10 · Trámite, permiso y representación en SEMIC y ODRL](tramite.md#prueba-manual).

[PR-10 · FOAF, Schema.org y SKOS · SRC-0070–0074](perfiles.md#prueba-manual).

[PR-10 · Odoo y ERPNext · SRC-0075–0087](empresa.md#prueba-manual).

[PR-10 · SBVR, UML, FIBO, ArchiMate y REA · SRC-0088–0094](conceptos.md#prueba-manual).

[PR-10 · CII D16B, UBL y reglas europeas · SRC-0095–0103](facturas.md#prueba-manual).

[PR-10 · Beneficiario y cuenta · 18 pruebas con SRC-0104 y SRC-0105](cobro.md#ensayo-reproducible).

[PR-10 · Dos instancias completas CII D16B · SRC-0106 y SRC-0107](instancias.md#resultados).

[PR-10 · CPPA, ebMS y AS4 · SRC-0108–0110](ebxml.md#prueba-manual).

[PR-10 · Asignaciones ARTS y ensayo de TMF632/TMF669](asignaciones.md#ensayo-sin-conexión).

[PR-10 · Diferencia UBL-SR-59 entre el XSLT de Git y el ZIP europeo](instancias.md#control-de-procedencia-ubl) y [validación XSD UBL 2.1 con SRC-0147](instancias.md#validación-xsd-ubl-21-2026-12-14).

[PR-10 · BSP v22A y CII D16B, SRC-0132 y SRC-0096](bsp.md#ocho-identificadores). El [cotejo UN/CCL 16B (#122)](../registro-investigacion/replicacion/111-ccl16b/README.md#cotejo-con-cii-d16b) documenta Buyer y Payee por función y contexto; no acredita equivalencia exacta entre las tres ediciones ni continuidad de identificadores.
