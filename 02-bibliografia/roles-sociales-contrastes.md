# Dos contrastes dirigidos sobre roles sociales

[S-0269 · issue #140; replacement PR #155](https://github.com/xiidigital/PartyRole-Spec/issues/140) · [Coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [S-0268, cruce DOI integrado en PR-12](../registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1/README.md) · [Índice](../incidencias/indice.md#pr-12)

## Pregunta y decisión

¿Qué aportan dos fuentes de Zenodo detectadas entre los dudosos de OpenAlex p. 1 al contraste de conceptos de rol social, sin atribuirles evidencia de una asignación organizativa concreta? Se verificaron los registros DataCite y Zenodo, las versiones y licencias y se inspeccionaron los artefactos vinculados. Ambas fuentes son pertinentes como contrastes dirigidos, pero ninguna demuestra una relación Party–Role concreta ni autoridad organizativa.

| Fuente | Aporte cotejado | Límite decisivo |
|---|---|---|
| [SRC-0176](SRC-0176.md) · Hlaszny, OCS | El PDF descriptivo v1-001 da “700+” en §1.1, p. 1; 674 en §4.4, p. 3; y 654 OCS + 36 BFO = 701 en p. 8 (la suma es 690). El OWL v1-002 tiene 665 declaraciones `owl:Class` locales contadas directamente; importa BFO, que no se expandió. | No acredita asignación concreta, vigencia, nombramiento o autoridad. Las declaraciones del PDF y el conteo del OWL se mantienen separados: son versiones distintas y no hay armonización de sus cifras. |
| [SRC-0177](SRC-0177.md) · Miyata, preprint de 2026 | Contraste teórico de coordinación, fijación, posiciones vacantes/disputadas y cambio de roles. | Preprint; sin modelo formal Party–Role ni validación empírica en el texto leído. |

## Síntesis acotada

El artefacto de OCS permite observar cómo un vocabulario de sociología computacional clasifica roles sociales; el preprint de Miyata permite contrastar cómo se describe su formación y transformación. En conjunto amplían la variedad de conceptos a revisar, pero no establecen que una entidad haya designado a una parte para un rol, que la asignación siga vigente ni que exista autoridad delegada. Esas distinciones permanecen separadas en la interpretación del proyecto.

```mermaid
flowchart LR
  A[DOI detectados en S-0268] --> B[S-0269 lectura dirigida]
  B --> C[SRC-0176 OCS: vocabulario formal]
  B --> D[SRC-0177 Miyata: contraste teórico]
  C --> E[Comparación de conceptos]
  D --> E
  E --> F[Sin prueba de asignación o autoridad]
```

La traza de consulta y verificación de archivos está en [S-0269](../registro-investigacion/replicacion/S-0269-lectura-dirigida/README.md). No se reanudó Scopus ni la paginación detenida por E-05; las etiquetas históricas del cribado se preservan.
