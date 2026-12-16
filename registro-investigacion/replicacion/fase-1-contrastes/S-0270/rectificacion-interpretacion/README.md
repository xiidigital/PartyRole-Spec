# Rectificar una interpretación sin reescribir la evidencia

[Seguimiento de S-0270 en #142](https://github.com/xiidigital/PartyRole-Spec/issues/142) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [expectativas y perspectivas en PR #149](https://github.com/xiidigital/PartyRole-Spec/pull/149) · [matriz de PR-10/#29](../../../../../02-bibliografia/posicion-obligacion-ejercicio.md)

## Hueco acotado

#29 ya cubre correcciones de fechas/identificadores de asignación y la necesidad de distinguir rectificación de reemplazo cuando hay estados enlazados antes/después ([control en #29](https://github.com/xiidigital/PartyRole-Spec/issues/29#issuecomment-7673967646)). #149 conserva afirmaciones sintéticas de expectativa enviada e interpretación recibida con marcas de tiempo propias, pero no modela un mensaje fuente inmutable ni el aislamiento de una rectificación ante mensajes idénticos en episodios diferentes.

Este caso añade una decisión concreta: una rectificación registra un enlace nuevo; no reescribe el contenido del mensaje ni elimina la interpretación previa, y su alcance queda limitado al episodio identificado. La rectificación, por sí sola, no asigna un rol ni acredita su ejercicio. Todo el ejemplo es sintético y no describe una conversación real.

## Par positivo/negativo

- **Positivo:** M-01 y M-02 contienen el mismo texto, pero pertenecen a episodios distintos. I-01 interpreta erróneamente el mensaje M-01 como asignación; R-01 enlaza M-01/I-01 con I-02, que corrige la lectura a expectativa. M-01, I-01, M-02 e I-03 permanecen.
- **Negativo:** se intenta sobrescribir un mensaje fuente o redirigir R-01 a I-03, del episodio E-02. El validador rechaza ambos casos.

```mermaid
flowchart LR
  M1["M-01 · E-01 · mensaje original"] --> I1["I-01 · lectura inicial"]
  R["R-01 · rectifica E-01"] --> I2["I-02 · lectura corregida"]
  M2["M-02 · E-02 · mismo texto"] --> I3["I-03 · lectura intacta"]
  M1 -. permanece idéntico .-> R
  R -. no altera .-> I3
```

## Reproducción

Con Python 3, desde este directorio:

    python3 test_rectification.py

Salida esperada:

    PASS: M-01 e I-01 preservados; R-01 solo rectifica E-01; M-02 e I-03 de E-02 permanecen idénticos.
    PASS (negativo): se rechazan la sobrescritura del mensaje y el enlace de rectificación a otro episodio.

El script valida solo estos casos controlados. Compara los mensajes fuente, conserva ambas lecturas y verifica los enlaces, episodios y tiempos separados: envío, interpretación inicial, rectificación e interpretación corregida. No implementa persistencia ni prescribe arquitectura.

## Alcance y dependencias

El ejemplo complementa la distinción de #149 entre expectativa enviada e interpretación recibida, con una rectificación local al mensaje/episodio. Esta carpeta está en rama independiente desde `main`; no duplica ni altera la rama de #149/#143. No cambia la matriz ni el alcance de #29. Issue reutilizado: #142; coordinación: #76. No se usaron fuentes privadas ni se modificaron registros bibliográficos.
