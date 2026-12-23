# Cotejo documental de cuatro obras prioritarias · E-05

23 de diciembre de 2026 · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #264](https://github.com/xiidigital/PartyRole-Spec/pull/264).

## Pregunta y alcance

Contrastar mecanismos que distinguen agentes o partes, roles, admisión, asignación, desempeño, acciones y autoridad. Se cotejaron cuatro textos completos de identidades previamente recuperadas; no se amplió el corpus ni se modificó el protocolo. La rama de revisión agrega cuatro decisiones I de etapa 2, preservando la etapa 1 P y las 505 filas originales de main `13342056d75c51f0dc009bebe457ca9dc465b74c`.

| Obra y registro | Localizadores | Dictamen |
|---|---|---|
| [#256](https://github.com/xiidigital/PartyRole-Spec/issues/256#issuecomment-8010937207) W2130256646 | §IV-A, §VI, conclusión: solicitud de rol, capacidades, decisión del gatekeeper y enactment. | I; rol especificado, agente y desempeño son distintos. |
| [#257](https://github.com/xiidigital/PartyRole-Spec/issues/257#issuecomment-8010940360) W2131480331 | pp. 636–637 y §III pp. 638–642: vinculación y desvinculación, contrato, responsabilidades, capacidades. | I; vinculación dinámica explícita. |
| [#259](https://github.com/xiidigital/PartyRole-Spec/issues/259#issuecomment-8010942228) W7165746909 | Editorial §§2–3, §5 tabla 1, defs. 5.1–5.2, §5.1; manuscrito aceptado pp. físicas 5, 7–8 y 11: parties, posiciones normativas y actos. | I; roles y posiciones normativas no son equivalentes. |
| [#260](https://github.com/xiidigital/PartyRole-Spec/issues/260#issuecomment-8010938779) W2519125769 | §2 defs. 1–3 pp. 3–5; defs. 5–7 y 10 pp. 6–10: cada parte posee su autómata, composición regulada de dos partes y cláusulas por parte. | I; modelo estructurado de parte y participación en contrato, no de identidad longitudinal ni asignación dinámica de rol. |

La reevaluación de #260 se fundamenta en las definiciones de la copia conservada: E-05 acepta formalizaciones de actores, partes, roles o participación; no exige vinculación dinámica en todas las obras. Su alcance es deliberadamente bilateral y contractual.

## Conservación y versiones

Las cuatro copias están conservadas localmente en `ref/pub/`, con nombres SRC-0183 a SRC-0186. El [registro de evidencia](decisiones.json) contiene versión, URL, fecha de cotejo, tamaño, SHA-256, páginas físicas y anclas comprobadas. Las copias no se redistribuyen mediante Git; las fichas [SRC-0183](../../../../02-bibliografia/SRC-0183.md), [SRC-0184](../../../../02-bibliografia/SRC-0184.md), [SRC-0185](../../../../02-bibliografia/SRC-0185.md) y [SRC-0186](../../../../02-bibliografia/SRC-0186.md) mantienen procedencia verificable.

Para #259 la descarga directa editorial devolvió 403. Se conservó el manuscrito aceptado de arXiv (2606.24344v1, 23-06-2026, DOI propio 10.48550/arXiv.2606.24344), que coincide con título/autores y los mecanismos contrastados en §§2–3 y §5 de la versión editorial accesible por web. No son binarios idénticos ni se retransfiere la huella o DOI de una versión a otra; no se cuenta como otra obra. Los demás tres archivos corresponden a las copias completas ya cotejadas, sin redistribuirlas.

```mermaid
flowchart LR
  A["Agente + capacidades"] --> B["Solicitud de rol (#256)"]
  B --> C["Admisión o rechazo"]
  C --> D["Enactment"]
  E["Especificación de rol (#257)"] --> F["Contrato y vinculación"]
  F --> G["Desempeño y desvinculación"]
  H["Partes (#259)"] --> I["Posiciones y actos normativos"]
  J["Partes 1 y 2 (#260)"] --> K["Composición de autómatas y cláusulas"]
  K --> L["Cumplimiento por parte"]
```

## Reproducción

```sh
python registro-investigacion/replicacion/fase-1-roles/cotejo-cuatro-textos-20261223/verificar.py --verify-formal
# Si están disponibles las cuatro copias conservadas:
python registro-investigacion/replicacion/fase-1-roles/cotejo-cuatro-textos-20261223/verificar.py --verify-formal --verify-copies
```

El verificador comprueba el prefijo histórico, las cuatro identidades/DOI y sus localizadores de la campaña, y reconstruye la adenda; rechaza dos controles negativos de identidad/decisión. El segundo modo valida los tamaños, SHA-256 y 14 anclas textuales de las cuatro copias. [Resultados estructurales](resultado-verificacion.json) y [validación de copias](resultado-copias.txt); regenerar la adenda requiere `--build`, sin reescribir el piloto. El modo normal no requiere red ni que el checkout público contenga PDF.

La rama de revisión contiene **509 filas: 80 I, 406 E1, 7 E2, 3 D, 13 A; 496/2346 decisiones definitivas si se integra, 1850 pendientes.** Main aún conserva 492 definitivas. Se preserva el registro histórico de cada decisión. #255, #261 y #262 aún carecen de texto exacto cotejable; no se declara nueva ronda de citas ni cierre.
