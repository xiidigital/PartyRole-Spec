# Cotejo dirigido no archivado — S-0272

[Issue #145](https://github.com/xiidigital/PartyRole-Spec/issues/145) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [ficha de S-0272](README.md) · [PR #170](https://github.com/xiidigital/PartyRole-Spec/pull/170)

## Fuente, identidad y método

Gimenez-Lugo, Gustavo; Jaime S. Sichman; Jomi Fred Hübner. “Integrating Knowledge Centered MAS through Organizational Links”, KIMAS 2003 / IEMC ’03, pp. 237–242. [DOI editorial](https://doi.org/10.1109/KIMAS.2003.1245051). La portada del documento visible identifica el título, los tres autores y LTI/EP/USP; concuerda con el registro bibliográfico ya preservado en la ficha y la traza Crossref existente.

El [PDF servido desde el directorio académico de un coautor en el dominio de USP](https://www2.pcs.usp.br/~jaime/papers/gimenez-lugo_kimas03_e.pdf) se consultó en el visor web público, que expuso seis páginas y texto seleccionable. El localizador reproducible que ofrece el visor es su página PDF (2–4 de 6), además de la sección/figura indicada abajo. La paginación editorial del artículo es 237–242 según la referencia bibliográfica; no se verificó visualmente la correspondencia exacta de cada página del visor con la paginación impresa.

No se descargó ni archivó el PDF y no se copió texto sustancial. El archivo no identifica de manera verificable si es manuscrito aceptado o versión editorial final; no se acredita equivalencia binaria con la edición IEEE ni permiso específico de conservación o redistribución. La [nota de derechos del coautor](https://jomifred.github.io/publications/) declara que los derechos permanecen con sus titulares y que no se debe volver a publicar sin permiso expreso. En consecuencia, este registro es un cotejo selectivo de una copia públicamente visible, no una copia archivada, una versión identificada ni un cotejo integral.

## Observaciones directas del texto visible

- **§3, tras la Fig. 1; página 2 de 6 del visor.** Describe cómo se define el rol como restricciones que el agente debe seguir al entrar en un grupo desempeñándolo, y los vínculos sociales entre agentes. En §3 se menciona que el aspecto deóntico del modelo no se trata; los vínculos de autoridad descritos en el nivel social no acreditan por sí mismos una autorización jurídica o un mandato externo.
- **§3, continuación; página 3 de 6 del visor.** Explica que los roles se juegan en el nivel colectivo, dentro de un grupo creado a partir de una especificación, y describe qué incluye esa especificación. También sitúa la dinámica de la entidad organizativa en una secuencia de estados que puede registrar creación de grupos, adopción de roles y compromisos de misión. Esta página sustenta la observación sobre grupo instanciado y estados organizativos.
- **§4, páginas 3–4 de 6 del visor; Fig. 2 en página 4.** El texto diferencia KUOS (uso del conocimiento en contexto, con agente, grupo, esquema social, rol, misión y fecha, además de valoraciones), KAOS (adquisición/aprendizaje) y Accessibility (quién puede acceder o compartir y con qué permiso). Fig. 2 presenta los campos; las entradas del ejemplo están en página 4. Son dimensiones separadas del modelo de contexto organizativo.
- **Ejemplo de Fig. 2; página 4 de 6 del visor.** Dos entradas KUOS usan el mismo identificador textual «Myself» y el rol professor, pero señalan grupos G4 y G5 y fechas 4 de junio y 1 de diciembre de 2010. El ejemplo ilustra dos contextos de uso fechados. No declara que sean una asignación continua de la misma entidad de negocio, ni define una relación persistente de asignación Party–Role.

Estas observaciones actualizan el nivel de lectura respecto del resumen: existe una lectura selectiva de pasajes más allá del resumen, pero permanece exploratoria porque la versión exacta no está identificada y el original no se conserva. El resumen y los metadatos continúan siendo la evidencia confirmatoria registrada en #146. No se crea SRC ni se modifica el cribado histórico, sus conteos o la parada E-05.

## Interpretación acotada

El aporte potencial para Party–Role es distinguir una especificación de rol, su juego en un contexto de grupo instanciado y un registro de uso del conocimiento situado con fecha. El ejemplo hace visible que la misma etiqueta de persona/rol puede aparecer en contextos y fechas distintas. Esto no demuestra continuidad, identidad empresarial estable, vigencia jurídica, autoridad, delegación ni que un acto haya ocurrido por virtud del rol. El modelo estudia organizaciones de sistemas multiagente y uso/adquisición/compartición de conocimiento; no se propone equivalencia con una ontología o esquema Party–Role.

```mermaid
flowchart LR
  RS[Especificación: rol y restricciones] -->|se instancia en| GE[Grupo dentro de un estado organizativo]
  GE -->|rol, misión y fecha| KUOS[KUOS: uso situado del conocimiento]
  KAOS[KAOS: adquisición o aprendizaje] -. dimensión separada .-> GE
  ACC[Accessibility: permiso para compartir] -. dimensión separada .-> GE
  KUOS -. no acredita por sí solo .-> LIM[Asignación empresarial continua, mandato o ejercicio jurídico]
```

## Estado y reproducción

El texto no está dentro del repositorio; por ello no hay hash del PDF ni reproducción independiente del visor en este proyecto. La consulta nueva consiste en localizar y leer selectivamente las páginas 2–4 de 6 mediante el visor web del enlace público. La reproducción de Crossref existente en [verificar_crossref.py](verificar_crossref.py) valida solo metadatos y no accede a esos pasajes. No se reporta una segunda corrida automatizada del cotejo visual.

Pendientes de #145: determinar la versión del documento y los permisos de conservación aplicables. Hasta entonces no se archiva el PDF, no se asigna SRC y la observación textual no se eleva a evidencia confirmatoria.
