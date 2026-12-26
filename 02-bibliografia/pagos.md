# Contexto de negocio y partes de una orden de pago

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Mapa](estandares.md#pruebas-comparativas) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Consultas S-0090–S-0093](../registro-investigacion/bitacora-busquedas.csv)

## Componente y contexto

[UN/CEFACT, ficha SRC-0025](https://unece.org/trade/documents/2009/09/uncefact-core-components-technical-specification-version-30) y [SRC-0057, Core Components Technical Specification 3.0](https://www.unece.org/fileadmin/DAM/cefact/codesfortrade/CCTS/CCTS-Version3.pdf), 29 de septiembre de 2009. Lectura parcial mediante extractos oficiales indexados. Localizadores de búsqueda dentro del documento: «Core Components Context Definition Model» y «individual business context category values». El componente básico (CC) carece de contexto de negocio particular. La entidad de información de negocio (BIE) se define mediante uno o más valores de categorías que en conjunto especifican su contexto. En esa lectura no se obtuvo el PDF completo para confirmar número de regla ni se inspeccionó una entrada Party de una biblioteca concreta. El [cotejo posterior #122 de UN/CCL 16B](../registro-investigacion/replicacion/111-ccl16b/README.md#filas-observadas) identifica Buyer y Payee en CCL y su correspondencia contextual con CII D16B, sin resolver por sí solo la derivación de los tipos de pago ISO 20022 desde CCTS.

**Interpretación para RQ-03–RQ-06.** El contexto distingue usos de una estructura reutilizable. Identificar el uso como iniciador o deudor deja abierta la identidad de quien lo desempeña. El contraste no presupone que los tipos de pago deriven de CCTS ni que una BIE sea una persona.

## Mensaje y grado de comprobación

El [archivo oficial SRC-0058](https://www.iso20022.org/catalogue-messages/iso-20022-messages-archive?search=pain.001), Payments Initiation, identifica pain.001.001.11 como CustomerCreditTransferInitiationV11. En el corte inicial, el [XSD archivado](https://www.iso20022.org/message/22096/download) no fue legible. La tabla y la prueba manual siguientes corresponden exclusivamente al [informe SRC-0059, parte 2, mantenimiento 2020–2021](https://www.iso20022.org/sites/default/files/2020-12/ISO20022_MDRPart2_PaymentsInitiation_2020_2021_v1_ForSEGReview.pdf), diciembre de 2020, DRAFT1pain.001.001.11 para evaluación del Payments SEG. No se extrapolan sus reglas a otras versiones ni a todo ISO 20022.

**Evidencia posterior.** [#112](https://github.com/xiidigital/PartyRole-Spec/issues/112) verificó el XSD `pain.001.001.11`. La [conciliación #124](../registro-investigacion/replicacion/29-versiones-110-117/README.md#iso-20022-pain001) cotejó por separado el MDR aprobado el 8 de enero de 2024 por Payments SEG, correspondiente a `pain.001.001.12`, y el XSD `.12`. Comparó estructuras de ambas versiones: seis expectativas de validación en dos corridas, incluidas las instancias sintéticas propias de cada namespace y el rechazo de cruces. No hay MDR aprobado `.11` cotejado; el MDR `.12` no confirma las reglas C34–C36 del borrador `.11`. Ninguno de estos artefactos demuestra autorización, mandato, titularidad, aceptación bancaria o ejecución real.

| Localizador del borrador | Evidencia explícita |
|---|---|
| §2.1 y §2.4.1, GroupHeader | InitgPty identifica al iniciador del mensaje. Puede enviarlo por cuenta del deudor cuando tiene facultades para ello. En el caso se llama ordenante al iniciador, sin presumir que sea el deudor. |
| §2.4.2, PaymentInformation y §6.1.16.3, pp. 160–162 | Dbtr es la parte deudora. DbtrAcct es la cuenta que recibe el cargo. DbtrAgt es la institución que presta servicio de cuenta al deudor. UltmtDbtr designa a quien en última instancia debe el importe. |
| §2.3, C34 y C35, p. 8 | Las directrices condicionan la presencia de UltmtDbtr a que difiera de Dbtr. La comparación no se hace contra InitgPty. |
| §2.3, C36, p. 8 y PaymentInstruction40, p. 156 | La regla excluye informar UltmtDbtr simultáneamente en el bloque de pago y en sus transacciones. Permite omitirlo en ambos niveles. |

## Prueba manual

Caso sintético del 2026-12-13. Mantener los [dos episodios de compra](procesos.md#prueba-reproducible) y simular una solicitud de pago por episodio. C es la compradora y obligada final por hipótesis. T es una tesorería distinta que figura como deudora en el pago, con cuenta K atendida por B. Los símbolos representan identidades ya conciliadas por el expediente. Se presupone autorización para iniciar por cuenta ajena en los casos positivos.

| Ensayo | InitgPty | Dbtr / DbtrAcct / DbtrAgt | UltmtDbtr en bloque / transacción | Resultado manual según C34–C36 |
|---|---|---|---|---|
| Enero | T | T / K / B | C / omitido | Compatible. Iniciador y deudor final distintos. |
| Marzo | C | T / K / B | omitido / C | Compatible con estas tres condiciones. Iniciador y deudor final coinciden. |
| Duplicación | C | T / K / B | C / C | Incumple C36 aun con el mismo valor. |
| Redundancia | T | T / K / B | T / omitido | Contradice la directriz de diferencia respecto del deudor. |
| Omisión | T | T / K / B | omitido / omitido | Admitida por C36. No identifica por sí sola a un tercero ni demuestra coincidencia. |

**Reproducción.** Para cada fila contar los niveles con deudor final informado. Descartar dos niveles por C36. Si hay uno, comparar el valor con Dbtr y después, por separado, con InitgPty. Los dos casos positivos comparten cuenta, agente y deudor final y cambian de iniciador. La inspección manual de este corte no valida XML, otras restricciones del mensaje, perfiles bancarios ni la ejecución de transferencias. La validación estructural posterior de #124 se informa separadamente arriba; no retrovalida el borrador ni estas condiciones manuales.

**Contraejemplo de representación.** Retirar del expediente la facultad de C para iniciar en marzo. Los campos y los resultados de las tres comprobaciones permanecen iguales. Su aceptación no acredita el mandato, la vigencia entre episodios ni una relación permanente entre las partes. El significado operativo de una omisión requiere consultar las reglas de la práctica aplicable.

[Matriz PR-10 · límites de validación](matriz-contrastes.md#dependencias-de-prueba).
