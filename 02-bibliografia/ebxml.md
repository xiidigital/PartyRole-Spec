# Una organización en dos acuerdos de mensajería

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Mapa](estandares.md#pruebas-comparativas) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Fuentes](fuentes.csv) · [S-0153–0155](../registro-investigacion/bitacora-busquedas.csv)

## Evidencia directa

Lectura dirigida del 13 de diciembre de 2026. Se comparan tres ediciones. Las correspondencias del caso son supuestos explícitos del proyecto. No se presupone que ebMS de 2007 requiera CPPA de 2020.

| Artefacto y localizador | Qué identifica o exige | Límite para el caso |
|---|---|---|
| SRC-0110 · [CPPA 3.0, Committee Specification 01, 24 de septiembre de 2020](https://docs.oasis-open.org/ebcore/cppa/v3.0/cs01/cppa-v3.0-cs01.html), §§2.2.2, 2.2.4 y 3.4.6 | El perfil de colaboración CPP lleva ProfileInfo y ProfileIdentifier. En ServiceSpecification, PartyRole corresponde a PartyInfo y CounterPartyRole a una contraparte potencial. El acuerdo CPA incluye AgreementInfo y AgreementIdentifier. CounterPartyRole ya se refiere a CounterPartyInfo. La implementación decide cómo formar el identificador del acuerdo. | Un perfil puede describir capacidades antes de conocer a la contraparte. Identificar un acuerdo entre dos partes tampoco identifica una ocurrencia del servicio. |
| SRC-0108 · [ebMS 3.0, parte 1, OASIS Standard, 1 de octubre de 2007](https://docs.oasis-open.org/ebxml-msg/ebms/v3.0/core/os/ebms_core-3.0-spec-os.html), §5.2.2, MessageInfo y PartyInfo, especialmente §§5.2.2.3–5.2.2.5 | MessageId es obligatorio y globalmente único. Tanto From como To contienen uno o más PartyId de la misma organización y un Role para su función autorizada en el intercambio. El atributo type distingue dominios de nombres y no puede repetirse en la lista. Sin type, el valor debe ser URI. | Contar identificadores de parte puede sobrecontar organizaciones. El rol del emisor o receptor no identifica a una persona con poder de representación. |
| SRC-0108 · mismo texto, §§5.2.2.6–5.2.2.10, CollaborationInfo | AgreementRef es opcional, único en el espacio acordado y puede referir un CPA. Service y Action identifican servicio y operación. ConversationId reúne mensajes relacionados. Cuando se referencia un CPA, la conversación debe distinguirse en ese contexto y respetar los límites del acuerdo. Su semántica concreta queda fuera del núcleo. | Una operación nombrada puede repetirse. Para contar pedidos hacen falta las referencias de negocio y su regla de correlación. Si falta AgreementRef no se puede aplicar sin más el agrupamiento de la prueba. |
| SRC-0109 · [AS4 1.0, OASIS Standard, 23 de enero de 2013](https://docs.oasis-open.org/ebxml-msg/ebms/v3.0/profiles/AS4-profile/v1.0/os/AS4-profile-v1.0-os.html), §§2.1.3.1 y 5.2 | El perfil ebHandler exige soporte de parámetros del modo de procesamiento (P-Mode), entre ellos Agreement, Initiator.Party, Initiator.Role, Responder.Party y Responder.Role. El apartado de acuerdos de uso orienta sobre opciones de interoperabilidad. | El soporte de configuración no vuelve obligatorio AgreementRef en toda cabecera. Se distingue esta edición aprobada de la candidata cos01 registrada en SRC-0039. |

## Prueba manual

P compra a Q en enero y marzo. Se mantienen el dominio y valor de PartyId de P, el destinatario Q, la función compradora y el servicio de pedidos. Se supone que las referencias A y B se resuelven a dos CPA distintos en un espacio acordado, cada uno permite la conversación indicada y ninguno exige unicidad entre acuerdos. Los símbolos son abreviaturas, sin pretensión de validar XML.

| Mes | MessageId | AgreementRef | ConversationId | Action |
|---|---|---|---|---|
| Enero | M1 | A | 7 | Enviar pedido |
| Enero | M2 | A | 7 | Modificar pedido |
| Marzo | M3 | B | 7 | Enviar pedido |

1. Contar valores distintos de MessageId. Se obtienen tres mensajes. Agrupar por acuerdo resuelto y ConversationId da dos conversaciones, A/7 y B/7. Las dos acciones en A/7 conservan el identificador de conversación.
2. Retirar la columna del acuerdo. Agrupar solo por 7 mezcla las dos conversaciones. Agrupar por emisor y rol también pierde la distinción. Este resultado depende del alcance de unicidad declarado, sin imponer una clave física.
3. **Contraejemplo de negocio.** Mantener la tabla y asociar M3 primero a un nuevo pedido y luego al reenvío de la misma solicitud comercial bajo B con nuevo MessageId. En el segundo supuesto la aplicación reconoce la misma referencia de pedido. Las cabeceras observadas permiten ambos recuentos. Un reenvío comercial aquí no significa retransmisión técnica.
4. **Control de continuidad.** Una función compradora continua y dos encargos separados por febrero producen la misma tabla. Para decidir entre ellos se necesitan las vigencias de los encargos. Para atribuir facultades a una persona se necesita evidencia independiente del mandato. El CPA y el rol técnico por sí solos no resuelven ninguna de esas preguntas.

El [contraste de procesos y transacciones](procesos.md#prueba-reproducible) sirve para comparar unidades de análisis. No se deduce filiación histórica entre Open-edi y ebXML. No se ejecutó mensajería ni se evaluó conformidad de implementaciones.

[Matriz PR-10 · documentos y relaciones](matriz-contrastes.md#documento-y-relación).
