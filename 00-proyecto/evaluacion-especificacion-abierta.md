# Evaluación de una posible especificación abierta

[PR-11 · issue #119](https://github.com/xiidigital/PartyRole-Spec/issues/119) · [Reclamo de coordinación en #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7752125322) · [Índice](../incidencias/indice.md#pr-11) · [Estado](../STATUS.md#pr-11) · [Hoja de ruta](../ROADMAP.md#linea-complementaria-119) · [Calendario](../CALENDARIO.md#linea-sin-fecha-programada) · [Track, pendientes](https://github.com/orgs/xiidigital/projects/1/views/3)

**Estado al 2026-12-15:** línea exploratoria delimitada; el contraste técnico e institucional no se ha ejecutado. No hay conclusión de que exista un vacío, se necesite una especificación nueva o PartyRole sea apto para CNCF. [PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) continúa por separado.

## Propósito y pregunta de trabajo

Evaluar, solo si la evidencia lo justifica, si hace falta una especificación abierta, agnóstica de dominio, proveedor, lenguaje y plataforma, para expresar participantes, roles, relaciones, responsabilidades y contexto en sistemas distribuidos o federados. La pregunta institucional —incluida una eventual opción CNCF Sandbox— es posterior y condicional: no presupone que la fundación sea el destino adecuado ni que se presente una candidatura.

Django podrá considerarse, si la evidencia y las etapas posteriores lo justifican, como posible implementación de referencia; no es una dependencia conceptual ni normativa de la especificación evaluada.

La línea usa las preguntas RQ-01–RQ-09 vigentes como antecedentes, sin cambiarlas ni sustituir sus criterios. Sus subpreguntas operativas no pasan a ser nuevas RQ ni se agregan al piloto académico.

## Hipótesis falsable y resultado negativo

**H-11 (hipótesis de trabajo):** en al menos dos escenarios distribuidos o federados pertinentes, los estándares y componentes existentes no permiten conservar sin ambigüedad las distinciones necesarias entre identidad técnica, función contextual, responsabilidad, ejercicio, delegación y permiso, aun cuando se combinen de manera explícita y trazable. Solo una brecha de ese tipo, corroborada en contextos distintos, mantendría abierta la justificación de una especificación nueva.

La hipótesis se debilita o se rechaza para el conjunto estudiado si las composiciones documentadas de especificaciones existentes conservan esas distinciones con mapeos verificables y sin atribuir hechos que sus fuentes no expresan. Ese resultado negativo —«no se justifica una especificación nueva con la evidencia y escenarios examinados»— es válido; no se convertirá en prueba de que ningún vacío exista fuera de la cobertura.

## Secuencia condicionada por evidencia

| Puerta | Trabajo cuando se alcance | Condición para avanzar | Resultado posible |
|---|---|---|---|
| 1. Contraste técnico | Inventario de versiones y fuentes primarias oficiales; matriz de capacidades, solapamientos y límites. Empezar por CloudEvents, OpenFeature, OpenFGA, Open Policy Agent, SPIFFE/SPIRE y Keycloak, junto con los ámbitos IAM, OIDC, RBAC, ABAC, ReBAC, delegación y representación indicados en #119. | Escenarios comparables y evidencia suficiente para distinguir identidad técnica, permiso, función, responsabilidad y ejercicio. | Cobertura adecuada por una solución existente o una brecha descrita con localizadores y contraejemplos. |
| 2. Necesidad de una especificación | Contrastar si la brecha persiste al combinar mecanismos existentes, y separar texto normativo, esquemas, contratos, implementaciones y pruebas de conformidad. | Brecha transversal reproducible; una limitación de acceso o de un producto aislado no basta. | Detener la propuesta, recomendar composición/perfil existente, o mantener justificada la evaluación de especificación. |
| 3. Vía institucional | Solo si la puerta 2 mantiene la necesidad: comparar, con fuentes oficiales fechadas, admisión, gobernanza, comunidad, licencias, propiedad intelectual, interoperabilidad y madurez de CNCF —incluida Sandbox—, OMG, OASIS Open, W3C, Eclipse Foundation, ISO/IEC JTC 1 y Linux Foundation. | Requisitos oficiales vigentes comprobados en la fecha de consulta y comparación de alcance pertinente. | Recomendar una vía, ninguna vía, o dejar la cuestión institucional abierta. No implica candidatura ni contacto. |

```mermaid
flowchart TD
  A[Escenarios y fuentes oficiales versionadas] --> B{¿La composición conserva las distinciones?}
  B -->|Sí, en la cobertura estudiada| N[Resultado negativo: no justificar una especificación nueva]
  B -->|No, brecha reproducible| C{¿La brecha es transversal y no se resuelve con perfil o combinación?}
  C -->|No o evidencia insuficiente| P[Documentar límite; detener o mantener abierto]
  C -->|Sí| D[Comparar vías institucionales con requisitos oficiales fechados]
  D --> E[Recomendación condicionada; sin candidatura ni contacto]
```

## Registro y límites metodológicos

- Esta línea se mantiene separada del piloto académico, de E-05/E-06 y de los conteos de selección; tampoco modifica el corpus o los criterios de PR-10 (#29). Si se abre un registro de fuentes, cada elemento tendrá emisor, edición, fecha de consulta, autoridad y nivel de lectura propios, y recibirá identificador solo al verificar la fuente.
- Se registrarán escenarios, requisitos comparados, mapeos, pérdidas, dependencias entre fuentes y evidencia que refutaría cada conclusión. Una API, esquema o prueba sintética no demuestra por sí sola semántica normativa, comportamiento de todas las implementaciones, mandato jurídico ni interoperabilidad real.
- Las afirmaciones sobre requisitos actuales de CNCF u otros organismos quedan pendientes de cotejo en sus fuentes oficiales y fecha de consulta. Este documento no los resume ni los da por satisfechos.
- Citar o resumir/parafrasear una fuente con atribución se distingue metodológicamente de reproducir o redistribuir textos o artefactos restringidos. Se registrarán las condiciones de uso declaradas cuando puedan verificarse y no se incorporará material restringido como si fuera propio. Esta pauta de manejo documental no constituye una conclusión jurídica.
- El trabajo permanece en fase 0. No incluye diseño de la especificación, implementación, candidatura, contacto institucional ni cambio del ritmo de publicación.

## Seguimiento

El issue [#119](https://github.com/xiidigital/PartyRole-Spec/issues/119) conserva alcance y entregables. El elemento correspondiente ya aparece en el [Track público](https://github.com/orgs/xiidigital/projects/1/views/3) con estado **Backlog**; al 2026-12-15 no tiene milestone ni iteración. No se le asigna fecha porque las iteraciones I-01/I-02 existentes tienen otro alcance y no hay planificación aprobada para esta línea. Ver [calendario](../CALENDARIO.md#linea-sin-fecha-programada).
