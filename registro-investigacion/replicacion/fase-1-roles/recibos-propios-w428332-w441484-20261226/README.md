# Recibos propios de W4283322020 y W4414847913

Paquete de dos respuestas OpenAlex ya obtenidas el 26-12-2026 (hora de Ciudad de México), con corte de publicación hasta `2026-12-12`. No contiene credenciales ni encabezados HTTP y no vuelve a consultar la API. Los filtros guardados son exactamente `cites:W4283322020,to_publication_date:2026-12-12` y `cites:W4414847913,to_publication_date:2026-12-12`; cada respuesta es una página terminal HTTP 200.

| W destino | Total declarado y recibido | Pares exactos | Archivo | Bytes | SHA-256 |
|---|---:|---:|---|---:|---|
| W4283322020 | 7/7 | 7 | `responses/W4283322020-p001.json` | 53776 | `82cfbb993a4bd103e4df0771000a30d3d1d650f17dcdde70368222954cad9e17` |
| W4414847913 | 4/4 | 4 | `responses/W4414847913-p001.json` | 55689 | `518d82dc6905b49b5c113761aedd8f738035c39041d45e674f38c95a90fbd5ef` |

Cada fila de `pares-entrantes.csv` conserva el citante, el título, el DOI si lo devuelve la respuesta, la fecha de publicación y el destino exacto. El verificador compara los filtros internos de cada cuerpo (`referenced_works` y `to_publication_date`), los IDs de citantes, el número declarado, la terminación, la tabla de pares y las sumas. También contrasta la fuente, la bibliografía y el estado histórico contra los artefactos versionados en la base `c41b0962f29e874e1c3c226b6d442ee4cdcca491`.

Reproducción offline desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/recibos-propios-w428332-w441484-20261226/construir_paquete.py
python3 registro-investigacion/replicacion/fase-1-roles/recibos-propios-w428332-w441484-20261226/verificar_recibos.py
cd registro-investigacion/replicacion/fase-1-roles/recibos-propios-w428332-w441484-20261226 && sha256sum -c SHA256SUMS
```

`construir_paquete.py` solo lee las dos respuestas guardadas y los CSV/manifest versionados; no contiene código de red. Las salidas son deterministas. `verificar_recibos.py` falla ante sustitución de respuesta, filtro u objetivo incorrecto, citante duplicado, cita no dirigida al W exacto, fila de tabla distinta, pérdida de referencia bibliográfica o cambio en los artefactos base.

## Estado de cobertura y selección

El corte previo de recibos propios de la base integrada era `176/195`. Estas dos respuestas terminales elevan el corte a `178/197`; quedan 19 identidades del denominador sin recibo terminal. La cifra mide recibos propios, no la cobertura completa de citas ni selección bibliográfica. La base `c41b0962` conserva 727 filas de piloto, 295 fuentes, 197 I y 17 E2, con 675/2346 decisiones históricas definitivas y 1671 pendientes. Este paquete no modifica `piloto.csv`, `fuentes.csv`, las decisiones ni el denominador.

## Cruce saliente de SRC-0311

Se contrastaron las referencias impresas 3:36–3:41 (páginas físicas del PDF 36–41) de `ref/pub/SRC-0311_audrito-collective-processes-2025.pdf`. La versión publicada LMCS tiene DOI `10.46298/lmcs-21(4:3)2025`, licencia CC BY 4.0 declarada en el PDF y SHA-256 `965a06381359953f9a5c959012086883a978d7951635830eec1dfc5a789801ff`. Los siete DOI primarios con W exacto están desglosados en `bibliografia_saliente.csv` y se cotejan contra el inventario R6 fijado:

- W2948036055, DOI `10.1007/978-3-030-22397-7_12`, p. 3:38.
- W2948460618, DOI `10.1007/978-3-030-22397-7_11`, p. 3:38.
- W2972522875, DOI `10.1016/j.jlamp.2019.100486`, p. 3:41.
- W3043898699, DOI `10.1016/j.future.2020.07.032`, p. 3:40.
- W3103135538, DOI `10.1016/j.engappai.2020.104081`, p. 3:38.
- W4380634695, DOI `10.1007/978-3-031-35361-1_4`, p. 3:36.
- W4383872698, DOI `10.1162/ARTL_A_00408`, p. 3:38.

Las siete filas siguen P/P. Seis no tienen resumen atribuible a esa edición exacta; el resumen exacto disponible para W4383872698 ya se había evaluado y no resuelve la unidad/relación relevante. La lista de referencias no sustituye los textos completos y no se infiere E1 por su ausencia. No se propone ninguna decisión nueva por el cruce.

## W7166687330

Permanece P. El cotejo textual previo y su límite constan en [#131, comentario 8019663622](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8019663622) y en [el registro de custodia 8020637738](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8020637738): §3.2 representa la organización mediante cantidades de tipos de agentes; la distribución de roles aparece como contexto de la literatura, pero el mecanismo propuesto no asigna un rol concreto a una parte identificada. La copia temporal no fue recuperada tras el reinicio, y no hay una segunda lectura independiente registrada. El archivo no está presente en este checkout; no se volvió a descargar ni se promovió la P.

## Referencias de seguimiento

- [#131, recibos y cruce bibliográfico](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8089273015).
- [PR #344 integrado](https://github.com/xiidigital/PartyRole-Spec/pull/344), que formalizó las dos I de etapa 2 y no incorporó estos recibos.
- [#76, coordinación de fase 1](https://github.com/xiidigital/PartyRole-Spec/issues/76).

La fase 1 permanece abierta. Los recibos no prueban elegibilidad de los citantes, no cambian el saldo científico y no demuestran saturación.
