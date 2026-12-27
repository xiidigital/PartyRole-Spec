# E-05 · Criba titular provisional de contrapartes de las diez I de #439

Se retoman los 1.417 pares dirigidos ya acreditados en [#439](https://github.com/xiidigital/PartyRole-Spec/pull/439), no una nueva consulta por términos. Sus 1.406 contrapartes W distintas incluyen 216 presentes como extremo de los 22.365 pares de los 14 insumos históricos del expediente; 20 coinciden directamente con la cohorte fija o un W directo ya registrado, todos dentro de esas 216. Quedan **1.190 W no localizadas en ese conjunto y la cohorte fija**, sin afirmar novedad global. Se comprobó también que no aparecen en las dos proyecciones de metadatos históricas ni en las otras diez listas previas/control de reservas incluidas en [insumos-previos.json](insumos-previos.json). No se reintenta ninguna cola reservada ni se añaden estas W al universo de 2.346.

El 27-12-2026 UTC se obtuvieron por ID exacto de OpenAlex, `corpus=core`, campos ID, DOI, título, fecha/año, tipo e idioma, en doce lotes de hasta cien y cuota gratuita previamente comprobada. Coste de cuota gratuita 0,0012 USD; sin cargo adicional ni reintentos. Los doce lotes fueron terminales en su alcance: **1.176 W exactas devueltas**, 14 W no devueltas del corpus core (no inexistencia universal). Se retienen los 1.190 IDs, proyecciones y recibos sin credenciales ni cabeceras de cuenta. La captura de 1.190 fue exclusivamente de metadatos; el cotejo de los 28 resúmenes se registra aparte, sin selección científica y sin ampliar el denominador del estudio.

## Resultado provisional de título, no elegibilidad

Cuatro bloques disjuntos de 294 W, identificación exacta por W y título, clasificación titular conservadora. Tres bloques se codificaron de manera independiente mediante lectura de títulos y grupos de motivos; el cuarto usó una regla léxica determinista reproducible (`criba4.py`), por lo cual se conserva su procedimiento y no se confunde con evaluación independiente de calidad ni con un protocolo formal de selección. El código de agrupación conserva las categorías de los cuatro bloques, normaliza prioridad por categoría y coteja todos los IDs sin duplicación. Las etiquetas son orientativas y pueden discrepar; deben contrastarse con resumen/texto, no son tasas científicas ni se excluye una obra solo por título. Particularmente, no se presupone transferencia técnica por la palabra «rol»; temas sociales, culturales o de género no se elevan a comparador directo sin mecanismo explícito. Los títulos genéricos o ambiguos permanecen en reserva o posible.

| Bloque | Directa | Posible | Reserva | Ajena provisional | Total |
|---:|---:|---:|---:|---:|---:|
| 1 | 9 | 73 | 6 | 206 | 294 |
| 2 | 8 | 209 | 9 | 68 | 294 |
| 3 | 1 | 197 | 25 | 71 | 294 |
| 4 | 10 | 166 | 79 | 39 | 294 |
| **Total** | **28** | **645** | **119** | **384** | **1.176** |

`DIRECTA`: prioridad para examinar un mecanismo sugerido por el título; `POSIBLE`: vínculo plausible no comprobado; `RESERVA`: identidad/versión/tema insuficiente; `AJENA_PROVISIONAL`: el título indica otro objeto, **no E1**. Las 28 candidatas directas fueron consultadas por ID exacto para recuperar el resumen indexado: 28 resultados, 16 resúmenes disponibles y 12 nulos. Un lote terminal dentro de cuota gratuita (0,0001 USD), ninguna nueva recuperación temática. Cuatro subbloques de siete cotejaron el mecanismo conceptual de manera provisional. [Registro de 28](directas-28-resumenes.csv) conserva huellas canónicas de los índices de resumen disponibles, motivos parafraseados y prioridad, no el texto ni el índice protegido. Se identifican seis candidatas de lectura alta, once prioridades por título con resumen nulo, seis lecturas medias, cuatro reservas y una ajena provisional; ninguna decisión de elegibilidad. W2576232503 y W7124132117 comparten título/año e índice exacto de resumen, pero difiere la evidencia DOI; reserva de identidad, no D ni doble evidencia. W2907031015 y W7216809036 presentan títulos coincidentes, no se colapsan. W4401775131 (volumen) y capítulos relacionados no transfieren contenido entre manifestaciones. No se descarta definitivamente ninguna de las 384 provisionales, y las 14 no devueltas no se clasifican. Este expediente no es una ronda completa de cierre ni prueba nuevas obras elegibles. No modifica el piloto, el catálogo, las fuentes de texto ni el maestro de aristas. La selección fija de #441 permanece 810/2.346 y 1.536 P/A; Fase 1 abierta.

## Reproducción sin red

Ejecutar desde un repositorio que contenga los blobs históricos:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-criba-contrapartes-439-1190-20261227/verificar.py --repo . --pruebas
```

El verificador reconstruye las 1.190 semillas a partir de #439, la cohorte y el conjunto histórico, coteja las 12 fuentes de metadatos/listas de reservas, demuestra que no repite IDs de esas fuentes, comprueba 12 recibos y 1.176 W de las proyecciones, deriva los cuatro bloques, reproduce el CSV consolidado en un directorio temporal, valida el subconjunto exacto de 28 y el estado 16/12, y prueba controles negativos. Con `--abstractos-local` coteja adicionalmente las huellas contra la proyección privada original autorizada; no reconstruye ni publica abstracts. La lista de clasificación no se vuelve a usar como fórmula de exclusión. `captura.py` preserva el procedimiento de red histórico; no volver a ejecutarlo en el repositorio ni repetir estas consultas. El servicio de datos de OpenAlex declara los datos CC0 ([referencia oficial](https://help.openalex.org/api/)); las copias de originales protegidos no se incluyen aquí. 
