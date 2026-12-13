# Dos facturas completas CII D16B

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Modelo](facturas.md#artefactos-y-alcance) · [Reglas de cobro](cobro.md#alcance-de-las-reglas) · [Fuentes](fuentes.csv) · [S-0150–0152](../registro-investigacion/bitacora-busquedas.csv)

## Resultados

El 13 de diciembre de 2026 se validaron dos ejemplos completos sin modificaciones de [ConnectingEurope validation-1.3.17](https://github.com/ConnectingEurope/eInvoicing-EN16931/releases/tag/validation-1.3.17). Se esperaba que cada ejemplo superara el esquema y las reglas europeas. Ambos cumplieron esos dos controles.

| Entrada | Errores XSD | Activaciones SVRL | Aserciones fallidas | Informes positivos |
|---|---:|---:|---:|---:|
| [SRC-0106 · ejemplo 01](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/examples/CII_business_example_01.xml#L283) | 0 | 283 | 0 | 0 |
| [SRC-0107 · ejemplo 02](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/examples/CII_business_example_02.xml#L116) | 0 | 114 | 0 | 0 |

En el [ejemplo 01, líneas 387–406](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/examples/CII_business_example_01.xml#L387-L406) hay un PayeeTradeParty con nombre distinto del vendedor. Dos instrucciones de código 30 repiten el mismo valor de IBANID. Contar instrucciones daría dos y contar valores bancarios distintos daría uno. En el [ejemplo 02, líneas 151–154](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/examples/CII_business_example_02.xml#L151-L154) hay una instrucción 30 con IBANID y el documento no contiene PayeeTradeParty. La ausencia del grupo es compatible con estos controles. No demuestra quién es titular de la cuenta. Tampoco el primer resultado acredita cesión ni facultades del beneficiario.

## Reproducción

1. Usar la revisión d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3. Conservar las rutas del [directorio de esquemas](https://github.com/ConnectingEurope/eInvoicing-EN16931/tree/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schema/D16B%20SCRDM%20%28Subset%29/coupled%20clm/CII) de la variante coupled clm. Se verificaron contra los identificadores de objeto Git los 54 XSD, los dos ejemplos y la transformación. Ambos XML declaran EUPL 1.2 en la cabecera. Se utilizaron localmente y se conservan solo referencias y huellas en este informe.
2. Compilar con lxml 6.1.1 y libxml2 2.14.6 el [esquema raíz SRC-0095](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/schema/D16B%20SCRDM%20%28Subset%29/coupled%20clm/CII/uncefact/data/standard/CrossIndustryInvoice_100pD16B.xsd) mediante XMLSchema. Validar por separado cada XML original con ese esquema explícito y contar las entradas del registro de errores.
3. Aplicar [SRC-0104](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/cii/xslt/EN16931-CII-validation.xslt) a cada original sin parámetros con SaxonC-HE 13.1 (saxonche 13.1.1). Contar en la salida SVRL fired-rule, failed-assert y successful-report. Las activaciones incluyen repeticiones. No miden reglas distintas ni cobertura total.
4. Para el control de identidad contar SellerTradeParty, PayeeTradeParty y SpecifiedTradeSettlementPaymentMeans. Comparar Name de ambas partes y los valores distintos de PayeePartyCreditorFinancialAccount/IBANID sin publicar los datos.

| Archivo | SHA-256 |
|---|---|
| CII_business_example_01.xml | 2ce8286333f4c2019166c505642963e1222f54c18558ae4210fd41fd5d526b2f |
| CII_business_example_02.xml | 53a636ac10592aa6fdc280190a366955380a64883519a4d58926b96802eb7163 |
| CrossIndustryInvoice_100pD16B.xsd | 2474ee34e3a2072b1fefa8361156c01170c9ef7f5e5f949d18b98513bc2383f1 |
| EN16931-CII-validation.xslt | 0757f07909938b1b297b8356ab7b66406c89f1b342325385d6a2def998c817f0 |

## Límites

Los resultados solo cubren estas instancias y artefactos. No certifican productos ni perfiles nacionales o Peppol. Para UBL, el [paquete europeo](https://github.com/ConnectingEurope/eInvoicing-EN16931/tree/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/ubl) incluye ejemplos y reglas pero carece de XSD. La conexión para descargar UBL-2.1.zip de OASIS devolvió 403 (S-0152). Para repetir ambos controles se necesita UBL-Invoice-2.1.xsd con sus dependencias y verificar la licencia del ejemplo elegido. El diccionario 2.4 CS01 no sustituye ese esquema.
