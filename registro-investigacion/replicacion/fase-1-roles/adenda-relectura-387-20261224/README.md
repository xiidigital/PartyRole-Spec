# E-05 · Relectura de 387 identidades en tres grupos

Cohorte congelada: main `70e2433fe151035ccb880a4fec028c3eb882cd8d`; incorporación propuesta sobre `37c9d0a95c22cd087fa56863e5180444337857ea` (#292).

| Grupo | Identidades conciliadas | Examen sustantivo | Limitadas/retiradas | E1 propuesta | P conservada |
|---|---:|---:|---:|---:|---:|
| 1 | 129 | 112 | 17 | 1 | 128 |
| 2 | 129 | 124 | 5 | 0 | 129 |
| 3 | 129 | 129 | 0 | 0 | 129 |
| **Total** | **387** | **365** | **22** | **1** | **386** |

Las 130 claves asignadas a Muse (grupo 4) no pertenecen al expediente, no se cuentan como revisadas ni se incorporan al piloto. Ninguna consulta nueva a proveedor o editor. En tres retiradas explícitas no se examina el contenido; la identidad y el ordinal del raw se vinculan mediante metadata archivada. Tres fichas del grupo 2 no aportan resumen conceptual. Las reservas temáticas del grupo 1 no se examinan operativamente. Se conserva P sin atribuir negativa ni exclusión.

Se cotejaron los 18 blobs versionados que contienen las 387 identidades; la identidad W/DOI, el ordinal, las huellas registradas y la P previa se contrastaron con la matriz semántica de campaña. Se reconstruyeron resúmenes asignables sin republicarlos; en W113276989 la lectura de CSV por el conector normalizó CRLF a LF, sin diferencia de contenido; la huella histórica se mantiene y no se afirma igualdad binaria del transporte. La matriz no contiene texto íntegro de abstracts. Las referencias a matrices precedentes preservan la P y no implican nueva revisión de texto íntegro.

**Única E1 ratificada:** SRC-S-1129 (identidad histórica canónica), W2610312603, DOI 10.4018/ijirr.2017070104, raw DOI-LIST-03, ordinal 18. El resumen describe extracción de roles semánticos de sustantivos en oraciones y fusión de conceptos/relaciones documentales para construir una ontología automáticamente; la evaluación mide la captura de información. Es objeto, método y resultado lingüístico/documental afirmativamente delimitados, no exclusión por mero silencio, dominio, o idioma. La ontología puede contener actores, pero la contribución declarada estudia papeles gramaticales. La revisión independiente ratificó E1. No se promueve ninguna otra fila.

Proyección al integrar: 575 filas (574 intactas y una E1 añadida), 562 decisiones definitivas globales, 558 históricas y 1788 pendientes de 2346, con 122 I y 217 fuentes inalteradas. No se cambia el denominador ni se da por cerrada la fase.

## Reproducción sin red

Ejecute `python verificar.py` desde esta carpeta. Valida tres grupos exactos y disjuntos, saldos, única E1 canónica, P previas, prefijo de piloto intacto y los tres prefijos de seguimiento. El verificador comprueba también la existencia física de los 12 archivos de antecedentes, sus blobs y los 405 localizadores por identidad exacta, distingue ordinal lógico de línea física y preserva su P. La corrección de revisión ajustó 34 rutas de matriz-131-1.csv sin cambiar sus blobs ni decisiones. Las mutaciones negativas se recogen en `resultado-verificacion.json`. Las matrices sólo contienen identificadores, localizadores, huellas y razones resumidas; no hay cuerpos originales, datos personales ni abstracts completos.
