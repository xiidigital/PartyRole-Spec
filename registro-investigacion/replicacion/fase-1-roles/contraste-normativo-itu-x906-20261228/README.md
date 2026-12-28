# Contraste primario normativo · UML para ODP: ITU-T X.906 / ISO/IEC 19793:2015

La referencia [5] de SRC-0217 (Linington et al.) identifica la norma. La [ficha oficial ITU](https://www.itu.int/itu-t/recommendations/rec.aspx?lang=en&rec=12152) declara ITU-T X.906 (10/2014), edición 2, aprobada 07-10-2014, vigente e idéntica a ISO/IEC 19793:2015 (Common). Su [PDF oficial](https://www.itu.int/rec/dologin_pub.asp?id=T-REC-X.906-201410-I%21%21PDF-E&lang=e&type=items) se obtuvo una sola vez, íntegro: 128 páginas físicas, 4.659.939 bytes, SHA-256 `dc177be63f6ac5324b70e9f0af573cf710fc06ad7e198214384deb0a5a990ddc`. © ITU 2015, derechos reservados; acceso gratuito no significa redistribución autorizada. Original resguardado en privado. Consultado 27-12-2026 CDMX.

Complementa la representación conceptual de [X.911/ISO 15414](../contraste-normativo-itu-x911-20261228/README.md) mediante UML. Es un artefacto distinto, no una teoría independiente ni evidencia duplicada de los conceptos base de ODP.

## Localizadores

| Cláusula | Páginas impresas | Contraste (paráfrasis) |
|---|---:|---|
| 7.2.10.2–.3 | 21–22 | Roles, objetos y pasos de proceso se representan como elementos diferenciados; ocurrencia de interacción con condiciones, y política de adscripción no confundida con ocurrencia. |
| 7.2.14.1–.6 | 25 | Parte, acto responsable, autorización, delegación, principal y agente son conceptos distintos. Una atribución de responsabilidad a un proceso se limita a pasos realizados por el rol en cuestión, no por otro rol. |
| 7.4.2 | 29 | Correspondencias explícitas entre vistas empresarial e informacional donde existan, no identidad automática entre representación de negocio y persistencia o ejecución. |
| Anexo B, B.1–B.2; figs. B.4–B.8 | 111–115 | Ejemplo informativo de una compra: se asocia una autorización y obligación al pedido, se transfieren a un subcontratista por acto distinto, ocurre la entrega, luego la confirmación y el pago. |

## Control conceptual (no es una ejecución)

En este ejemplo publicado, la referencia al pedido se mantiene mientras cambian los portadores de las facultades y obligaciones. Un esquema de observación distingue los siguientes estados y actos, sin copiar diagramas o texto de la norma:

| Acto en el ejemplo | Cambio distinguible | No equivale a |
|---|---|---|
| Formalizar pedido | Establecer permiso y deber vinculados al pedido | Delegación ya realizada |
| Delegar | Cambiar portador de permiso y deber de entrega | Entrega efectuada |
| Entregar | Usar la autorización y satisfacer el deber de entrega modelado | Confirmación |
| Confirmar | Acto separado respecto de la entrega | Identidad de la adscripción del rol |
| Pagar | Cumplir el deber asociado al pago | Mandato jurídico acreditado |

El Anexo B es informativo. La clave común de la transacción permite seguir los elementos en el caso ilustrado, no acredita una clave persistente de adscripción, una regla de identidad tras rectificación/reingreso ni una traza de producción. No se ha ejecutado el ejemplo ni comprobado conformidad con sistemas existentes. RQ-03/04/05/06: antecedente documentado, F-0001 provisional. En #119 no demuestra por sí solo puerta 1, H-11, cumplimiento ni necesidad de especificación nueva. Se conserva la investigación de Muse disjunta.

Una fuente normativa complementaria en catálogo, sin cambios en piloto, cohorte E-05 o número de inclusiones académicas. La matriz y la ficha son derivadas, el PDF oficial no se replica en el repositorio. Las páginas físicas corresponden a impresas +8.
