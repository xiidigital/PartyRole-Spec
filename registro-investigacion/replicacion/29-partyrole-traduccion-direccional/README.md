# Traducción direccional de Party–Role y pérdida de ida y vuelta

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7795462091) · [#156: unidades y pérdida por proyección](https://github.com/xiidigital/PartyRole-Spec/pull/156) · [#158: ORG `Role` / TMF `PartyRole`](https://github.com/xiidigital/PartyRole-Spec/pull/158) · [matriz de contrastes PR-10](../../../02-bibliografia/matriz-contrastes.md#traduccion-direccional-partyrole).

Este control estudia una pregunta diferente de agrupar unidades o declarar una correspondencia SKOS: al proyectar una asignación entre familias de artefactos, ¿qué datos sobreviven y qué no se recupera al invertir la transformación? Los dos ejemplos son sintéticos; la matriz resume campos y límites declarados en artefactos ya integrados. No propone una equivalencia normativa ni implementa el modelo común.

## Ediciones y anclas

- **W3C ORG 2014**, Recommendation de 16-ene-2014, §§2.2 y 5.3.4–5.3.5: `org:Membership` relaciona `org:member`, `org:organization`, `org:role` y, opcionalmente, `org:memberDuring`; `org:Role` se distingue de la relación contextual. [Ficha y cotejo en el proyecto](../../../02-bibliografia/perfiles.md#decision-org-role-tmf-partyrole) y [cotejo de Membership](../../../02-bibliografia/episodios.md#membresía).
- **TMF632 Organization v5.0.0** (`11c6a0e…`) y **TMF669 Party Role Management v5.0.0** (`c55514a…`), ambos OpenAPI 3.0.1. En TMF669, `#/components/schemas/PartyRole` describe el papel de una parte en un contexto; `role`, `engagedParty`, `partyRoleSpecification`, `relatedParty`, `status` y `validFor` tienen propiedades distintas. El `id` se describe como único, aunque el esquema no lo exige estructuralmente. [Esquemas fijados y límites del ensayo](../../../02-bibliografia/asignaciones.md#contratos-fijados).
- **ARTS ODM 7.3**, diccionario OMG: `PartyRoleAssignmentID` es clave primaria; `PartyID` y `PartyRoleTypeCode` son claves foráneas; `StatusCode`, `EffectiveDate` y `ExpirationDate` son atributos. `PA_RO_PRTY` registra la relación con el minorista. La fila examinada no declara `context_id`; no se lo incorpora como campo ARTS. [SRC-0111/0112 y control local](../../../02-bibliografia/asignaciones.md#clave-declarada-en-arts).
- **UBL 2.1**, OASIS Standard 04-nov-2013: el árbol fuente del proyecto está fijado a `64a1d5d2ff76758bdf1dec737850c2ee5d3aca2c`. El XSD raíz Invoice tiene SHA-256 `40fae8cb436f3a9506d7acce65ba162caef3b0bed4d5cbc0992b2153ded4edf4`; la fila Invoice del inventario local registra `AccountingSupplierParty` con cardinalidad `1..1` (XSD, línea 619). [Árbol UBL 2.1 fijado](https://github.com/xiidigital/PartyRole-Spec/tree/64a1d5d2ff76758bdf1dec737850c2ee5d3aca2c/ref/src/UBL-2.1) · [XSD Invoice](https://github.com/xiidigital/PartyRole-Spec/blob/64a1d5d2ff76758bdf1dec737850c2ee5d3aca2c/ref/src/UBL-2.1/xsd/maindoc/UBL-Invoice-2.1.xsd#L619) · [inventario estructural](../29-ubl/UBL21-XSD/matriz-familias-party-role.csv).

La capa de servicio, la base de datos, las licencias de los ejemplos y la custodia no se reabren. Este paquete no copia ni modifica esos artefactos fuente.

## Matriz de traducción

**Nativo** significa que el artefacto presenta ese dato dentro de su propio alcance. **Externo** indica que hace falta una identidad, regla o perfil fuera del artefacto para traducirlo. **No inferible** significa que el artefacto no acredita esa afirmación por sí solo; no significa que el hecho sea falso.

| Familia / unidad examinada | Identidad de la parte | Tipo o función de rol | ID de asignación | Contexto de asignación | Intervalo | Función declarada en documento | Ejercicio | Autoridad |
|---|---|---|---|---|---|---|---|---|
| W3C ORG 2014 · `Membership` y `Role` | `member` identifica el agente en el grafo; enlazarlo con ID de otro sistema es **externo** | `role` apunta a recurso de rol; la taxonomía no la suministra ORG | La Membership puede tener IRI si se nombra; su unicidad como clave de negocio no está garantizada. `Role` no es ID de Membership | `organization` es **nativo** en Membership | `memberDuring` es opcional; ausencia no prueba continuidad | No es un rol de factura | Membership no registra una actividad: **no inferible** | **No inferible** |
| TMF632/669 v5.0.0 · Organization + `PartyRole` | `Organization.id` y `PartyRef.id` distinguen recursos API; concordancia global con otra familia es **externa** | `PartyRole.role` es texto; `partyRoleSpecification` puede aportar referencia a especificación | `PartyRole.id` identifica el recurso según su descripción, pero no es obligatorio por esquema | La descripción de PartyRole lo sitúa en contexto; no hay traducción automática de `org:organization` a otro campo. `relatedParty`/`agreement` necesitan regla explícita | `validFor` es **nativo** en PartyRole | No designa por sí solo una función dentro de una factura concreta | Asignación/estado no demuestra actuación: **no inferible** | **No inferible** |
| ARTS ODM 7.3 · `PartyRoleAssignment` | `PartyID` refiere a una parte dentro del diccionario; reconciliar IDs con otros sistemas es **externo** | `PartyRoleTypeCode` refiere a tipo; catálogo/correspondencia externa fuera del diccionario requiere regla explícita | `PartyRoleAssignmentID` es clave primaria | La relación con el minorista está modelada en `PA_RO_PRTY`; enlazar ese contexto con ORG/TMF requiere regla externa | `EffectiveDate`/`ExpirationDate` son **nativos** | No designa una función en un documento individual | Asignación y `StatusCode` no prueban actividad: **no inferible** | **No inferible** |
| UBL 2.1 · fragmento `Invoice` | `PartyIdentification/ID` con su esquema identifica a la parte documental según el documento; concordancia con Party ID es **externa** | `AccountingSupplierParty` declara la función contable **en este Invoice**, no un tipo de rol global | `Invoice.ID` identifica el documento; no se observa ID de asignación | El propio documento e `IssueDate` dan contexto documental y fecha; no contexto de una asignación de largo plazo | `IssueDate` es un punto documental, no un intervalo de asignación | **Nativo**: función indicada por la ruta en el Invoice | El documento registra la declaración del proveedor; no prueba por sí solo suministro ejecutado ni actividad fuera del documento | **No inferible** |

### Criterios mínimos que deja abiertos para el modelo común

1. Mantener por separado el identificador de la parte, el tipo/concepto de rol, la identidad de la asignación y el identificador del documento o contexto. Una coincidencia de etiqueta no basta para unirlos.
2. Conservar la procedencia y dirección de cada traducción, las reglas usadas para identidad externa y los campos descartados. Si no hay clave o enlace de origen, la inversa puede devolver varios candidatos.
3. Representar por separado `validFor`/membresía, fecha del documento y tiempo de actividad. No convertir una fecha de Invoice en vigencia del rol.
4. Marcar actividad, autoridad o mandato como **no acreditados** salvo que haya evidencia específica enlazada a parte, alcance, contexto y tiempo. Una función documentada tampoco prueba cumplimiento.
5. No declarar conformidad ni `exactMatch` a partir del ejercicio: los campos de las familias tienen unidades y alcances distintos.

## Casos sintéticos y pérdida de ida y vuelta

### C1 · Dos asignaciones vigentes, un AccountingSupplierParty

`entrada.json` define dos recursos TMF669 para la misma `PartyRef` P-17 y el rol textual `Supplier`, con IDs `PR-A`/`PR-B`, contextos externos `Contrato-A`/`Contrato-B` e intervalos diferentes. Ambos intervalos incluyen `2026-06-15`. La proyección sintética genera el mismo fragmento `Invoice/AccountingSupplierParty/Party/PartyIdentification` cualquiera sea la asignación elegida.

El fragmento conserva el ID de la factura, su fecha, la identidad documental codificada de P-17 y la función contable declarada. No contiene el ID de PartyRole, el contexto contractual ni el intervalo de ninguna asignación; invertirlo deja dos candidatos. El supuesto de que `PartyRef.id` corresponde al identificador documental está declarado como condición del fixture, no como equivalencia entre identificadores. La correspondencia de `Supplier` con `AccountingSupplierParty` también es una regla sintética del fixture: la ruta UBL declara la función contable de esta factura y no equivale al tipo `VENDOR` de ARTS ni a un tipo global de rol.

En C1, `contexto_externo` es una etiqueta de escenario inventada para el fixture, no un campo nativo añadido al esquema TMF669. La omisión del contexto y de `PartyRole.id` es una decisión de esta regla de proyección: TMF669 describe PartyRole como papel en contexto, contempla relaciones y especificaciones, y describe `id` como único aunque no lo exige estructuralmente. El ejemplo no afirma que TMF669 carezca de capacidad para expresar identificadores o contexto; no se definió un enlace para transportarlos a este fragmento UBL.

### C2 · Dos ORG Membership, una proyección parcial a TMF PartyRole

Dos `Membership` nombradas comparten miembro, rol y vigencia, pero apuntan a organizaciones O-1 y O-2. La regla explícita de `entrada.json` proyecta `member`, la etiqueta de rol y `memberDuring` a los campos TMF seleccionados, omitiendo IRI de Membership, URI de organización y URI de `org:Role`. Los dos resultados son idénticos; la inversa no recupera a cuál organización o Membership se refería cada origen.

La pérdida pertenece a **esa regla parcial de traducción**. TMF669 también declara `relatedParty`, `agreement` y `partyRoleSpecification`; no se afirma que TMF carezca de formas para transportar datos relacionados. Usarlas para expresar una organización ORG requeriría una regla documentada y prueba separada.

```mermaid
flowchart LR
  A[TMF PartyRole PR-A<br/>P-17 · Supplier · Contrato-A] --> X[Proyección hipotética<br/>omite ID/contexto/validFor]
  B[TMF PartyRole PR-B<br/>P-17 · Supplier · Contrato-B] --> X
  X --> U[UBL 2.1 Invoice<br/>AccountingSupplierParty = P-17]
  U -. inversa ambigua .-> A
  U -. inversa ambigua .-> B
  M1[ORG Membership M1<br/>member P-17 · org O-1] --> Y[Proyección parcial<br/>omite Membership IRI/org/role URI]
  M2[ORG Membership M2<br/>member P-17 · org O-2] --> Y
  Y --> T[TMF PartyRole sin ID<br/>P-17 · Supplier · validFor]
```

## Reproducción

Requiere Python 3.12+ estándar; no instala paquetes ni lee fuentes externas. Desde este directorio:

```sh
python3 verificar.py entrada.json > /tmp/partyrole-run-1.json
python3 verificar.py entrada.json > /tmp/partyrole-run-2.json
cmp /tmp/partyrole-run-1.json /tmp/partyrole-run-2.json
cmp /tmp/partyrole-run-1.json resultado.json
cmp /tmp/partyrole-run-2.json repeticion.json
sha256sum -c SHA256SUMS
```

`resultado.json` y `repeticion.json` son las dos salidas versionadas. El verificador exige que haya exactamente dos asignaciones vigentes en la fecha de documento, que ambas proyecciones de C1 coincidan, y que dos Membership de contextos diferentes colapsen solo bajo la regla parcial declarada en C2. La prueba demuestra la no inyectividad de esos dos ejemplos sintéticos; no es validación completa de UBL, TMF, ORG o ARTS, ni una evaluación legal.

**Resultado observado en dos corridas idénticas:** C1 tiene 2 asignaciones elegibles y 1 fragmento UBL idéntico; C2 tiene 2 Membership y 1 resultado TMF parcial idéntico. El JSON enumera explícitamente los datos no recuperables y los límites de inferencia.
