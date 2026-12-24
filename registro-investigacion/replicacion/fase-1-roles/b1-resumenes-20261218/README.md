# Cotejo de las ocho prioridades B1 por resumen

**Estado de esta revisión:** evaluación acotada de resúmenes y metadatos editoriales/institucionales. No se leyó ningún artículo completo en este bloque, no se reprodujeron obras, y no se tomó una decisión de inclusión formal. La falta de acceso al texto completo se registra como pendiente de lectura, no como exclusión.

Este paquete documenta las ocho obras ya marcadas como P provisional con apoyo de resumen en la primera tanda de 30. Se verificó la identidad de cada registro mediante OpenAlex ID y DOI/título/autores contra la fuente editorial o institucional exacta. Las afirmaciones de contenido se limitan al resumen o a un fragmento introductorio visible en la página fuente; los términos de versión se anotan tal como los describe el registro. No se infiere una asignación real, autoridad o ejercicio a partir de un modelo o ejemplo.

## Hallazgos por obra

| ID / obra | Versión y localizador revisado | Qué sustenta el resumen | Qué no demuestra | Próxima lectura requerida |
|---|---|---|---|---|
| `W2130485792` · Guizzardi et al. | CAiSE 2004, LNCS 3084, pp. 112–126; [Springer](https://link.springer.com/chapter/10.1007/978-3-540-25975-6_10), resumen | Perfil UML fundamentado en UFO/GOL y patrón de modelado de roles. | Identidad del portador, asignación concreta, contexto suficiente, vigencia, autoridad o acto. | Patrón y restricciones del perfil. El registro institucional de Twente localiza una versión camera-ready, pero el archivo no se abrió por el visor y no se reintentó. |
| `W3161906559` · Guizzardi et al. | *Data & Knowledge Engineering* 134 (2021), artículo 101891; [Elsevier](https://www.sciencedirect.com/science/article/abs/pii/S0169023X21000185), resumen y fragmento introductorio mostrado | Teoría formal de tipos de endurantes, incluidos `kind`, `role`, `phase` y `mixin`; restricciones y soporte OWL. | El resumen no acredita una asignación de party, acto observado, vigencia ni autoridad. | Axiomas de role/phase, condiciones de identidad y mapeo OWL; el artículo completo no se leyó. |
| `W2057020862` · Kühn et al. | SLE 2015, pp. 113–124; [TU Dresden Qucosa](https://tud.qucosa.de/en/landing-page/https%3A%2F%2Ftud.qucosa.de%2Fapi%2Fqucosa%253A75116%2Fmets/), resumen y metadatos de versión | Modelo formal que combina roles relacionales y dependientes del contexto, con un ejemplo de modelado. | No queda determinada la identidad del portador, una asignación real, temporalidad, autoridad o ejercicio. | Modelo, condiciones del relator y ejemplo. Qucosa etiqueta el archivo como versión aceptada/postprint/author version; el archivo no fue accesible por el visor y no se verificó licencia de redistribución. |
| `W1803729400` · Guizzardi | SELMAS 2005; capítulo publicado en 2006, volumen 3914, pp. 143–160; [Springer](https://link.springer.com/chapter/10.1007/11738817_9), resumen | Contrasta dos nociones de rol de agente desde UFO y una solución de modelado al problema de conteo. | No permite recuperar solución detallada, asignación organizativa, vigencia, acto o autoridad. | Definiciones rivales y criterio de conteo; el texto completo no aparece en el acceso editorial consultado. |
| `W1994210842` · Bögel et al. | *Business Process Management Journal* 20(4) (2014), pp. 598–614; [Emerald](https://www.emerald.com/bpmj/article-abstract/20/4/598/273225/A-role-model-based-approach-for-modelling), resumen | Enfoque propuesto de procesos colaborativos basado en modelos de roles y tipo dinámico. El resumen dice que el prototipo aún no había sido probado. | No es evidencia de operación observada, ni demuestra asignación real, vigencia, autoridad o identidad de participante. | Relación entre modelo de roles, procesos y participantes; texto completo pendiente. |
| `W1577370705` · Boella y van der Torre | DALT 2006, LNCS/LNAI 4327, pp. 78–88; [Springer](https://link.springer.com/chapter/10.1007/11961536_6), resumen editorial, metadatos y tabla de contenidos | El resumen propone una ontología fundacional de organización y rol, con axiomas, estructura organizativa y dependencia relacional entre rol y organización descrita. | No acredita asignación de una party real, vigencia, autoridad jurídica ni ejecución. El texto completo no se leyó. | La lectura más detallada ya tiene seguimiento en [#133](https://github.com/xiidigital/PartyRole-Spec/issues/133); este paquete registra el nivel de resumen sin duplicar esa investigación. |
| `W2171475148` · Yusuke Fukazawa, Takefumi Naganuma, Kunihiro Fujii y Shoji Kurakake (2006) | ISWC 2006, LNCS 4273, pp. 806–819; [Springer](https://link.springer.com/chapter/10.1007/11926078_58), resumen | Ontología de roles de servicio que relaciona conceptos de rol y tareas; el rol actual del usuario y su historial se usan para generar listas de tareas/servicios. | No se demuestra identidad jurídica de party, asignación persistente, autoridad, acto externo ni vigencia. | Construcción de la ontología y procedencia del rol actual/historial; texto completo pendiente. |
| `W2121939662` · Loebe | *Applied Ontology* 2(2) (2007), pp. 127–158; [SAGE/IOS Press](https://sage.cnpereading.com/doi/10.3233/APO-2007-031), resumen consultado previamente | Marco teórico que distingue roles abstractos y sociales, role-players y contextos. El ejemplo de paciente en hospital contextualiza el marco. | El ejemplo no prueba una asignación empresarial ni acto real; no acredita autoridad o vigencia. | Definiciones y argumentos del artículo completo. La página indica acceso restringido y una visita posterior presentó una pantalla anti-bot; no se reintentó. |

## Síntesis provisional

Los resúmenes justifican mantener las ocho como P provisionales para evaluación posterior. Apuntan a mecanismos distintos: tipificación e individuación conceptual; combinación de roles relacionales y contextuales; roles vinculados a descripciones organizativas; y vínculo entre rol, tarea y proceso. Esa diversidad puede orientar la lectura, pero los resúmenes no permiten comparar las formalizaciones en detalle ni concluir que alguna sustente el núcleo de parties y roles.

En particular, una relación rol–organización descrita en una ontología no equivale por sí misma a asignación vigente ni a facultad jurídica; un rol en un sistema o proceso tampoco prueba que una parte lo tenga asignado en un intervalo; y un ejemplo de modelado no es un registro de ejercicio observado. La categoría de Loebe incluye «social roles» en un marco teórico; el término por sí solo no autoriza exclusión ni inclusión. El DOI de Boella tiene seguimiento individual en #133; aquí solo se añade su localización editorial exacta y no se reproduce aquel análisis. Todas las ocho filas conservan `formal_inclusion = not_decided`.

## Reproducción

Desde este directorio:

```sh
python3 verify.py
sha256sum -c SHA256SUMS
```

El verificador confirma ocho IDs/DOIs únicos, localizador, versión, evidencia, nivel de acceso, límites por dimensión, estado formal no decidido y ausencia de rutas privadas o archivos fuente. No vuelve a consultar servicios, no comprueba contenido de los textos completos y no convierte la revisión de resúmenes en selección formal.

## Límites del paquete

No contiene PDF, HTML editorial, copias de autor, texto sustancial ni datos de acceso. Se publica solo la elaboración propia necesaria para registrar lo leído y lo que queda pendiente. No cambia E-05, E-06 o E-08 ni los estados de selección. Boella se deja ligado al seguimiento ya existente #133. Las otras siete obras no tenían un issue individual por DOI al comprobar GitHub; la continuidad del bloque se mantiene bajo el issue existente [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
