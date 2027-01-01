# Open Ontologies · complemento documental de Fase 1

**Estado:** propuesta de incorporación como complemento documental de Fase 1, fuera de E-05. El PR [#479](https://github.com/xiidigital/PartyRole-Spec/pull/479), vinculado a [#478](https://github.com/xiidigital/PartyRole-Spec/issues/478), permanece en borrador y no está integrado. Responsable de seguimiento: César Benjamín, autor de #478 (sin persona asignada formalmente). Siguiente paso: revisión técnica independiente del head corregido y, antes de integrar, reconciliación con `main` vigente. El orden depende de completar la revisión y actualizar la base; este expediente permanece separado de las correcciones E-05. No se suma una decisión a la cohorte fija, no se añade una fila al piloto y no se inicia fase 2.

## Identidad y versión

Fabio Rovai, *Open Ontologies: Tool-Augmented Ontology Engineering with Stable Matching Alignment*. arXiv:2605.09184v1, categoría cs.AI, fecha del v1: 9 de mayo de 2026. DOI `10.48550/arXiv.2605.09184`; el resolver respondió HTTP 200 y dirigió a `https://arxiv.org/abs/2605.09184`. El HTML del v1 muestra `License: CC BY 4.0`. El PDF fijado tiene 10 páginas y SHA-256 `bf1198a5017b310512ae6648c597dda6bab61f1119cda469a3581025de7713c6`. La licencia del manuscrito es independiente de la licencia MIT que el artículo atribuye al software.

El preprint se descargó una sola vez desde `https://arxiv.org/pdf/2605.09184v1` el 2027-01-01 UTC. Se conserva con atribución en `ref/pub/SRC-0477_rovai-open-ontologies-2605.09184v1.pdf` y con nota de licencia en `ref/pub/SRC-0477_rovai-open-ontologies-2605.09184v1-attribution.txt`. No se copió el código del repositorio mencionado por el artículo.

## Lectura y alcance

El artículo presenta un sistema de ingeniería de ontologías en Rust que expone construcción, razonamiento, alineación y ciclo de vida a través de MCP. En §§3–5 describe un matching estable 1:1 entre clases fuente y destino y reporta, como resultados de sus autores, F1 0.832 en OAEI Anatomy, 0.438 en Conference y 0.717 para acceso MCP frente a 0.323 al leer OWL crudo y 0.431 sin archivo. Estos resultados no se volvieron a ejecutar.

La lectura de §§6–8 conserva los límites declarados por el autor: Anatomy no se envió a evaluación oficial OAEI; la ablation de pesos se limita a Anatomy, donde los datos estructurales son escasos; la condición de lectura de OWL usa subagentes Claude y no una API controlada; y el desempeño depende de un único desarrollador y un modelo LLM. La estructura de asignación analizada es de clases de ontologías, no de partes a roles. No acredita membresía Party–Role, autoridad jurídica, mandato, continuidad ni acto ejecutado.

Se conserva una lectura íntegra previa comunicada por la coordinación en [#478](https://github.com/xiidigital/PartyRole-Spec/issues/478) y un cotejo local independiente contra el PDF v1: portada, resumen, §§3–8, tabla 3, límites y versión/licencia. La clasificación aquí es una inclusión documental de Fase 1; no es una disposición de E-05.

La [adenda metodológica posterior](adenda-metodologica-upstream-4be779d.md) conserva los resultados históricos de v1 y añade evidencia de documentación posterior fijada al commit upstream `4be779dadc18a57eb6853c9c7558e9ccd8be5335`. Separa el tie-order fix de Anatomy y la reevaluación Claude de OntoAxiom; no atribuye nuevas corridas a este expediente ni reemplaza el original.

## Reproducción local

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/phase-1-open-ontologies-2605.09184v1-20270101/verificar.py
python3 registro-investigacion/replicacion/fase-1-roles/phase-1-open-ontologies-2605.09184v1-20270101/verificar.py --pruebas
sha256sum -c registro-investigacion/replicacion/fase-1-roles/phase-1-open-ontologies-2605.09184v1-20270101/SHA256SUMS
```

El verificador usa archivos locales y `pdfinfo`/`pdftotext`; no consulta la red ni corre los benchmarks del artículo. `verificacion.json` registra el resultado y los dos controles negativos.
