# E-05 · SRC-S-0234 retenida en P/P

Este expediente documenta por qué no se formaliza una propuesta E2 para SRC-S-0234 (SRC-0285; Joan Font Fàbregas y Paloma Fontcuberta Rueda, “Participación política versus participación electoral”, *Papers* 34, 1990; DOI 10.5565/rev/papers/v34n0.1560; OpenAlex W1881873629). La página editorial identificada es https://papers.uab.cat/article/view/v34-font-fontcuberta. La ficha declara CC BY-NC 4.0; se conserva la referencia y la licencia, no el PDF en el repositorio.

La manifestación observada tiene 17 páginas físicas y termina en la página impresa 61; su encabezado indica pp. 45–62, mientras que la ficha editorial y el índice del volumen dan 45–61. El manifiesto privado disponible registra identidad, nombre de archivo, tamaño, hash, número de páginas y un fragmento de portada, pero no registra la URL de recuperación ni una comparación página a página con el original editorial. Esa información no acredita la correspondencia exacta de la copia con la manifestación digital completa.

El segundo cotejo consideró que el contenido observado compara participación política, electoral y asociativa mediante encuestas, escalas y tablas, y que ese objeto no demuestra por sí mismo un mecanismo PartyRole. Sin embargo, esa conclusión sustantiva no basta para formalizar E2 sin acreditar primero la integridad de la manifestación. Por eso la decisión se mantiene **P/P**: el dictamen E2 anterior queda como provisional y no se añade una fila a `piloto.csv`.

La retención y el límite de evidencia quedaron registrados en [#131, comentario 8085912193](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8085912193). El PR #345 se corrige en la punta con un commit normal y se cierra sin integrar; su historial previo no se reescribe. El PDF no está en la punta corregida ni en `main`; la copia privada local se preserva por separado.

## Estado de la rama al cierre

La base de #345 fue `29803970b222455414fd8f361e0ce8c2a58eac4d`: 727 filas de piloto, 295 fuentes, 197 I, 17 E2, 675 decisiones históricas definitivas de 2.346 y 1.671 pendientes. Después, #346 añadió siete artefactos de citas por una ruta disjunta; el `main` actual es `c41b0962f29e874e1c3c226b6d442ee4cdcca491` y los maestros mantienen los mismos conteos. La rama conserva la ficha y la referencia de SRC-0285 como `Candidata dirigida`, sin decisión de selección; su paquete local registra 727 filas de piloto, 296 fuentes de referencia, 197 I, 17 E2, 675/2.346 definitivas y 1.671 pendientes. El cierre de #345 no altera `main`.

## Reproducción

Desde la raíz del repositorio:

```bash
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-font-participacion-e2-20261226/construir.py
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-font-participacion-e2-20261226/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-font-participacion-e2-20261226/SHA256SUMS
git diff --check
```

El constructor conserva byte por byte el piloto base, agrega únicamente la ficha bibliográfica y su referencia, y rechaza una copia PDF pública en `ref/pub`. El verificador valida identidad, DOI, estado P/P, referencia, licencia, prefijos, manifiesto y hashes, con 10 controles negativos. No realiza consultas ni descargas.
