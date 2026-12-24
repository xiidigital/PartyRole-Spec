# Cruce exacto de los lotes históricos #193–200

Corte reproducible del bloque solicitado. **No se hicieron consultas externas ni nuevas búsquedas, descargas o rondas de citas.** Se preserva el commit precedente dd482dd49bd0cccf537418b80891956ba22f4c37; este expediente solo crea archivos locales en la copia aislada y no modifica el PR #248 ni publica otro PR.

## Conjunto y método

- **180 claves** desde prior-keys.jsonl de #199, fijado en commit 7f0731a7a4ef6ce4a17f5241f9d42b235b9c8338: B1 30 + lotes R2 ordinales 1–150, 30 por cada uno de #193–197. No se añade B5 151–180 ni B6 181–210: esos lotes no pertenecen a las 180 claves requeridas.
- **184 filas** R2 ordinales canónicos 211–394, extraídas de cuatro CSV fijados en #184 commit 465404299015010c2c24b6c63ab327fb311614a5, conforme a #200 commit 7accbef8881b531188c1c9360a3d0e4aa411f543. La clasificación histórica de ese tramo es 182 P y 2 E1; no se convierte en dictamen nuevo.
- Unión total **364 claves / 364 ID OpenAlex únicos**, 262 DOI normalizados no vacíos y 102 sin DOI. No hay claves repetidas dentro de los 364.
- Identidad comparada únicamente por ID OpenAlex normalizado y/o DOI normalizado. **Título/autor no se usan para declarar identidad.** Los casos sin DOI siguen cotejándose por ID exacto. Las manifestaciones con posibles versiones distintas permanecen separadas.
- Los antecedentes #186 y #204 quedan fijados como contexto de procedencia en heads 8c3ce333b713ded52e4f8839028c68491a0341b6 y 92ebbfe91889e062db72e5585044aa8c70136865. Su cruce informado contra los 697 P/D de #247 coincide con el único resultado aquí reproducido: W2108234081 / SRC-029.
- Corrección de referencia: el piloto real de #248, ya integrado, tiene **318 filas**. Se coteja con `piloto.csv` de `main` en `8143925a40c3157b96a46313f1eb6dd7de0d78a2`, SHA-256 `2c4508696a14168125f962871244e749deeb1c18fdaad549bb7dae4baf94acf3`. La captura anterior de 72 filas se atribuyó por error a #248 y se retiró del cálculo; el head `8b72cc960ed5654dfe138b91460650174ae1a40a` y `adjudicacion-final.csv` (SHA-256 `1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70`, 907 identidades) pertenecen al corte de #247. Se mantiene esa adjudicación como un contraste aparte del piloto.

## Saldo reproducido

| Cruce exacto | Resultado |
|---|---:|
| Claves 180 + 184 | 364 |
| Decisiones históricas R2 211–394 | 182 P, 2 E1 |
| Duplicados internos por ID/DOI | 0 |
| Coincidencias con el piloto integrado de main (#248, 318 filas) por OpenAlex ID exacto | 30 |
| Coincidencias con ese piloto por DOI exacto | 0 |
| Unión de coincidencias con el piloto (ID ∪ DOI) | 30 |
| Coincidencias con la adjudicación #247 (907 filas) | 1: W2108234081 / SRC-029, decisión P |
| Coincidencias con las 16 I finales de #247 | 0 |

Las 30 coincidencias del piloto integrado se distribuyen en 22 filas P/I, 4 P/E1, 3 P/A y 1 D sin etapa 2. La conciliación trata `piloto.csv.id` como una clave mixta: compara los IDs `W…` con OpenAlex ID y los DOI literales con DOI normalizado; los 30 matches son por ID y no hay match adicional por DOI. El par 364 + 318 tiene **652 identidades** tras restar la intersección exacta de 30. La comparación separada con las 907 adjudicaciones de #247 tiene **1 coincidencia**, W2108234081 / SRC-029, aún P; su unión es **1.270**. Son dos conjuntos alternativos y no se suman entre sí. No se usan títulos para crear identidad.

La única intersección con el conjunto #247 de 907 adjudicaciones es W2108234081, ya documentada como SRC-029, y conserva P. Coincide con el resultado aportado para los documentos #186/#204. Ninguna de las 16 I finales cruza con estas 364 claves. No hay doble conteo ni transferencia de dictamen.

## Evidencia dirigida y candidatos

candidatos-e05.csv enlaza los pasajes genuinos ya registrados en #200 con el instrumento vigente. Solo hay **una recomendación previa no formalizada y exacta que puede consolidarse como candidata**: Caetano y Tribolet, W123169093, DOI 10.1007/978-3-642-27260-8_13, R2 ordinal 324. La lectura previa registrada de §§3, 3.1 y fig. 2, y el comentario de #218, distinguen entrar en un rol al comenzar comportamiento de una asignación administrativa anterior. Se propone reciclar esa recomendación en una próxima consolidación, no presentarla como un hallazgo nuevo. Sigue pendiente el vínculo de manifestación entre la copia IFIP leída y los mismos bytes de Springer; no hay SHA de archivo en los registros reutilizados. Acción mínima: comprobar si ya existe copia local verificable; si no, mantener la recomendación pendiente, sin descargar en este bloque. El pasaje no prueba autoridad jurídica ni acto real.

Otros casos relevantes:

- W7138911676 / ordinal 374, W7241990778 / 383 y W4404868183 / 392 ya constan en el piloto main como I de etapa 2. Sus notas y localizadores se reciclan sin duplicar altas. En 374 el capítulo se reportó CC BY 4.0 y separa cualificación/expectativas/contexto/poderes; no acredita por sí solo autoridad efectiva. En 383, el modelo técnico enlaza agente, rol y contexto; el registro previo anota un 403 del PDF editorial y no autoriza transferir una copia no verificada. En 392, la versión publicada identificada distingue nombramiento, autorización que crea posición y acción posterior; acceso Taverne sin redistribución y no prueba de acto observado.
- W4213032647 / ordinal 278 queda en P/A por edición: copia atribuida al autor y ficha Wiley no bastan para identificar la misma manifestación; se conserva la discrepancia de cardinalidad.
- W7119512388 / ordinal 394 queda P: solo hay resumen editorial. No se transfiere evidencia de 392 por compartir autores o tema.
- Los ordinales 216 (W1529717444, ficha ORBilu, cuatro autores, pp. 95–111) y 241 (W2399729479, DOI Dagstuhl, siete autores, pp. 1–17) se mantienen distintos. Título próximo, enlace o redirección no demuestran que sean la misma edición.
- Las notas de los demás registros no acreditan texto completo exacto y mecanismo transferible; el estado continúa pendiente. Ni resúmenes ni metadatos se elevan a I.

## Próxima integración con menos PRs

No abrir un PR separado para este cruce. Reutilizar estas filas y pasajes cuando exista la próxima consolidación autorizada de selección: adjuntar únicamente el caso 324 si se resuelve la copia ya existente, y enlazar 374/383/392 a sus filas del piloto en lugar de duplicarlas. Mantener 278 como A/P, 394 como P y 216/241 separados. No cambiar #248 mientras siga en revisión, ni declarar E-05 o fase 1 cerrada.

## Reproducción offline

Desde la raíz de este checkout, con los objetos Git fuente fijados ya disponibles y la copia de solo lectura del repositorio fuente en /workspace/PartyRole-Spec:

~~~sh
python3 registro-investigacion/replicacion/fase-1-roles/cruce-historicos-364-20261222/reproducir.py /workspace/PartyRole-Spec
python3 registro-investigacion/replicacion/fase-1-roles/cruce-historicos-364-20261222/verificar.py /workspace/PartyRole-Spec
(cd registro-investigacion/replicacion/fase-1-roles/cruce-historicos-364-20261222 && sha256sum -c SHA256SUMS)
~~~

El script lee objetos Git fijados, produce cruce-364.csv y balance.json; no altera ni trae objetos remotos. verificar.py repite dos veces, compara las salidas byte por byte y comprueba conteos, identidades, colisiones exactas, únicos saldos y candidatos puntuales.
