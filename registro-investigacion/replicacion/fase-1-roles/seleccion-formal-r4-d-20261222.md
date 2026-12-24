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

## Adenda · dictamen final WOA y control de precondición posterior

El [dictamen complementario #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7956948925) resuelve la P descrita en las secciones anteriores, sin nueva consulta. El [expediente WOA L213](https://github.com/xiidigital/PartyRole-Spec/blob/a7fdf6257aa3410bf8c3217aab93740993736a50/registro-investigacion/replicacion/fase-1-roles/conciliacion-dudosos-r4-20261220.md#L213) recoge §II.B–C ej.2 y §III def.1/ej.4, pp. 28–36: una vinculación de servicio compatible de manera local no garantiza la precondición posterior de la interacción. [L210](https://github.com/xiidigital/PartyRole-Spec/blob/a7fdf6257aa3410bf8c3217aab93740993736a50/registro-investigacion/replicacion/fase-1-roles/conciliacion-dudosos-r4-20261220.md#L210) distingue en Helena tipo admisible, instancia adoptada y conducta; WOA añade la dependencia relacional posterior del funcionamiento de la interacción. [L215](https://github.com/xiidigital/PartyRole-Spec/blob/a7fdf6257aa3410bf8c3217aab93740993736a50/registro-investigacion/replicacion/fase-1-roles/conciliacion-dudosos-r4-20261220.md#L215) anticipó el control. Se incorpora W2740307432 como I de contraste técnico para RQ-04/05/06/08, no como modelo de identidad de unidad, autoridad, ni ejercicio observado. Las aristas históricas R2/R4 no fueron corroboradas por el texto o bibliografía de WOA; EUMAS es edición distinta. No se modifica la matriz de propuestas históricas ni el instrumento anterior a este corte.

### Prueba sintética de transferencia

~~~mermaid
flowchart LR
 A[Tipo y plaza] --> B{Compatible local}
 B -->|Sí| C{Precondición posterior}
 B -->|No| D[No aplicable]
 C -->|Sí| E[Traza derivada compatible]
 C -->|No| F[Traza incompatible]
 E -. No acredita .-> G[Ejercicio o autoridad]
~~~

El [script](verificar-woa-compatibilidad-contextual-20261222.mjs) y la [salida íntegra](resultado-woa-compatibilidad-contextual-20261222.json) definen una plaza `review/C1` y tres candidatos. P1 satisface tipo y salida validada; P2 satisface tipo local pero no la precondición posterior; P3 no es compatible y la precondición no aplica (null). Los dos últimos campos, ejercicio y autoridad acreditados, son falsos para todos. Este control es una transferencia sintética del mecanismo, no una reproducción literal de los ejemplos del artículo, ni prueba de que se haya realizado una acción.

~~~sh
node registro-investigacion/replicacion/fase-1-roles/verificar-woa-compatibilidad-contextual-20261222.mjs
node registro-investigacion/replicacion/fase-1-roles/verificar-adjudicacion-r4-d-20261222.mjs
~~~

Salida del núcleo del ejemplo sintético: `[[true,true,true,false,false],[true,false,false,false,false],[false,null,false,false,false]]`. Resultado del núcleo del verificador integral, con nueve negativos y dos ejecuciones idénticas sobre entradas archivadas y la selección propuesta:

~~~json
{"historico":{"I_PROPUESTA":5,"E1":29,"A":6,"I_MAIN":5,"E2":1,"D":1},"formal":{"filas_previas":72,"filas_totales":108,"I":57,"counts":{"I":6,"E1":28,"E2":1,"D":1}},"repeticion":true,"negativos":{"id":true,"linea":true,"decision":true,"localizador_formal":true,"comentario_formal":true,"psd2_formal":true,"comentario_woa":true,"perdida":true,"historial":true}}
~~~

Se preservan 72 filas anteriores y las 36 nuevas quedan en 6 I, 28 E1, 1 E2 y 1 D. Total propuesto 108 filas y 57 I. El saldo histórico del expediente se conserva (29 E1 propuestas, 5 I propuestas), sin convertir la P anterior en un dato histórico diferente. Las seis I nuevas necesitan rastreo conforme E-05. El núcleo JavaScript y la prueba sintética se ejecutaron en el mismo intérprete alojado; la ejecución del wrapper Git/Node con este nuevo head queda para la sesión de nube con acceso vigente. No se reintentó el acceso de red cancelado. No se amplió el corpus de candidatos ni se declara cierre de fase 1.
