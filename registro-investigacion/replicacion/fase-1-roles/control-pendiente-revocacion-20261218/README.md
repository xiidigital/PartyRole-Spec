# PR-10 · Un pendiente no reactiva una facultad revocada

[Seguimiento #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7855600305). Todos los datos son inventados. Se contrastan tres registros: asignación, instrumento y trabajo pendiente; no se modela validez jurídica ni se demuestra quién ejerció una facultad.

En la [definición 8.2 y §8.6 de Hulstijn](https://link.springer.com/chapter/10.1007/978-981-96-5290-7_8#:~:text=Definition%208.2), citado como SRC-0182 en #200, la salida del rol tiene una condición asociada a responsabilidades de logro. No traslado esa condición a un mecanismo general de revocación. [#167](https://github.com/xiidigital/PartyRole-Spec/pull/167) distingue intervalos de asignación y actividad; [#173](https://github.com/xiidigital/PartyRole-Spec/pull/173) distingue participación de autoridad y comprueba el vencimiento y la falta de enlace. El control nuevo conserva explícitamente el estado **pendiente abierto** después de revocar la facultad, sin equipararlo a continuidad del rol ni inferir de ese registro solo que la obligación jurídica subsista.

```mermaid
flowchart LR
 A["Asignación: su propio intervalo"] --> C["Estado de asignación"]
 B["Instrumento: intervalo y revocación"] --> D["Estado del instrumento"]
 T["Trabajo pendiente: abierto o cerrado"] --> P["Historial del trabajo"]
 P -. "no reactiva" .-> D
 P -. "no prolonga" .-> C
```

| Caso | Dato que cambia | Resultado del control |
|---|---|---|
| C1 | Antes de revocación | Asignación e instrumento vigentes en su registro; pendiente abierto. |
| C2 | Instante de revocación | Asignación aún vigente; instrumento revocado aunque queda el pendiente. |
| C3 | Extremo final de asignación | Asignación terminada; instrumento revocado; pendiente visible. |
| C4 | Pendiente cerrado | El cierre del trabajo no cambia la revocación ni reabre la asignación. |
| C5 | No hay instrumento disponible | Facultad no acreditada; no se presume revocada ni vigente. |
| C6 | Aparece un instrumento nuevo, sin asignación nueva | El registro del instrumento es vigente; no acredita que exista una asignación vigente ni ejercicio autorizado. |

El caso usa tiempo entero, con inicio inclusivo y fin exclusivo por hipótesis del fixture. `vigente_en_el_registro` describe solo el instrumento modelado, no autoriza un acto. La regla errónea «pendiente abierto implica facultad vigente» falla en C2, C3 y C5.

```sh
p=registro-investigacion/replicacion/fase-1-roles/control-pendiente-revocacion-20261218
node "$p/verificar.mjs" > /tmp/control-pendiente-revocacion.json
cmp /tmp/control-pendiente-revocacion.json "$p/traza-esperada.json"
```

La función de decisión y el control negativo produjeron dos trazas iguales en memoria. El lanzador Node desde un checkout no se ejecutó en este cotejo. No hay nuevos documentos fuera de los datos sintéticos y no se modifica la selección de fase 1.
