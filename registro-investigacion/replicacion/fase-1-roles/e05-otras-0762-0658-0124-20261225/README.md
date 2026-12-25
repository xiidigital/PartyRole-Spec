# E-05 · relectura de tres identidades OTRAS · 25-12-2026

El paquete parte del `main` `fa054ca68d03c2df479cb238df96377775482e9a`, posterior a la integración de #328, y se publicó para revisión en [PR #329](https://github.com/xiidigital/PartyRole-Spec/pull/329). Las tres identidades estaban como P en el saldo histórico fijado. Se cotejaron sus ediciones exactas ya conservadas en Library privada; no hubo nuevas búsquedas ni descargas editoriales. El paquete no publica los PDF, sus hashes privados, ni identificadores o rutas de custodia.

## Dictámenes

| Identidad histórica | Decisión candidata | Evidencia de texto completo | Alcance y límite |
| --- | --- | --- | --- |
| SRC-S-0762 / W7225023156 · Pedro Teixeira Zanchin (2026) | I parcial, etapa 2 | pp. 151–154 impresas (PDF físico 3–6) distinguen unidad, individuación numérica, diferencia epistemológica y persistencia; pp. 155–158 (PDF físico 7–10) comparan continuidad de forma/organización con continuidad material, con casos del navío; p. 159 sintetiza el límite del argumento. | Comparador explícito de criterios de identidad diacrónica. Trata sustancias materiales y debate aristotélico; no formaliza identidad de partes organizativas, asignación de roles, participación, mandato ni autoridad. Se conserva P en etapa 1. |
| SRC-S-0658 · Stark y Esswein (2012), DOI `10.1007/978-3-642-34002-4_6` | E2, etapa 2 | pp. 80–84 impresas (PDF físico 3–7), tablas 1–3, clasifican resultados empíricos y no validados sobre entidades/propiedades, relaciones, legibilidad y comprensión; pp. 85–86 resumen dependencias y trabajo futuro. | Revisión estructurada de hipótesis cognitivas de modelado conceptual. El texto no ofrece una estructura inspectable de actor, parte, rol, identidad o asignación para E-05. E2 se basa en el cotejo completo, no en falta de acceso. |
| SRC-S-0124 / W7222928755 · Mallikarjuna Yadav Bachu (2024), DOI `10.15662/ijrai.2024.0703017` | I parcial, etapa 2 | Tabla 12, p. 10872 impresa (PDF físico 12), asigna a cada fase un “Primary Owner” y sus actividades; tabla 16, p. 10875, trata el responsable de seguimiento; la conclusión y el cuestionario de pp. 10877–10878 sitúan la asignación dentro de un ciclo de evaluación y relación contractual. | Comparador aplicado de asignación contextual de responsabilidad: fase del proceso → función propietaria. El marco evalúa proveedores de IA generativa; no define una ontología general de Party/Role, identidad persistente ni autoridad jurídica. Se conserva P en etapa 1. La propuesta E2 del comentario previo se corrige porque la tabla 12 sí expone una asignación inspeccionable, dentro del criterio E-05 para casos estructurados. |

La lectura fue realizada por el responsable del expediente; no se presenta como acuerdo entre revisores independientes. La autorización, custodia privada y derecho de redistribución se mantienen separados de la decisión científica. Zanchin indica CC BY-NC-SA 4.0; Stark es una copia editorial compartida por autora con copyright Springer; Bachu no tiene licencia de redistribución acreditada. Ningún binario se incorpora al repositorio.

## Identidad y versión

- **SRC-0273 / SRC-S-0762 / W7225023156.** Pedro Teixeira Zanchin, “Individuação e identidade diacrônica em Aristóteles: matéria, forma e o estatuto ontológico das formas substanciais”, *Hypnos*, vol. 57, 2.º semestre de 2026, pp. 149–160; publicado el 29 de octubre de 2026. La ficha anterior no registra DOI. [Ficha editorial](https://hypnos.org.br/index.php/hypnos/article/view/774). Edición editorial completa de 12 páginas, CC BY-NC-SA 4.0; no se redistribuye el binario.
- **SRC-0274 / SRC-S-0658.** Jeannette Stark y Werner Esswein, “Rules from Cognition for Conceptual Modelling”, actas ER 2012, LNCS 7532, pp. 78–87, DOI `10.1007/978-3-642-34002-4_6`. [Ficha de edición compartida por la autora](https://www.researchgate.net/publication/262364417_Rules_from_Cognition_for_Conceptual_Modelling). Copia completa de 10 páginas; copyright Springer, sin permiso de redistribución acreditado.
- **SRC-0275 / SRC-S-0124 / W7222928755.** Mallikarjuna Yadav Bachu, “A Security Due-Diligence Framework for Evaluating Third-Party Generative AI Vendors”, *International Journal of Research and Applied Innovations*, 7(3), mayo–junio de 2024, pp. 10861–10879, DOI `10.15662/ijrai.2024.0703017`; la fecha editorial registrada es 20 de junio de 2024. [Ficha editorial](https://ijrai.org/index.php/ijrai/article/view/770). PDF exacto de 19 páginas, sin licencia de redistribución acreditada.

La identidad por W, DOI o identificador histórico se cotejó contra `piloto.csv`, `02-bibliografia/fuentes.csv` y el saldo congelado; no se encontró fila formal previa ni duplicado por esos identificadores. No se infieren equivalencias por título.

## Recibos propios

Se hicieron únicamente las dos consultas exactas para las inclusiones propuestas, sin credenciales y con el corte E-05 `2026-12-12`. Ambas respuestas fueron HTTP 200 terminales, una página y cero resultados. Son ceros observados en una respuesta terminal, no inferencias por ausencia de W.

| Semilla | Filtro | Páginas | Estado | Obras citantes |
| --- | --- | ---: | --- | ---: |
| W7225023156 | `cites:W7225023156,to_publication_date:2026-12-12` | 1 | HTTP 200, terminal | 0 |
| W7222928755 | `cites:W7222928755,to_publication_date:2026-12-12` | 1 | HTTP 200, terminal | 0 |

La cobertura pasa de 158/164 a 160/166; permanecen seis inclusiones sin recibo terminal. No se consultó SRC-S-0658 porque no tiene W exacto en la captura disponible. Las respuestas, horas CDMX, filtros, cursores, tamaños y hashes de los JSON públicos constan en el [ledger de recibos](../recibos-entrantes-0762-0124-20261225/ledger.json) y en `manifest.json`. El recibo no evalúa obras citantes ni constituye una ronda de citas completa.

## Conciliación candidata

`piloto.csv` conserva byte por byte sus 668 filas de base y añade tres: dos I parciales y una E2. `fuentes.csv` conserva 257 filas de base y añade tres registros bibliográficos con estado explícito. El candidato tiene 671 filas y 260 fuentes. En la cohorte histórica fija de 2.346, las tres identidades eran P: la proyección es 618 decisiones definitivas y 1.728 pendientes, con I 166 y E2 15; las 13 A siguen separadas. El conteo del piloto incluye filas fuera de la cohorte histórica y no se usa como denominador global. No se declara saturación ni cierre de fase 1.

## Verificación

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-otras-0762-0658-0124-20261225/verificar.py --repo .
python3 registro-investigacion/replicacion/fase-1-roles/e05-otras-0762-0658-0124-20261225/verificar.py --repo . --self-test
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-otras-0762-0658-0124-20261225/SHA256SUMS
git diff --check
```

El verificador exige las tres identidades y decisiones exactas, verifica saldos históricos, bibliografía, localizadores, respuestas terminales, cursores, bytes, hashes y prefijos binarios. Los negativos comprueban omisión, duplicación, sustitución de ID/DOI, cambio de categoría o localizador, pérdida del prefijo, sustitución de semilla/archivo, respuesta no terminal y JSON modificado aun cuando el hash del ledger se actualice.
