# Rectificar una lectura del mensaje sin reescribir evidencia

[Seguimiento de S-0270 en #142](https://github.com/xiidigital/PartyRole-Spec/issues/142) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [expectativas y perspectiva de rol en PR #149](https://github.com/xiidigital/PartyRole-Spec/pull/149) · [matriz de PR-10/#29](../../../../../02-bibliografia/posicion-obligacion-ejercicio.md)

> **Estado E-08 propuesto:** SRC-0178 queda como registro histórico, excluido del corpus directo y de la síntesis activa. Los fixtures de #149/#150 siguen siendo sintéticos; las citas a la fuente preservan procedencia de diseño, no evidencia empírica.

## Hueco acotado y términos

#29 ya cubre correcciones de fechas/identificadores de asignación y la necesidad de distinguir rectificación de reemplazo cuando hay estados enlazados antes/después ([control en #29](https://github.com/xiidigital/PartyRole-Spec/issues/29#issuecomment-7673967646)). #149 conserva expectativas enviadas e interpretaciones recibidas de rol con marcas de tiempo propias, pero no modela el mensaje fuente ni la corrección posterior de una lectura documental.

Este ensayo usa **lectura documental** para la clasificación que una persona revisora atribuye a un mensaje y **rectificación** para el evento que enlaza esa lectura previa con otra nueva. No son la *interpretación recibida de rol* (`received_role_interpretation`) de #149, que representa la percepción del focal person. La distinción evita confundir una anotación sobre el texto fuente con la percepción de rol de un participante.

La decisión de este caso es acotada: la rectificación agrega un enlace; no cambia el mensaje fuente ni elimina la lectura anterior, y no cruza de episodio. Por sí sola, no asigna un rol ni acredita ejercicio. Todo el ejemplo es sintético y no representa conversación real.

## Par positivo/negativo

- **Positivo:** M-01 y M-02 tienen texto idéntico, pero pertenecen a episodios E-01 y E-02. L-01 clasifica erróneamente M-01 como asignación; R-01 enlaza M-01/L-01 con L-02, que lo clasifica como expectativa. M-01, L-01, M-02 y L-03 permanecen.
- **Negativo:** se intenta sobrescribir un mensaje fuente o redirigir R-01 a L-03 de E-02. El validador rechaza ambos casos.

```mermaid
flowchart LR
  M1["M-01 · E-01 · mensaje original"] --> L1["L-01 · lectura documental inicial"]
  R["R-01 · rectificación local a E-01"] --> L2["L-02 · lectura corregida"]
  M2["M-02 · E-02 · mismo texto"] --> L3["L-03 · lectura documental intacta"]
  M1 -. permanece idéntico .-> R
  R -. no altera .-> L3
```

## Reproducción

Con Python 3, desde este directorio:

    python3 test_rectification.py

Salida esperada:

    PASS: M-01 y L-01 preservados; R-01 solo rectifica E-01; M-02 y L-03 de E-02 permanecen idénticos.
    PASS (negativo): se rechazan la sobrescritura del mensaje y el enlace de rectificación a otro episodio.

El script valida solo estos casos controlados. Compara los mensajes fuente, conserva ambas lecturas documentales y verifica enlaces, episodios y tiempos separados: envío, lectura inicial, rectificación y lectura corregida. No implementa persistencia ni prescribe arquitectura.

## Alcance y dependencias

El ejemplo complementa #149 pero emplea términos separados para la lectura documental del mensaje y la interpretación recibida del rol. Esta carpeta está en rama independiente desde `main`; no altera #149/#143, no cambia #29 ni las rutas compartidas. Issue reutilizado: #142; coordinación: #76. No se usaron fuentes privadas ni se modificaron registros bibliográficos.
