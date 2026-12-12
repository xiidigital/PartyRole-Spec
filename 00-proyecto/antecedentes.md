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

## Alcance temporal y tecnológico

No se establece una fecha inicial de publicación: los antecedentes históricos pueden ser necesarios para reconstruir las genealogías conceptuales. La fecha de corte de las búsquedas se fijará y registrará en el protocolo. El estudio es independiente de plataformas, lenguajes, bases de datos y marcos de desarrollo. La posible aplicación en Django se considerará solo después de formular y evaluar una especificación conceptual.

## Estado de los antecedentes

Las conversaciones previas muestran una transición desde el diseño preliminar de un Party Model hacia una investigación conceptual independiente de la implementación. El investigador cuestionó las recomendaciones inconsistentes entre estándares y sistemas, y pidió reconstruir primero el problema y sus fundamentos. Por eso, las propuestas anteriores se conservan como antecedentes sujetos a revisión y no como requisitos del resultado. La secuencia y procedencia disponibles se describen en [discusiones previas](discusiones-previas.md).
