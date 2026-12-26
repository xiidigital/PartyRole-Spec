# Auditoría de las doce A activas del piloto

## Alcance y corte

Esta auditoría reconcilia las doce filas con A en la segunda etapa del piloto base, main f2e7396f408e0b21a9d317415b1c2c944e007bcf. No hace consultas, descargas ni reintentos. Contrasta el CSV actual, el cierre histórico de fase 0, los expedientes ya versionados y los comentarios existentes de #79 y #131.

El corte base tiene 727 filas, 675 decisiones definitivas de 2.346, 1.671 pendientes, 197 inclusiones de segunda etapa y 12 A. Todas las doce conservan P en etapa 1. La conciliación encuentra una sola transición justificable: W4405285128 pasa de P/A a P/I parcial. Las otras once permanecen P/A.

## W4405285128 · Trubina (2023)

El antecedente del piloto de fase 0 ya registra P/I por una lectura dirigida de las páginas 112–114. El estado A posterior del instrumento se apoyaba en que el PDF editorial no se había recuperado en el pase inicial. El comentario de #79 documenta después la copia aportada, la correspondencia con la edición editorial y una segunda verificación de las páginas 112–114.

En esta auditoría se cotejó de nuevo la copia privada exacta, completa y de 13 páginas, con la edición editorial de *The Digital Scholar: Philosopher's Lab* 6(3), páginas impresas 105–117, DOI 10.32326/2618-9267-2023-6-3-105-117. En las páginas 112–114, el texto presenta los modos de existencia como proyecciones de un todo y describe la ciudad como contexto que abre posibilidades de elección de roles sociales y de autoidentificación.

Esto aporta un contraste conceptual parcial sobre contexto, potencialidad y elección de roles. El texto no formaliza una asignación concreta, una autoridad de nombramiento ni el ejercicio actual de un rol. Por ello se conserva P en etapa 1 y se registra I parcial en etapa 2; no se asigna E1 ni E2.

La copia se mantiene para lectura privada de investigación. La ficha pública no declara licencia abierta de redistribución; el PDF, su ubicación privada y sus huellas no se incorporan al repositorio.

## Las otras once filas

| Identidad | Obra y DOI | Evidencia ya archivada | Disposición |
|---|---|---|---|
| W2013175759 | Fales (1977), DOI 10.1177/004839317700700202 | El expediente de #78 registra que no hubo resumen ni texto leído. | A; sin base para decisión científica. |
| W2198544034 | Natanson (1966), DOI 10.1007/978-3-642-85978-6_18 | Vista previa editorial de pp. 255–256; el resto del capítulo no está cotejado. | A; la vista previa no resuelve la lectura. |
| W4417469616 | Capítulo CAiSE, DOI 10.1007/978-3-032-28117-3_20 | El preprint relacionado no sustituye la edición editorial que requiere cotejo. | A; la manifestación objetivo sigue pendiente. |
| W86882898 | *Modeling and Programming with Roles: Introducing JavaStage*, DOI 10.3233/978-1-61499-125-0-124 | El registro IPCB y los metadatos no dan acceso al cuerpo exacto. | A; no se decide por metadatos. |
| W2012264922 | *A Context-Role Based Modeling Framework for Engineering Adaptive Software Systems*, DOI 10.1109/APSEC.2014.25 | La bibliografía de un tercero identifica la obra, sin pasajes del texto. | A; falta cotejo del artículo exacto. |
| W2100180274 | *Refactoring to role objects*, DOI 10.1145/1985793.1985854 | Hay un manuscrito de proyecto, pero no se acreditó que sea la edición objetivo. | A; no se sustituye la versión. |
| W2117520906 | *Applying Adaptive Role-Based Model to Self-Adaptive System Constructing Problems: A Case Study*, DOI 10.1109/EASE.2011.12 | La bibliografía identifica la obra; no se encontraron pasajes del artículo. | A; no se infiere su contenido. |
| W2162152221 | *Using roles to model crosscutting concerns*, DOI 10.1145/2451436.2451449 | La publicación de 2012 de título parecido no es la edición identificada de 2013. | A; la manifestación exacta no está cotejada. |
| W10714571 | *Using Roles as Units of Composition*, DOI 10.1007/978-3-642-45422-6_2 | Solo constan resumen y referencias; el cuerpo de las páginas 16–32 no está cotejado. | A; genealogía y resumen no reemplazan el texto. |
| W1584612305 | *Generic Roles: Reducing Code Replication*, DOI 10.34626/wjy7-xn06 | El registro y la defensa de la tesis están identificados; el cuerpo no está disponible en los artefactos revisados. | A; no se adjudica por el título. |
| W3206217478 | *Consolidating Economic Exchange Ontologies for Corporate Reporting Standard Setting*, DOI 10.1007/978-3-030-89022-3_25 | Hay ficha y una genealogía hacia una publicación de 2023 distinta; no hay cotejo del texto de 2021. | A; no se transfiere evidencia entre ediciones. |

Los localizadores históricos individuales están en el CSV de auditoría que acompaña este informe y en los expedientes enlazados allí. A significa acceso pendiente para la manifestación y pregunta delimitadas; no significa exclusión, inexistencia del documento ni cierre de toda vía.

## Efecto propuesto

El piloto conserva sus 727 filas; el catálogo bibliográfico suma el registro SRC-0313 para la obra ya presente en el piloto. Si esta propuesta pasa revisión e integración, el saldo de selección cambia de 675/2.346 a 676/2.346 definitivas y de 1.671 a 1.670 pendientes. Las inclusiones de etapa 2 pasan de 197 a 198 y las A de 12 a 11. Las once restantes no cambian.

El corte de recibos de la base es 178/197. No existe una fila terminal propia de W4405285128 en los artefactos de recibos versionados. Si la decisión se integra sin una conciliación posterior, el denominador de inclusiones sería 198 y el numerador seguiría en 178; esto deja una fila sin recibo terminal registrado, no demuestra cero citas.

La fase 1 continúa abierta. No se modifican el cierre histórico de fase 0, la etapa 1 de ninguna fila, ni los estados científicos de las otras once A.

## Reproducción

Desde la raíz del repositorio, ejecutar:

    python3 registro-investigacion/replicacion/fase-1-roles/auditoria-12-a-activas-20261226/verificar.py

El verificador compara el piloto y catálogo con la base fijada, comprueba que W4405285128 sea la única fila modificada, verifica las once A restantes y el antecedente histórico P/I, y ejecuta controles negativos de promoción, reversión y omisión. La prueba no abre ni copia el original privado.
