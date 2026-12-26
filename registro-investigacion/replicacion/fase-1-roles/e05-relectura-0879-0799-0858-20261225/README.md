# E-05 · segunda lectura de tres fuentes MATRIZ

Este expediente se prepara sobre `main` `675b15040ac3d20056cca1e4db619644895a3e0c`, después de integrar #338. Contrasta tres identidades históricas P con las copias exactas ya preservadas; no ejecuta búsquedas bibliográficas ni modifica el protocolo.

## Dictámenes propuestos

| Identidad histórica | Etapa 1 | Etapa 2 | Fundamento y límite |
|---|---:|---:|---|
| SRC-S-0879 · DOI 10.5120/168-294 | P | I | La encuesta secundaria distingue agente, capacidad y rol, y describe el registro/búsqueda de habilidades y roles en facilitadores (secc. 2.3, pp. impresas 19–20, tabla 1; secc. 2.5). Comparador parcial de descriptores de agentes; no se atribuyen a esta encuesta los modelos que cita ni se infiere identidad persistente, asignación formal o mandato. |
| SRC-S-0799 · W7167065144 · DOI 10.48550/arxiv.2607.00006 | P | I | arXiv:2607.00006v1; el manuscrito está fechado 2026-05-01 (no se confunde esa fecha interna con la fecha de depósito), 30 páginas, CC BY-NC-SA 4.0 según la ficha de esa versión. §§1.2 y 4.1 (PDF pp. 4 y 17) proponen individuación del contenido representacional como par vehículo–régimen; la semejanza entre regímenes no prueba identidad del sustrato. Comparador acotado de individuación contextual, no un modelo organizativo de partes/roles ni un criterio universal. |
| SRC-S-0858 · W2118966239 · DOI 10.1109/WIIAT.2008.140 | P | P | La copia de cinco páginas describe monitoreo de actividad de negocio y trazas temporales; las páginas físicas 2–3 muestran sorts ALARM/OBJECT y predicados de eventos. La copia de autor no acredita si es AAM o VOR ni resuelve la manifestación editorial. Se conserva P y no se añade al piloto o al catálogo. |

Las dos I mantienen P en etapa 1: no se excluyen como irrelevantes ni se afirman como modelos generales. La tercera identidad permanece pendiente de versión, no se convierte en E2 por ese impedimento. Los archivos exactos se verificaron en custodia privada local; no se incorpora ningún PDF, ZIP, hash privado ni ruta de custodia al cambio público.

## Reproducción

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-relectura-0879-0799-0858-20261225/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-relectura-0879-0799-0858-20261225/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-relectura-0879-0799-0858-20261225/SHA256SUMS
git diff --check
```

El generador fija la base, conserva byte por byte los prefijos del piloto, fuentes y bibliografía, añade solo las dos decisiones I identificadas, y aplica adendas idempotentes al README, STATUS, índice y bitácora. La verificación comprueba claves históricas, DOI/W, etapas, fuentes, balances, manifiestos y huellas; los negativos intentan omisión, sustitución de identidad, promoción de etapa 1, incorporación indebida de SRC-S-0858 y duplicación. El subpaquete [recibos-w338](recibos-w338/README.md) contiene 11 respuestas terminales de los 12 W exactos, 26 pares citantes→destino y un primer intento que no pudo archivarse; ese intento no se repitió ni se cuenta como cero.

## Saldo condicionado

La base integrada de #338 conserva 723 filas de piloto, 289 fuentes, 193 I y 17 E2; dentro de la cohorte fija hay 671/2.346 decisiones definitivas y 1.675 pendientes. Si ambas propuestas pasan revisión e integración, quedarían 725 filas, 291 fuentes, 195 I, 17 E2, 12 A, 673/2.346 definitivas y 1.673 pendientes. SRC-S-0858 permanece P y no suma a ninguno de esos conteos. La cobertura de recibos propios pasa del corte base 164/193 al candidato 175/193, con 18 pendientes: 11/12 W exactos nuevos tienen respuesta terminal y el primer intento de W4381888725 quedó desconocido por un fallo local de archivo, sin reintento. Las 26 aristas no son decisiones de elegibilidad. La fase 1 sigue abierta.
