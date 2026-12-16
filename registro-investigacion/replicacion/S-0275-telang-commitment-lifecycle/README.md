# S-0275 — ciclo de vida de compromisos

Seguimiento: [issue #153](https://github.com/xiidigital/PartyRole-Spec/issues/153) · [PR #154](https://github.com/xiidigital/PartyRole-Spec/pull/154) · ficha [SRC-0179](../../../02-bibliografia/SRC-0179.md).

## Propósito y fuente

Contraste sintético de los estados de compromiso descritos en la figura 1 de SRC-0179. El árbol actual conserva el elemento JATS 1.4 del artículo PMC4634947.1, cuyo propio aviso declara CC BY 4.0; véase SRC-0179 para URL OAI-PMH, huellas y atribución. No contiene la envoltura HTML de PLOS, los binarios de figuras ni el apéndice suplementario en PDF. Un commit ancestro de esta rama sí incluyó la captura HTML; sigue en el historial y este cambio no lo reescribe ni purga.

## Reproducción

Requiere Python 3.8 o posterior; no usa dependencias externas.

    python3 fixture.py < casos.json > resultado-generado.json
    diff -u resultado.json resultado-generado.json

Son cuatro casos con siete aserciones cada uno. Los booleanos de casos.json son hechos temporales preclasificados frente a ventanas sintéticas; el fixture no calcula timestamps ni fija una regla de frontera. Verifica que los campos de éxito/fallo y la observación tardía no se contradigan.

## Casos

- C1: antecedente y consecuente se cumplen en sus ventanas; el compromiso queda satisfecho.
- C2: el antecedente se cumple; el consecuente se observa tarde y no es verdadero dentro de su ventana. Esa observación tardía no cuenta como cumplimiento temporal.
- C3: el antecedente falla al cerrar su ventana; el compromiso expira antes de activarse el consecuente.
- C4: el consecuente se cumple aunque el antecedente no se cumpla; la figura 1 describe la satisfacción cuando el consecuente se cumple con independencia del antecedente.

Los rótulos médico/paciente son artificiales. El fixture no modela cancelación, liberación, suspensión ni otros estados fuera de los casos nombrados; no infiere nombramiento, autoridad ni responsabilidad jurídica.

## Trayectorias de los cuatro casos

El diagrama resume únicamente las trayectorias codificadas en `casos.json`; no enumera un ciclo de vida completo ni añade estados al fixture.

```mermaid
flowchart LR
    C1["C1: ambos en ventana"] --> C1A["activo condicional"] --> C1D["desacoplado"] --> C1S["satisfecho"]
    C2["C2: consecuente solo tardío"] --> C2A["activo condicional"] --> C2D["desacoplado"] --> C2I["incumplido"]
    C3["C3: antecedente falla por plazo"] --> C3A["activo condicional"] --> C3E["expirado antes de activarse"]
    C4["C4: consecuente en ventana"] --> C4A["activo condicional"] --> C4S["satisfecho"]
```

## Historial

La rama contiene un commit ancestro con la antigua captura HTML. El commit de sustitución la quita del árbol actual, sin reescribir ni purgar el historial. Si el dueño autoriza una integración posterior, debe hacerse mediante squash desde el árbol final sin la captura; un merge que arrastre los ancestros volvería a incluir el historial de la captura.
