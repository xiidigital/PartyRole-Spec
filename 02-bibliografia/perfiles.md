# Dos perfiles y dos periodos en una organización

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Fuentes](fuentes.csv) · [Consultas S-0109–S-0113](../registro-investigacion/bitacora-busquedas.csv)

## Evidencia directa

Corte del 13 de diciembre de 2026. Lectura dirigida de definiciones y ejemplos. Las pruebas siguientes son inferencias manuales del proyecto.

- SRC-0070 · FOAF 0.99, Paddington Edition, 14 de enero de 2014. [PersonalProfileDocument](https://xmlns.com/foaf/spec/#term_PersonalProfileDocument) describe en RDF a una sola persona, autora y tema principal del documento. [primaryTopic](https://xmlns.com/foaf/spec/#term_primaryTopic) vincula documento y tema. [account](https://xmlns.com/foaf/spec/#term_account) relaciona al agente con una OnlineAccount. La autoría del perfil y la titularidad de la cuenta son afirmaciones separadas.
- SRC-0071–0073 · Schema.org, fichas vivas en vista de desarrollo al corte. [ProfilePage](https://schema.org/ProfilePage) especializa WebPage. [Role](https://schema.org/Role) permite cualificar una relación. [OrganizationRole](https://schema.org/OrganizationRole) restringe el tema a funciones organizativas. Véanse propiedades heredadas startDate, endDate y roleName (texto o URL) y el ejemplo JSON-LD que repite member a ambos lados del nodo intermedio. Es un patrón ilustrativo. De él no se deduce una clave ni una convención de extremos temporales.
- SRC-0074 · [SKOS Reference, Recomendación del 18 de agosto de 2009](https://www.w3.org/TR/2009/REC-skos-reference-20090818/), §§5 y 10, S14 y S41–S46. Cada recurso admite como máximo una prefLabel por etiqueta de idioma. broadMatch y narrowMatch son inversas, relatedMatch es asociativa y simétrica. exactMatch expresa alta confianza en la intercambiabilidad para recuperación de información en aplicaciones diversas. Es simétrica, transitiva y subpropiedad de closeMatch. La transitividad de closeMatch no está declarada. El §10.6.8 distingue la correspondencia conceptual de la identidad de recursos y de la equivalencia de clases o propiedades.

## Prueba manual

1. La organización O redacta dos páginas D1 y D2 para directorios distintos. Describir ambas como ProfilePage y foaf:Document con foaf:primaryTopic P. Declarar P como foaf:Person y añadir P foaf:account A. Al seguir los dos enlaces se llega al mismo P por construcción. Hay dos documentos y una cuenta declarada. La autoría institucional impide justificar PersonalProfileDocument por el mero contenido biográfico.
2. Para cada E de la tabla, escribir O → member → E → member → P. Usar OrganizationRole para E y la URL del concepto R como roleName. Las fechas pertenecen a E.

| Nodo | startDate | endDate | Función |
|---|---|---|---|
| E1 | 2026-01-01 | 2026-01-31 | R |
| E2 | 2026-03-01 | 2026-03-31 | R |

3. Dar al concepto SKOS R las etiquetas preferidas «analista» en español y «analyst» en inglés. Se cumple S14. Otra etiqueta preferida distinta con el mismo código de idioma infringiría S14. La elección de vincular la URL con ese concepto corresponde al proyecto.
4. Añadir R exactMatch S y S exactMatch T en tres tesauros. Se obtiene R exactMatch T y T closeMatch R. Añadir además R broadMatch T produce una incompatibilidad por S46. Repetir desde cero con solo dos enlaces closeMatch deja sin justificar el salto de R a T. Ninguna variante identifica personas ni fusiona E1 y E2.

**Contraejemplo.** Conservar ambas páginas, la cuenta y el concepto, pero sustituir E1 y E2 por un único nodo de enero a marzo. Las páginas y etiquetas permanecen idénticas y cambia la cobertura de febrero. Los dos periodos iniciales documentan recurrencia. Descartar otra asignación en febrero exige cobertura completa. Si se retiran los enlaces al mismo P, la coincidencia de nombres entre directorios tampoco restablece esa identidad.

## Comparación acotada

[ORG, §5.3.4](episodios.md#membresía) permite asociar dos Membership al mismo miembro y organización con memberDuring y org:role. Aquí se repite member y se fechan dos nodos intermedios. Se conserva la distinción de episodios sin trasladar las propiedades funcionales de ORG a Schema.org.

En la [matriz de semillas](semillas.md#matriz-rq-03-rq-06), el ejemplo de Steimann §4.2 permite conservar el sujeto entre empleos (RQ-03). Separar R de P recuerda la clasificación de Masolo A11 y D3, pero el enlace con O no demuestra la dependencia D2 (RQ-04). El contexto institucional de Toyoshima §3.1 ayuda a preguntar dónde se ocupa una posición (RQ-05). Ni las etiquetas ni las fechas demuestran que la posición subsista vacante entre periodos (RQ-06).

<a id="decision-org-role-tmf-partyrole"></a>

## Decisión provisional de correspondencia: W3C ORG Role y TMF669 PartyRole

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · SRC-0023 · SRC-0045 · [SKOS Reference](#evidencia-directa)

**Versiones y unidades.** SRC-0023 registra W3C ORG, Recomendación del 16 de enero de 2014. En §2.2, la explicación separa la clase `org:Role` —representación explícita del rol organizativo— de las instancias de la relación n-aria `org:Membership`, que expresan a un agente cumpliendo ese rol dentro de una organización; §§5.3.4–5.3.5 documentan ambas clases. La Recomendación también indica en §1 que ORG no proporciona una taxonomía de roles: los perfiles del dominio pueden definirla. El ejemplo de §2.2 asigna una instancia `org:Role` a través de `org:role` en una Membership.

SRC-0045 registra TMF669 Party Role Management v5.0.0 en el [YAML fijado](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4737-L4805). El JSON Pointer del esquema es `#/components/schemas/PartyRole`; la descripción y sus campos están en `#/components/schemas/PartyRole/allOf/1/description`, `#/components/schemas/PartyRole/allOf/1/properties/role`, `.../engagedParty`, `.../partyRoleSpecification`, `.../validFor` y `.../status`. La definición describe el papel desempeñado por una parte en un contexto; el registro contiene la parte y el rol (texto, precisable por una especificación de PartyRole o utilizable sin ella), entre otros datos.

**Decisión de mapeo.** No se afirma `skos:exactMatch` ni otra relación SKOS entre la clase `http://www.w3.org/ns/org#Role` y el esquema/recurso TMF669 `PartyRole`. En ORG, Role y Membership son unidades distintas: la primera representa el rol; la segunda, la relación contextual con agente, organización y rol. En TMF, el esquema PartyRole describe un registro contextual que incluye participante y rol. Compartir la palabra “role” no demuestra que ambos elementos sean intercambiables. La sección [SRC-0074](#evidencia-directa) recuerda además que SKOS `exactMatch` relaciona conceptos para recuperación y no establece identidad de recursos ni equivalencia de clases o propiedades. Un posible cotejo posterior de `org:Role` con un concepto controlado o una especificación TMF requeriría identificar ambos términos y su alcance; no se acuña URI ni se presupone una correspondencia. Membership y PartyRole quedan como candidatos estructurales para otra comparación, no como equivalencia declarada aquí.

**Contraejemplo sintético reproducible.** Crear un solo nodo local de rol y dos Membership que lo refieran:

```turtle
@prefix : <urn:local:role-crosswalk:> .
@prefix org: <http://www.w3.org/ns/org#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

:R a org:Role ; skos:prefLabel "CTO"@en .
:M1 a org:Membership ; org:member :P1 ; org:organization :O1 ;
    org:role :R ; org:memberDuring :E1 .
:M2 a org:Membership ; org:member :P2 ; org:organization :O2 ;
    org:role :R ; org:memberDuring :E2 .
```

Como control de contraste, representar dos recursos TMF669 con identificadores locales distintos, mismo término de rol y partes distintas:

```json
[
  {"@type":"PartyRole","id":"test-pr-1","name":"CTO","role":"CTO",
   "engagedParty":{"@type":"PartyRef","id":"test-party-1"}},
  {"@type":"PartyRole","id":"test-pr-2","name":"CTO","role":"CTO",
   "engagedParty":{"@type":"PartyRef","id":"test-party-2"}}
]
```

Los IDs y etiquetas son datos sintéticos del ejemplo, no URIs publicados ni instancias de negocio. La lectura manual cuenta 1 concepto ORG Role, 2 instancias ORG Membership y 2 recursos TMF PartyRole. Si se tratara el concepto ORG como si fuera cada recurso TMF, se perdería la distinción entre el concepto compartido y las participaciones contextuales; si se colapsan los recursos TMF por el texto “CTO”, se pierde la distinción entre sus partes. El ejemplo no acredita ejercicio observado, equivalencia de Membership con PartyRole, ni una validación completa del esquema.

```mermaid
flowchart LR
  subgraph ORG["W3C ORG · modelo de roles"]
    R[":R · org:Role · concepto"]
    M1[":M1 · Membership"]
    M2[":M2 · Membership"]
    M1 -->|org:role| R
    M2 -->|org:role| R
  end
  subgraph TMF["TMF669 v5.0.0"]
    S["PartyRole · esquema de registro contextual"]
    T1["test-pr-1 · party 1 · CTO"]
    T2["test-pr-2 · party 2 · CTO"]
    S -. describe .-> T1
    S -. describe .-> T2
  end
  R -. "sin relación SKOS afirmada" .- S
```

**Límite.** La decisión es de correspondencia conceptual a partir de la Recomendación ORG y el contrato TMF669 v5.0.0. No compara implementaciones ni demuestra cómo una instalación materializa asignaciones; tampoco convierte un registro TMF en evidencia de actuación efectiva.
