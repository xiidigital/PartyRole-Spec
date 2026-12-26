# Adenda: seis bibliografías de fuentes preservadas tras #357

Corte de evidencia: `463abde40ae59ced9783a63aaa9aab182c54e7c1`. Las 198 inclusiones del censo previo permanecen intactas. No se descargan nuevas fuentes externas ni se adjudican registros.

- Enumeración reproducida de cinco bibliografías completas de la manifestación usada: W3204449497 (53, pp. físicas 7–9), W4285794235 (37, pp. 12–14), W4360845889 (60, pp. 19–21), W4386998813 (45, pp. 42–46, preprint v1) y SRC-S-1037 (19, pp. 6–7).
- SRC-S-1015: se recuperan 11 entradas de la sección §9, página física 9, del PDF descriptivo SRC-0176 v1-001, pero el artefacto formal incluido es OWL v1-002. No se transfieren cifras ni se acredita bibliografía íntegra de esta evidencia formal; se clasifica como cobertura parcial.
- El extracto de Dagstuhl W2261790196 (SRC-0247) tiene ocho páginas sin sección bibliográfica. No implica que la obra carezca de referencias. Se mantiene sin evidencia enumerada.
- 225 entradas nuevas enumeradas (214 completas y 11 acotadas). De los 198 registros del corte se pasa de 58 a 63 con bibliografía completa; 24 parciales, uno solo notas y 110 sin evidencia enumerada. Acumulado: 3,327 entradas bibliográficas, 3,202 de listas completas y 125 acotadas. W3204449497 tenía una comparación parcial, sin recuento completo, por lo que se incorpora la lista completa una sola vez. Las dos versiones Engelmann no se consideran dos modelos independientes.
- Cuatro referencias bibliográficas a inclusiones existentes: Steimann 2000, Masolo et al. 2004, Boella–van der Torre 2006 (alias acreditado SRC-0172/W1577370705) y Engelmann et al. 2022 citado por su extensión de 2023. Cuatro DOI coinciden con el inventario histórico y cuatro candidatos por título quedan en seguimiento; no son inclusiones. Un DOI parcial o un título compartido por un libro y una revisión, un editorial y una reimpresión, no acredita identidad.
- El archivo enumerado contiene solo identificación, ordinal, página, etiqueta de la entrada y DOI literales extraídos; no reproduce secciones de las obras. El expediente está anclado a hashes SHA-256 y Git blob de siete PDF versionados. Los DOI detectados se mantienen literales y pueden ser fragmentarios por la extracción; solo los cuatro exactos al inventario se registran como candidatos. No se equipara el listado bibliográfico a una cita comprobada en el cuerpo, a una nueva obra o a elegibilidad.
- No hay cambio de decisiones científicas, universo fijo ni recibos de citas entrantes. Se preserva el censo de 198 como corte histórico y se separa cualquier inclusión posterior.

## Reproducción

Con Python 3 y Poppler (`pdftotext`), en un checkout que conserve los archivos anclados del corte, ejecutar `python enumerar.py RAIZ_REPOSITORIO --salida DIRECTORIO_TEMPORAL`. El programa verifica siete blobs PDF, censo #357 e inventario congelado, continuidad de ordinales y controles positivos/negativos. Comparar las salidas CSV/JSON con las incluidas; las rutas de origen constan en `fuentes.json`. Los PDF ya están versionados; no se duplican ni se publican binarios.

Seguimiento: [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
