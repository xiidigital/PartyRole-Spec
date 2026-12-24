# E-05 · Saldo de la campaña de 171 identidades (24-12-2026)

[Issue #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8046114765) · [Reclamo científico](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8046117571).

Base fija `803f003e2614f62f3362adae5c8de7ebcc5a6ef8`, tras la integración de #269. Se conserva su corte de 529 filas y 91 I, incluidas las ocho I de #268 y #269. La matriz completa de la campaña contiene 171 identidades exactas: cuatro I ya integradas en #269, ocho I nuevas propuestas, cuatro E2 propuestas y 155 P conservadas. No se añade fila para una P sin mecanismo o acceso acreditado; no se excluye por disciplina, por mero silencio ni por falta de PDF. Las constancias de impedimentos de recuperación documentan cautela y no autorizan reintentos de accesos denegados. Las doce decisiones se apoyan en los pasajes y límites de `datos.json` y `matriz-171.csv`; E2 se refiere al objeto inspeccionado y no adjudica obras relacionadas.

## Inclusiones de etapa 2 (8)
| Identidad | Ficha | Localizador |
|---|---|---|
| W2514588022 | [SRC-0200](../../../../02-bibliografia/SRC-0200.md) | Cap. 10 pp225–226 (PDF245–246), tablas10.1–10.2; p231/PDF251 tabla10.4; cap9 pp194–206. |
| W2735569652 | [SRC-0201](../../../../02-bibliografia/SRC-0201.md) | Manuscrito aceptado §III.A p4 física; §IV.C p6; §V.A p7. |
| W4210927892 | [SRC-0202](../../../../02-bibliografia/SRC-0202.md) | §1 p2; §4 pp9–10; §8 p26. |
| W4417348094 | [SRC-0203](../../../../02-bibliografia/SRC-0203.md) | §2 pp6–7; §2.2 pp10–18. |
| W1529883528 | [SRC-0204](../../../../02-bibliografia/SRC-0204.md) | §5.3 pp94–95 (PDF108–109), §5.4 pp103–105 (PDF118). |
| W1972470233 | [SRC-0205](../../../../02-bibliografia/SRC-0205.md) | §III p1056; §IV.A–B pp1056–1057; Tabla I. |
| W2010855491 | [SRC-0206](../../../../02-bibliografia/SRC-0206.md) | §Smart Residential Buildings as Multi-agent Organizations pp35–36 (PDF3 para p36), pp41–42 (PDF8–9). |
| W2017435659 | [SRC-0207](../../../../02-bibliografia/SRC-0207.md) | arXiv:1604.04728v1 §I p1; §II.A p2; §II.B p3. |

## Exclusiones de etapa 2 (4)
- **W2892520266:** arXiv:1809.09805v4 §1 p2, §2 p2, §6 pp15–16. Contribución inspeccionada es taxonomía de lenguajes y verificación de contratos; partes se introducen como contexto, no como estructura conceptual pertinente al problema de comparación. No exclusión por dominio ni por falta de novedoso mecanismo universal; conservar referencia contextual.
- **W4200336792:** Prefacio PDF5, índice PDF6, editorial pp1–2 (PDF8–9). ID corresponde a volumen de reimpresión con editores y artículos individualmente citables; editorial/índice describen alcance de contribuciones, no estructura conceptual unitaria pertinente. No adjudica piezas individuales ni incorpora candidatos nuevos ni extrapola por ámbito.
- **W4412959843:** §2.1–2.3 pp744–746; §4.2 pp748–749. Objeto formal inspeccionado: interacción entre decisiones de subsistemas adquirente/objetivo y modos de aculturación; parámetro gerencial de retención de decisiones y rendimiento. No modela el vínculo entre dos partes como unidad ni la asignación de función a portador. No exclusión por estudiar fusión ni por simple falta de la palabra rol; no inferir efectos jurídicos.
- **W4308578607:** Cap4 p66 impresa/PDF89; §7.2.1.1–2 p154/PDF177. Revisión tercera independiente: el propio texto delimita modelo individual de decisión por valores, normas y metas; señala ausencia de roles sociales/dinámica grupal y propone identidad/roles como futuras extensiones; interacción social escasa. No estructura pertinente de relación o participación en el objeto implementado. No negar pertinencia contextual de normas/valores ni excluir por ámbito socioecológico; edición editorial repositorio DOI y fecha 11 nov 2022 frente a captura 8 nov.

## Constancias y límites
El cotejo de manifestaciones exactas distingue versión editorial y manuscrito de autor; no se presume equivalencia ni autoridad jurídica. La matriz registra los localizadores históricos de recuperación y las huellas de resúmenes archivados; se verificaron privadamente 30 PDF existentes dos veces contra bytes, huellas y modo de acceso. Las constancias de custodia no son una licencia de republicación. Para SRC-0202 y SRC-0203, las versiones editoriales cotejadas declaran CC BY 4.0 aplicable al artículo; se verificaron portada/DOI/autores, indicaciones de licencia y créditos, sin exclusión específica de material de terceros, marcas de descarga personal, adjuntos ni metadatos privados identificados. Conforme a AGENTS.md regla 5, se conservan las copias públicas exactas en `ref/pub/`, con atribución, licencia y enlace desde las fichas. Las restantes seis inclusiones no tienen autorización irrestricta acreditada de republicación íntegra: sus limitaciones concretas se registran en `datos.json` y fichas. El inventario privado, huellas de PDF privados, binarios restringidos y rutas privadas no se publican. El verificador comprueba las constancias declaradas, identidad semántica y las huellas de los dos PDF públicos exactos; no pretende volver a verificar los archivos privados. No se ejecutan consultas nuevas ni se infieren aristas/recibos propios de bibliografías completas.

## Corte propuesto
541 filas únicas: 99 I, 415 E1, 11 E2, 3 D, 13 A. 528 decisiones definitivas de 2.346 identidades trazadas, 1.818 pendientes. Se preserva byte por byte el prefijo de piloto y fuentes, incluidas todas las decisiones anteriores. Este saldo no es porcentaje de completitud de fase 1; no se declara saturación.

## Replicación
Desde raíz del repositorio, después de aplicar esta propuesta:
```sh
python registro-investigacion/replicacion/fase-1-roles/adenda-171-saldo-12-20261224/verificar.py --self-test
```
El verificador es de solo lectura: valida prefijos, adenda, catálogo, matriz 171, identidad y huella de resúmenes contra el blob semántico fijado, colisiones, saldo y diez negativos, incluidos PDF público omitido o alterado. Dos ejecuciones de la propuesta en memoria fueron idénticas. La revisión exacta y la coordinación del orden serial de integración siguen siendo necesarias.

## Copias públicas sin modificación

- [SRC-0202](../../../../ref/pub/SRC-0202_christie-chopra-singh-2022-mandrake.pdf): © The Author(s) 2022; Samuel H. Christie V, Amit K. Chopra y Munindar P. Singh; Autonomous Agents and Multi-Agent Systems 36:16, DOI 10.1007/s10458-021-09540-8. Copia exacta, sin modificaciones. [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SHA-256 `e841385221041b5e68ebc518575f317eda50a5a8197ca26a95e1617b3642a981`, 1768746 bytes, 30 páginas.
- [SRC-0203](../../../../ref/pub/SRC-0203_ray-2025-monitoring-teams.pdf): © 2025 copyright held by the owner/author(s); Korok Ray; Journal of Artificial Intelligence Research 84, artículo 26, DOI 10.1613/jair.1.19798. Copia exacta, sin modificaciones. [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SHA-256 `2633a709a8dd3549f6b59c325d27fa5f23b16ec3b76251ef198aea6268c44b4f`, 439224 bytes, 28 páginas.
