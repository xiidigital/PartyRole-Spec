# DDEX ERN · Alcance de un crédito musical

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#documento-y-relación) · [Fuentes](fuentes.csv) · [S-0241–0244](../registro-investigacion/bitacora-busquedas.csv)

**RQ-03, RQ-05 y RQ-06.** Una persona aparece como solista e ingeniera de grabación en A9. ¿Qué dato permite atribuirle el violín solo como solista? ¿Se conserva su identidad al repetir la referencia en otro mensaje?

## Edición y evidencia

- [SRC-0138 · Parte 1 y notas de versión](https://ern.ddex.net/electronic-release-notification-message-suite-part-1-definitions-of-messages/) y [SRC-0139 · catálogo, ERN Part 1](https://kb.ddex.net/reference-material/standards-specifications/) identifican 4.3.2. La corrección publicada concierne al tipo de BrandId. [§6.1](https://ern.ddex.net/electronic-release-notification-message-suite-part-1-definitions-of-messages/6-message-definition/6.1-namespace) indica `http://ddex.net/xml/ern/432`. [§6.5](https://ern.ddex.net/electronic-release-notification-message-suite-part-1-definitions-of-messages/6-message-definition/6.5-allowed-value-sets) exige AvsVersionId e indica 6 al publicarse, con actualizaciones posibles del vocabulario. Su espacio es `http://ddex.net/xml/allowed-value-sets`.
- [§6.2](https://ern.ddex.net/electronic-release-notification-message-suite-part-1-definitions-of-messages/6-message-definition/6.2-structure-of-the-newreleasemessage) distingue las partes en PartyList, los recursos en ResourceList y las condiciones comerciales en DealList. [§6.8](https://ern.ddex.net/electronic-release-notification-message-suite-part-1-definitions-of-messages/6-message-definition/6.8-describing-exploitations-of-releases) aborda la explotación de lanzamientos. El crédito del recurso por sí solo deja sin determinar quién puede explotarlo, dónde y por cuánto tiempo.
- [SRC-0140 · guía de instrumentación](https://kb.ddex.net/implementing-each-standard/best-practices-for-all-ddex-standards/guidance-on-contributors%2C-artists-and-writers/roles-and-instrumentation-in-performances/) distingue en ERN 4.3.x la indicación de InstrumentType bajo Contributor de la asociada a un Role con Value. La primera deja abierta la distribución entre varias funciones. La segunda permite precisar la función correspondiente. La ausencia de instrumento bajo otro rol no excluye usos adicionales.
- [SRC-0141 · ejemplo de audio inmersivo](https://kb.ddex.net/implementing-each-standard/best-practices-for-all-ddex-standards/guidance-on-releaseresourcework-metadata/handling-immersive-audio/), primer NewReleaseMessage, PartyList y SoundRecording A1. P0000U enlaza una entrada PartyReference con ContributorPartyReference. El ejemplo usa ern/43 y AVS 4. Solo ilustra la referencia dentro del mensaje. No identifica el parche 4.3.2.

**Acceso del 2026-12-13.** [§6.4](https://ern.ddex.net/electronic-release-notification-message-suite-part-1-definitions-of-messages/6-message-definition/6.4-syntax-and-semantics-of-messages) remite al XSD como parte del estándar. El visor devolvió la portada al seguir ese enlace y la consulta directa al portal recibió 403. Sin ZIP recuperado, quedan sin verificar la versión interna del XSD, sus importaciones AVS, cardinalidades y restricciones de referencia.

## Cuatro controles locales

```mermaid
flowchart LR
  A[A9] --> C[Contribución de P7]
  C --> S[Solista]
  C --> I[Ingeniería de grabación]
  S --> V[Violín en el caso específico]
  C -.-> G[Alternativa global sin reparto explícito]
```

Python 3, biblioteca estándar. Ensayo y Alias son etiquetas auxiliares. Se proyectan fragmentos en XML sin espacio de nombres. La búsqueda se limita a una lista de partes por documento. El criterio local exige una coincidencia única para resolver la referencia. Se mantiene el mismo formato de Role para aislar el efecto de mover InstrumentType.

```python
from xml.etree import ElementTree as ET
def caso(parte, alcance, ref):
    doc = ET.fromstring(f"""<Ensayo>
    <PartyList><Party><PartyReference>P7</PartyReference>
    <Alias>{parte}</Alias></Party></PartyList>
    <SoundRecording><ResourceReference>A9</ResourceReference>
    <Contributor><ContributorPartyReference>{ref}</ContributorPartyReference>
    <Role><Value>Soloist</Value></Role>
    <Role><Value>RecordingEngineer</Value></Role>
    </Contributor></SoundRecording></Ensayo>""")
    c = doc.find('.//Contributor')
    padre = c if alcance == 'global' else c.find('Role')
    ET.SubElement(padre, 'InstrumentType').text = 'Violin'
    doc = ET.fromstring(ET.tostring(doc))
    c = doc.find('.//Contributor')
    clave = c.findtext('ContributorPartyReference')
    partes = [p.findtext('Alias') for p in doc.findall('PartyList/Party')
              if p.findtext('PartyReference') == clave]
    roles = [r.findtext('Value') for r in c.findall('Role')
             if r.findtext('InstrumentType') == 'Violin']
    return partes, c.findtext('InstrumentType'), roles
assert caso('X','global','P7') == (['X'],'Violin',[])
assert caso('X','rol','P7') == (['X'],None,['Soloist'])
assert caso('X','rol','P8') == ([],None,['Soloist'])
assert caso('Y','rol','P7') == (['Y'],None,['Soloist'])
```

| Variación | Observación al ejecutar | Límite |
|---|---|---|
| P7, instrumento global | X, violín sin reparto explícito | Atribuirlo a ambas funciones añadiría información. |
| P7, instrumento en el primer rol | X, violín asociado a Soloist | El enlace depende del rol dentro de A9. |
| P8 sin entrada | XML bien formado, cero coincidencias | El control local detecta una referencia rota. |
| Otro documento con P7 | La misma clave resuelve a Y | Comparar solo P7 fusionaría dos alias distintos en este caso ficticio. |

**Resultado.** Pasaron las cuatro aserciones, incluida la detección del caso negativo. El ejemplo representa una contribución por recurso. Una identificación entre mensajes exigiría evidencia adicional sobre las partes. No se probaron conformidad XSD, vigencia de una asignación, permisos ni titularidad.
