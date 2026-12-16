# Dos asignaciones y una corrección de inicio

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Caso anterior](renovaciones.md#caso) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Fuentes](fuentes.csv) · [S-0156–0159](../registro-investigacion/bitacora-busquedas.csv)

## Clave declarada en ARTS

El diccionario de OMG alojado en ARTS ODM 7.3 permite precisar lo que quedó pendiente en la vista 07000. En Data Definition y Relationships de [PartyRoleAssignment, SRC-0111](https://www.omg.org/retail-depository/arts-odm-73/%7BBC41808A-3A09-4435-A4EE-3C664952F2D2%7D%2B00000000.html), PA_RO_PRTY registra la relación temporal con el minorista. La clave primaria es PartyRoleAssignmentID (ID_PRTY_RO_ASGMT, entero). PartyID y PartyRoleTypeCode son claves foráneas. [PartyRole, SRC-0112](https://www.omg.org/retail-depository/arts-odm-73/%7B5DA72FD2-24DF-4CEC-A180-74B459BEDA7E%7D%2B00000000.html) declara PartyRoleTypeCode como clave primaria del tipo. StatusCode, EffectiveDate y ExpirationDate son atributos de la asignación.

Prueba manual con valores ficticios. En un mismo minorista, suponer existentes la organización 17 y el tipo VENDOR (seis caracteres). Usar asignaciones 101 y 102 con esa misma pareja, vigentes respectivamente del 1 de enero al 1 de febrero y del 1 de marzo al 1 de abril de 2026. Las claves primarias difieren. Rectificar EffectiveDate de 102 al 2 de marzo conserva todos los componentes de la clave. La ficha no basta para descartar índices únicos adicionales, confirmar escrituras ni recuperar el valor anterior. No se ejecutó una base de datos.

## Contratos fijados

Ambos documentos declaran OpenAPI 3.0.1 y versión 5.0.0. Las letras P, A y B corresponden en el ejemplo a 17, 101 y 102 por convención local. El minorista permanece fijo fuera de los cuerpos. No se prueba la identificación de la contraparte mediante relatedParty.

- SRC-0044 · [TMF632, GET /organization/{id}](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/11c6a0ecf2b9a7007f43e86601b37e45d9f39b1e/TMF632-Party_Management-v5.0.0.oas.yaml#L401), [respuesta 200](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/11c6a0ecf2b9a7007f43e86601b37e45d9f39b1e/TMF632-Party_Management-v5.0.0.oas.yaml#L4913-L4919) y [Organization](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/11c6a0ecf2b9a7007f43e86601b37e45d9f39b1e/TMF632-Party_Management-v5.0.0.oas.yaml#L2642). Se ensaya `{"@type":"Organization","id":"P"}`. La resolución de la referencia de TMF669 a este recurso es un supuesto.
- SRC-0045 · [TMF669, GET /partyRole](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L207-L216) devuelve en [200PartyRoleArray](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L6420-L6433) una lista de [PartyRole](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4737-L4805). [Addressable](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L550-L559) describe id como único, pero no lo exige estructuralmente. [EntityRef](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L2114-L2134) sí exige id para [PartyRef](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4688-L4696). La lista no declara uniqueItems ni una restricción por id o por pareja de parte y función.
- [POST /partyRole](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L238-L242) usa [PartyRole_FVO](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L5161-L5169) con name y engagedParty obligatorios. [PATCH /partyRole/{id}](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L297-L307) exige [id de ruta de tipo cadena](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L6163-L6169). Para [application/merge-patch+json](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L6199-L6211) remite a PartyRole_MVO, que [admite validFor](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L5236-L5243) y hereda de [Entity_MVO](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L2466-L2469) la obligación de [@type](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L2649-L2665). [TimePeriod](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L6053-L6066) tipa ambos extremos como date-time sin compararlos.

## Ensayo sin conexión

Lista sintética para GET y cuerpo de corrección dirigido a /partyRole/B. El segundo cuerpo solo cambia el inicio y conserva el discriminador de tipo.

```json
[
  {"@type": "PartyRole", "id": "A", "role": "VENDOR", "name": "A", "engagedParty": {"@type": "PartyRef", "id": "P", "@referredType": "Organization"}, "validFor": {"startDateTime": "2026-01-01T00:00:00Z", "endDateTime": "2026-02-01T00:00:00Z"}},
  {"@type": "PartyRole", "id": "B", "role": "VENDOR", "name": "B", "engagedParty": {"@type": "PartyRef", "id": "P", "@referredType": "Organization"}, "validFor": {"startDateTime": "2026-03-01T00:00:00Z", "endDateTime": "2026-04-01T00:00:00Z"}}
]
```

```json
{"@type":"PartyRole","validFor":{"startDateTime":"2026-03-02T00:00:00Z"}}
```

El 13 de diciembre de 2026 se leyeron los YAML con PyYAML 6.0.3. Para repetir, tomar cada esquema indicado como raíz con components del mismo archivo para resolver referencias locales. Activar FORMAT_CHECKER. Con openapi-schema-validator 0.9.0, OAS30Validator validó directamente los dos TimePeriod y el del cambio, y rechazó el inicio `mal`. En Organization, la lista y PartyRole_MVO se produjo RecursionError al resolver discriminadores. Por ejemplo, [PartyRole se remite a sí mismo](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4801-L4805). El fallo del validador deja inconclusa la validación OpenAPI integral.

Para aislar las restricciones estructurales se aplicó jsonschema 4.26.0 Draft4Validator sobre los esquemas originales, sin interpretación del discriminador OpenAPI. Se repitió con OAS30Validator sobre una copia en memoria retirando solo discriminator de los esquemas con allOf en components.schemas. Se conservaron referencias, propiedades y campos requeridos. Las dos comprobaciones parciales coincidieron. Las correspondencias de @type se revisaron aparte en los mapas de Party, PartyRole, PartyRef y sus variantes de entrada.

| Prueba estructural | Resultado observado |
|---|---|
| Organization P y lista A, B | Sin errores. |
| POST simulado con A sin id, luego sin engagedParty | Primero sin errores. Después falta engagedParty. |
| PartyRole A sin id propio, luego A original sin engagedParty.id | Se admite la primera omisión y se rechaza la segunda. |
| Cuerpo de corrección con y sin @type | Sin errores con el tipo. Falta @type al suprimirlo. |
| Sustituir localmente solo el inicio de B por el 2 de marzo y volver a evaluar la lista | Sin errores. B conserva su id por construcción. |
| Sustituir el inicio de B por el 1 de mayo a medianoche UTC, después por mal | La fecha posterior al fin pasa. La cadena mal falla el formato. |
| Repetir A exactamente o sustituir solo el id de B por A | Ambos controles pasan pese a repetir el identificador. |

**Límite.** Una respuesta estructuralmente admisible puede contradecir la unicidad descrita en prosa o presentar un intervalo invertido. Las pruebas no demuestran que un proveedor admita ambos episodios, mantenga el fin al aplicar el parche, conceda permisos o conserve versiones. El [control posterior](#control-de-herencia) aísla un diagnóstico del segundo motor sin completar la validación. La edición del SID requiere evidencia propia.

SHA-256 de los contratos descargados desde las revisiones enlazadas.

- TMF632 · `629e0236773c10ddade53598bd3d3c254f0e097e6e5c178aa51eeb8b297aecc2`
- TMF669 · `bcd250ef6a3337ef063e572198da1d2c9e7aa1fdd2c0ab8eba87d9fb92dd8645`

[Matriz PR-10 · identidad tras la corrección](matriz-contrastes.md#corrección-del-inicio).

[Actualización de PR-10 · SID R20.0 y v22.0, SRC-0124–0127](sid.md#evidencia-de-clase) · [Límite de atribución a 25.5 y 26.0](sid.md#procedencia-de-los-informes).

## Control de herencia

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Matriz](matriz-contrastes.md#dependencias-de-prueba) · [S-0238](../registro-investigacion/bitacora-busquedas.csv). Seguimiento del [PR #47](https://github.com/xiidigital/PartyRole-Spec/pull/47), 2026-12-13.

**Evidencia.** [OpenAPI 3.0.1, Schema Object, composición (SRC-0136)](https://spec.openapis.org/oas/v3.0.1.html#schema-object) exige satisfacer los esquemas de `allOf` conjuntamente. En el [YAML de TMF669 5.0.0 (SRC-0045)](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4688-L4696), PartyRef declara el discriminador. EntityRef requiere id (2114–2134) y Extensible requiere @type (2649–2665). Esta última obligación también alcanza a la referencia de la parte P en A y B.

```mermaid
flowchart LR
  P[PartyRef] -->|allOf| E[EntityRef exige id]
  E -->|allOf| X[Extensible exige @type]
  E -->|allOf| A[Addressable]
```

**Reproducción sin conexión.** Guardar el YAML original como TMF669, SHA-256 `bcd250ef6a3337ef063e572198da1d2c9e7aa1fdd2c0ab8eba87d9fb92dd8645`. En Node 24.22.3 con openapi-enforcer 1.23.0, la carga completa mediante `E('./TMF669',{fullResult:true})` devuelve errores de definición antes de probar instancias. Entre ellos figura la exigencia de declarar @type como obligatorio en engagedParty del cuerpo PartyRole_FVO. Para aislar el diagnóstico ejecutar este bloque CommonJS con js-yaml 4.3.3 pasando la ruta del YAML como primer argumento.

```js
const E = require('openapi-enforcer')
const yaml = require('js-yaml')
const fs = require('node:fs')
async function prueba() {
  const original = yaml.load(fs.readFileSync(process.argv[2], 'utf8'))
  for (const caso of ['heredado','reiterado','ausente']) {
    const schemas = {}
    for (const k of ['PartyRef','EntityRef','Extensible','Addressable'])
      schemas[k] = structuredClone(original.components.schemas[k])
    if (caso === 'reiterado') schemas.PartyRef.required = ['@type']
    if (caso === 'ausente') delete schemas.Extensible.required
    const doc = {openapi:'3.0.1',info:{title:'Caso',version:'1'},
      paths:{},components:{schemas}}
    const r = await E(doc,{fullResult:true})
    console.log(caso,String(r.error))
  }
}
prueba()
```

Contrastar con PyYAML 6.0.3 y jsonschema 4.26.0, mismo argumento. Este segundo control evalúa solo estructura. Omite la selección por discriminador.

```python
import sys, yaml
from jsonschema import Draft4Validator
s = yaml.safe_load(open(sys.argv[1]))['components']['schemas']
for caso in ('heredado', 'reiterado', 'ausente'):
    from copy import deepcopy
    t = deepcopy(s)
    if caso == 'reiterado': t['PartyRef']['required'] = ['@type']
    if caso == 'ausente': del t['Extensible']['required']
    v = Draft4Validator({'components': {'schemas': t}, **t['PartyRef']})
    print(caso, [v.is_valid(x) for x in
                 [{'id':'P','@type':'PartyRef'}, {'id':'P'}, {'@type':'PartyRef'}]])
```

| Variante en memoria | Error de definición en PartyRef | id y @type | Solo id | Solo @type |
|---|---|---|---|---|
| Heredado, componentes originales | Exige @type obligatorio | Pasa | Falla | Falla |
| Reiterado en PartyRef | Ninguno en el recorte | Pasa | Falla | Falla |
| Ausente en Extensible | Exige @type obligatorio | Pasa | Pasa | Falla |

**Interpretación.** En estos nueve controles, reiterar la obligación cambia el diagnóstico sin cambiar las tres respuestas estructurales. Eliminarla cambia la respuesta para solo id. El aviso aislado no permite concluir que falte la obligación en el contrato. La prueba localiza un problema distinto de la recursión del primer motor. Sigue pendiente validar el contrato completo con resolución de discriminadores. No se modificó el YAML ni se consultó un servicio de negocio.

## Tipo de referencia y tipo referido

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [S-0239](../registro-investigacion/bitacora-busquedas.csv) · [Matriz](matriz-contrastes.md#dependencias-de-prueba) · [Datos originales](#ensayo-sin-conexión). RQ-03 y RQ-05, 2026-12-13.

**Pregunta.** Si P identifica una organización, ¿puede sustituirse el tipo de la referencia por el de la organización? En SRC-0045, [EntityRef, líneas 2114–2134](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L2114-L2134) reserva `@referredType` al tipo del objeto referido. El [mapa de PartyRef](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4688-L4696) usa `@type` y declara la entrada PartyRef. El [mapa de PartyRole](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4801-L4809) incluye Supplier. La función VENDOR se mantiene en el atributo role durante el contraste.

```mermaid
flowchart LR
  B[Asignación B] -->|engagedParty| R[Referencia de tipo PartyRef]
  R -->|id P| P[Organización supuesta]
  R -->|@referredType| T[Organization]
```

**Documento.** Con el mismo [YAML y digest](#control-de-herencia), Swagger Parser aceptó la definición completa. Como control negativo, repetir la llamada a validate tras eliminar únicamente `info.title` de una copia en memoria. El motor rechazó la copia por falta de título. Este resultado depende de la herramienta y es compatible con el [diagnóstico distinto del PR #66](https://github.com/xiidigital/PartyRole-Spec/pull/66).

**Cuerpos.** Ajv evalúa cada raíz con el diccionario original de esquemas, sin incorporar ejemplos de otras secciones como esquemas. Su primera columna ignora el discriminador. La segunda añade una regla local que exige entrada explícita en el mapa correspondiente y comprueba el destino una vez por objeto, sin volver a despachar sobre la misma referencia. Una falta de correspondencia indica que esta prueba no resolvió el tipo. Las filas GET cambian solo B respecto de la lista original.

| Caso en orden de ejecución | Estructura | Con regla local |
|---|---|---|
| GET original | Pasa | Pasa |
| GET con id A repetido | Pasa | Pasa |
| GET con tipo Supplier | Pasa | Pasa |
| GET con tipo Desconocido | Pasa | Falla |
| GET con Organization en @type de engagedParty, manteniendo @referredType | Pasa | Falla |
| POST de A sin id | Pasa | Pasa |
| POST con engagedParty nulo | Falla | Falla |
| PATCH de inicio de B | Pasa | Pasa |
| PATCH sin @type | Falla | Falla |
| PATCH con inicio mal formado | Falla | Falla |

**Reproducción.** Node 24.22.3, CommonJS, @apidevtools/swagger-parser 12.1.0, js-yaml 4.3.3, ajv 8.17.1, ajv-draft-04 1.0.0 y ajv-formats 3.0.1. Pasar al bloque como argumentos la ruta del YAML y la de este Markdown, en ese orden. El aviso sobre el formato base64 ignorado afecta a una propiedad content ausente de los ejemplos.

```js
const fs = require('node:fs'), S = require('@apidevtools/swagger-parser')
const leer = p => fs.readFileSync(p, 'utf8')
const doc = require('js-yaml').load(leer(process.argv[2]))
const [lista, parche] = [...leer(process.argv[3]).matchAll(/```json\n([\s\S]*?)```/g)]
  .slice(0,2).map(m => JSON.parse(m[1]))
const Ajv = require('ajv-draft-04')
const ajv = require('ajv-formats')(new Ajv({strict:false}))
const c = doc.components, s = c.schemas
const validar = schema => ajv.compile({components:{schemas:s}, ...schema})
const get = validar(c.responses['200PartyRoleArray'].content['application/json'].schema)
const post = validar(s.PartyRole_FVO), patch = validar(s.PartyRole_MVO)
function mapa(nombre, valor) {
  const d = s[nombre].discriminator
  const ruta = d.mapping[valor[d.propertyName]]
  return !!ruta && validar({$ref:ruta})(valor)
}
async function ensayo() {
  const base = await S.validate(structuredClone(doc), {resolve:{external:false}})
  console.log(base.info.version)
  const [a,b] = lista, {id,...alta} = a
  for (const [op, cuerpo] of [
    ['GET',lista], ['GET',[a,{...b,id:a.id}]],
    ['GET',[a,{...b,'@type':'Supplier'}]],
    ['GET',[a,{...b,'@type':'Desconocido'}]],
    ['GET',[a,{...b,engagedParty:{...b.engagedParty,'@type':'Organization'}}]],
    ['POST',alta], ['POST',{...alta,engagedParty:null}],
    ['PATCH',parche], ['PATCH',{validFor:parche.validFor}],
    ['PATCH',{...parche,validFor:{startDateTime:'mal'}}]
  ]) {
    const suf = {GET:'', POST:'_FVO', PATCH:'_MVO'}[op]
    const evaluar = {GET:get, POST:post, PATCH:patch}[op]
    const estructura = evaluar(cuerpo)
    const filas = op === 'GET' ? cuerpo : [cuerpo]
    const combinado = estructura && filas.every(x =>
      mapa('PartyRole'+suf,x) &&
      (!x.engagedParty || mapa('PartyRef'+suf,x.engagedParty)))
    console.log(op, estructura, combinado)
  }
}
ensayo()
```

**Alcance.** La distinción entre referencia y objeto cambia el resultado aun cuando se conserva P. La comprobación del mapa deja pasar un id repetido. Para afirmar que P existe o que la corrección conserva el vínculo hacen falta evidencias del servicio. Quedan fuera la selección automática de discriminadores por un motor OpenAPI integral, las cabeceras, los permisos y la persistencia. No se transmitió ninguna solicitud.
