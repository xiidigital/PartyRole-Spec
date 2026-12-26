# Cotejo de dos originales históricos recuperados: una I parcial y una E2

Seguimiento #131 y #3, base #368. Dos obras de la cohorte fija R6 en P; se recuperaron las copias exactas de lecturas anteriores por sus rutas primarias ya registradas, HTTP 200, y se comprobó íntegramente la identidad de los bytes comparando SHA-256 con las huellas históricas del [expediente #351](../consolidado-100-rutas-77-admin385-20261226/lecturas-pdf-efimeras-10.csv). Se hizo una segunda lectura independiente del texto completo, dirigida a los localizadores conceptuales, sin transferir decisiones por título, licencia o mera disponibilidad. Originales conservados privadamente, sin redistribución acreditada. No se reproducen datos de contacto ni contenido de los artículos.

## W7204132066 / SRC-0319 — I parcial

Yuyuan Feng et al., *Graph Engineering in the Era of LLM Agents: From Individual Intelligence to System Intelligence*, preprint [arXiv:2608.21156v2](https://arxiv.org/pdf/2608.21156), 26 de agosto de 2026, DOI de obra 10.48550/arxiv.2608.21156. 64 páginas, 10.191.816 bytes, SHA-256 112dd94327e7686497d7d2d7db706fa5568a489092a7a6f8b1f9cb4cd1a67271. La versión y fecha de portada preceden al corte. El segundo nombre de autor presenta variante bibliográfica en el índice, no se equipara la forma de nombre con una identidad personal verificada; la portada, título, W/DOI y versión controlan el cotejo.

- Figura 7 p.17, §4.3.1 pp.17–18: diferencia capacidad, recursos, permiso técnico y criterio de idoneidad de un agente; una aptitud no es por sí misma una asignación de rol.
- §4.3.2 pp.18–19: representación de agente, rol y tarea como nodos distintos; relaciones tipadas de asignación, delegación, supervisión, verificación y reporte; separa responsabilidad relativamente estable de reconfiguración contextual.
- §4.3.3 p.19 y §4.4.1 p.20: distingue estructura organizativa de relaciones de comunicación activadas; revisión, retroalimentación y registro de lo efectivamente ocurrido frente a la planificación.
- §5.1 p.23: el grafo estructural no garantiza semántica compartida ni causalidad; el texto es revisión de enfoques y representación conceptual técnica, no validación de una ontología jurídica.

I parcial RQ-04–RQ-06 por distinción de capacidad, permiso, rol, asignación técnica y realización/registro. No se afirma personería, autoridad legal, mandato, vigencia ni equivalencia jurídica entre agente y parte humana.

## W7133196886 / SRC-0320 — E2

Wenhan Huang et al., *Multiagent Q-Learning with Sub-Team Coordination*, NeurIPS 2022, [copia de actas](https://www.proceedings.com/content/068/068431-2134open.pdf), DOI impreso 10.52202/068431-2134, p. física 1 impresa 29427. 13 páginas, 2.329.136 bytes, SHA-256 7cb59e3ac8ba76a251129b1e8cac3896eb572c4c0d9e5e79d23167ba0dff2ddb. La portada y DOI exacto controlan la manifestación.

El resumen e introducción p. física 1 delimitan el objeto como optimización y agrupamiento computacional de agentes. El planteamiento conceptual (§3 p. física 3) distingue subequipos respecto de subtareas, pero no modela una entidad de rol, portador o acto de asignación contextual de rol transferible a E-05. La conclusión (§6 p. física 10) confirma el propósito matemático-computacional de aprendizaje coordinado y no establece un mecanismo formal de identidad, capacidad, facultad, mandato o ejercicio de roles que responda a RQ-03–RQ-06. El agrupamiento no demuestra una relación parte–rol.

E2 por objeto de estudio verificado en texto completo y falta de una estructura conceptual pertinente, no por imposibilidad de acceso ni palabra clave. No se analizan métodos de control, pruebas tácticas ni detalles operativos. P de etapa 1 se conserva para ambas obras; no se altera el protocolo ni se declara saturación.

## Salientes impresas de W7204132066

La lista principal de referencias de arXiv v2, pp. 35–62, permite enumerar 517 localizadores consecutivos [1]–[517]. Las menciones numeradas fuera de esa lista no se cuentan de nuevo. Se registra cada página inicial y, cuando se encuentran, tokens DOI (68 filas) y arXiv (227 filas), sin presumir que todos los tokens sean completos o que una referencia implique una manifestación editorial idéntica. El cotejo literal de tokens DOI y de claves de índice arXiv derivadas 10.48550/arxiv.* contra el inventario 1.969 y el catálogo de la base #368 no arrojó una correspondencia exacta; no se infiere novedad, elegibilidad ni ausencia global. Son 517 localizadores impresos, no 517 obras únicas ni citas entrantes. El verificador de salientes se reproduce con el PDF privado autorizado, sin nueva descarga y sin publicar el documento. La E2 de W7133196886 no se convierte en nodo I para recibos de citas.

## Reproducción

En el expediente, ejecutar sha256sum -c SHA256SUMS. El control verificar.py recibe --base (checkout de #368), --candidato (checkout con esta adenda) y opcional --custodia-privada (directorio con las dos copias íntegras). Verifica prefijos exactos, pertenencia a la cohorte, huellas históricas #351, cambios de decisión y localizadores. Para regenerar la enumeración impresa: python3 extraer-referencias.py --pdf /ruta/W7204132066.pdf --salida /ruta/salientes-localizadores.csv. No necesita ninguna consulta externa. Fase 1 permanece abierta.
