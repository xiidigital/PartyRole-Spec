# Partes comerciales en el vocabulario BSP y en CII D16B

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#documento-y-relación) · [Factura](facturas.md#artefactos-y-alcance) · [Fuentes](fuentes.csv) · [S-0225–0230](../registro-investigacion/bitacora-busquedas.csv)

## Ediciones y límite de atribución

El [archivo de UNECE](https://unece.org/trade/uncefact/unccl-archives) enumera en su índice de 2016 dos distribuciones separadas, UN/CCL 16B y SCRDM 16B. En el corte inicial, el acceso directo al archivo, al [catálogo](https://unece.org/trade/uncefact/unccl) y a la [vista alternativa](https://unece.org/trade/standards/core-components-library-unccl-new-layout) devolvió HTTP 403; no se obtuvo entonces el ZIP ni se verificaron sus hojas. Más tarde, [#122](../registro-investigacion/replicacion/111-ccl16b/README.md#insumos-fijados-e-integridad) cotejó el libro UN/CCL 16B aportado y su informe de validación; se conserva aquella incidencia de acceso como antecedente, no como el estado del cotejo posterior.

El contraste retrospectivo usa [SRC-0132, unece.jsonld](https://github.com/uncefact/vocabulary-outputs/blob/51768f9c41be13673bc6d555c8c21c79d9e481a0/unece.jsonld) del repositorio de publicación de UN/CEFACT. [La configuración](https://github.com/uncefact/vocabulary-outputs/blob/51768f9c41be13673bc6d555c8c21c79d9e481a0/_config.yml#L5) indica v22A para BSP y la [página de presentación](https://github.com/uncefact/vocabulary-outputs/blob/51768f9c41be13673bc6d555c8c21c79d9e481a0/pages/about.html#L10) identifica el modelo Buy-Ship-Pay. Esta etiqueta corresponde al vocabulario. No identifica por sí sola una edición de UN/CCL. Se compara con el [XSD reutilizable de SRC-0096](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schema/D16B%20SCRDM%20%28Subset%29/coupled%20clm/CII/uncefact/data/standard/CrossIndustryInvoice_ReusableAggregateBusinessInformationEntity_100pD16B.xsd), subconjunto SCRDM D16B de CII, variante coupled clm.

## Ocho identificadores

En el JSON, buscar por unece:cefactUNId dentro de unece:cefactElementMetadata. El agregado Trade_Party.Details lleva **UN01004594**. Las tres asociaciones siguientes declaran TradeParty en schema:rangeIncludes. Se comparan por contexto y tipo con el XSD, sin interpretar ese campo del vocabulario como una restricción de validación XML.

| Contexto BSP y componente | Ruta homóloga observada en D16B | Lectura |
| --- | --- | --- |
| Header_TradeAgreement.Buyer, UN01011552 | HeaderTradeAgreementType → BuyerTradeParty, línea 316 | Comprador, ram:TradePartyType |
| Header_TradeAgreement.Seller, UN01011551 | HeaderTradeAgreementType → SellerTradeParty, línea 315 | Vendedor, ram:TradePartyType |
| Header_TradeSettlement.Payee, UN01011664 | HeaderTradeSettlementType → PayeeTradeParty, línea 379 | Beneficiario del pago, ram:TradePartyType |
| Trade_Party.Identification, UN01004595 | TradePartyType → ID, línea 1031 | Valor de identificación de la parte |
| Trade_Party.Role, UN01004599 | TradePartyType → RoleCode, línea 1034 | Código de función adicional al contexto de la asociación |
| Trade_Party.Postal, UN01004603 | TradePartyType → PostalTradeAddress, línea 1038 | Dirección de tipo TradeAddressType |
| TradeSettlement_PaymentMeans.Payee_Party, UN01004519 | TradeSettlementPaymentMeansType → PayeePartyCreditorFinancialAccount, línea 1228 | Cuenta de tipo CreditorFinancialAccountType |

**Inferencia del proyecto.** El identificador UN selecciona un componente del vocabulario. El valor de ID en una factura identifica a la parte declarada. Un vendedor que cobra directamente y uno que designa otro beneficiario usan los mismos tipos de parte. Contar tipos no distingue ambas situaciones. Tampoco puede deducirse la titularidad de la cuenta por su posición en el medio de pago.

**Actualización del cotejo.** No aparecen esos identificadores UN en el XSD examinado. [#122](../registro-investigacion/replicacion/111-ccl16b/README.md#cotejo-con-cii-d16b) cotejó Buyer y Payee en UN/CCL 16B con `BuyerTradeParty` y `PayeeTradeParty` del encabezado CII D16B: comprueba correspondencia funcional contextual, con ASCC `0..n` y asociaciones de encabezado CII `0..1` (las filas Message-BIE distinguen el nivel contextualizado). No demuestra `exactMatch`, equivalencia normativa, identidad entre partes o asignaciones, correspondencia de todos los ocho identificadores ni derivación histórica entre BSP v22A, CCL y CII. La estabilidad requiere otra edición identificada; tampoco se afirma conformidad de UBL.

## Extracción local

Guardar los dos originales enlazados como u60.json y ram60.xsd. SHA-256 respectivos `1c8ffd952621d49f121cf7620467be1db4d94f8e7699fd79bb33a7bfd4c1d8f8` y `1f4b5926bae1ca87fe3845ca67e7257a1a35993ce8c775b87ae906a799b5e98f`. Python 3, lectura estática. Se obtuvieron ocho componentes y ocho elementos XML. Uno de los elementos XML es otro ID, el de TradeSettlementPaymentMeansType. Se excluye de la fila de identificación de parte porque cambia el padre.

```python
import json
import xml.etree.ElementTree as ET
g=json.load(open('u60.json'))['@graph']
ids={'UN01004594','UN01011551','UN01011552','UN01011664',
     'UN01004595','UN01004599','UN01004603','UN01004519'}
for x in g:
    for m in x.get('unece:cefactElementMetadata',[]):
        k=m.get('unece:cefactUNId')
        if k in ids:
            print(k, m['@id'], x.get('schema:rangeIncludes'))
for t in ET.parse('ram60.xsd').findall('{*}complexType'):
    if t.get('name') in ['HeaderTradeAgreementType','HeaderTradeSettlementType',
                          'TradePartyType','TradeSettlementPaymentMeansType']:
        for e in t.findall('{*}sequence/{*}element'):
            if e.get('name') in ['SellerTradeParty','BuyerTradeParty','PayeeTradeParty',
                    'ID','RoleCode','PostalTradeAddress','PayeePartyCreditorFinancialAccount']:
                print(t.get('name'),e.get('name'),e.get('type'))
```
