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

## Control de procedencia UBL

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [S-0160–0163](../registro-investigacion/bitacora-busquedas.csv) · [SRC-0105 y SRC-0113](fuentes.csv) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10)

**Resultado del 13 de diciembre de 2026.** La conexión al [paquete OASIS UBL 2.1](https://docs.oasis-open.org/ubl/os-UBL-2.1/UBL-2.1.zip) falló con 403 al establecer el túnel. No se obtuvieron bytes para verificar su huella o licencia. La búsqueda del nombre UBL-Invoice-2.1.xsd en los repositorios indexados de oasis-tcs y ConnectingEurope no produjo coincidencias. El [directorio de esquemas europeo](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/ubl/schema/README.md) remite a OASIS. El [antecedente de esa decisión](https://github.com/ConnectingEurope/eInvoicing-EN16931/issues/145) explica la remisión.

Se comprobó la integridad de [SRC-0113](https://github.com/ConnectingEurope/eInvoicing-EN16931/releases/download/validation-1.3.17/en16931-ubl-1.3.17.zip) con unzip -t y se enumeraron con unzip -Z1 las 31 entradas, incluidos directorios. Ninguna es XSD. Las cabeceras de examples/guide-example1.xml y examples/guide-example2.xml declaran EUPL 1.2. Esa comprobación no determina la licencia del paquete externo de OASIS.

### Dos artefactos bajo una etiqueta

Para reproducir, cotejar el SHA-256 del ZIP con el publicado en la [entrega europea](https://github.com/ConnectingEurope/eInvoicing-EN16931/releases/tag/validation-1.3.17). Extraer xslt/EN16931-UBL-validation.xslt sin modificar sus bytes y comparar mediante diff con [SRC-0105 en la revisión de Git](https://github.com/ConnectingEurope/eInvoicing-EN16931/blob/d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3/ubl/xslt/EN16931-UBL-validation.xslt#L14997).

| Archivo | SHA-256 |
|---|---|
| ZIP oficial, activo 633724982 | bf02a0e3f6cbe692a4a28e70be7bdcaded5612b4169b543e13d6cb4f33c29e92 |
| XSLT dentro del ZIP | fc4e6cfa8596bba0c2abd19038a98960c6ee9fc1f44566787c115efd4f4aca7c |
| XSLT del commit d0dea7300c2ad60d50af4a4f31e122fdbf7c0ed3 | 60341f616c6e716dd43a1c5270d26bb2e532e4fe56b073162cca7477780993b6 |

La única diferencia observada es la inserción de las líneas 14998–15012 del XSLT distribuido. En la plantilla cac:PaymentMeans, modo M12, UBL-SR-59 marca un fallo fatal si hay cac:PayeeFinancialAccount y el recuento de sus cbc:ID en ese medio de pago difiere de uno. Se cotejó la expresión estáticamente. Los [recuentos de los fragmentos](cobro.md#ensayo-reproducible) corresponden al archivo de Git. No se trasladan al ZIP.

**Condición para reanudar.** Obtener el XSD raíz de Invoice 2.1 con todas sus dependencias y procedencia comprobable. Aplicarlo a dos facturas propias y por separado ejecutar la transformación del ZIP fijada arriba, con un control sin identificador de cuenta. Este bloque no validó instancias UBL completas ni aplicó reglas de Peppol o de países concretos.

[Matriz PR-10 · documentos y relaciones](matriz-contrastes.md#documento-y-relación).
