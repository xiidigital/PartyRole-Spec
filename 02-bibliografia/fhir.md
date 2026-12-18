# FHIR R5 y la vigencia por ubicación

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#dos-episodios) · [Fuentes](fuentes.csv) · [S-0175–0188](../registro-investigacion/bitacora-busquedas.csv)

## Alcance de cada periodo

[Practitioner](https://hl7.org/fhir/R5/practitioner.html) (SRC-0118) describe al profesional. Mantener la referencia Practitioner/p fija la persona del ejemplo. [PractitionerRole](https://hl7.org/fhir/R5/practitionerrole.html) (SRC-0033, §8.5, Scope and Usage) recomienda separar instancias si varían los detalles por lugar o servicio. Su period declara cuándo la persona está autorizada para ejercer esas funciones en la organización. La recomendación orienta la representación. No hay una invariante en la raíz que detecte discrepancias con un calendario externo.

[OrganizationAffiliation](https://hl7.org/fhir/R5/organizationaffiliation.html) (SRC-0117, Scope and Usage) describe otra relación. Su period cubre la afiliación de la organización participante a la principal. Cambiar el sujeto del ejemplo por una entidad permite contrastar el mismo problema temporal, sin deducir de la afiliación las facultades de su personal.

En el [paquete HL7 5.0.0](https://registry.npmjs.org/hl7.fhir.r5.core/-/hl7.fhir.r5.core-5.0.0.tgz) (SRC-0119, CC0-1.0 según package.json, SHA-256 `09f22107bef64313545a50d2c127d20f81173c499a395672fae089bc23e72fab`), consultar package/StructureDefinition-{tipo}.json, snapshot.element por path.

| Tipo | Elementos observados | Consecuencia para el caso |
| --- | --- | --- |
| PractitionerRole | practitioner y organization 0..1 cada uno, code 0..*, period 0..1, location 0..* | El intervalo corresponde al conjunto declarado. |
| OrganizationAffiliation | organization y participatingOrganization 0..1 cada uno, code 0..*, period 0..1, location 0..* | La misma asimetría se aplica a las sedes de la afiliación. |
| Reference y Period | location referencia Location. Reference carece de period directo. En Period, per-1 exige orden compatible de los extremos cuando ambos tienen valor. | La posición de la referencia en la lista no le asigna fechas. |
| Meta | versionId y lastUpdated 0..1 cada uno | Identificador de versión e instante de actualización del recurso. Corregir el dato en abril no desplaza por ello el ejercicio a abril. |

## Dos ubicaciones

[Ocho archivos sintéticos](fhir/) sin datos clínicos. Leer cada JSON por separado. El prefijo indica el tipo. En cada serie se fija Organization/o, la función ficticia de coordinación y Practitioner/p o, en la segunda serie, Organization/q como participante. Se comparan los siguientes sufijos de archivo durante 2025.

| Entrada por serie | Resultado del cotejo | Inferencia del proyecto |
| --- | --- | --- |
| ab, A y B del 1 de enero al 31 de marzo | Un periodo y dos referencias caben en ambas estructuras. | No se puede recuperar cuál sede correspondía a enero y cuál a marzo. Intercambiar los meses entre sedes produce la misma agregación. |
| a y b, una sede por recurso | A del 1 al 31 de enero y B del 1 al 31 de marzo quedan asociados a periodos propios. | Se conserva la diferencia. La ausencia de febrero en estos datos no demuestra que haya cesado toda relación con la organización. |
| error, A del 1 de marzo al 31 de enero | Las cantidades siguen dentro de rango. Las fechas incumplen per-1. | El control distingue orden temporal de cardinalidad. |

Para reproducir el cotejo estático, comprobar version 5.0.0, recorrer los elementos directos del snapshot de cada tipo y comparar min y max con el número de valores (ausente cero, escalar uno, lista por longitud). En las ocho entradas se cumplieron esos límites. Comparar start y end como fechas completas AAAA-MM-DD de igual precisión. Seis pares ordenados y dos invertidos. Esta comprobación parcial no ejecuta FHIRPath ni resuelve referencias.

Se intentó la validación local con [validator_cli.jar 7.0.10](https://github.com/hapifhir/org.hl7.fhir.core/releases/tag/7.0.10), Java 21.0.13, opciones `-version 5.0.0 -no-http-access -tx n/a`, caché con el núcleo y hl7.fhir.xver-extensions 0.1.0. La carga se detuvo antes de validar por faltar hl7.terminology.r5 6.2.0 (404 en npm y 403 en las rutas de distribución ensayadas, S-0181–0185). Queda pendiente ejecutar el validador con esa dependencia. No se afirma conformidad completa.

Los identificadores locales separan las instancias del ejemplo. No se probaron unicidad de negocio, conservación de historial, autorización de acceso, mandato jurídico ni aceptación por un servidor. Un perfil o una extensión podrían imponer condiciones adicionales.

## Claim y referencia a PractitionerRole

El cotejo de los JSON originales del paquete SRC-0119 verifica una ruta estructural adicional: `Claim.item.careTeamSequence` enlaza por número una línea con `Claim.careTeam.sequence`; `Claim.careTeam.provider` puede tener como destino `PractitionerRole`. El recurso permite una `id` lógica y declara `practitioner`, `organization`, `code` y `period`, pero estos elementos tienen cardinalidad mínima 0. La línea también puede declarar `serviced[x]` como fecha o periodo. Véanse los localizadores, huellas y [reproducción estática](../registro-investigacion/replicacion/29-fhir-claim-practitionerrole/README.md).

Este es un ejemplo de capacidad de representación en la definición, no evidencia de una instancia real ni de servicio ejecutado. `Claim.use` permite `claim`, `preauthorization` y `predetermination`; la relación de secuencia también es opcional. Los perfiles base aquí cotejados no imponen por esa sola estructura que la fecha del servicio cruce `PractitionerRole.period`, y este control no verifica referencias resueltas, autorización efectiva ni conducta. El aporte difiere de #160/#166, que prueban pérdidas y recuperación bajo mapeos sintéticos, y de #173, que separa autoridad declarada y acto observado en casos sintéticos; no aporta un acto empírico ni sustituye el cotejo de #169.
