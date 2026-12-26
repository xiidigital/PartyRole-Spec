# Cruce completo de 1.241 destinos con el corte histórico de 2.346 claves (v2)

## Corte y procedencia

Esta versión sustituye la limitación del cruce v1, que no tenía el blob exacto de las 572 filas de piloto. Se obtuvo el blob público exacto `a7a5369a95c78b47ab14dc11ddc3f26adcfc6010` y se verificó tanto su Git blob SHA-1 como 572 IDs únicos. Se retiran únicamente cuatro filas posteriores al corte fijo —`W4415532933`, `W3154360074`, `W7152552949` y `W7225742120`—, verificadas presentes en ese blob. El resultado congelado conserva 568 IDs.

Se unieron esas 568 filas con las 1.969 identidades de `inventario-pd-1969.csv`. La intersección entre ambos conjuntos es 191; por tanto, `1.969 + 568 - 191 = 2.346` claves, que concuerdan con el manifiesto del universo histórico. Los cuatro IDs excluidos se guardan como control y no forman parte de ese universo.

La comparación toma las 1.241 claves W distintas de las 1.300 apariciones de `referenced_works` de 28 listas de metadatos archivadas para I. Resuelve coincidencias con W exacto, DOI normalizado explícito y aliases explícitos registrados en piloto/inventario/disposiciones/fuentes. Nunca usa título aislado. La clasificación como I/P u otra etapa se copia de la evidencia oficial vigente o del registro histórico identificado; una arista de índice no constituye selección.

## Resultado

| Resultado | Obras W distintas | Apariciones |
|---|---:|---:|
| Coincidencia exacta con identidad en el corte histórico, hoy I | 7 | 20 |
| Coincidencia exacta con identidad en el corte histórico, hoy P | 23 | 27 |
| Sin clave W/DOI/alias explícita suficiente para conciliar | 1.211 | 1.253 |
| Total | 1.241 | 1.300 |

No hubo matches ambiguos ni coincidencias exactas fuera del corte de 2.346. «Sin clave explícita suficiente» no significa obra fuera del universo, irrelevante, nueva o no citada: queda sin conciliar. Tampoco se infiere una decisión de etapa por falta de match. No aparecieron E1, E2, D ni A entre las 30 coincidencias exactas.

## Las 23 identidades P encontradas

`p23-priority.csv` ofrece el desglose individual con título/DOI, clave canónica, cuántas apariciones y qué fuentes I las mencionan, localizador del inventario, nivel de evidencia archivada y acción documental ya registrada. El desglose se ordena por nivel de evidencia, no por una nueva evaluación científica:

- 2 tienen `resumen_historico_nivel_no_uniforme` y ambos flags previos (`evidencia_resumen=si`, `consulta_previa=si`);
- 4 tienen etiqueta de disposición `resumen_asignable_mecanismo_plausible`, pero el inventario marca `evidencia_resumen=no`;
- 8 tienen etiqueta de disposición `resumen_asignable_otra_categoria`, pero el inventario también marca `evidencia_resumen=no`;
- 5 tienen un impedimento literal archivado; se preserva y no se reintenta su ruta;
- 4 aparecen sin resumen asignable en el inventario consultado.

Estas son pistas para priorización offline. Una adenda posterior, `p23-local-abstract-audit.csv`, cotejó los archivos de respuesta exactos: las 12 filas cuya etiqueta histórica de disposición decía resumen pero cuyo flag en el inventario marcaba `no` sí tienen abstracts exactos y asignables en respuestas archivadas posteriores. El flag del inventario es un corte anterior, no evidencia de ausencia actual de resumen. W1498444112 y W2108234081 también tienen resúmenes exactos. En total, 14/14 expedientes revisados tienen abstract archivado; para ninguno se afirma aquí texto completo. Cinco otros registros mantienen impedimentos literales (sin reintento) y cuatro aparecen sin resumen asignable en los artefactos revisados. Las P se conservan sin decisión nueva. Para W2108234081 (SRC-029/tesis de Guizzardi) se conserva metadata del resumen y enlace institucional en la respuesta, pero no se afirma disponer del PDF íntegro.

## Archivos y reproducción

- `piloto-congelado-572.csv`: blob de entrada exacto, con 572 filas.
- `pilot-frozen-568-derived.csv`: filtro reproducible que elimina solo los cuatro IDs listados.
- `full-intersection-v2-w1241.csv`: una fila por W distinto, conteo de apariciones, lista de I que lo referencia, clave canónica, estado, pertenencia al corte y locators exactos.
- `full-intersection-v2-summary.json`: subtotales conciliados.
- `p23-priority.csv`: registro aditivo no adjudicativo de las 23 P.
- `p23-local-abstract-audit.csv`, `p23_local_abstract_audit.py`, `verify_p23_local_abstract_audit.py`, `README-p23-local-audit.md`: cotejo reproducible de 14 abstracts archivados y límites de evidencia.
- `build_full_intersection_v2.py`, `make_p23_priority.py`: generadores reproducibles.
- `verify_full_intersection_v2.py`: verificador solo lectura y controles negativos.

Desde la carpeta del paquete, con el snapshot histórico local indicado:

```sh
python3 build_full_intersection_v2.py --snapshot-dir /ruta/al/snapshot
python3 make_p23_priority.py --snapshot-dir /ruta/al/snapshot
python3 verify_full_intersection_v2.py --snapshot-dir /ruta/al/snapshot
python3 p23_local_abstract_audit.py --snapshot-dir /ruta/al/snapshot
python3 verify_p23_local_abstract_audit.py --snapshot-dir /ruta/al/snapshot
```

El verificador confirma el blob, las cuatro exclusiones, 568 IDs restantes, 1.969 + 568 − 191 = 2.346, la integridad de 1.241 W/1.300 apariciones, estados/locators, 7 I y 23 P, y ejecuta seis negativos en memoria (omisión, duplicado, etiqueta, exclusión, fila P omitida y conteo de cohorte alterado). Es de solo lectura. La reconstrucción de salidas se comparó dos veces byte por byte. No se hicieron consultas, nuevas descargas ni cambios al repositorio.

Los 28 JSON de respuestas de metadatos permanecen en el snapshot fuente y se excluyen del ZIP. El ZIP contiene solo los CSV de extracción/cotejo, scripts, resúmenes y huellas necesarios para reproducir el resultado; no incluye textos completos.

## Corrección documental posterior

La [adenda de 14 abstracts](README-p23-local-audit.md) concilia las 12 discrepancias de flags como cortes temporales distintos y confirma también los dos abstracts con flags afirmativos. El corte de 23 P y 7 I de esta matriz se mantiene congelado; el cotejo científico posterior de SRC-029/W2108234081 se registra por separado. Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
