# R2 · cribado de resúmenes · ordinales 61–90

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · fuente: [PR #184](https://github.com/xiidigital/PartyRole-Spec/pull/184), head `465404299015010c2c24b6c63ab327fb311614a5`. El tramo fuente es `screening-batch-03.csv`, blob Git `e68a5b090d35e386323f92e6262194a6fd887164`.

Este paquete trata los ordinales canónicos 61–90 en su orden fuente. No repite #193 (1–30) ni #194 (31–60); no incluye 91–120. El cruce exacto por OpenAlex ID y DOI no encontró solapamiento con las 30 entradas de #193 ni #194. El ordinal 83 se mantiene aparte: es una obra Helena distinta por DOI/título; solo se enlaza la lectura relacionada ya publicada para evitar trasladar evidencia entre obras.

## Resultado del cotejo

- 30 filas; las 30 conservan el juicio original P de etapa 1 y `formal_inclusion=not_decided`.
- Se verificaron 19 resúmenes o pasajes en fuentes editoriales, institucionales o primarias de la obra. Las paráfrasis describen solo lo que ese nivel permite.
- En 10 obras no se cotejó contenido primario en este bloque. Se conserva P y quedan pendientes de resumen/pasaje; esto no significa acceso denegado ni exclusión.
- La fila 83 hace referencia a la lectura relacionada de Helena en #193, pero no reusa sus hallazgos para esta publicación distinta.
- No se propuso E1 ni se cambió ninguna decisión del CSV fuente. Ningún resumen equivale a inclusión formal. Autoridad, asignación efectiva y ejercicio no se infieren de capacidad de representación o ejecución de software.
- No se consultaron APIs ni se repitieron búsquedas por lote. El paquete no contiene PDF, texto completo, respuestas crudas, cursores ni credenciales.

Las filas exactas originales del tramo están en `source-rows.jsonl`; `records.jsonl` añade nivel de lectura, fuente, versión, mecanismo, límite y disposición sin sustituir los campos originales. El archivo `contexto-lecturas-previas.json` enlaza, sin duplicar sus resultados, los cotejos Helena y CERIF ya registrados en [#76 comentario 7844590788](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7844590788).

## Lecturas y límites destacados

| Ordinal | Lectura | Qué permite sostener | Límite |
|---:|---|---|---|
| 64 | Resumen de la versión FOIS 2004 de una ontología de realidad social centrada en agentes. | Aporta un marco de representación ontológica de agentes y realidad social. | El resumen no acredita una asignación individual, autoridad ni ejercicio. |
| 69 | Pasajes iniciales de las actas FIG/LADM 2013, pp. 2–5. | La fuente propone representar roles en una ontología de administración de tierras. | Es una capacidad de modelado, no un acto real observado. |
| 72 | Resumen oficial SLE 2018. | Las facetas de objetos abiertos pueden aportar tipos, slots y restricciones de forma dinámica. | Una faceta no se equipara a una asignación Party–Role. |
| 74 | Resumen de actas SLE 2016, ficha/copia pública de DNB. | FRaMED genera representación formal/código para modelos de roles y restricciones. | Una herramienta no demuestra asignación ni ejercicio organizacional. |
| 78 | Resumen institucional de MATES 2008. | Describe organización, rol, agente, enactment e invocación de poderes en un marco de programación. | Capacidad/invocación computacional no prueba autoridad jurídica ni acto externo. |
| 86 | Resumen oficial JTDE 2025 (fragmento accesible). | Propone un marco conceptual para data spaces y colaboración entre organizaciones. | No se infiere la clasificación anunciada en el título sin el texto correspondiente. |
| 87 | Resumen editorial de Springer 2025/26. | Modela contexto y transiciones de rol en sistemas de enjambre de software. | No representa por sí mismo una organización real ni evidencia ejercicio humano. |

Los demás registros separan expresamente resumen cotejado, metadatos únicamente consultados y la relación con una lectura previa. El detalle por obra en `records.jsonl` conserva URL, edición, paráfrasis y límite.

## Lecturas relacionadas ya publicadas

Las lecturas Helena/ensembles y CERIF siguen enlazadas desde #131 y #76, con sus localizadores y límites. `contexto-lecturas-previas.json` ofrece navegación versionada: Helena se refiere a §1.2/§3 y CERIF a §5.2, pp. 8–9, según el comentario citado. Esos modelos describen estructura o capacidad; no evidencia de ejercicio real. No se copiaron ni se redistribuyeron las fuentes.

La columna `access_date` registra la fecha del [bloque de cotejo documentado](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7845281573), no la de publicación ni una hora por URL. Solo figura en los 19 registros con consulta de contenido primario en este bloque.

## Reproducción

Desde la raíz del clon, en esta carpeta:

```sh
sha256sum -c SHA256SUMS
python3 verify_package.py
```

El verificador es offline: confirma rango, consecutividad, identidad y procedencia, igualdad de los campos fuente, niveles de lectura y denominadores; requiere inclusión formal no decidida y dos salidas versionadas idénticas byte a byte. No consulta internet ni decide pertinencia automáticamente.

```mermaid
flowchart LR
  A["#184 · screening-batch-03.csv · head/blob fijados"] --> B["30 obras · 61–90"]
  B --> C["19 resúmenes/pasajes cotejados"]
  B --> D["10 pendientes de contenido primario"]
  B --> E["1 obra relacionada con lectura previa; no se transfiere evidencia"]
  C --> F["P de etapa 1 preservado"]
  D --> F
  E --> F
  F --> G["Inclusión formal: no decidida"]
```

Este bloque no completa R2, no ratifica E-05/E-06/E-08, no concluye saturación ni cierra fase 1. Próximo paso: resolver por fuente exacta las pendientes con mayor contribución potencial a parties y roles —en especial #64, #69, #77, #78, #86 y #89— antes de cualquier cambio de estado.

## Revalidación de procedencia y custodia (24-12-2026)

Se cotejan 660 valores idénticos (22 campos × 30) con la captura congelada; las 30 etiquetas `tranche` históricas del paquete dicen `B3-consecutivo-61-90`, frente a `B3-consecutivo-61-120` en la captura. El verificador exige exactamente esta diferencia de etiqueta de recorte; no pretende identidad literal de ese campo. Se conserva la anotación original y los estados. Se verifica directamente el blob Git de #184 presente en el repositorio. Los hashes y trazas no reproducen el contenido de fichas externas. Las 19 fuentes consultadas siguen sin copia autorizada acreditada; no se obtuvieron nuevas copias. El P1 de conservación sigue abierto; no se altera etapa 1 ni inclusión formal.


### Recuperación de copias y recibos · 24 de diciembre de 2026

El [registro de custodia](custodia-20261224.json) documenta 19 referencias ya cotejadas y 2 copias privadas conservadas de forma duradera, con identidad y huellas de copia. No se redistribuyen los archivos. Una respuesta HTTP 200 no equivale a copia conservada ni a permiso de publicación; un bloqueo HTTP no se reintentó. Para los PDF consultados solamente en nivel de resumen, no se descargó el texto íntegro. El P1 de conservación sigue abierto: no todas las manifestaciones exactas se pudieron recuperar con derechos comprobables. Los estados científicos y las decisiones de selección originales no cambian.

### Localización recuperable bajo custodia privada

El titular de la investigación (César Benjamín; `cesarbenjamindotnet`) conserva los dos resúmenes en la custodia identificada lógicamente como `partyrole-custodia-20261224`. El [registro de custodia](custodia-20261224.json) y [manifiesto](manifest.json) enlazan el inventario privado `inventario-verificado-20261224.csv` (huella de la comprobación del 24-12-2026 `59413f1081d9faebf76f524e94ecb232e4e91d7d03f046e1cc34bc2934b7a375`). Los localizadores, relativos a esa raíz privada y no al repositorio, son:

| Ordinal / ID | Localizador lógico | Bytes |
|---|---|---:|
| 63 · W1571050595 | `r2-pr194-195/pr195-63-W1571050595-resumen-privado.json` | 1274 |
| 86 · W4409149489 | `r2-pr194-195/pr195-86-W4409149489-resumen.json` | 1405 |

Para un relevo autorizado, solicitar al titular acceso a ese resguardo y la ubicación local de su raíz; comprobar los archivos allí, no desde sus URLs editoriales. Desde esta carpeta:

```sh
python3 verificar_custodia.py
python3 verificar_custodia.py --raiz-privada "$CUSTODIA_PRIVADA"
```

La primera orden valida el registro sin acceso privado. La segunda requiere la ruta local autorizada en `CUSTODIA_PRIVADA`, comprueba existencia, tamaño, SHA-256, inventario y modo restringido sin imprimir rutas reales ni texto de los resúmenes; falla si el archivo falta o no coincide. La comprobación no redistribuye archivos ni equivale a lectura íntegra o licencia de publicación. **El P1 general de conservación sigue abierto**, especialmente los originales 64 y 69: esta corrección solo resuelve la trazabilidad de las dos copias privadas ya existentes. No se reabren URL ni se alteran estados.
