# F-0001 · Qué cambia al contrastar TVC con PRO y PSO

[Incidencia #3](https://github.com/xiidigital/PartyRole-Spec/issues/3) · Adenda provisional al [contraste de #427](../f0001-spar-20261227/README.md).

**Resultado.** TVC 1.1.1 declara que el sujeto de `withValue` es una situación temporal. PRO coincide. PSO declara además en su propio archivo un rango que clasifica el objeto como situación temporal. La diferencia afecta a qué entidad se le exigirían valor, tiempo y contexto si se combinaran los axiomas. Los archivos locales por sí solos dejan indeterminada la versión que resolvería un sistema externo.

## Procedencia y límites de la versión

[SRC-0418](../../ref/pub/SRC-0418_tvc-1.1.1.ttl) · Silvio Peroni, *The Time-indexed Value in Context pattern*, con David Shotton, Fabio Vitali y Sebastian Barzaghi. [Original oficial fechado](https://github.com/SPAROntologies/tvc/blob/63208dcfa8e1b7befb662e5bb8f017fe3d6e7112/docs/2026-10-05/tvc.ttl), copia íntegra sin modificaciones bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode). Véanse líneas 31–37 y 121–139. La lectura y la comparación son propias.

El 27-12-2026, hacia las 05:00 UTC, se buscaron `site:github.com Time Indexed Value in Context ontology SPAROntologies tvc license owl GitHub` y `site:sparontologies.net TVC Time indexed value context ontology`. En GitHub se revisaron los nombres en docs/imports de PRO fijado en #427 y la lista de repositorios de SPAROntologies. Se eligió el repositorio autónomo tvc. Se consultaron HEAD, raíz, README, CHANGELOG, docs, current y los Turtle fechados de 2012 y octubre de 2026. El árbol de docs/current coincidía con docs/2026-10-05. El [manifiesto](manifest.json) fija los objetos, bytes y SHA-256 calculados. En el Turtle archivado bajo 2012-06-08 la búsqueda insensible a mayúsculas de `license`, `rights` y `creativecommons` no acreditó una licencia interna. Solo se conserva la huella de control de esa edición.

En #427 la búsqueda Git sin distinción de mayúsculas de `Time.indexed Value in Context|purl.org/spar/tvc|essepuntato.it/2012/04/tvc|tvc:withValue` encontró solo PRO, PSO y su contraste. El negativo se limita a ese corte y esos términos.

**Identificación.** El IRI de ontología es `http://purl.org/spar/tvc`, común a las importaciones sin versión de [PRO 253–254](../../ref/pub/SRC-0416_pro-1.6.3.ttl#L253-L254) y [PSO 274–276](../../ref/pub/SRC-0417_pso-1.8.3.ttl#L274-L276). Los términos usan `http://www.essepuntato.it/2012/04/tvc/`. En TVC, `dc:date` indica 2026-09-18 y `dcterms:modified` 2026-10-05. La cita interna y `owl:versionInfo` indican 1.1.1. Hay una anomalía conservada literalmente en las líneas 5, 17 y 134–139. Tanto `priorVersion` como `versionIRI` usan el prefijo `literal:` de literalreification, mientras que `backwardCompatibleWith` usa `tvc:`. La identificación del archivo descansa en el commit, el árbol fechado y sus bytes. No se corrigió el IRI ni se resolvieron importaciones. El campo DOI contiene TBA.

## Lectura estática de las declaraciones

Las líneas sin otro prefijo corresponden al Turtle de TVC. Los ejemplos anotados no se cuentan como axiomas.

| Eje | Evidencia local | Alcance |
|---|---|---|
| Portador | `hasValue` va de entidad a `ValueInTime` por rango y especializa `tisit:hasTimeIndexedSetting` (151–166). Esta última es inversa de `tisit:forEntity` (215–220). | La inversa general no individualiza un portador entre todos los participantes. Las restricciones de 300–310 no exigen un enlace entrante `hasValue`. La cardinalidad uno del portador procede de PRO 1124–1127 y PSO 1178–1180. |
| Valor y contexto | `ValueInTime` especializa `tisit:TimeIndexedSituation`. Requiere algún `withValue` y algún `withinContext`, ambos hacia `owl:Thing`. Ambas propiedades tienen por dominio `ValueInTime` y especializan `tisit:forEntity` (174–208, 287–310). | No se exige que los destinos difieran ni que cada propiedad tenga un único valor. El archivo carece de clave OWL, disjunción explícita de clases, propiedad funcional o inversamente funcional y cardinalidad numérica. |
| Tiempo | `tvc:atTime` va de `ValueInTime` a `time:TemporalEntity`. Se exige algún instante o intervalo. `ti:TimeInterval` se declara equivalente a `time:Interval` (222–246, 248–268, 300–306). | `tisit:atTime` tiene rango `ti:TimeInterval`. Ambas propiedades especializan `sit:isSettingFor`. PRO 1112–1120 y PSO 1166–1174 añaden requisitos de intervalo a sus clases. |

**Prueba conceptual de dirección.** Para una afirmación de que una situación S tiene estado V mediante `pso:withStatus`, la subpropiedad de PSO 1058–1071 da `S tvc:withValue V`. El dominio de TVC 186, igual al de PRO 919, tiparía S. El rango de PSO 1024 tipa V. En una unión hipotética con TVC, V también necesitaría algún valor, contexto y tiempo por 300–310. Los dos tipos se acumulan sin imponer S = V, S ≠ V ni una contradicción por sí mismos. No se descarta el rango de PSO ni se presupone un error editorial.

**Dos reglas condicionales.** La primera regla SWRL (318–334) pasa de `tvc:atTime(x,t)` a `tisit:atTime(x,t)` si t es `ti:TimeInterval`. La segunda (336–352) hace el recorrido inverso si x es `tvc:ValueInTime`. Para un instante sin tipado de intervalo la primera regla no basta. Si se aplicara la primera a dos intervalos de la misma situación junto con la funcionalidad de `tisit:atTime` de PRO 843 o PSO 894, se inferiría igualdad de esos intervalos. Esta consecuencia condicional no vuelve funcional a `tvc:atTime` en general, ni identifica dos situaciones que compartan intervalo. No se ejecutaron reglas ni razonador.

**Límite de F-0001.** La coincidencia de portador, valor, tiempo y contexto deja abierta la diferencia entre rectificación y reingreso. Tampoco demuestra vacancia, autoridad o ejercicio. SRC-0418 es un complemento documental fuera de E-05. El piloto permanece en 875 filas con 292 I y el corte fijo en 797/2346 con 1549 P/A. Sin conclusión de saturación.

Desde la raíz, `python3 08-vacios-investigacion/f0001-tvc-20261227/verificar.py` comprueba sin red la copia de 2026, las anclas Git de #427 y las marcas de dirección. Requiere ese commit local. La huella histórica de 2012 se registra solo como procedencia y no se revalida contra una copia local.
