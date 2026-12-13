# Un proveedor y dos destinos en OCDS

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#documento-y-relación) · [Fuentes](fuentes.csv) · [S-0195–0200](../registro-investigacion/bitacora-busquedas.csv)

## Qué identifica cada dato

Una única sociedad ficticia recibe la adjudicación A1 de dos partidas. Una caja se entrega en Norte y otra en Sur. Se mantiene una sola dirección postal de la sociedad, Sede central. Son destinos de las partidas, sin atribuir al proveedor la propiedad de los lugares.

- [SRC-0008, OCDS 1.1.5](SRC-0008.md#evidencia-del-esquema). En [Organization](https://github.com/open-contracting/standard/blob/af0d0d41c64be26d8bbd57dcca8b474937e5851c/schema/release-schema.json#L1283), parties[].id permite referencias dentro de la publicación. P1 se distingue del par identifier.scheme e identifier.id, para el que se prefiere una identificación legal. TEST y L1 son simulados y no se ha comprobado registro alguno. El nombre legal tampoco sustituye al identificador.
- [partyRole.csv](https://github.com/open-contracting/standard/blob/af0d0d41c64be26d8bbd57dcca8b474937e5851c/schema/codelists/partyRole.csv) enumera supplier en una lista abierta. parties[].roles clasifica la participación en el proceso. El vínculo con A1 se expresa en awards[].suppliers[]. El [esquema, líneas 1212–1221](https://github.com/open-contracting/standard/blob/af0d0d41c64be26d8bbd57dcca8b474937e5851c/schema/release-schema.json#L1212), pide que nombre e id correspondan a la parte. El ensayo cuenta coincidencias por id antes de comprobar el nombre para no ocultar colisiones.
- El núcleo carece de campos específicos de entrega en Item. [SRC-0120, Location](https://extensions.open-contracting.org/en/extensions/location/master/), [etiqueta v1.1.5 compatible con la serie 1.1](https://github.com/open-contracting-extensions/ocds_location_extension/blob/d5e4d8bbb554eb957488c2bd917246cbdbee9358/extension.json), añade [dos propiedades](https://github.com/open-contracting-extensions/ocds_location_extension/blob/d5e4d8bbb554eb957488c2bd917246cbdbee9358/release-schema.json#L4) por partida. deliveryAddress referencia un objeto Address y deliveryLocation permite describir geografía o un lugar de nomenclátor según la [guía](https://github.com/open-contracting-extensions/ocds_location_extension/blob/d5e4d8bbb554eb957488c2bd917246cbdbee9358/README.md). Se ensaya solo la primera en awards[].items[]. La extensión se declara en el paquete de publicación. Aquí se valida únicamente la publicación individual.

## Seis controles

Cada fila parte de los mismos datos. Se aplicó JSON Schema draft-04 primero al núcleo y después al núcleo con el parche. La última columna cuenta las entradas de parties que resuelven el id de la referencia.

| Variante | Núcleo | Con Location | Coincidencias |
| --- | --- | --- | --- |
| Sin destinos | Acepta | Acepta | 1 |
| Dos partidas con una dirección cada una | Acepta | Acepta | 1 |
| Referencia P9 inexistente | Acepta | Acepta | 0 |
| Segunda parte con id P1 y nombre distinto | Acepta | Acepta | 2 |
| Dos direcciones en una lista en la primera partida | Acepta | Rechaza | 1 |
| Se omite roles y se conserva suppliers | Acepta | Acepta | 1 |

**Interpretación.** El núcleo tolera propiedades adicionales. Su aceptación de la lista no demuestra soporte nativo. La extensión comprueba la forma de la dirección pero no resuelve las referencias. En este ejemplo solo una coincidencia permite continuar el cotejo del nombre. Incluso una coincidencia única no autentica a la sociedad. La variante sin roles conserva el vínculo documental.

El [EndpointID de UBL y el perfil Peppol](episodios.md#función-documental) sirve para encaminar documentos. El [alcance de un GLN](identificacion.md#evidencia-por-nivel) depende de qué identifica. Ni el destino electrónico ni el recuento de direcciones postales determinan el número de personas jurídicas.

## Reproducción local

Guardar el [original retenido](../ref/pub/SRC-0008_ocds.json) como core.json y el [parche](https://github.com/open-contracting-extensions/ocds_location_extension/blob/d5e4d8bbb554eb957488c2bd917246cbdbee9358/release-schema.json) como release-schema.json. El primero coincide con la revisión oficial por SHA-256 `fac192e1ccfb061f5164bdb2d64c29e517c0f81661996b97de40cebc55a2c1bc`. El segundo da `8df684493b9097c1fc05a11e97c1b307d7455a4330154d2d360a3d6d1e72bf84`. Python con jsonschema 4.26.0. Se incorporaron las dos adiciones de Item y la definición Location sin modificar los archivos. No se evaluaron formatos opcionales, catálogos completos, paquetes, entregas efectivas ni coherencia entre publicaciones.

```python
import json
from copy import deepcopy
from jsonschema import Draft4Validator as V
base=json.load(open('core.json'))
ext=deepcopy(base)
parche=json.load(open('release-schema.json'))['definitions']
ext['definitions']['Location']=parche['Location']
ext['definitions']['Item']['properties'].update(parche['Item']['properties'])
for s in (base,ext): V.check_schema(s)
p=dict(id='P1',name='Ficticia',roles=['supplier'],identifier=dict(scheme='TEST',id='L1',legalName='Ficticia'),address=dict(streetAddress='Sede central'))
items=[dict(id=i,description='Caja',deliveryAddress=dict(streetAddress=i)) for i in ['Norte','Sur']]
a=dict(id='A1',suppliers=[dict(id='P1',name='Ficticia')],items=items)
r=dict(ocid='ocds-abcdef-demo',id='R1',date='2025-01-01T00:00:00Z',tag=['award'],initiationType='tender',parties=[p],awards=[a])
for caso in ['base','dos','rota','duplicado','lista','sin rol']:
 d=deepcopy(r)
 ref=d['awards'][0]['suppliers'][0]
 lineas=d['awards'][0]['items']
 if caso=='base':
  for l in lineas:del l['deliveryAddress']
 if caso=='rota':ref['id']='P9'
 if caso=='duplicado':d['parties'].append(dict(p,name='Otra'))
 if caso=='lista':lineas[0]['deliveryAddress']=[l['deliveryAddress'] for l in lineas]
 if caso=='sin rol':del d['parties'][0]['roles']
 candidatos=[q for q in d['parties'] if q['id']==ref['id']]
 if len(candidatos)==1:assert candidatos[0]['name']==ref['name']
 print(caso,[V(s).is_valid(d) for s in (base,ext)],len(candidatos))
```
