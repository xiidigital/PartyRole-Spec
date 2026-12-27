# SESsION 1.0: contraste estático con Parties y Roles

Fuente complementaria independiente, artefacto posterior; no modificar E-05. Anclas exactas a `SESsION.owl` del commit: https://github.com/gretaAd/session/blob/263f03fcbf27508b52798f0732d9d8a55415057d/SESsION.owl.

| Anclas | Aporte acotado | Cautela |
|---|---|---|
| L574–620 Actor, L529–568 Activity; L198–204 performedBy | Actor como entidad agencial, Activity como evento; nexo formal de realización de actividad Actor. | No identidad jurídica, facultad ni autorización. |
| L501–524 ActionSituation; L175–194 involves | Situación gUFO que requiere al menos dos actores, con propiedad de involucramiento. | Los tres rangos simultáneos OWL (Actor, InformationObject, Resource) se intersectan formalmente; no inferir unión o participantes distintos más allá de restricción. |
| L2480–2518 Role, L1098–1213 FunctionalRole; L2329–2430 Resource | Role como SocialObject, comentario de contextualidad; subtipos FunctionalRole y Resource. | No propiedad explícita de portador/plays-as ni asignación temporal. Actor y Role separados en vocabulario, sin afirmar disjunción. Resource no equivale a persona o parte. |
| L773–800 CommitmentBasedService, L1260–1287 Governance | Governance es subclase explícita de CommitmentBasedService; comentario invoca acciones, normas y compromisos coordinados. | El comentario describe ValueActivity, distinta de la superclase declarada. No convertir comentario en axioma ni prueba de mandato/delegación. |
| L2782–2854 ValuationRelationship; L2846–2853 comentario/etiqueta ValueAscription | Relación reificada subtipo gUFO Relator, comentario describe actores y valores. | Conservar diferencia IRI/etiqueta; no inferir asignación de rol, relación jurídica o mecanismo de autoridad. |

Pertinencia: permite contrastar entidades actuantes, actividades, situaciones y un concepto contextual de rol. No establece portador–tipo–instancia de rol como relación operacional, persistencia de identidad, mandato, delegación, autorización ni ejercicio verificable bajo facultad. Inspección XML local, no inferencia, no validación de consistencia, no ejecución. Conservar como fuente complementaria no incluida, separada del capítulo 2022 que permanece P.
