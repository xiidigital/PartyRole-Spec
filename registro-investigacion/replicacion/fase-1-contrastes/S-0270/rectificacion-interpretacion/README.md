# Rectificar una interpretación sin reescribir la evidencia

[Seguimiento de S-0270 en #142](https://github.com/xiidigital/PartyRole-Spec/issues/142) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [expectativas y perspectivas en PR #149](https://github.com/xiidigital/PartyRole-Spec/pull/149) · [matriz de PR-10/#29](../../../../../02-bibliografia/posicion-obligacion-ejercicio.md)

## Hueco acotado

#29 ya cubre correcciones de fechas/identificadores de asignación y la necesidad de distinguir rectificación de reemplazo cuando hay estados enlazados antes/después ([control en #29](https://github.com/xiidigital/PartyRole-Spec/issues/29#issuecomment-7673967646)). #149 conserva afirmaciones sintéticas de expectativa enviada e interpretación recibida con marcas de tiempo propias, pero no modela un mensaje original inmutable ni un acto que rectifique una interpretación anterior.

Este caso añade una decisión distinta y pequeña: rectificar crea un registro enlazado nuevo; no altera el contenido del mensaje fuente ni borra la lectura anterior. La rectificación, por sí sola, no asigna un rol ni acredita su ejercicio. Todo el contenido del ejemplo es sintético y no describe una conversación real.

## Par positivo/negativo

- **Positivo:** el mensaje M-01 se envía en T0; I-01 se registra después y lo clasifica erróneamente como asignación; R-01, en T2, enlaza M-01, I-01 e I-02; I-02, en T3, corrige la lectura a expectativa. M-01 y I-01 permanecen.
- **Negativo:** se altera el texto guardado en M-01 para “arreglar” la lectura. El validador rechaza el caso porque la rectificación no autoriza a reescribir la evidencia fuente.

```mermaid
flowchart LR
  M["M-01 · mensaje original · T0"] --> I1["I-01 · interpretación inicial · T1"]
  R["R-01 · rectificación · T2"] -->|preserva I-01 y crea enlace| I2["I-02 · interpretación corregida · T3"]
  M -. permanece idéntico .-> R
  R -. no implica .-> A["Asignación"]
  R -. no implica .-> E["Ejercicio"]
```

## Reproducción

Con Python 3, desde este directorio:

    python3 test_rectification.py

Salida esperada:

    PASS: M-01 permanece idéntico; I-01 se conserva; R-01 enlaza I-01 con I-02; no se infieren asignación ni ejercicio.
    PASS (negativo): la sobrescritura del mensaje fuente se rechaza.

El script valida solo este caso controlado, no implementa persistencia ni prescribe arquitectura. Compara el mensaje antes/después, conserva las dos interpretaciones, verifica sus enlaces y tiempos separados (mensaje, interpretación inicial, rectificación e interpretación corregida) y mantiene vacías las relaciones derivadas.

## Alcance y dependencias

El ejemplo se apoya en la distinción de #149 entre expectativa e interpretación, pero esta carpeta está añadida en rama independiente basada en `main`; no duplica ni altera la rama de #149/#143. No cambia la matriz ni el alcance de #29. Issue reutilizado: #142; coordinación: #76. No se usaron fuentes privadas ni se modificaron registros bibliográficos.
