# Reproducción acotada de CROI: Böhme (2017)

## Identificación y procedencia

El objeto de referencia es W3132173392, Stephan Böhme, *Context Reasoning for Role-Based Models* (tesis doctoral, TU Dresden, 2017). La lectura documental conservada se identifica como `latpub:Boehme-Diss-2017`; el ejemplar descrito tiene 102 páginas, portada fechada en junio de 2017 y defensa en octubre de 2017. Su SHA-256 registrado es `b238750183cfb4de4f77eedd488d24e4273fe980cadc098df36e3d716a6671ed`.

El antecedente de lectura y localización está en [#131, comentario 7865203769](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7865203769) y la nota posterior de custodia y límites en [#131, comentario 8202406071](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8202406071). El contraste previo de compatibilidad de tipos frente a vínculo individual está en [#29, comentario 7865964706](https://github.com/xiidigital/PartyRole-Spec/issues/29#issuecomment-7865964706).

La tesis leída en TU Dresden y la ficha Qucosa de 2018 asociada a W3132173392 no se han cotejado como manifestaciones idénticas. Tampoco se resuelve aquí una posible relación con una manifestación editorial. La diferencia queda abierta: no se transfiere una conclusión entre manifestaciones por compartir título o autor.

La copia de la tesis se conserva fuera de este expediente. No se incluye ni redistribuye el PDF; tampoco se reproduce texto extenso. No se ha identificado licencia explícita de redistribución para la copia custodiada.

## Alcance formal y método

El cotejo acotado corresponde a la Definición 2.9, condiciones 3–4, y a la Definición 2.10, pp. impresas 18–21 (pp. 24–27 del PDF). El fixture usa tres clases de elementos explícitas: un objeto natural `o1` de tipo `Person`, compartimentos `c1`/`c2` de tipo `Organization` e instancias `r1`/`r2` de tipo `MemberRole`.

- `fills` expresa compatibilidad entre tipos naturales y tipos de rol; no asigna un rol a una persona concreta.
- `plays` representa una asignación ternaria entre objeto, compartimento e instancia de rol.
- La condición 3 restringe cuántas instancias de rol del mismo tipo puede jugar un objeto en un mismo compartimento.
- La condición 4 exige que cada instancia de rol sea jugada por exactamente un par objeto–compartimento.
- La Definición 2.10 distingue aserciones tipadas `play_assert` y `link_assert`. Este fixture representa directamente estructuras finitas; no ejecuta esas aserciones como un lenguaje ni como software CROI.

Cada compartimento tiene una entrada vacía en `links`, de modo que se prueba la forma de la función total y se evita confundirla con `plays`. Las condiciones 5–6 solo se comprueban para pares de roles presentes; como los cuatro casos tienen conjuntos vacíos, este expediente no prueba vínculos no vacíos ni la semántica completa de `link_assert`.

## Casos y controles negativos

| Caso | Estructura | Resultado esperado |
| --- | --- | --- |
| `one_assignment` | `o1–c1–r1` | Satisface las condiciones 3–4. |
| `two_same_type_instances_same_context` | El mismo `o1` juega `r1` y `r2` del mismo tipo en `c1`. | Control negativo: viola la condición 3; cada rol sigue teniendo un único par para la condición 4. |
| `same_instance_two_contexts` | El mismo `r1` es jugado por `o1` en `c1` y `c2`. | Control negativo: viola la condición 4. |
| `distinct_instances_two_contexts` | `r1` se juega en `c1` y `r2` en `c2`. | Satisface las condiciones 3–4; las instancias son distintas por construcción del fixture. |

El verificador local compara las clasificaciones con `results.json` y falla ante cualquier divergencia. Es un conjunto finito de testigos de reglas escritas, no una prueba empírica, una búsqueda exhaustiva ni una ejecución de software externo.

## Contraste y límites

En el ejemplo, la persona es el objeto natural, la organización el compartimento y `r1`/`r2` instancias de rol. La compatibilidad `fills` pertenece al nivel de tipos; `plays` documenta el vínculo concreto en un compartimento. Esa distinción concuerda con el contraste de #29 entre compatibilidad de tipos y vínculo individual, pero no implica equivalencia con `org:Membership`, TMF669 `PartyRole` ni el modelo futuro de PartyRole.

Los casos no modelan vigencia temporal, identidad longitudinal, mandato, autoridad, titularidad jurídica ni un acto ejecutado. Los nombres distintos `r1` y `r2` solo identifican elementos distintos dentro de estos datos sintéticos; no son evidencia de continuidad o separación en un sistema real.

El material es suplementario para fase 1 y para el contraste documentado en #29/#131. No añade una fila bibliográfica, una inclusión o una decisión E-05; no actualiza el catálogo, F-0001, el piloto, STATUS, el índice ni la bitácora. La adenda de seguimiento de esos maestros queda pendiente de conciliar después de la cadena y #479.

## Reproducción

Se requiere únicamente Python 3 estándar. No hay red, dependencias externas ni PDF:

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py
```

`casos.json`, `results.json` y `verify.py` se conservan sin cambios desde el ZIP de ensayo local. `SHA256SUMS` verifica los archivos de este expediente.
