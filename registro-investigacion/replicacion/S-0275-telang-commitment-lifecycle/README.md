# S-0275 — ciclo de vida de compromisos

Seguimiento: [issue #153](https://github.com/xiidigital/PartyRole-Spec/issues/153) · [PR #154](https://github.com/xiidigital/PartyRole-Spec/pull/154) · ficha [SRC-0179](../../../../02-bibliografia/SRC-0179.md).

## Propósito

Contraste sintético de los estados de compromiso descritos en la figura 1 de SRC-0179. Los rótulos médico/paciente son artificiales: separar creador, deudor, acreedor, antecedente, consecuente y estado no acredita nombramiento, autoridad ni responsabilidad jurídica.

## Reproducción

Requiere Python 3.8 o posterior; no usa dependencias externas.

    python3 fixture.py < casos.json > resultado-generado.json
    diff -u resultado.json resultado-generado.json

Son cuatro casos con siete aserciones cada uno. Los booleanos de casos.json son hechos temporales preclasificados frente a la ventana sintética de cada antecedente/consecuente; el fixture no calcula timestamps ni fija una regla de frontera para “dentro del plazo”. Verifica que los campos de éxito/fallo y la observación tardía no se contradigan.

## Casos

- C1: antecedente y consecuente se cumplen en sus ventanas; el compromiso queda satisfecho.
- C2: el antecedente se cumple; el consecuente se observa tarde y no es verdadero dentro de su ventana. Esa observación tardía no se cuenta como cumplimiento temporal; el resultado es incumplido.
- C3: el antecedente falla al cerrar su ventana; el compromiso expira antes de activarse el consecuente.
- C4: el consecuente se cumple aunque el antecedente no se cumpla; la figura 1 describe la satisfacción cuando el consecuente se cumple con independencia del antecedente.

El fixture no modela cancelación, liberación, suspensión ni resultados posteriores a la expiración; no agrega semántica sobre esos casos.

## Fuente y límites

Véase la ficha SRC-0179 para la captura y procedencia. La figura 1 es el anclaje del ciclo de estados. La captura HTML PLOS contiene el envoltorio del sitio además del artículo; el artículo declara CC BY 4.0, pero no se presume que esa licencia cubra scripts de la página. Se identificó el XML JATS oficial de PMC con el mismo DOI y licencia CC BY 4.0 como candidato de artículo sin envoltorio. No se sustituyó la captura en este cambio.
