# Dos episodios de una misma persona en el mismo rol

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Mapa](estandares.md#pruebas-comparativas) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Bitácora](../registro-investigacion/bitacora-busquedas.csv)

## Caso y criterio

RQ-03–RQ-06, 2026-12-13. Caso sintético. P presta servicios a O en enero y marzo de 2026 en la misma función R. En febrero cesa la asignación. Hay dos actividades y dos notas de crédito. Se presupone que P es la misma persona por evidencia independiente y que el registro de asignaciones es completo para esos tres meses. Para la vista documental P actúa en nombre propio como proveedor contable. La correspondencia entre ese papel, la función organizativa y la participación en la actividad es una hipótesis del caso.

Prueba de contraste manual. Mantener fijos P, O, R, actividades y notas. Sustituir los dos periodos por una asignación continua de enero a marzo. Si la representación puede permanecer igual en ambos escenarios, por sí sola no permite decidir entre ellos. Los nombres M1 y M2 designan episodios distintos por estipulación. No se presupone que dos nombres RDF obliguen a distinguir dos individuos.

## Membresía

**SRC-0023.** [W3C ORG, Recomendación del 16 de enero de 2014](https://www.w3.org/TR/2014/REC-vocab-org-20140116/), §§5.3.1 y 5.3.4, Membership. El agente se vincula mediante `org:member` y la organización mediante `org:organization`. Ambas propiedades son funcionales por membresía. Eso limita a un valor distinto cada una por membresía, sin imponer que el par identifique una membresía única. `org:role` expresa la función. `org:memberDuring` es opcional. La nota de cambios sobre su rango aconseja un intervalo sin exigir la clase concreta de OWL-Time.

**Resultado.** Registrar M1 y M2 con el mismo miembro P, organización O y rol R, cada una con su intervalo explícito. La alternativa continua utiliza una membresía y un intervalo. Reducir ambos casos a P `org:memberOf` O pierde la diferencia. Los periodos separados dejan febrero fuera de esas dos membresías. Para descartar una tercera se necesita la premisa de cobertura completa. Omitir fechas no prueba continuidad.

## Participación

**SRC-0029.** [W3C PROV-O, Recomendación del 30 de abril de 2013](https://www.w3.org/TR/2013/REC-prov-o-20130430/), §3.1 y fichas del §4 para Activity, Association, qualifiedAssociation, agent y hadRole. La actividad puede vincular una asociación cualificada con el agente responsable y expresar su rol mediante `prov:hadRole`. Los tiempos `prov:startedAtTime` y `prov:endedAtTime` describen los límites de la actividad.

**Resultado.** A1 en enero y A2 en marzo tienen asociaciones separadas con el mismo agente P y rol R. Son dos participaciones distinguibles. Las mismas asociaciones sirven si P siguió contratado en febrero. Tampoco se deduce que P participó durante toda la duración de cada actividad. Para fechar la membresía se requiere evidencia adicional.

## Función documental

**SRC-0022.** [OASIS UBL 2.4, estándar del 20 de junio de 2024](https://docs.oasis-open.org/ubl/os-UBL-2.4/UBL-2.4.html), §2.4, tabla 1. La función depende del contexto. El proveedor contable que reclama el pago puede diferir del beneficiario. El §3.2.18 distingue el esquema normativo de Credit Note y su [informe de componentes](https://docs.oasis-open.org/ubl/os-UBL-2.4/mod/summary/reports/UBL-CreditNote-2.4.html). Las siguientes multiplicidades proceden de ese informe y se aplican dentro del contenedor indicado.

| Contenedor y elemento | UBL 2.4 | Alcance |
|---|---|---|
| CreditNote / AccountingSupplierParty | 1 | Proveedor contable del documento, fila 37 |
| SupplierParty / Party | 0..1 | Detalle de la parte dentro del proveedor |
| Party / PartyIdentification | 0..n | Identificadores de la parte, fila 1648 |
| Party / EndpointID | 0..1 | Identificador de encaminamiento, fila 1646 |

**SRC-0037.** [Peppol BIS Billing 3.0, noviembre de 2026, CreditNote, AccountingSupplierParty/Party/EndpointID](https://docs.peppol.eu/poacc/billing/3.0/2026-Q4/syntax/ubl-creditnote/cac-AccountingSupplierParty/cac-Party/cbc-EndpointID/), Cardinality, Attributes y Rules. El perfil exige una dirección electrónica del vendedor (1..1) con esquema identificador. Esta comparación de rutas no presupone que el perfil esté basado en UBL 2.4.

**Resultado.** Dos notas pueden repetir el identificador de P bajo un esquema acordado. Se observan dos intervenciones documentales compatibles con una asignación continua o dos separadas. Un cambio de dirección electrónica no prueba un cambio de persona. Eliminar EndpointID donde existe Party satisface el mínimo local del informe base e incumple el perfil en esa ruta. No se evaluó la validez del documento completo. El acceso directo a los XSD de CreditNote y CommonAggregateComponents falló y no se ejecutó validación XML ni Schematron.

## Control y límites

[OFBiz 24.09.09, SRC-0010, E10.1–3 y prueba de claves](SRC-0010.md#contraste-de-episodios). Al mantener fijos los extremos y roles, enero y marzo dan dos claves de PartyRelationship por el inicio. La clave de PartyRole se repite. Una sola relación continua tendría una única clave. Sin cotejar el fin de la primera, dos inicios también admiten solapamiento.

La prueba identifica qué información se pierde al cambiar de representación. No establece equivalencias normativas ni compara instalaciones. Falta cotejar los esquemas y reglas ejecutables y documentar la autoridad que concilia identificadores entre sistemas.

[PR-10 · Renovación y corrección del inicio en modelos empresariales](renovaciones.md#evidencia-y-límites).

[PR-10 · BPMN, Open-edi y representación en dos compras](procesos.md#fuentes-y-alcance).

[PR-10 · Comprador y consignatario en NAD, GLN y LEI](identificacion.md#prueba-manual).

[PR-10 · Intervalos y validación con OWL-Time y SHACL](tiempo.md#ensayo-ejecutado).

[Matriz PR-10 · continuidad y episodios](matriz-contrastes.md#dos-episodios).

[PR-10 · Relevo, SRC-0009 y SRC-0023](relevo.md#evidencia-por-artefacto).
