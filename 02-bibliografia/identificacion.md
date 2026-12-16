# Quién compra, quién recibe y dónde se entrega

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Mapa](estandares.md#pruebas-comparativas) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Consultas S-0083–S-0089](../registro-investigacion/bitacora-busquedas.csv)

## Evidencia por nivel

Consulta dirigida del 2026-12-13 para RQ-03–RQ-06. Se mantiene el directorio histórico D.00A del mapa. Las reglas GS1 posteriores se usan como contraste independiente. No se presupone que las incorporara aquel directorio.

| Fuente oficial y localizador | Qué permite distinguir | Límite |
|---|---|---|
| [SRC-0036 · UN/EDIFACT D.00A, NAD](https://service.unece.org/trade/untdid/d00a/trsd/trsdnad.htm), posiciones 010–030 | Dentro de NAD, 3035 es obligatorio una vez. El compuesto C082 es condicional, máximo uno. Dentro de C082, 3039 identifica a la parte y es obligatorio. 1131 indica lista y 3055 agencia responsable, ambos condicionales. C058 admite nombre y dirección. | La función puede figurar sin identificador en C082. La repetición de NAD se debe comprobar en el mensaje y perfil concretos. |
| [SRC-0052 · 3035](https://service.unece.org/trade/untdid/d00a/tred/tred3035.htm), entradas BY, CN y DP | BY señala al comprador y CN al consignatario. DP identifica a quien se debe entregar cuando difiere del consignatario. | Son funciones en el intercambio. Un punto de descarga no es por ese solo hecho una parte DP. |
| [SRC-0053 · 3055](https://service.unece.org/trade/untdid/d00a/tred/tred3055.htm), entrada 9 | El directorio denomina EAN a la agencia de esa entrada. | La agencia de lista no certifica al titular del valor 3039. Para reconocer un GLN se requiere conocer el esquema pactado y verificar su asignación. |
| [SRC-0031 · GS1 Web Vocabulary, partyGLN](https://ref.gs1.org/voc/partyGLN) y [SRC-0054 · GS1 GLN Allocation Rules Standard 3.0.2](https://ref.gs1.org/standards/gln-allocation/), agosto de 2022, §2.2.2 | partyGLN designa con 13 dígitos una entidad legal o función. Si se informa el tipo debe incluir una de ellas. GS1 exige GLN separados cuando hace falta identificación independiente y admite combinaciones sujetas a todas las reglas aplicables. | Una función identificada por GS1 puede ser una unidad operativa. Su código no determina el papel BY o CN en una compra. Un GLN exclusivamente de ubicación física queda fuera de partyGLN. |
| SRC-0054, §§3.5.1, 3.5.1.1 y 3.5.2, pp. 20–22 | Mudar el acceso de una ubicación física fija a otro edificio exige nuevo GLN de ubicación. La entidad o función puede conservar su GLN si este no identifica también el lugar físico. | No se ensayan ubicaciones móviles ni simples cambios de escritura de dirección. |
| [SRC-0055 · GLEIF, The Legal Entity Identifier](https://www.gleif.org/en/about-lei/introducing-the-legal-entity-identifier-lei), descripción e ISO 17442, y [SRC-0056 · Get an LEI](https://www.gleif.org/en/organizational-identity/get-an-lei-vlei/get-an-lei-find-lei-issuing-organizations), paso 1 | El LEI es un código alfanumérico de 20 caracteres para identificar entidades legales. GLEIF administra el sistema y las unidades operativas locales emisoras ofrecen registro, verificación y renovación. | Documentación institucional, sin consulta de un titular concreto ni lectura normativa de ISO 17442. El LEI no asigna función documental, ubicación o facultades a una persona. |

El lector directo no abrió las tres páginas de UNECE. Se cotejaron los campos y entradas en extractos oficiales indexados del mismo directorio. Para GS1 se consultaron el vocabulario y el PDF de reglas. La URL del PDF es móvil. Reproducir con la versión de portada indicada.

## Prueba manual

Se conservan los [pedidos de enero y marzo](procesos.md#prueba-reproducible). El maestro sintético vincula a C con GLN de entidad G y LEI L por verificaciones independientes. La unidad de recepción U de C tiene GLN de función F. Los almacenes fijos tienen GLN físicos X e Y. Las letras son símbolos, sin pretensión de validez sintáctica. Se presupone un acuerdo que interpreta 3039 como GLN en estos registros. Cada par siguiente representa 3035 y 3039 en una observación, sin construir un mensaje completo.

| Ensayo | Entrada | Resultado esperado y observado al aplicar las reglas |
|---|---|---|
| Misma organización | Enero: BY/G y CN/G, entrega en X. Marzo: BY/G y CN/G, entrega en Y. | Cuatro observaciones, dos funciones documentales, una entidad identificada y dos lugares. La mudanza altera el identificador físico. La continuidad de C procede del maestro supuesto. |
| Unidad operativa | En marzo sustituir CN/G por CN/F y mantener BY/G. | Dos GLN de parte en marzo. El registro de U permite vincular la recepción a C sin convertir U en otra entidad legal. Sin ese registro queda sin resolver la relación entre F y G. |
| Contraejemplo de combinación | Sustituir G y X por un GLN combinado para entidad y ubicación. Trasladar el acceso a otro edificio. | Por §2.2.2 se aplica también §3.5.1. Cambia el GLN combinado aunque C siga siendo la misma por hipótesis. Un cambio de número no demuestra sucesión jurídica. |
| Contraejemplo de autoridad | Retirar el acuerdo de esquema y la vinculación del maestro. Mantener BY, CN y las cadenas de caracteres. | Persisten las funciones. La igualdad textual no acredita identidad jurídica ni permite derivar L. La entrada 9 de 3055 por sí sola no restituye la evidencia perdida. |

**Reproducción.** Agrupar primero por pedido y 3035. Resolver luego cada identificador por esquema, autoridad, tipo de referente y fecha de asignación según el maestro supuesto. Contar por separado entidades y ubicaciones. Repetir retirando las vinculaciones indicadas. Los resultados son deducciones de escritorio, sin validación de mensajes ni verificación registral. Ninguna fila acredita representación, actividad ininterrumpida entre compras o permiso para actuar.

## Enlace documental

En [UBL y Peppol](episodios.md#función-documental), la dirección electrónica del vendedor identifica un destino de comunicación. Incluso cuando coincida su valor con otro identificador, hay que comprobar la ruta, el esquema y su referente antes de equipararlos. Tampoco se deduce una dirección física de recepción del destino electrónico.

Quedan por comprobar la estructura de un mensaje concreto y sus restricciones de repetición. El contraste de pagos aborda CCTS y un mensaje versionado de ISO 20022. Las reglas de tiempo y validación constituyen un grupo separado.

[PR-10 · Contexto y roles en pagos](pagos.md#prueba-manual).
