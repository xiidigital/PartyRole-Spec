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

La unidad de recuperación es la aparición seed→citante. Hay **154 apariciones y 153 IDs distintos** dentro de R4 porque W3199651620 cita dos semillas. Veinte apariciones coinciden por ID con registros de obras ya presentes en R1/R2/R3; se conservan sus nuevas procedencias como `D` de duplicado previamente registrado y no se vuelven a contar como obras nuevas. La comparación por DOI normalizado no encontró coincidencias con un ID distinto ni DOI repetidos entre IDs distintos dentro de R4; las coincidencias de DOI detectadas corresponden al mismo ID. Así quedan **133 IDs distintos no presentes por ID en esas rondas previas**; esta comparación no sustituye la deduplicación global ni una decisión final de inclusión. W3135634956, por ejemplo, es una semilla ya registrada y no una obra nueva.

## Cribado

`cribado-r4.csv` tiene una decisión por cada aparición y un motivo. `D` significa coincidencia exacta con una obra ya registrada por OpenAlex ID; conserva la arista y no hereda una decisión. `E1` significa exclusión en etapa 1 por título/metadatos: el título nombra un objeto de dominio distinto y no hace visible un mecanismo transferible de party, identidad, rol, relación organizacional o participación. `P` conserva una candidata cuyo título expone un mecanismo técnico potencialmente comparable (roles, relaciones, agentes/organizaciones, tipos, identidad, contexto, ontología o modelado conceptual). Cuando el título no resuelve la pertinencia, se mantiene P. Cada P sigue pendiente de revisar resumen/texto; no equivale a pertinencia confirmada ni inclusión formal. Las decisiones de título no pretenden demostrar mecanismos que no aparecen en el título.

| Resultado de cribado por aparición | Cantidad |
|---|---:|
| P, pasa a revisión siguiente | 111 |
| E1 por título/metadatos | 23 |
| D, ID ya registrado; arista preservada | 20 |
| **Total** | **154** |

Los **111 P son apariciones de 110 IDs**: W3199651620 cita dos semillas. Para la siguiente revisión se agrupan obras por ID y se mantienen ambas procedencias. Los 20 D y las aristas cruzadas no se suman a obras únicas. El paquete no concede inclusión y no afirma saturación fuera de estas cinco listas de citas.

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
  A --> P[111 apariciones P · 110 IDs]
  A --> E[23 E1 de título]
  P -. pendiente .-> I[Inclusión formal]
~~~

## Relectura aditiva de títulos y resúmenes · 2026-12-20

Como siguiente paso de las 110 obras únicas con P histórico, se consultó OpenAlex una sola vez por bloque de IDs ya recuperados: no se repitió ninguna búsqueda de citas ni se incorporaron obras nuevas. Los tres recibos [lote 1](resumenes/lote-01.json), [lote 2](resumenes/lote-02.json) y [lote 3](resumenes/lote-03.json) conservan HTTP 200, lista solicitada/devuelta, total declarado y metadatos permitidos. Se obtuvieron resúmenes para 79 IDs; para 31 no había resumen. No se guardó texto de resúmenes: el recibo conserva disponibilidad, longitud y SHA-256. La clave se usó solo en el encabezado `Authorization`.

El [cribado aditivo por obra](cribado-aditivo-resumen-r4.csv) aplica el orden E-05 a título, resumen disponible y metadatos, sin modificar `cribado-r4.csv`: **40 P** pasan a lectura de texto completo; **47 D** quedan dudosos sin exclusión definitiva; **23 E1** se excluyen en etapa 1 por el objeto explícito que describen. Las 110 obras representan 111 apariciones y cada fila conserva las localizaciones `semilla:página:ordinal`. La P no significa inclusión ni pertinencia ya adjudicada. Los 40 textos completos siguen por revisar; los 47 D requieren resolver ambigüedad antes de cerrar selección. No se afirma completitud ni saturación de la fase 1.

Para orientar esa lectura sin abrir búsquedas de citas, se consultaron los 40 IDs P exactos una vez más, solicitando únicamente metadatos OpenAlex de acceso y ubicaciones. El recibo [acceso-texto-completo-p.json](acceso-texto-completo-p.json) muestra 40/40 IDs, con 26 marcados `is_oa=true` y ubicación abierta, y 14 sin ubicación abierta registrada. Esto no equivale a haber descargado ni leído esos textos y no prueba que los otros 14 sean inaccesibles por toda vía; solo permite priorizar la siguiente lectura y cotejar la versión.

La decisión aditiva se reproduce y verifica en modo solo lectura desde la raíz:

```sh
p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220
python3 -B "$p/generar_cribado_aditivo.py" --output /tmp/r4-a.csv
python3 -B "$p/generar_cribado_aditivo.py" --output /tmp/r4-b.csv
cmp /tmp/r4-a.csv /tmp/r4-b.csv
cmp /tmp/r4-a.csv "$p/cribado-aditivo-resumen-r4.csv"
python3 -B "$p/verificar_cribado_aditivo.py"
```

El verificador comprueba 110 identidades, 111 apariciones, enlaces a los tres recibos y controles negativos de omisión, duplicidad y etiqueta. Esta relectura es un corte aditivo de cribado, no una inclusión formal ni una sustitución de los conteos históricos de recuperación y primera lectura.
