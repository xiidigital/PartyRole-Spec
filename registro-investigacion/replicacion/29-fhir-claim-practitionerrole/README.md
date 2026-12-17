# Enlace estructural entre Claim y PractitionerRole en FHIR R5

Este cotejo responde una pregunta limitada de PR-10 / [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29): ¿la edición FHIR R5 5.0.0 permite enlazar una entrada de equipo de una partida de `Claim` con un recurso `PractitionerRole` identificable?

## Evidencia de la fuente

La fuente es el paquete oficial HL7 FHIR R5 Core 5.0.0, `hl7.fhir.r5.core`, publicado con licencia CC0-1.0. Su archivo de distribución `hl7.fhir.r5.core-5.0.0.tgz` tiene SHA-256 `09f22107bef64313545a50d2c127d20f81173c499a395672fae089bc23e72fab`; se conserva `package.json` exacto y una extracción de los elementos `snapshot.element` pertinentes de Claim y PractitionerRole, además de ValueSet-claim-use, en `../../../../ref/pub/`. Los JSON de extracción no son StructureDefinition completos: registran nombre, ruta seleccionada y SHA-256 del archivo original de cada recurso.

Localizadores en los JSON Snapshot del paquete:

- `SRC-0119_fhir-r5-core-5.0.0_Claim-elements.json`, extracción de `StructureDefinition-Claim.json`, `snapshot.element[]` con `path=Claim.item.careTeamSequence`: referencia, por número positivo, a miembros de `Claim.careTeam` relacionados con el producto o servicio.
- `StructureDefinition-Claim.json`, `path=Claim.careTeam.sequence`: número positivo que identifica una entrada de equipo y ofrece el mecanismo para enlazar personas con detalles del reclamo.
- `StructureDefinition-Claim.json`, `path=Claim.careTeam.provider`: `Reference` cuyo `targetProfile` permite `PractitionerRole`, además de `Practitioner` u `Organization`.
- `SRC-0119_fhir-r5-core-5.0.0_PractitionerRole-elements.json`, extracción de `StructureDefinition-PractitionerRole.json`, `path=PractitionerRole.id`: identificador lógico del recurso; `period`: periodo autorizado; `practitioner`, `organization` y `code`: persona, organización y roles que puede desempeñar. Estos campos tienen cardinalidad mínima 0 en el perfil base.
- `SRC-0119_fhir-r5-core-5.0.0_Claim-elements.json`, `path=Claim.item.serviced[x]`: fecha o periodo declarado para el suministro/realización del producto o servicio.
- `SRC-0119_fhir-r5-core-5.0.0_Claim-elements.json`, `path=Claim.use`, y `ValueSet-claim-use.json`: se distinguen `claim`, `preauthorization` y `predetermination`.

El enlace de secuencia es una capacidad del modelo estructural: una partida puede señalar los miembros de equipo aplicables y su proveedor puede ser un `PractitionerRole`. No se inspeccionó una instancia real de Claim.

```mermaid
flowchart LR
  I["Claim.item.careTeamSequence<br/>opcional"] -->|número de secuencia| C["Claim.careTeam.sequence<br/>identifica entrada"]
  C --> P["Claim.careTeam.provider<br/>Reference admite PractitionerRole"]
  P --> R["PractitionerRole<br/>id, practitioner, organization,<br/>code y period opcionales"]
  I -. "serviced[x]: date o Period; el esquema no impone aquí una comparación temporal" .-> R
  U["Claim.use: claim / preauthorization / predetermination"] -. "no demuestra servicio ocurrido" .-> I
```

## Diferencia respecto de controles previos

Este cotejo se limita al enlace definido entre una línea y una entrada de equipo en un recurso Claim y al tipo de recurso que puede ocupar `careTeam.provider`. No repite el control sintético de #173 sobre autoridad/mandato/acto, la proyección direccional de #160 ni la recuperación por tabla externa de #166: no usa datos de personas ni intenta decidir si alguien ejerció. Tampoco resuelve el pendiente de conservación/cotejo del expediente Raskin en #169. La novedad es únicamente que FHIR R5 ofrece este camino explícito de referencia desde la línea hasta un recurso que puede identificar una relación Practitioner–Organization–role/period; sus definiciones no prueban que un registro real use el camino.

## Alcance y límites

La fuente define una forma de expresar la relación entre una partida y un miembro del equipo identificado por secuencia, incluso mediante una referencia a `PractitionerRole`. No es un caso empírico ni una extracción de datos asistenciales. La estructura tampoco demuestra por sí sola que la referencia resuelva, que la asignación estuviera vigente al momento del servicio, que la persona actuara con autoridad efectiva, ni que el servicio se hubiera ejecutado. La relación de secuencia y varios datos de `PractitionerRole` son opcionales. Aunque `serviced[x]` permite declarar una fecha/periodo y `PractitionerRole.period` permite declarar un periodo autorizado, esta comprobación no encuentra ni prueba una regla de cruce temporal entre ambos.

La prueba no ejecuta FHIRPath, no valida un recurso contra el paquete completo, no ejecuta perfiles o reglas de implementación, y no usa una instancia de Claim. Sus mutaciones son controles sintéticos del verificador, no mutaciones de la especificación.

## Reproducción

Requisitos: Python 3 estándar, sin dependencias externas ni red. Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/29-fhir-claim-practitionerrole/verificar.py > /tmp/fhir-claim-run-1.json
cmp /tmp/fhir-claim-run-1.json registro-investigacion/replicacion/29-fhir-claim-practitionerrole/resultado.json
python3 registro-investigacion/replicacion/29-fhir-claim-practitionerrole/verificar.py > /tmp/fhir-claim-run-2.json
cmp /tmp/fhir-claim-run-2.json registro-investigacion/replicacion/29-fhir-claim-practitionerrole/repeticion.json
cmp /tmp/fhir-claim-run-1.json /tmp/fhir-claim-run-2.json
sha256sum -c registro-investigacion/replicacion/29-fhir-claim-practitionerrole/SHA256SUMS
```

`verificar.py` lee los cuatro artefactos de `ref/pub/SRC-0119_*`, comprueba versión/licencia/huellas, verifica los elementos estructurales y dos mutaciones negativas en memoria. Emite JSON estable a stdout y nunca modifica referencias ni resultados versionados. `resultado.json` y `repeticion.json` son las salidas de dos ejecuciones limpias.
