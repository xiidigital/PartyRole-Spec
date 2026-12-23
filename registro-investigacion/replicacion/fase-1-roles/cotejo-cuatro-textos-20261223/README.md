# Cotejo documental de cuatro obras prioritarias · E-05

23 de diciembre de 2026 · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

## Pregunta y alcance

Contrastar qué mecanismos distinguen agentes o partes, roles, admisión, asignación, desempeño, acciones y autoridad. Se cotejaron cuatro textos completos de identidades previamente recuperadas; no se amplió la campaña ni se modificó el protocolo. La capa de decisiones se propone de forma aditiva sobre el corte de main `13342056d75c51f0dc009bebe457ca9dc465b74c` (505 registros), sin modificar el instrumento maestro.

| Obra y registro | Evidencia exacta | Resultado propuesto |
|---|---|---|
| [#256](https://github.com/xiidigital/PartyRole-Spec/issues/256#issuecomment-8010937207) W2130256646 | §IV-A, §VI, conclusión: solicitud de rol, capacidades, decisión del gatekeeper y enactment. | I de etapa 2; papel especificado ≠ agente ≠ desempeño. |
| [#257](https://github.com/xiidigital/PartyRole-Spec/issues/257#issuecomment-8010940360) W2131480331 | pp. 636–637 y §III pp. 638–642: ciclo de vinculación y desvinculación, contrato, responsabilidades, capacidades. | I de etapa 2; vinculación dinámica explícita. |
| [#259](https://github.com/xiidigital/PartyRole-Spec/issues/259#issuecomment-8010942228) W7165746909 | §§2–3, §5 tabla 1 y defs. 5.1–5.2, §5.1: parties, posiciones normativas, relators, reglas y actos. | I de etapa 2; diferencia entre rol y posición normativa. |
| [#260](https://github.com/xiidigital/PartyRole-Spec/issues/260#issuecomment-8010938779) W2519125769 | §1 defs. 1–2 pp. 3–4, §§3–4: dominio de dos partes, acciones, obligaciones y cumplimiento. | P conservada; comparador contractual, a resolver su alcance respecto a RQ-03/RQ-04. El criterio no exige asignación dinámica en todos los casos. |

Las fichas de evidencia en [decisiones.json](decisiones.json) contienen autoría, edición, DOI, enlaces de la fuente, fecha de cotejo, localizadores, interpretación, preguntas y límites. La lectura se realizó el 23 de diciembre. No se redistribuyen manuscritos o PDF licenciados; no se afirma disponibilidad local de copias ni se inventan huellas. La integridad de los artefactos de análisis no prueba integridad de los PDF externos.

```mermaid
flowchart LR
  A["Agente + capacidades"] --> B["Solicitud de rol (#256)"]
  B --> C["Admisión o rechazo"]
  C --> D["Enactment"]
  E["Especificación de rol (#257)"] --> F["Contrato y vinculación"]
  F --> G["Desempeño y desvinculación"]
  H["Partes (#259)"] --> I["Posiciones y actos normativos"]
  J["Partes 1 y 2 (#260)"] --> K["Acciones, obligaciones y cumplimiento"]
  K -.-> L["Alcance conceptual pendiente"]
```

## Reproducción

Ejecutar desde el repositorio:

```sh
python registro-investigacion/replicacion/fase-1-roles/cotejo-cuatro-textos-20261223/verificar.py
```

El verificador comprueba el prefijo histórico de 275968 bytes mediante SHA-256, las cuatro identidades y DOI contra registros exactos de la campaña existente (líneas físicas y lotes conservados), y las tres propuestas I. Reconstruye la adenda sin escribir archivos en modo normal; rechaza como controles negativos un DOI distinto y la promoción no justificada del cuarto caso. Comparar la salida con [resultado-verificacion.json](resultado-verificacion.json). Para reproducir [adenda-propuesta.csv](adenda-propuesta.csv), añadir `--build`; solo escribe ese archivo en este directorio.

Proyección si las tres inclusiones se aceptan: **508 filas, 79 I, 406 E1, 7 E2, 3 D, 13 A; 495 decisiones definitivas / 2346, 1851 pendientes**. En el corte maestro de la preparación permanecen 492 definitivas, 1854 pendientes. No se declara nueva ronda de citas ni cierre de fase.

Los textos exactos de #255, #261 y #262 no se pudieron cotejar; sus respectivas solicitudes conservan la evidencia del obstáculo. No se alteraron decisiones por falta de acceso.
