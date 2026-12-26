# Cotejo de 174 antecedentes documentales del saldo histórico

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76); corte de fuentes [#379](https://github.com/xiidigital/PartyRole-Spec/commit/461694152a123956d0a2bfbfc24cbfffd2e417a0), saldo conciliado [#378](https://github.com/xiidigital/PartyRole-Spec/pull/378). Los tres bloques son disjuntos por identidad exacta y forman 174 de las 1.653 claves pendientes. Se revisan antecedentes ya archivados, no se repiten dictámenes con iguales evidencias, no se consultan proveedores y no se convierte ningún antecedente en un nuevo dictamen.

## Actas preexistentes (137)

De las 151 claves iniciales con acción LOCALIZAR_ACTA_PREEXISTENTE_SIN_RECONSULTA, 14 ya enlazan a decisiones definitivas de piloto al corte #376, como documenta la conciliación #378. Las 137 restantes aparecen en acta como P (123 P_conservada, 14 retener_a_P); la cola tiene 135 P_COTEJO_DE_MECANISMO y dos D_INSUFICIENCIA_PENDIENTE (SRC-026 y SRC-S-1030). Estos dos códigos de cola no constituyen exclusiones ni alteran el acta. La matriz histórica conserva 149 apariciones de 137 identidades, todas PROPUESTA_NO_FINAL: 134 P_REEVALUADO_TITULO, 12 P_SIGUE_PENDIENTE, 3 D_PENDIENTE_TEXTO. La revisión posterior de nueve identidades mantiene P. No se identificó un pasaje sustantivo nuevo sin cotejar en esos registros. El cruce no es una nueva lectura íntegra.

## Resúmenes archivados (24)

El bloque LOCALIZAR_RESUMEN_ARCHIVADO_SIN_RECONSULTA tiene 20 claves SRC/SRC-S con campo archivado (18 OpenAlex, 2 Crossref) y 4 W con resumen en consultas dirigidas previas. Los 24 conservan P; 23 campos son sustantivos y uno es descripción breve no sustantiva (SRC-117). La completitud editorial no está demostrada. Las huellas identifican el campo de resumen, no un PDF; no se reproducen los abstracts. No se identifica evidencia nueva suficiente para I, E1 o E2.

## Custodia histórica (13)

Los 13 W marcados VERIFICAR_CUSTODIA_LEGITIMA_PREEXISTENTE_NO_REPETIR constan como PDF_PRIVADO_VERIFICADO y P_CONSERVADA en la matriz de 171 antecedentes. El manifiesto histórico indicaba ola/línea, pero la tabla pública no contiene SHA de PDF, tamaño o identificador de copia: `sha256_resumen_no_pdf` conserva exclusivamente la huella del resumen. En esta pasada se cotejaron dos índices privados y nombres/metadatos de diez paquetes de PartyRole ya presentes en la colección autorizada, sin asociación exacta a estos 13 W; no se abrió contenido operativo ni se descargó de proveedores. El entorno de trabajo histórico no inició por falta de espacio. Por tanto **no se acredita hoy disponibilidad de bytes de ninguno de los 13**, ni se infiere que se hayan perdido o que su recuperación sea imposible. Localizar las copias preexistentes si vuelven a ser accesibles; no repetir rutas, no redistribuir originales restringidos ni modificar P sin nueva evidencia legítima.

## Replicación

Las tres tablas recogen claves, ordinales, estados y huellas de resumen cuando corresponde, sin pasajes, abstracts ni originales. El número de registro cuenta la cabecera como 1 incluso si un campo CSV incluye saltos de línea. `manifest.json` fija los nueve blobs fuente. Ejecutar `python3 registro-investigacion/replicacion/fase-1-roles/e05-cotejo-174-antecedentes-20261226/verificar.py` desde la raíz del repositorio: comprueba las huellas y reproduce exactamente las tres tablas; la verificación de custodia histórica no sustituye la verificación actual de PDF privados.

Nuevos dictámenes: **0**. Permanecen 693/2.346 decisiones definitivas, 1.653 pendientes, 220 I globales y 182/220 recibos terminales; censo histórico 178/198. No se declara saturación ni cierre de Fase 1.
