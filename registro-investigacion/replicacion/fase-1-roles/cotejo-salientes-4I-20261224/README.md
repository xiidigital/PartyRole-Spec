# Citas salientes documentales acotadas de cuatro I: SRC-0227–0230

**Propuesta local, sin Git/publicación.** Tras integración #285, cuatro fuentes I con pasajes pertinentes: Valenzuela (#280), Piazza (#282), Cranefield/Oren (#285) y Eitan/Bukchin-Peles (#285). No se consultaron nuevas fuentes citadas ni se hicieron consultas de OpenAlex/Scopus. Se consolidan notas de agentes, cuatro derivados públicos exactos y los cortes archivados pos-#285. Se verificaron blobs/huellas de los derivados y maestres, el DOI/título impreso en su región de bibliografía y la situación de las cuatro I en CSV. No se incluyen los originales privados, sus huellas ni pasajes de las obras citadas.

## Matriz exacta y denominadores

| Fuente | Registros salientes documentales | DOI impreso | Identidad sin DOI/W | Mención no resuelta |
|---|---:|---:|---:|---:|
| SRC-0227 | 10 | 6 | 3 | 1 |
| SRC-0228 | 5 | 0 | 5 | 0 |
| SRC-0229 | 5 | 0 | 5 | 0 |
| SRC-0230 | 12 | 12 | 0 | 0 |
| Total | 32 | 18 | 13 | 1 |

31 entradas bibliográficas y 1 mención sin entrada. Hay 17 DOI distintos: 18 aristas documentales con DOI menos la única duplicidad de Abbott 2017, que aparece en SRC-0227 y SRC-0230. **Dos DOI exactos conocidos (tres aristas):** Abbott 2017 DOI 10.1177/0002716216688272, W2596228668/SRC-S-0087, P del inventario histórico #247; Valenzuela 2025 DOI 10.1093/polsoc/puaf032, W4415532933/SRC-0227, I integrada #280 y P archivada en R7 sin reescritura. Los otros 15 DOI distintos tienen cero coincidencias exactas en estos cortes; no son nuevas W verificadas ni obras elegibles. Las 13 referencias sin DOI/W conservan identidad literal y localizadores sin deducción ni fusión. La mención literal Korula (2018), sin ficha correspondiente, no equivale a Kourula et al. (2019), aun cuando esta última esté impresa en otra obra. No contar crédito propio de Tabla 1 como arista externa.

Reacreditación de año impreso: Dubnick, ref24 de SRC-0229, 2003. Se conserva anotación histórica anterior si contenía 2005, no se reescribe la nota de origen.

Universo histórico 2,346; 555 definitivas, 1,791 pendientes, intacto. Total actual 559 definitivas, 122 I; 572 filas piloto y 217 fuentes. **0 nuevas consultas, 0 decisiones, 0 nuevas semillas, 0 cambios de maestros.** Las citas son documentales y la cobertura está limitada a las secciones de las inclusiones, no bibliografía exhaustiva, no prueba de elegibilidad/saturación ni ronda sin nuevas elegibles.

## Reproducción offline

Desde la raíz del repositorio, sin red, utilizando los blobs congelados posteriores a #285:

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/cotejo-salientes-4I-20261224/verificar.py --repo .
```

El manifiesto `salientes.json` contiene la identidad de los siete archivos de contraste y cuatro derivados públicos ya versionados. `verificar.py` comprueba sus blobs, las cuatro inclusiones efectivas, los localizadores, títulos/DOI, cardinalidad y cruce exacto. El resultado se conserva en `resultado-verificacion.json`: dos ejecuciones CLI iguales sobre réplica de blobs exactos y diez mutaciones rechazadas mediante la función de verificación Python. `resultado-QA-local.json` conserva los controles anteriores realizados en JavaScript (no una ejecución CLI). Las huellas y el alcance son del corte post-#285, sin afirmar exhaustividad saliente.

No se efectuaron peticiones externas ni se recuperaron originales privados. No hay nuevas semillas, decisiones o modificaciones de piloto/fuentes. Los enlaces locales y los derivados ya integrados permiten inspeccionar las secciones citadas, no sustituyen el artículo completo ni garantizan cobertura de toda su bibliografía.
