# Cotejo E-05 de identidad y rol contextual · 25-12-2026

## Alcance

Este bloque parte del `main` exacto `fa0da1a35fbdca0e257a3721204ff9ef36d0ee55`, posterior a la integración revisada de #331. Las decisiones y cambios descritos son una propuesta en esta rama, pendiente de revisión exacta; no amplían el corpus ni repiten consultas. Coteja dos textos primarios ya identificados y deja una tercera propuesta en P por falta de evidencia de exclusión.

| Identidad | Decisión del bloque | Fundamento y límite |
| --- | --- | --- |
| W3205241569 · SRC-0279 | I parcial de etapa 2; etapa 1 P | La versión arXiv v1 describe coaliciones orientadas a una meta y posiciones contextuales de líder/seguidor cuyos ocupantes dependen de la situación del grupo. Es un comparador técnico de pertenencia y ocupación de rol. No constituye una ontología general de parte, un criterio universal de identidad, un mandato ni autoridad jurídica. |
| W7115949444 · SRC-S-0772 / SRC-0280 | I parcial de etapa 2; etapa 1 P | El texto distingue la identidad del individuo de las propiedades que lo diferencian. Es un comparador conceptual de identidad frente a atributos contingentes, no un modelo de partes organizativas ni de asignación de roles. |
| SRC-137 | P, sin cambio | El extracto editorial describe identidad e individuación en pensamiento político feminista y antirracista. El tema cae dentro de la pregunta de identidad, y el extracto no demuestra que la obra esté fuera de alcance; la falta de un mecanismo de rol en el extracto no basta para E1. No se afirma lectura completa. |
| W3029173285 · SRC-097 / SRC-0265 | I, sin cambio; ya está en `main` | El piloto base conserva su fila y su segunda lectura independiente. No se vuelve a agregar ni se modifica. |

## Cruces que no generan decisión formal

- **W7242598674 · SRC-S-0213.** La ficha de artefacto enlazada en [#131/8077209551](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077209551) identifica gUFO. El blob upstream `a1e4bece9ac9e61c5fd7aa5fe4a8db38f810c1ac` se comparó con `ref/pub/SRC-0007_gufo.ttl`: ambos son idénticos (101.109 bytes). El protocolo, en `01-protocolo-investigacion/protocolo-investigacion.md`, sección «Decisiones y control» → «Registro de decisiones», exige que `duplicado_de` apunte a otra fila retenida del mismo `piloto.csv`. SRC-0007 solo está en `fuentes.csv`, no en el piloto; por ello se conserva el cruce exacto, pero no se ingresa D ni se suma una decisión. Es el artefacto de software gUFO; no se confunde con el artículo DOI `10.4230/TGDK.4.3.5`.
- **SRC-S-0198 · DOI 10.4018/jismd.2010040101.** El titular aporta en [#131/8077209551](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077209551) una versión autoral y localizadores de introducción y conclusiones. El manuscrito no quedó materializado en este entorno; el lector web no pudo abrir el PDF y no se repitió el acceso. La nota del titular se conserva como antecedente, pero no constituye una segunda lectura propia: el estado permanece P y no se incorpora fila I.

## Evidencia y derechos

Para W3205241569 se cotejó la versión exacta arXiv `2110.15390v1`, fechada 28-10-2021, en HTML público. La ficha de versión identifica a Yao Long, Ryan T. Elliott y Daniel S. Kirschen y relaciona el DOI editorial `10.1109/TPWRS.2021.3120195`; no se equipara el manuscrito aceptado con la versión final de la revista. Los localizadores son §III, pp. 3–4; §IV-A, p. 5; y el ejemplo de ocupación de liderazgo, p. 11. No se publica ni se conserva un PDF en este paquete.

Para W7115949444 se cotejó el PDF editorial público de 44 páginas: introducción, pp. impresas 1–2, y pp. 38–40. La política editorial declara CC BY-NC-ND 4.0: permite compartir el original sin modificaciones para fines no comerciales, con atribución y enlace a la licencia. El paquete conserva referencia, enlace, atribución, análisis y localizadores; no incluye binario porque la copia ya preservada no está materializada en este entorno y no se vuelve a descargar. No se altera ni relicencia el original.

La evidencia de SRC-137 se limita al registro bibliográfico y al extracto del editor documentados en [#131, comentario 8076633386](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8076633386). Se conserva P; no se atribuye lectura del capítulo completo.

No se publican copias privadas, huellas privadas ni rutas de custodia. No se hicieron consultas temáticas, nuevas búsquedas de citas ni llamadas a índices.

## Conciliación

La base contiene 674 filas de piloto, 263 fuentes, 169 I y 621 decisiones definitivas de 2.346; 1.725 siguen pendientes. El candidato añade dos filas de etapa 2 y dos registros bibliográficos, preservando byte por byte los prefijos: 676 filas, 265 fuentes, 171 I, 623 decisiones definitivas y 1.723 pendientes. Las etapas 1 de ambas nuevas inclusiones permanecen P. SRC-137 no se añade al piloto.

El último numerador conocido de recibos propios es 162/169. Este bloque no hace consultas de recepción: el denominador del candidato sería 171, con 162 recibos previamente confirmados y nueve sin recibo terminal conocido, incluidos W3205241569 y W7115949444. No se infiere un cero para ninguno.

## Verificación

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/verificar.py
python3 registro-investigacion/replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/pruebas.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/cotejo-identidad-contexto-20261225/SHA256SUMS
git diff --check
```

El verificador comprueba los prefijos de `piloto.csv`, `fuentes.csv` y `referencias.bib`, la identidad y el DOI de las dos nuevas filas, la permanencia de W3029173285 en la base, la retención de SRC-137 y SRC-S-0198 como P, el cruce byte a byte de gUFO sin formalizar D, los totales y las fichas bibliográficas. Los quince controles negativos cubren omisión, sustitución de identidad/fuente/DOI, duplicación, cambio de categoría o localizador, regresión de la decisión histórica, promoción improcedente de SRC-137/SRC-S-0198, formalización de D contra una fuente fuera del piloto, alteración del prefijo y sustitución del saldo del manifiesto. El verificador coteja el manifiesto y el conjunto exacto de rutas en SHA256SUMS. Los controles negativos preservan literalmente los prefijos al alterar solo las filas añadidas, y cada uno exige el mensaje de rechazo específico; así un fallo de prefijo no puede simular la detección del defecto probado.

Seguimiento en el issue existente [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). La fase 1 permanece abierta; este delta no implica saturación.
