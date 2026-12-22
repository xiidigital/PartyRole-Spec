# Selección R4-D — contraste y actualización formal

22-12-2026, Ciudad de México. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#242](https://github.com/xiidigital/PartyRole-Spec/pull/242) · [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7956622016).

Sobre `3e1fbc91048a1f6a9b46e561f8b97c43aa4fff80`, cotejé las 47 identidades con los expedientes versionados y los cuatro dictámenes de #131, sin consultas bibliográficas nuevas ni relectura externa. Preservo el corte de 29 E1, 1 D, 1 E2 y 5 I propuestas; ajusto W2740307432 de E1 propuesta a P sin dictamen definitivo porque la vinculación entre plazas de servicio, precondiciones y trazas derivadas es un comparador técnico plausible. No atribuyo ejecución real ni mandato. W7222850024 remite a L184, no L185; su exclusión temática no demuestra elegibilidad temporal. W4405775388 remite además a [cola R4 L87](https://github.com/xiidigital/PartyRole-Spec/blob/3e1fbc91048a1f6a9b46e561f8b97c43aa4fff80/registro-investigacion/replicacion/fase-1-roles/cola-r4-cotejada-20261220.csv#L87), cotejo PSD2; la L41 es un índice. Las cinco I nuevas se incorporan como comparadores, con límites en `piloto.csv`; Helena@Work y ASWEC 2014 no son corroboraciones independientes. W4390048758 conserva reserva de versión (preprint, no cotejo editorial íntegro). W4401023541 conserva DOI separado como resumen derivado E2, no duplicado exacto.

~~~mermaid
flowchart LR
 R["47 D históricas"] --> A["6 A sin resolver"]
 R --> O["5 I en main"]
 R --> N["36 filas nuevas"]
 N --> I["5 I de contraste"]
 N --> E["28 E1 + 1 E2"]
 N --> D["1 D"]
 N --> P["1 P pendiente"]
~~~

## Reproducción

El [verificador](verificar-adjudicacion-r4-d-20261222.mjs) lee el piloto histórico fijado, la nueva base y el piloto actual; comprueba pertenencia exacta de ID y referencia de evidencia (la relación con el resumen IJCAI se prueba por excepción explícita), conservación de cada fila, decisiones por ID y duplicado. Las entradas son los CSV versionados, el expediente fijado y sus localizadores. Ejecuté el **mismo núcleo JavaScript** del verificador sobre los contenidos obtenidos por GitHub de los commits fijados, dos veces; no ejecuté un checkout Node ni certifico esa parte del entorno. Reproducción del entorno Git/Node:

~~~sh
node registro-investigacion/replicacion/fase-1-roles/verificar-adjudicacion-r4-d-20261222.mjs
~~~

Salida del núcleo comprobada:

~~~json
{"historico":{"I_PROPUESTA":5,"E1":29,"A":6,"I_MAIN":5,"E2":1,"D":1},"formal":{"filas_previas":72,"filas_totales":108,"I":56,"counts":{"I":5,"E1":28,"P":1,"E2":1,"D":1}},"repeticion":true,"negativos":{"id":true,"linea":true,"decision":true,"perdida":true,"historial":true}}
~~~

El negativo de localizador cambia ambas matrices a L185 donde se menciona la obra equivocada; se rechaza por identidad de la primera celda. Otros negativos prueban sustitución de ID, cambio de decisión P, pérdida de fila e historia alterada. Los seis A y las cinco I ya registradas no se añaden. El saldo de 108 filas y 56 I corresponde a la rama propuesta: no es una ronda de citas ni cierre de fase. Las cinco nuevas I necesitan sus propios recibos entrantes y referencias; W2740307432 sigue P. No se desplaza el corte E-05.

## Adenda · enlace exacto de la selección formal

El cotejo de revisión detectó que el primer verificador comprobaba la presencia de un comentario y un localizador, pero no su identidad en la fila formal. El guardia ahora exige el comentario exacto de #131 y el localizador de la matriz por ID, con ambos localizadores para PSD2 (L41 y L87). Tres negativos adicionales modifican únicamente la fila del piloto (W722 L184→L185; W722 comentario de otro bloque; PSD2 L87→L88); las matrices de entrada siguen intactas. No se alteran decisiones ni datos. Resultado del núcleo:

~~~json
{"historico":{"I_PROPUESTA":5,"E1":29,"A":6,"I_MAIN":5,"E2":1,"D":1},"formal":{"filas_previas":72,"filas_totales":108,"I":56,"counts":{"I":5,"E1":28,"P":1,"E2":1,"D":1}},"repeticion":true,"negativos":{"id":true,"linea":true,"decision":true,"localizador_formal":true,"comentario_formal":true,"psd2_formal":true,"perdida":true,"historial":true}}
~~~
