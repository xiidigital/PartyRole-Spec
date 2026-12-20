# Citas entrantes R4 para cinco candidatas R1/B1

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240). **Corte:** 2026-12-20, America/Mexico_City. **Estado:** recuperación completa de cinco semillas; cribado de título/metadatos versionado; etapa 2 e inclusión formal pendientes.

## Alcance y método

Se verificaron por título, DOI, autor inicial y año las cinco semillas P de etapa 2 del [cotejo R1/B1](../evaluacion-r1-b1-candidatas-20261220/README.md). Para cada una se ejecutó OpenAlex `filter=cites:<ID>,to_publication_date:2026-12-12`, `per_page=100`, cursor inicial `*`, y selección limitada a ID, DOI, título, año y autorías. La clave se usó solo como Bearer en el encabezado, sin lectura, impresión ni persistencia en el paquete. Se capturó, guardó y cribó cada página antes de iniciar otra semilla. No hubo continuación: todas las consultas devolvieron menos de 100 filas y `has_more=false`.

| Semilla | HTTP | Total declarado | Filas | Páginas | Parada |
|---|---:|---:|---:|---:|---|
| W4206325157 | 200 | 14 | 14 | 1 | respuesta agotada |
| W3161906559 | 200 | 86 | 86 | 1 | respuesta agotada |
| W2998269553 | 200 | 0 | 0 | 1 | cero real, no error |
| W2133727307 | 200 | 53 | 53 | 1 | respuesta agotada |
| W3204449497 | 200 | 1 | 1 | 1 | respuesta agotada |
| **Total** | **5 respuestas 200** | **154** | **154** | **5** | agotamiento de las cinco respuestas |

La unidad de recuperación es la aparición seed→citante. Hay **154 apariciones y 153 IDs distintos** dentro de R4 porque W3199651620 cita dos semillas. Veinte apariciones coinciden por ID con registros de obras ya presentes en R1/R2/R3; se conservan sus nuevas procedencias como `D` de duplicado previamente registrado y no se vuelven a contar como obras nuevas. Así quedan **133 IDs distintos no presentes por ID en esas rondas previas**; esta comparación no sustituye la deduplicación global por DOI ni una decisión final de inclusión. W3135634956, por ejemplo, es una semilla ya registrada y no una obra nueva.

## Cribado

`cribado-r4.csv` tiene una decisión por cada aparición y un motivo. `D` significa coincidencia exacta con una obra ya registrada por OpenAlex ID; conserva la arista y no hereda una decisión. `E1` significa exclusión en etapa 1 por título/metadatos: el título nombra un objeto de dominio distinto y no hace visible un mecanismo transferible de party, identidad, rol, relación organizacional o participación. `P` conserva una candidata cuyo título expone un mecanismo técnico potencialmente comparable (roles, relaciones, agentes/organizaciones, tipos, identidad, contexto, ontología o modelado conceptual). Cuando el título no resuelve la pertinencia, se mantiene P. Cada P sigue pendiente de revisar resumen/texto; no equivale a pertinencia confirmada ni inclusión formal. Las decisiones de título no pretenden demostrar mecanismos que no aparecen en el título.

| Resultado de cribado por aparición | Cantidad |
|---|---:|
| P, pasa a revisión siguiente | 111 |
| E1 por título/metadatos | 23 |
| D, ID ya registrado; arista preservada | 20 |
| **Total** | **154** |

Los P incluyen una cita que aparece en dos semillas; para la siguiente revisión se agrupan obras por ID y se mantienen ambas procedencias. Los 20 D y las aristas cruzadas no se suman a obras únicas. El paquete no concede inclusión y no afirma saturación fuera de estas cinco listas de citas.

## Reproducción y archivos

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220
(cd "$p" && sha256sum -c SHA256SUMS)
python3 -B "$p/verificar_paquete.py"
```

El capturador `capturar_una_pagina.py` guarda una página por invocación y mantiene una continuación temporal local con permisos restringidos si una respuesta la requiere. En este corte no hubo continuación. No se versiona cursor opaco. El verificador es offline y de solo lectura.

~~~mermaid
flowchart LR
  S[5 semillas P etapa 2] --> Q[5 consultas OpenAlex · una página cada una]
  Q --> A[154 apariciones · 153 IDs en R4]
  A --> D[20 aristas a IDs previos · no nuevas obras]
  A --> P[111 P en siguiente revisión]
  A --> E[23 E1 de título]
  P -. pendiente .-> I[Inclusión formal]
~~~
