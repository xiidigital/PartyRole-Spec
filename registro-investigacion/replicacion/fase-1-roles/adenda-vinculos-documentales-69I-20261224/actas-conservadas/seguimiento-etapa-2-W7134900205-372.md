# Lectura de segunda etapa · W7134900205 · R2 ordinal 372

**Estado:** propuesta de elegibilidad textual para la segunda etapa; no es inclusión consolidada.  
**Fecha de acceso al texto institucional:** 2026-12-19.  
**Procedencia R2:** [screening-batch-08.csv, head de #184 `465404299015010c2c24b6c63ab327fb311614a5`, B8, ordinal 372 (línea 13)](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-08.csv#L13). Blob Git de la fila fuente: `1a533123f5d5527aac1fc26c2734630e96fab188`. Se conserva su etiqueta original **P** de etapa 1 y `not decided`; esta ficha no edita ni reclasifica el CSV.

## Identificación y edición

Eva-Maria Grote, *Systematik zur Entwicklung von unternehmensspezifischen Rollenmodellen für das Advanced Systems Engineering*, disertación de la Universität Paderborn, 2026; defensa el 10 de febrero de 2026. DOI [10.17619/UNIPB/1-2520](https://doi.org/10.17619/UNIPB/1-2520), URN [urn:nbn:de:hbz:466:2-57540](https://nbn-resolving.org/urn:nbn:de:hbz:466:2-57540). La [ficha de la biblioteca universitaria](https://digital.ub.uni-paderborn.de/hs/content/titleinfo/8239121) identifica autora, título, tipo, fecha, DOI, URN y versión institucional; el texto cotejado es el [PDF institucional completo](https://digital.ub.uni-paderborn.de/hs/content/titleinfo/8239121/full.pdf).

La ficha del repositorio señala CC BY 4.0; el preámbulo del PDF también incluye un aviso de copyright. En atención al alcance de este trabajo, no se archiva, adjunta ni reproduce el PDF o sus figuras; el registro usa referencias y paráfrasis breves.

## Pasajes y lectura

| Localizador de la disertación | Lo que describe | Alcance de la evidencia |
|---|---|---|
| §4.2.2, figura 4-2, pp. impresas 92–93 ([PDF, pp. 92–93](https://digital.ub.uni-paderborn.de/hs/content/titleinfo/8239121/full.pdf#page=112)) | El metamodelo distingue actor, rol y tarea organizativa. El actor puede ser individuo o grupo; motivación, cualificación, experiencia y competencias inciden en su capacidad de asumir y cumplir roles. El rol conecta al actor con la tarea y se vincula a responsabilidades, competencias, derechos y deberes. | Compromiso conceptual/modelado para RQ-03 y RQ-04; no identifica una persona u organización real ni una asignación persistente. |
| §4.2.2, texto y figura 4-2, pp. impresas 92–94 ([PDF, pp. 92–94](https://digital.ub.uni-paderborn.de/hs/content/titleinfo/8239121/full.pdf#page=112)) | La figura imprime `Akteur (n=1)`, `Rolle (n=1)` y tarea organizativa `(1…N)`. La prosa de p. 93 dice además que un actor puede asumir varias roles y que una misma role puede ser realizada por varios actores; la asignación se basa en capacidades, experiencia y estructura organizativa. | Hay una diferencia interna entre las etiquetas cardinales de la figura y la relación múltiple expresada en prosa. Se conserva como ambigüedad de representación; no se “corrige” a una cardinalidad universal. |
| §4.2.2, pp. impresas 93–94 ([PDF, pp. 93–94](https://digital.ub.uni-paderborn.de/hs/content/titleinfo/8239121/full.pdf#page=113)) | `Rollenhaushalt` designa el repertorio de roles que puede asumir un actor, simultáneamente o en distintos momentos. `Rollenmodell-Ebene` representa el conjunto de roles de una organización y sus relaciones. El actor también tiene estatus organizativo, asociado a relaciones de autoridad e influencia en decisiones. | Repertorio individual y modelo organizacional son niveles distintos; no equivalen a una instancia de asignación. El texto no aporta aquí un intervalo fechado, clave estable o acto de autoridad externo. |
| §4.4.2, figura 4-8 y texto, pp. impresas 107–108 ([PDF, pp. 107–108](https://digital.ub.uni-paderborn.de/hs/content/titleinfo/8239121/full.pdf#page=127)) | El formato de perfil separa tareas, competencias, responsabilidades, expectativas y roles de interfaz. Responsabilidad incluye ámbitos de incumbencia y facultades de decisión definidas para el perfil. Las tareas describen actividades que se deben realizar dentro del rol. | Es un esquema para definir y documentar perfiles. No prueba que un actor concreto recibió el perfil, tuvo una facultad jurídicamente válida o ejecutó una tarea particular. |

La disertación describe actores que realizan tareas en el contexto ASE; en los pasajes cotejados esa afirmación funciona como semántica del modelo. No aparece una instancia fechada de actor–asignación–tarea que opere como registro de un acto observado. Tarea prescrita o asociada al perfil no se convierte por sí sola en evidencia de ejecución.

## Diferencia entre niveles y cardinalidades

- **Actor:** unidad del metamodelo que puede representar individuo o grupo; no equivale a una identidad con clave longitudinal.
- **Rol y perfil:** el rol articula actor y tarea; el perfil documenta contenido esperado. No se debe tratar el rol organizacional como un rol individual ya asignado.
- **Cardinalidades:** la figura señala `n=1` en actor y rol y `1…N` en tarea. La prosa del mismo apartado describe multiplicidad actor↔rol. Se registra la tensión figura/prosa sin escoger una de las dos como regla transferible.
- **Repertorio frente a modelo de organización:** el repertorio pertenece al nivel del actor; el modelo organizacional reúne roles y relaciones de la organización. Ninguno de los dos, por sí solo, es una asignación fechada ni un historial de participación.
- **Tarea frente a acto:** una tarea o expectativa especifica trabajo asociado al perfil; un acto observado requeriría identificar evento, ejecutor, contexto, tiempo y una traza independiente. Estos localizadores no aportan esa traza.

## Relevancia para las preguntas vigentes

Las [preguntas oficiales](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/00-proyecto/preguntas-investigacion.md) justifican una revisión de segunda etapa: **RQ-03**, por distinguir actor, rol, capacidad y participación; **RQ-04**, por la relación modelada entre actor, rol, tarea y contenido de responsabilidad; **RQ-05**, por su alcance ASE y por la ambigüedad cardinal figura/prosa; y **RQ-06**, por ofrecer unidades que pueden compararse sin asumir correspondencia uno-a-uno. Es un vínculo analítico de esta ficha, no una decisión formal de selección.

## Referencia [GWK+24]

La disertación lista [GWK+24] entre las publicaciones previas; el registro bibliográfico relacionado ya está en [#214](https://github.com/xiidigital/PartyRole-Spec/issues/214), *Roleplaying made easy – A Meta-model for Roles in Systems Engineering*, DOI 10.1109/isse63315.2024.10741132. Aquí se registra solo como referencia citada por la tesis: **no se leyó ese artículo ni se transfiere a él la evidencia de esta disertación**. El pie de la figura 4-2 imprime la clave distinta `GKW24`; esta ficha no presume que la diferencia de etiqueta esté resuelta.

## Mermaid de los niveles descritos

```mermaid
flowchart LR
  subgraph actor["Nivel del actor · §4.2.2"]
    A["Actor: individuo o grupo"] --> H["Rollenhaushalt: repertorio"]
  end
  subgraph org["Nivel organizacional · §§4.2.2, 4.4.2"]
    O["Rollenmodell-Ebene"] --> R["Rol / perfil"]
    R --> T["Tarea organizativa"]
  end
  H -. "roles que puede asumir; no asignación fechada" .-> R
  A -. "relación de asignación descrita; figura/prosa difieren" .-> R
  R -. "responsabilidad y expectativas del perfil no prueban ejercicio" .-> T
  T -. "no es una traza de evento" .-> E["Acto observado con ejecutor, contexto y fecha: no acreditado aquí"]
```

## Resultado de esta ficha

**Propuesta:** mantener la P histórica de etapa 1 y considerar la obra pertinente para lectura analítica de segunda etapa, por el metamodelo actor–rol–tarea y el esquema de perfil. **No** se declara inclusión consolidada, conformidad con otra ontología, mandato jurídico, asignación individual vigente ni acto efectivamente ejecutado. La siguiente revisión puede evaluar el alcance de la tesis completa contra los criterios de calidad del protocolo sin heredar evidencia de [#214](https://github.com/xiidigital/PartyRole-Spec/issues/214).
