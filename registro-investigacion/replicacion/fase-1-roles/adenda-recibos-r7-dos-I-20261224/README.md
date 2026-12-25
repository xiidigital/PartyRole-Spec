# R7 — Adenda de recibos propios de dos inclusiones nuevas

E-05, fecha de corte de publicación de citantes **2026-12-12**. La fotografía congelada de #279 no cambia. Posteriormente #280 incorporó SRC-0227 y #282 SRC-0228 como I comparativas parciales, fuera del universo histórico de 2346. Esta adenda registra exclusivamente sus series propias por W exacto, no vuelve a consultar las semillas de #279 ni amplía la búsqueda temática.

| Semilla formal | DOI exacto | Serie propia | HTTP | Total/página | Terminal |
|---|---|---|---:|---:|---|
| SRC-0227 / W4415532933 | 10.1093/polsoc/puaf032 | página 1 | 200 | 2/2 | Sí |
| SRC-0228 / W3154360074 | 10.3390/su13084363 | página 1 | 200 | 20/20 | Sí |

Dos peticiones públicas sin credencial, iniciadas a las 19:24:43 y 19:25:11 del 24 de diciembre de 2026 (CDMX). El proveedor reportó USD 0.0001 por petición del presupuesto gratuito diario, USD 0.0002 en total, saldo gratuito USD 0.0998 y prepago USD 0. No hubo cargos facturados ni acceso de pago. No hubo paginación ni consultas adicionales. Los recibos contienen únicamente metadatos bibliográficos públicos proyectados; las huellas de respuesta original son observaciones de la captura (no se conserva la respuesta original ni puede verificarse offline su contenido), mientras que las huellas del archivo y la normalización saneada sí se comprueban contra el archivo. No contiene valores de cursor, credenciales, contactos, resúmenes ni textos originales.

**22 pares dirigidos distintos y 22 W citantes distintos**, de los que 20 tienen DOI y dos carecen de DOI. Ninguno coincide exactamente por W o DOI con R7 previo, el inventario histórico de 1969, la base de piloto de 379 ni el piloto/fuentes vigentes al corte de preparación #282. No es una afirmación de novedad bibliográfica absoluta ni de elegibilidad. Se conservan los 22 como **P provisional** de R7 sin adjudicar, sin darles alta en piloto/fuentes, ni mover el saldo histórico ni los totales de inclusión. La conciliación agregada de aristas R7 es 1942 pares y 1919 W (antes 1920 y 1897). Los archivos congelados no se reescriben.

| Corte | W con serie terminal | Ediciones inequívocas |
|---|---:|---:|
| #279, congelado | 117/118 | 116/118 |
| Tras altas #280 y #282, antes de la adenda | 117/120 | 116/120 |
| Tras estas dos series exactas | 119/120 | 118/120 |

Siguen las dos salvedades previas: edición ECGI exacta sin serie propia acreditada y ambigüedad DOI/edición de W2056265290. Las series terminales no demuestran saturación, ni hacen desaparecer estas salvedades. Se mantiene el universo histórico 2346, 555 decisiones definitivas y 1791 pendientes históricas; 557 definitivas y 120 inclusiones globales al corte de #282. Esta adenda aporta exclusivamente los recibos y la cola provisional de citantes.

## Verificación reproducible

Desde la raíz del repositorio, sin red ni dependencias externas:

```shell
python3 registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-dos-I-20261224/verificar-recibos.py --repo . --self-test
```

El verificador comprueba los blobs exactos de las seis anclas de preparación #282, la condición formal I de ambas semillas, los dos archivos raw proyectados, la huella canónica y física, las observaciones HTTP/terminal y coste declarado, las 22 aristas con orden y ordinal exactos, la ausencia de coincidencias identificadoras y la invariancia de los denominadores. Las pruebas negativas cambian identidad, DOI, ordinal/orden, duplicidad, estado, cobertura, denominador, ancla, huella raw y campo prohibido. El resultado observado se archiva por separado. No reproduce ninguna solicitud ni verifica el proveedor en vivo.
