# S-0272 · KIMAS 2003: agentes, roles y contexto organizativo

[Issue #145](https://github.com/xiidigital/PartyRole-Spec/issues/145) · [Coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [PR #146](https://github.com/xiidigital/PartyRole-Spec/pull/146) · [PR #170](https://github.com/xiidigital/PartyRole-Spec/pull/170) · Fase 1 / PR-12

## Pregunta y alcance

¿Aporta *Integrating knowledge centered MAS through organizational links* un contraste pertinente sobre la relación entre agentes participantes, roles sociales y contexto organizativo? Este registro documenta identificación bibliográfica, resumen y cotejo selectivo del texto accesible. No es una lectura analítica completa ni una inclusión definitiva como fuente.

## Identificación y procedencia

Crossref devolvió HTTP 200 para el DOI [10.1109/KIMAS.2003.1245051](https://doi.org/10.1109/KIMAS.2003.1245051) y registra a G. Gimenez-Lugo, J. S. Sichman y J. F. Hubner, artículo de actas de 2003, pp. 237–242, en las actas de IEMC '03/KIMAS. La página de publicaciones de [Jomi Hübner](https://jomifred.github.io/publications/#2003) y el [perfil académico institucional de Jaime Simão Sichman](https://www2.pcs.usp.br/~jaime/index_engl.html) confirman el asiento bibliográfico y KIMAS 2003.

La respuesta Crossref consultada el 2026-12-16 04:00:43 CDMX tuvo 5,999 bytes y SHA-256 `363a77e84930b2236c4d432e78399fe0abd97904c85412dc5260496c1fdaef92`. [crossref-metadata.json](crossref-metadata.json) conserva los campos observados; [verificar_crossref.py](verificar_crossref.py) vuelve a consultar el endpoint y comprueba DOI, título, tipo, año, páginas y autores. La huella corresponde a aquella respuesta y puede cambiar si Crossref actualiza sus metadatos.

## Acceso, versión y permisos

El [PDF alojado bajo el directorio académico de Sichman en el dominio de la Universidade de São Paulo](https://www2.pcs.usp.br/~jaime/papers/gimenez-lugo_kimas03_e.pdf) se consultó mediante un visor web. El visor informó seis páginas y presentó texto extraído; no se descargó ni guardó el archivo. La portada muestra el título, los tres autores y su afiliación LTI/EP/USP. El registro y la bibliografía confirman KIMAS 2003, pero no se pudo determinar si el PDF corresponde al manuscrito aceptado o a la versión editorial final. No se observó aviso de copyright en el texto que entregó el visor.

La [página de publicaciones del coautor](https://jomifred.github.io/publications/) indica que los derechos permanecen con los autores u otros titulares, que los materiales se ofrecen para difusión académica no comercial y que no deben volver a publicarse sin permiso expreso del titular. La [política de IEEE para artículos de actas](https://conferences.ieeeauthorcenter.ieee.org/get-published/post-your-paper/) permite compartir una versión aceptada en el sitio del autor o de su empleador/repositorio institucional bajo condiciones y con aviso de copyright; para la versión final publicada bajo el acuerdo estándar, no permite su publicación en línea y requiere autorización para usos de terceros. Con la versión exacta sin identificar y sin una autorización específica para este archivo, no se acredita permiso de conservación local ni de redistribución. La consulta fue posible desde el sitio institucional; eso, por sí solo, no demuestra esos permisos.

## Evidencia y lectura selectiva

El resumen describe conceptos ontológicos anotados con el contexto organizativo en que se aprendieron y usaron, razonamiento de agentes sobre uso y privacidad y roles sociales en comunidades web. El visor permitió observar también pasajes sobre MOISE+, roles y grupos, pero no fue posible establecer si esa copia es la versión aceptada o final. Esas observaciones se registran como exploratorias, no como evidencia confirmada. Para la evaluación sustantiva se toma solo el resumen verificable; este no demuestra un modelo de asignación Party–Role, identidad de la parte, autoridad, vigencia ni cardinalidad.

**Nivel de lectura:** metadatos y resumen verificables; se observaron pasajes en un PDF de seis páginas servido desde el directorio institucional del coautor, pero la versión exacta no se pudo identificar. Esas observaciones no se usan como evidencia confirmatoria ni equivalen a lectura analítica completa. No se descargó ni conservó PDF, no se asigna SRC y no se afirma licencia abierta para redistribución.


## Cotejo dirigido adicional

La observación exploratoria anterior se amplió con un cotejo selectivo de pasajes sobre roles, estados organizativos y contexto de uso, sin descargar ni archivar el PDF. El resultado y sus localizadores están en el [cotejo dirigido](cotejo-dirigido.md). La versión exacta sigue sin identificarse y no se acredita permiso de archivo o redistribución; el resumen y los metadatos del registro de #146 siguen siendo la evidencia confirmatoria.

## Reproducción y límites

Desde la raíz del repositorio, con red disponible:

```sh
python3 registro-investigacion/replicacion/fase-1-contrastes/S-0272/verificar_crossref.py
```

La verificación reproduce solo la consulta a Crossref; no vuelve a consultar el PDF. No modifica las decisiones originales de S-0268 ni los conteos y la parada E-05. No amplía los alcances de #3, #8 o #29. Sigue pendiente identificar la versión exacta y establecer permisos específicos para archivo; cualquier análisis posterior debe conservarse como cotejo dirigido, separado de la revisión sistemática.
