# E-05 · recibo W137437123 y segunda lectura de SRC-S-0095 — 25-12-2026

## Alcance y resultado

El paquete documenta una sola consulta pública, no autenticada y dirigida a W137437123, una I de etapa 2 ya integrada por #325. Se usó el filtro exacto `cites:W137437123,to_publication_date:2026-12-12`, una página de hasta 100 resultados, cursor inicial `*` y selección de ID, DOI, título, año y autores. OpenAlex devolvió HTTP 200 y 24 resultados terminales; el cursor siguiente es nulo. `ledger.json` conserva la URL sin credenciales, las horas originales en CDMX, los bytes, la huella pública y el nombre de la captura. `pares-entrantes.csv` contiene 24 pares dirigidos y 24 IDs citantes distintos.

La arista de índice solo registra la relación citante → W137437123. No prueba que la referencia aparezca en la bibliografía impresa, que el inventario de referencias sea completo ni que las obras citantes sean elegibles. No se consultó ninguna otra identidad. Las dos I de #325 sin un W exacto permanecen sin recibo resoluble; no se registran como ceros.

En el mismo bloque, una segunda lectura focalizada de la edición pública expurgada de la tesis de Rosalind A. Napleton-King (2018), DOI de la versión de registro `10.22024/UniKent/01.02.69133`, reconsidera la propuesta E2 de #131/8070306424. El PDF de la copia del repositorio identifica una versión pública expurgada, pero declara `UNSPECIFIED` como versión del documento; el DOI se atribuye a la versión de registro, no se usa para afirmar identidad binaria. No se buscó una versión no expurgada ni se redistribuye la copia.

La segunda lectura encuentra una estructura conceptual inspeccionable: PDF físico p. 15 (impresa p. 13) delimita actores como personas u organizaciones con agencia y usa “parties” para actores involucrados en una actividad, arreglo, situación o intercambio; se omite un número de sección para esta página porque no se corroboró. §1.2.2, PDF pp. 16–18 (impresas pp. 14–16), trata actores y relaciones; §2.4.2.3, PDF p. 31 (impresa p. 29), representa actores como nodos y relaciones como aristas, y describe posiciones relacionales como puente, experto de confianza, líder o persona influyente. Se propone I parcial como comparador de parte, participación y posición contextual derivada de relaciones. No modela una asignación formal de rol, identidad persistente, mandato, autoridad jurídica ni validez de una asignación. La segunda lectura es del mismo responsable y no estima acuerdo entre revisores; queda a revisión exacta.

La copia de tesis permanece privada y no se incorpora al paquete. Su registro institucional indica CC BY-NC-ND y el texto consultado contiene expurgaciones de confidencialidad. La ficha cita solo metadatos, paráfrasis y localizadores.

## Saldos diferenciados

La base `ca7e683c80b1c7d4352dbe78e5a241c2b175b676` tiene 665 filas de piloto, 254 fuentes, 161 I, 612 decisiones definitivas de 2.346 y 1.734 pendientes. El último corte anterior a esta consulta registraba 156/161 recibos terminales; al completar W137437123 son 157/161, con cuatro pendientes conocidos: ECGI, SRC-S-0285, SRC-S-0316 y SRC-S-0332. Los casos sin W exacto siguen pendientes.

La propuesta de SRC-S-0095 añade una I histórica, una fila de piloto y una fuente: 666 filas de piloto, 255 fuentes, 162 I, 613/2.346 decisiones definitivas y 1.733 pendientes (OTRAS: 161). Como no se consultó el recibo de W2903799494, la cobertura proyectada del candidato es 157/162; permanecen pendientes ECGI, SRC-S-0285, SRC-S-0316, SRC-S-0332 y W2903799494. Selección y recibos son denominadores distintos. Estos son saldos candidatos hasta que se revise e integre el PR.

## Reproducción

Desde la raíz del repositorio, con la base congelada disponible:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-post325-recibo-y-segunda-lectura-20261225/construir.py --repo .
python3 registro-investigacion/replicacion/fase-1-roles/e05-post325-recibo-y-segunda-lectura-20261225/verificar.py --repo .
python3 registro-investigacion/replicacion/fase-1-roles/e05-post325-recibo-y-segunda-lectura-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/e05-post325-recibo-y-segunda-lectura-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

El constructor usa solo la respuesta JSON congelada. El verificador reconstruye los 24 pares, contrasta ID/DOI/catálogo del destino, preservación exacta de los prefijos del piloto y fuentes, la fila de decisión, el estado de la fuente y la conciliación de saldos. Los controles negativos rechazan destino sustituido, origen sustituido, omisión, duplicación, DOI cambiado, categoría cambiada y denominador alterado. No se incluye ningún PDF.
