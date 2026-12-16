# S-0275 — ciclo de vida de compromisos

## Propósito

Contraste sintético de los estados que la fuente SRC-0179 atribuye al ciclo Comma: satisfecho, incumplido y expirado antes de activación. El conjunto usa el escenario médico/paciente solo como ejemplo artificial. No contiene datos clínicos ni reproduce la evaluación empírica del artículo.

La nueva discriminación consiste en mantener separados: acto de creación, deudor, acreedor, condición, vencimiento y estado del compromiso. Los rótulos de rol no causan por sí solos la obligación ni prueban nombramiento o autoridad.

## Reproducción

Requiere Python 3.8 o posterior; no usa dependencias externas.

    python3 fixture.py < casos.json > resultado-generado.json
    diff -u resultado.json resultado-generado.json

El programa ejecuta doce aserciones (cuatro por caso): creador igual a deudor, deudor distinto de acreedor, acto creador admitido y trayectoria igual al estado esperado.

## Casos

- C1-satisfecho: el antecedente ocurre; el médico proporciona el diagnóstico dentro del plazo.
- C2-incumplido: el antecedente ocurre; el plazo del consecuente vence sin diagnóstico.
- C3-expirado: el antecedente no ocurre antes de su vencimiento, por lo que nunca se activa el consecuente.

La transición de desacoplado corresponde a que se cumple el antecedente de un compromiso condicional. “Expirado antes de activación” no equivale a incumplimiento del consecuente: ese consecuente no llegó a activarse.

## Límite inferencial

Cada caso declara explícitamente que el resultado no acredita nombramiento, autoridad ni responsabilidad jurídica. Tampoco permite inferir que el rol de médico o paciente exista en una organización real, que el actor tenga facultad para asumir compromisos jurídicos o que haya ocurrido conducta fuera de los datos sintéticos.

## Anclaje y licencia

Véase SRC-0179: sección “Commitments” y figura 1 para el ciclo de estados; figuras 3 y 4 para el escenario y el modelo Comma. Fuente editorial versión de registro, CC BY 4.0, con copia HTML y huella consignadas en la ficha. El fixture es elaboración propia y no copia datos empíricos.

## Diagrama de estados

~~~mermaid
flowchart LR
  C[Compromiso activo condicional] --> A{Antecedente cumplido antes del plazo?}
  A -- Sí --> D[Desacoplado]
  A -- No: venció --> E[Expirado antes de activarse]
  D --> S{Consecuente cumplido antes del plazo?}
  S -- Sí --> T[Satisfecho]
  S -- No: venció --> V[Incumplido]
~~~
