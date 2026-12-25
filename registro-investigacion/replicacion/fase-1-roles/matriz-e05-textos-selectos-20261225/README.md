# E-05 · Textos MATRIZ cotejados · 25-12-2026

## Alcance y resultado

Propuesta publicada en el PR [#320](https://github.com/xiidigital/PartyRole-Spec/pull/320), basada en `main` `a1e7ae4f94fc139b605d1b86a6ec943f500ceb05` y en revisión. El expediente trata un subconjunto de ocho identidades ya capturadas de la cohorte histórica MATRIZ. En la base exacta, el saldo vigente de esa categoría es 883; el corte anterior de 886 fue sustituido por la conciliación de `saldo322-recepcion-limitada-20261225/saldo-historico-1749.csv`. No vuelve a cribar el saldo ni amplía el corpus. Excluye del reclamo los siete IDs reservados en #315: W3121834766, W3148151105, W4416739505, W1867825113, SRC-S-0123, W7235365858 y SRC-137.

Las lecturas exactas y las segundas lecturas sustentan cuatro propuestas I y una E2. Las otras tres filas quedan P y no se agregan al piloto:

| Identidad | Propuesta | Aporte o impedimento |
|---|---|---|
| W4386998813 | I | GoOrg formaliza estructura organizativa, posiciones, metas y vínculo agente–posición; no es una teoría general de roles ni prueba identidad persistente. |
| W4360845889 | I | RV4JaCa formaliza eventos de interacción con remitente/destinatario y restricciones de secuencia; comparador de participación temporal, no de asignación o autoridad. |
| W4285794235 | I | Versión de conferencia del mismo linaje RV4JaCa; conserva un mecanismo de interacción inspeccionable. El artículo de 2023 se declara extendido y mejorado; se registran dos identidades, pero una sola línea de trabajo. |
| W2737869184 | I | Normas grupales distinguen grupo, destinatario, actor, representante y responsable; team plans descomponen normas y enlazan responsabilidades por norma. No acredita identidad persistente de parte ni autoridad jurídica general. |
| W2891869745 | E2 | El texto completo trata retos de modelado industrial, roles cambiantes y holarquías, pero declara que no propone soluciones ni un método propio. No presenta mecanismo inspeccionable de identidad, ocupación/reasignación de rol o autoridad para E-05. |
| W2884545890 | P | La ruta institucional exacta respondió HTTP 503. No reintentar; no se infiere exclusión. |
| W2896838659 | P | La ruta institucional exacta respondió HTTP 503. No reintentar; no se infiere exclusión. |
| W4391591831 | P | Se conserva la versión arXiv v1 ya cotejada. El texto trata razonamiento contextual; el mecanismo de relaciones organizativas queda como trabajo futuro, por lo que esta pasada no cambia su estado. |

Las decisiones nuevas se registran con etapa 1 P y etapa 2 I/E2 en `registro-investigacion/piloto.csv`. Las cuatro fuentes incluidas reciben SRC-0257 a SRC-0260. E2 no recibe un SRC de inclusión.

## Evidencia y derechos

Se conservan en `ref/pub/pdf/` cuatro archivos con licencia explícita de redistribución: ResearchSquare CC BY 4.0, MDPI CC BY 4.0, EPTCS CC BY 4.0 y W2891869745 CC BY 3.0. El PDF de W2891869745 se conserva como evidencia de la propuesta E2; no recibe SRC ni cuenta como inclusión científica. Las atribuciones, edición, DOI, huellas y pasajes están en `decisiones.csv` y el manifiesto.

La tesis de Nottingham de W2737869184 se consultó desde su ruta institucional exacta. El PDF no muestra una licencia explícita de reutilización; por eso la copia queda en custodia privada de investigación y no se añade al repositorio. Se publica solo referencia, hash, fecha de acceso y localizadores. La copia editorial exacta de W2891869745 se archiva en `ref/pub/pdf/`: el PDF declara licencia Creative Commons Attribution 3.0 y se conserva como evidencia pública de una propuesta E2, sin asignar SRC ni convertirla en inclusión científica. Los dos errores 503 se conservan como estado de acceso, no como decisión científica.

No se publican cookies, URL firmadas, rutas absolutas de custodia privada ni copias sin permiso expreso. No se afirma equivalencia entre versiones de preprint y publicaciones posteriores.

## Conciliación

Antes del delta: 650 filas de piloto, 241 fuentes, 637 decisiones definitivas globales (148 I, 473 E1, 13 E2 y 3 D), 13 A separadas; 597/2.346 definitivas históricas y 1.749 pendientes. El delta agrega cinco decisiones históricas: cuatro I y una E2. Proyección después de integrar: 655 filas, 245 fuentes, 642 definitivas globales (152 I, 473 E1, 14 E2 y 3 D), 13 A separadas; 602/2.346 definitivas históricas y 1.744 pendientes. La cohorte MATRIZ pasa de 883 a 878 pendientes; el saldo de 883 se verifica por ID en el inventario `saldo322-recepcion-limitada-20261225/saldo-historico-1749.csv`. Este corte no declara saturación ni cierre de fase.

Las 379, 517 u otras cifras de pilotos de trabajos anteriores no sustituyen el prefijo actualmente integrado: este paquete verifica las 650 filas y 241 fuentes de su base exacta. Los archivos fuente previos deben permanecer byte por byte como prefijo.

## Reproducibilidad

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/matriz-e05-textos-selectos-20261225/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/matriz-e05-textos-selectos-20261225/SHA256SUMS
```

El verificador comprueba las huellas del saldo congelado, las ocho identidades dentro de MATRIZ, prefijos de `piloto.csv` y `fuentes.csv`, cinco filas añadidas exactas, los cuatro enlaces SRC/DOI, ausencia de duplicados, las cuatro copias CC BY, la omisión deliberada de la tesis sin licencia explícita y los conteos. Ejecuta además controles negativos offline para pérdida del prefijo, omisión, duplicación, sustitución de categoría, cambio de DOI y cambio de categoría documental MATRIZ. No hace consultas de red.

## Próximo límite

El expediente solo resuelve cinco identidades del subconjunto priorizado. Las rutas de W2884545890 y W2896838659 necesitan texto accesible por una vía autorizada si se quiere cambiar P; no se vuelven a intentar las URLs que dieron 503. Los demás pendientes MATRIZ quedan abiertos según su propio impedimento o sin examen en este paquete. La integración remota requiere revisión limpia del head exacto y coordinación de aterrizaje con Dot; este trabajo no se fusiona aquí.
