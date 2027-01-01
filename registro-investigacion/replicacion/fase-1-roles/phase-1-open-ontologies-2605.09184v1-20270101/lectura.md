# Lectura independiente · Open Ontologies: Tool-Augmented Ontology Engineering with Stable Matching Alignment

**Fuente cotejada:** arXiv:2605.09184v1, Fabio Rovai, 9 de mayo de 2026; 10 páginas; SHA-256 `bf1198a5017b310512ae6648c597dda6bab61f1119cda469a3581025de7713c6`. La versión v1 y la licencia CC BY 4.0 se verificaron en el registro HTML; la primera página del PDF fija el mismo identificador `2605.09184v1`.

## Contenido por localizador

- **Resumen y §1:** el trabajo propone una plataforma Rust para construcción, razonamiento OWL, alineación y gestión de ciclo de vida mediante MCP. Presenta tres afirmaciones empíricas sobre matching estable, modalidad de acceso y el sistema integrado.
- **§3:** el motor usa Oxigraph, OWL-RL, SHIQ parcial, SHACL y reglas. El módulo de alineación calcula seis señales y aplica matching estable 1:1, reteniendo el mejor destino por clase y evitando pares muchos-a-muchos. “Asignación” aquí describe alineación de clases fuente/destino.
- **§4, especialmente §4.3 y tabla 3:** los autores comparan lista de nombres, archivo OWL crudo y herramientas MCP para OntoAxiom; reportan F1 0.431, 0.323 y 0.717, respectivamente. El texto también informa OAEI Anatomy F1 0.832 y Conference F1 0.438. No se reprodujeron tablas, mediciones, benchmarks ni código.
- **§5:** en Anatomy, cinco configuraciones con matching dan F1 de 0.830–0.834 y tres sin matching 0.728. La conclusión de que la estrategia domina los pesos se limita al conjunto probado, donde la mayoría de pares carecen de estructura compartida.
- **§6–§8:** se discute por separado la modalidad de acceso y el diseño de matching. Los límites incluyen no haber presentado resultados a OAEI oficial, ablation limitada a Anatomy, una condición de archivo OWL basada en subagentes, perfiles de razonamiento diferentes, proyecto de un solo desarrollador y dependencia de Claude.

## Adenda posterior fijada a commit upstream

Los resultados impresos en v1 se conservan como historia del manuscrito. La [adenda metodológica](adenda-metodologica-upstream-4be779d.md) registra por separado la documentación fijada a `4be779dadc18a57eb6853c9c7558e9ccd8be5335`: el tie-order fix de Anatomy informa 0.829 (P 0.960, R 0.730, cifra 1,152), mientras el default 0.833 es otro resultado; Conference permanece en 0.438 con 15/21 pares, sin nueva corrida en esta revisión. La tabla posterior de Claude para OntoAxiom informa macro nombres/raw/MCP 0.451/0.768/0.713 y micro 0.397/0.686/0.717. La lectura posterior revierte la comparación v1 de nombres y OWL crudo en macro y micro, y no demuestra una superioridad general de MCP en exactitud; sí atribuye a MCP consultas auditables. No se reprodujo ninguna medición.

## Delimitación para PartyRole-Spec

El objeto de estudio es ingeniería de ontologías y matching de clases. El PDF no propone ni evalúa una regla de asignación de una parte a un rol. Tampoco aporta evidencia de autoridad, mandato, duración, ejercicio o acto real. La fuente es un complemento metodológico de Fase 1, fuera de E-05 y de la cohorte fija; no crea una decisión ni fila de piloto.

La licencia CC BY 4.0 del manuscrito permite conservar y atribuir esta versión. La licencia MIT del software que menciona el artículo no se extiende ni se necesita para este expediente.
