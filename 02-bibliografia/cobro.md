# Beneficiario tercero y cuenta de pago

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Facturas](facturas.md#reglas-europeas) · [Fuentes](fuentes.csv) · [S-0148–0149](../registro-investigacion/bitacora-busquedas.csv)

## Alcance de las reglas

13 de diciembre de 2026. Caso sintético de factoraje. El vendedor S pide pagar a F mediante la cuenta A1. El documento declara un destinatario y una instrucción de pago. Los controles se basan en el paquete ConnectingEurope validation-1.3.17 para CII D16B y UBL 2.1 (SRC-0103). Se leyeron las formulaciones abstractas de [CII](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schematron/abstract/EN16931-CII-model.sch#L19-L20) y [UBL](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/ubl/schematron/abstract/EN16931-model.sch#L171-L178), sin cotejar el texto íntegro de la norma ni añadir perfiles nacionales o Peppol.

- **Beneficiario.** [BR-17](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schematron/abstract/EN16931-CII-model.sch#L135) requiere su nombre BT-59 cuando difiere del vendedor. En [CII](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schematron/CII/EN16931-CII-model.sch#L25) PayeeTradeParty pertenece a la liquidación del caso. La expresión exige Name y rechaza coincidencias con el vendedor por Name, ID o identificador de organización legal. En [UBL](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/ubl/schematron/UBL/EN16931-UBL-model.sch#L24) PayeeParty requiere PartyName/Name y la comparación usa ese nombre y PartyIdentification/ID frente a los correspondientes del proveedor contable. No compara RegistrationName. Estas expresiones se evalúan al encontrar el grupo de beneficiario. No descubren por sí solas un tercero omitido.
- **Cuenta.** BR-50 comprueba contenido no vacío de BT-84 y BR-61 condiciona su presencia al medio BT-81. En [UBL](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/ubl/schematron/UBL/EN16931-UBL-model.sch#L53-L61), BR-61 verifica desde PaymentMeans la presencia de PayeeFinancialAccount/ID para 30 o 58. [BR-50](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/ubl/schematron/UBL/EN16931-UBL-model.sch#L212) opera sobre la cuenta.
- **Diferencia de contexto.** En [CII](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schematron/CII/EN16931-CII-model.sch#L54-L62) ambas pruebas se aplican a la [cuenta existente](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schematron/CII/EN16931-CII-model.sch#L274) para 30 o 58, con IBANID o ProprietaryID. Si falta todo el grupo, la regla de sintaxis [CII-SR-470](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/xslt/EN16931-CII-validation.xslt#L10361-L10369) detecta desde la liquidación que el medio de pago carece de ambos identificadores. Su gravedad es fatal en esta versión.

## Ensayo reproducible

Aplicar con SaxonC-HE 13.1 (saxonche 13.1.1) la transformación oficial de cada sintaxis al fragmento correspondiente. Usar el documento como entrada sin parámetros y recoger cada atributo id de svrl:failed-assert en la salida XML. Reiniciar desde el control en cada fila. Los valores son ficticios. En la columna de resultados se listan los fallos adicionales respecto del control y, entre paréntesis, el total bruto. Los 18 resultados se contrastaron con las expresiones. La revisión de CII-SR-470 se hizo después de observar su diagnóstico.

| Cambio único respecto del control salvo donde se indique | CII | UBL |
|---|---|---|
| 30, F, F1, cuenta A1 | Ninguno (11) | Ninguno (14) |
| Quitar Name del beneficiario, en UBL retirar PartyName | BR-17 (12) | BR-17 (15) |
| Sustituir F por S y conservar F1 | BR-17 (12) | BR-17 (15) |
| Retirar todo el grupo de cuenta | CII-SR-470 (12) | BR-61 (15) |
| Conservar el grupo vacío y retirar su identificador | BR-50, BR-61, CII-SR-470 (14) | BR-50, BR-61 (16) |
| Sustituir A1 por un espacio | BR-50 (12) | BR-50 (15) |
| Cambiar 30 por 58 y retirar el grupo de cuenta | CII-SR-470 (12) | BR-61 (15) |
| Cambiar 30 por 10 y retirar el grupo de cuenta | Ninguno (11) | Ninguno (14) |
| Sustituir F1 por S1 y conservar F | BR-17 (12) | BR-17 (15) |

Los fragmentos son deliberadamente incompletos. El control CII produjo BR-01 a BR-05, BR-07 a BR-11 y BR-16. El de UBL produjo BR-01 a BR-08, BR-10, BR-16, BR-CO-18 y UBL-SR-19 a UBL-SR-21. Por ejemplo, PartyName permite probar BR-17 aunque falte RegistrationName para BR-06. Ningún resultado acredita conformidad integral. No se ejecutó validación XSD.

**Contraejemplo.** Mantener el XML de control y cambiar únicamente el supuesto externo de que F tiene derecho a cobrar o de que A1 pertenece a F. Las transformaciones reciben los mismos datos y producen la misma salida de reglas. La identificación del beneficiario, la titularidad bancaria, la cesión y las facultades requieren evidencias distintas. Incluso dos entidades con nombres iguales e identificadores distintos pueden activar BR-17 en el ejemplo.

## Entradas y huellas

[SRC-0104 · EN16931-CII-validation.xslt](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/xslt/EN16931-CII-validation.xslt) · SHA-256 `0757f07909938b1b297b8356ab7b66406c89f1b342325385d6a2def998c817f0`

```xml
<?xml version="1.0" ?>
<rsm:CrossIndustryInvoice xmlns:rsm="urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100" xmlns:ram="urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100">
  <rsm:SupplyChainTradeTransaction>
    <ram:ApplicableHeaderTradeAgreement>
      <ram:SellerTradeParty>
        <ram:ID>S1</ram:ID>
        <ram:Name>S</ram:Name>
      </ram:SellerTradeParty>
    </ram:ApplicableHeaderTradeAgreement>
    <ram:ApplicableHeaderTradeSettlement>
      <ram:PayeeTradeParty>
        <ram:ID>F1</ram:ID>
        <ram:Name>F</ram:Name>
      </ram:PayeeTradeParty>
      <ram:SpecifiedTradeSettlementPaymentMeans>
        <ram:TypeCode>30</ram:TypeCode>
        <ram:PayeePartyCreditorFinancialAccount>
          <ram:ProprietaryID>A1</ram:ProprietaryID>
        </ram:PayeePartyCreditorFinancialAccount>
      </ram:SpecifiedTradeSettlementPaymentMeans>
    </ram:ApplicableHeaderTradeSettlement>
  </rsm:SupplyChainTradeTransaction>
</rsm:CrossIndustryInvoice>
```

[SRC-0105 · EN16931-UBL-validation.xslt](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/ubl/xslt/EN16931-UBL-validation.xslt) · SHA-256 `60341f616c6e716dd43a1c5270d26bb2e532e4fe56b073162cca7477780993b6`

```xml
<?xml version="1.0" ?>
<Invoice xmlns="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2" xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2" xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
  <cac:AccountingSupplierParty>
    <cac:Party>
      <cac:PartyIdentification>
        <cbc:ID>S1</cbc:ID>
      </cac:PartyIdentification>
      <cac:PartyName>
        <cbc:Name>S</cbc:Name>
      </cac:PartyName>
    </cac:Party>
  </cac:AccountingSupplierParty>
  <cac:PayeeParty>
    <cac:PartyIdentification>
      <cbc:ID>F1</cbc:ID>
    </cac:PartyIdentification>
    <cac:PartyName>
      <cbc:Name>F</cbc:Name>
    </cac:PartyName>
  </cac:PayeeParty>
  <cac:PaymentMeans>
    <cbc:PaymentMeansCode>30</cbc:PaymentMeansCode>
    <cac:PayeeFinancialAccount>
      <cbc:ID>A1</cbc:ID>
    </cac:PayeeFinancialAccount>
  </cac:PaymentMeans>
</Invoice>
```

[PR-10 · Dos instancias completas CII D16B · SRC-0106 y SRC-0107](instancias.md#resultados).

[PR-10 · Diferencia UBL-SR-59 entre el XSLT de Git y el ZIP europeo](instancias.md#control-de-procedencia-ubl).

[Matriz PR-10 · límites de validación](matriz-contrastes.md#dependencias-de-prueba).
