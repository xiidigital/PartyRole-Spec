# Decisión de elegibilidad textual · SocialRbSC · W7241990778 · ordinal 383

Registro aditivo de segunda etapa para [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Esta ficha no modifica la observación histórica de etapa 1 ni determina inclusión consolidada.

| Campo | Registro |
| --- | --- |
| Fecha de cotejo | 2026-12-18 (America/Mexico_City) |
| Responsable | cesarbenjamindotnet |
| Identidad de obra | OpenAlex **W7241990778** · DOI [10.3390/software5040055](https://doi.org/10.3390/software5040055) · Orçun Oruç y Uwe Aßmann, “SocialRbSC Language for Social Agents and Role Identity Development with Smart Contract Technology”, *Software* 5(4), artículo 55 (2026). |
| Procedencia | Citas entrantes R2, B8 consecutivo, ordinal 383, desde SRC-0001 (W2038429440, p. 5, posición 53). La fila está en [screening-batch-08.csv, línea 24, fijado al commit de #184](https://github.com/xiidigital/PartyRole-Spec/blob/465404299015010c2c24b6c63ab327fb311614a5/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-08.csv#L24); blob Git: 1a533123f5d5527aac1fc26c2734630e96fab188. |
| Estado de etapa 1 | **P**, preservado sin cambio. En B8 solo se revisaron título y metadatos; la fila indica que resumen y texto completo no se revisaron entonces. Inclusión formal: no decidida. |
| Decisión textual de etapa 2 | **P propuesta**: el texto completo HTML describe una especificación técnica explícita de agentes, roles y vínculos en contexto, pertinente para una evaluación de RQ-03/RQ-04. No es una decisión de inclusión consolidada. |
| Versión y nivel | Página HTML editorial de MDPI consultada el 18-12-2026 (CDMX), con metadatos de *Software* 2026, 5(4), 55. Las [notas oficiales de versión](https://www.mdpi.com/2674-113X/5/4/55/notes) consignan que el HTML se actualizó el 14-12-2026 a las 09:18 CET; también distinguen el PDF VOR de noviembre y una carga PDF actualizada el 14-12. Este cotejo usa solo el HTML editorial disponible y sus secciones; no usa ni sustituye el PDF de noviembre. |
| Localizadores leídos | §§5.1–5.3: modelo y anotaciones; coherencia de la lista de roles jugables con declaraciones de rol (C2/C3) y límite de jugadores simultáneos (C7). §7.8: amenazas a la validez; §7.9: reproducibilidad y dependencias fijadas. Tablas 13 y 14, indicadas por su número editorial. |
| motivo_etapa2 | La anotación **@PlayableRoles** declara los tipos de rol que un agente puede jugar. C2 exige que **bindingRole** remita a una clase **@Role** declarada en la misma unidad de compilación; C3 exige que los roles listados para el agente tengan declaración correspondiente en la sociedad. C7 limita el número de jugadores simultáneos para un rol. Estas piezas permiten estudiar por separado elegibilidad técnica, tipo de rol, vínculo contextual y cardinalidad. No son por sí mismas identidad universal de una party, un nombramiento externo ni una facultad jurídica. |
| Alcance de la validación | La **Tabla 13** se titula “Case Study Validation” y mapea requisitos funcionales de su caso médico de suministro a mecanismos y requisitos de ese mismo caso; no representa una observación externa de una organización. La **Tabla 14** lista dependencias y versiones fijadas para reproducir mediciones; “13” y “14” son números de tabla, no conteos de casos ni de dependencias. La sección 7.8 delimita la evaluación a una EVM local, escenarios de diversidad limitada y una configuración de compilador; el consumo de gas es un proxy de coste computacional. El artículo reporta evaluación de su implementación, pero esta ficha no ejecuta código ni verifica independientemente sus medidas. |
| Límite para parties y roles | La especificación modela agentes/roles de software en un sistema de contratos inteligentes. Un rol habilitado no equivale a una asignación activa; una referencia y una cardinalidad no demuestran ejercicio fuera de ese sistema, autoridad organizacional, vigencia de un mandato ni identidad persistente de una party empresarial. La Tabla 13 es una validación interna de caso de uso, no evidencia empírica externa sobre actores organizacionales. |
| Próximo paso | Mantener P como candidata textual. Si la selección formal de fase 1 la retiene, contrastar la versión y alcance del modelo con las fuentes organizacionales pertinentes y registrar explícitamente qué distinciones no se transfieren. No inferir inclusión a partir de la etiqueta “role identity” o de la evaluación del caso. |

```mermaid
flowchart LR
  A["Agente de software"] -->|declara @PlayableRoles| E["Roles técnicamente elegibles"]
  R["Declaración @Role en Society"] --> C3["C3: coherencia agente–rol"]
  E --> C3
  B["Compartment.bindingRole"] -->|referencia comprobable| C2["C2: clase @Role declarada"]
  C2 --> X["Vínculo de rol contextual"]
  K["@RoleCardinality"] -->|máximo de jugadores simultáneos| X
  X -.-> L["No acredita por sí solo identidad de party, mandato ni actuación organizacional"]
```

El diagrama resume las restricciones examinadas en §§5.1–5.3, no una extracción o ejecución independiente del código ni una equivalencia normativa.
