# Antecedentes y delimitación del problema

## Origen del proyecto

PartyRole surge de una línea de trabajo sobre la representación de personas, organizaciones y otras entidades participantes en sistemas de información. En las conversaciones que dieron origen al proyecto se discutieron modelos Party–Role, patrones de arquitectura empresarial, ontologías, estándares de interoperabilidad y sistemas sectoriales. También se exploró la posibilidad de reutilizar estos fundamentos en una biblioteca configurable para Django.

La idea de una biblioteca constituye una motivación de largo plazo, no el punto de partida metodológico. La investigación actual antecede a cualquier implementación y examina primero qué conceptos y compromisos están respaldados por la literatura y los modelos existentes. El resultado puede ser una síntesis, una adaptación de propuestas existentes o, si la evidencia lo justifica, un marco conceptual nuevo.

## Problema de investigación

La representación de actores y de sus formas de participación aparece en modelos de propósito general, ontologías fundacionales, estándares sectoriales y sistemas operativos. La misma terminología puede referirse a entidades de naturaleza distinta: una persona u organización, una identidad o registro, una posición relacional, una clasificación, una función institucional o una capacidad. Esta variación hace que la interoperabilidad no dependa solo de traducir nombres; exige identificar qué entidades postula cada modelo, cómo las individúa y qué relaciones establece entre ellas.

La pregunta central no es cómo implementar un modelo PartyRole, sino si el campo presenta problemas conceptuales que continúan abiertos y qué fundamentos permiten tratarlos con coherencia entre dominios. La investigación debe determinar también cuándo dos propuestas son comparables y cuándo responden a propósitos diferentes.

## Orientación de la investigación

El análisis comprende teorías de roles, ontologías sociales y fundacionales, modelos empresariales, vocabularios semánticos, estándares sectoriales e implementaciones. Estos materiales se estudian como propuestas con alcances y compromisos propios. Su inclusión en el corpus no implica que se adopten como base del eventual modelo.

La investigación mantiene abiertas, entre otras, las siguientes cuestiones: qué distingue una entidad participante de su identidad o representación; si un rol es una entidad, una relación, una clasificación o una combinación de facetas; cómo intervienen el contexto y el tiempo; y cómo se representan relaciones n-arias, participación, delegación, derechos, responsabilidades y evidencia.

## Decisiones vigentes y propuestas anteriores

Las decisiones vigentes de esta etapa son metodológicas: estudiar primero el estado del arte; tratar modelos, estándares y sistemas como objetos de análisis sin privilegiar uno de antemano; mantener abierta la necesidad de una contribución conceptual nueva; y aplazar cualquier diseño o implementación para Django hasta que la evidencia y una especificación neutral a tecnología lo justifiquen. Estas decisiones delimitan el trabajo actual, pero no anticipan sus resultados.

Las propuestas de construir un modelo Party general, separar Party de User, Identity y Account, permitir roles simultáneos, incluir asignaciones, relaciones, identificaciones, contactos y direcciones, o usar Arches como proyección semántica pertenecen a etapas exploratorias previas. Se conservan para reconstruir la génesis del problema y orientar preguntas, no como requisitos ni decisiones de diseño. El registro de su procedencia y de los límites documentales está en [antecedentes de discusión](discusiones-previas.md) y en el [borrador PR-01](../incidencias/borradores/PR-01-antecedentes.md).

## Alcance temporal y tecnológico

No se establece una fecha inicial de publicación: los antecedentes históricos pueden ser necesarios para reconstruir las genealogías conceptuales. La fecha de corte de las búsquedas se fijará y registrará en el protocolo. El estudio es independiente de plataformas, lenguajes, bases de datos y marcos de desarrollo. La posible aplicación en Django se considerará solo después de formular y evaluar una especificación conceptual.

## Estado de los antecedentes

El registro interno disponible describe una transición desde el diseño preliminar de un Party Model hacia una investigación conceptual independiente de la implementación. Sin transcripciones completas, la secuencia es una reconstrucción documental provisional: no permite atribuir con precisión cada formulación ni recuperar el contexto íntegro de las recomendaciones. Por ello, solo las orientaciones metodológicas reiteradas y asentadas en los documentos vigentes rigen el trabajo actual; las especificaciones anteriores permanecen como propuestas históricas. La procedencia y los vacíos se detallan en [antecedentes de discusión](discusiones-previas.md).

## Cronología consolidada con alcance cotejado

La cronología consolidada se limita a los pasajes disponibles: cuatro pasajes de marzo–mayo, la especificación del 12 de julio y las discusiones del 11 y del 14 de noviembre. Las afirmaciones fechadas fuera de esos cotejos no pasan a integrar esta cronología firme. Cuando la síntesis retrospectiva las menciona, conservan su carácter de atribución no acreditada y no sostienen decisiones vigentes.

Las atribuciones pendientes, el material que podría resolverlas y la regla para reaperturas quedan registradas en el [inventario de atribuciones pendientes](discusiones-previas.md#inventario-pendientes). Si aparece una exportación o transcripción original, debe cotejarse antes de incorporar una atribución a la cronología.

## Cotejo parcial de julio

La especificación de implementación del 2026-07-12 permite precisar las distinciones entre parte y rol, la vigencia de las asignaciones y la prioridad histórica de los referentes. El [cotejo por afirmación](discusiones-previas.md#cotejo-julio) delimita los detalles pendientes de julio. Las conversaciones restantes de marzo–noviembre siguen pendientes en [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).

## Cotejo parcial de noviembre

El [registro por fecha y afirmación](discusiones-previas.md#cotejo-noviembre) distingue las hipótesis de la propuesta 0.5 del 11 de noviembre y el papel opcional de Arches discutido el día 14. [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4) mantiene pendientes las atribuciones restantes.

## Cotejo de marzo–mayo

La [cronología de marzo–mayo](discusiones-previas.md#cotejo-marzo-mayo) fecha las opciones de diseño y delimita qué atribuciones siguen pendientes. Se propone consolidar el registro de los pasajes disponibles. El cotejo de las discrepancias restantes continúa en [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4).
