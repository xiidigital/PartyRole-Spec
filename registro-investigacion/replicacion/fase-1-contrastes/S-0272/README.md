# S-0272 · KIMAS 2003: agentes, roles y contexto organizativo

[Issue #145](https://github.com/xiidigital/PartyRole-Spec/issues/145) · [Coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · Fase 1 / PR-12

## Pregunta y alcance

¿Aporta *Integrating knowledge centered MAS through organizational links* un contraste pertinente sobre la relación entre agentes participantes, roles sociales y contexto organizativo? Este registro cubre metadatos y resumen solamente; no representa una lectura completa ni una inclusión definitiva como fuente.

## Identificación y procedencia

Crossref devolvió HTTP 200 para el DOI [10.1109/KIMAS.2003.1245051](https://doi.org/10.1109/KIMAS.2003.1245051) y registra a G. Gimenez-Lugo, J. S. Sichman y J. F. Hubner, artículo de actas de 2003, pp. 237–242, en las actas de IEMC '03/KIMAS. El [listado de publicaciones del coautor Jomi Hübner](https://jomifred.github.io/publications/#2003) confirma la misma cita y el DOI.

La respuesta Crossref consultada el 2026-12-16 04:00:43 CDMX tuvo 5,999 bytes y SHA-256 `363a77e84930b2236c4d432e78399fe0abd97904c85412dc5260496c1fdaef92`. [crossref-metadata.json](crossref-metadata.json) conserva los campos observados; [verificar_crossref.py](verificar_crossref.py) vuelve a consultar el endpoint y comprueba DOI, título, tipo, año, páginas y autores. La huella corresponde a la respuesta de esa ejecución y puede cambiar si Crossref actualiza sus metadatos.

Crossref no declara relaciones ni un DOI diferente para una versión. Incluye un enlace IEEE marcado `vor` para comprobación de similitud y referencias a términos generales de IEEE; eso no acredita una licencia abierta para redistribuir el PDF. Una [copia enlazada en una página universitaria de coautoría](https://www2.pcs.usp.br/~jaime/papers/gimenez-lugo_kimas03_e.pdf#page=1) se localiza, pero no se descargó ni verificó si es versión editorial, manuscrito aceptado u otra edición.

## Evidencia del resumen

El resumen público/indexado plantea anotar conceptos ontológicos con información sobre la organización y la situación en que se aprendieron o usaron. Describe razonamiento de agentes sobre uso y privacidad, roles sociales en comunidades web y un modelo organizativo MOISE+. Por el resumen, el candidato es pertinente para explorar rol y contexto organizativo; no permite decidir cómo el artículo modela ocupación, asignación, ejercicio, vigencia o autoridad.

**Nivel de lectura:** metadatos y resumen. El cuerpo del artículo y sus ejemplos no se leyeron. No se descargó ni conservó PDF, no se asigna SRC y no se afirma permiso de redistribución. La respuesta Crossref no incluye abstract; el resumen citado es el que aparece asociado al registro/fuente pública enlazada.

## Reproducción y límites

Desde la raíz del repositorio, con red disponible:

```sh
python3 registro-investigacion/replicacion/fase-1-contrastes/S-0272/verificar_crossref.py
```

La verificación reproduce la consulta al registro bibliográfico, no una lectura del artículo. El resultado de la primera ejecución fue HTTP 200, 5,999 bytes y la huella anotada arriba. No modifica las decisiones originales de S-0268 ni los conteos/parada E-05. No amplía los alcances de #3, #8 o #29. La comprobación de versión exacta y derechos, y cualquier lectura adicional, sigue pendiente en [#145](https://github.com/xiidigital/PartyRole-Spec/issues/145).
