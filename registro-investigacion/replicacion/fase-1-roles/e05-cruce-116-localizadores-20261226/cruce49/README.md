# Cruce de 49 localizadores de tres fuentes incluidas (§ E-05)
 
Corte exacto main `07758c3e0a2faa41903cbebbca98fdd24c1eb8db` (#384). Esta adenda documental no consulta nuevas semillas, no representa recibos de servicios de índice y no modifica selección, estados P/I ni decisiones. Cotejo de referencias impresas exclusivamente: manual, sin lectura operativa. CEUR [1], [3] y [7] conservan solo ordinal/página y reserva.
 
| Fuente | SHA-256 de copia cotejada | Páginas físicas | Localizadores |
|---|---|---|---:|
| W2574801296 | 3fbab81c991188425e9f53cc50626f315d4127f499f473b070b0bf5c8c0ba801 | 8-9 | 22 |
| W2183829215 | 2f5739261b9d84f100d647e3bfeabc491a59940f05217b0e7f7215a011d4a7b8 | 31-32 | 21 |
| W28160164 | ad4e1b1790124d1878f00ff1588d7618ac068154df95d8354edf8014ee0eb7b3 | 2 | 6 |
 
### Anclas comparativas
- Piloto main, blob `3b71ceaaf3f72377bdfae2947defab404a846f8d`.
- Catálogo main, blob `a8ed186dafad6dcd5cea146f4a5324876a0fa764`.
- Inventario PD-1969 archivado, blob `f281d75879a8c94e7334468c3f952f7e4f6a0953`.
- Matriz semántica versionada archivada, blob `7999906fc1e023f3b74896f4283880a66cc30673`.
- Adjudicación formal #247, blob `89d17d744768b9008bae65815aeb43e5f35f478b`, SRC-S-0995: DOI, título y edición 2004, copia autorial 2005 y condición de no equivalencia binaria editorial.
 
Los registros de CSV citados son números lógicos desde cabecera=1, no número físico si hay multilinea. Se normalizaron mayúsculas, espacios, diacríticos y puntuación para buscar candidatos de título; se comprobó manualmente combinación de título, autores, año y, donde existe, detalle bibliográfico publicado en los artefactos. La puntuación de similitud no decide identidad. Las variantes de año, autores o manifestación se separaron de identidades cotejadas. En los 49 localizadores no hay DOI impresos; el TR 07-43 sí es una clave de informe impresa. Los DOI presentes en archivos del índice/repo se consignan en una columna distinta, no se atribuyen al PDF origen.
 
## Resultado
 
- 3 localizadores a 2 destinos I ya existentes: CEUR/W2574801296 [13] y AAMAS/W28160164 [3], DOI 10.1017/s0269888905000317 (Horling/Lesser, referencia a edición editorial 2004, la inclusión existente se apoya en copia autorial 2005); TR/W2183829215 [13] W28160164, título base sin sufijo, correspondencia por autores, año y pp1329–1330 impresas verificadas.
- 4 localizadores a 4 destinos P existentes: CEUR [2] W2211931215, [5] W2145548735, [6] W259864207; TR [21] W1602036692. Son coincidencias de identidad bibliográfica por título, autores y año, no equivalencia binaria de ejemplar ni nuevas decisiones.
- 4 probables reservadas: TR [9] sobre Horling cita 2005 en vez de edición editorial 2004; TR [17] Sims registra 2007 vs 2008 de la referencia; AAMAS [2] byline distinta (Horling vs dos nombres en archivo); AAMAS [5] TR 07-43 vs artículo. En TR [13] el otro registro W133077321 se deja como alternativa no acreditada, no segundo enlace; DOI retrospectivo no impreso.
- 35 localizadores sin clave cotejable exacta en los insumos examinados.
- 3 localizadores reservados por seguridad, no cotejados.
 
**22+21+6=49**, siete enlaces de identidad (3 I y 4 P), cuatro probables, 35 sin clave, tres reservas. No son 49 obras únicas, ni 49 citas nuevas de OpenAlex, ni siete decisiones. Un destino I aparece dos veces; no se infiere I para otro destino. No se descargó material ni se reabrieron rutas. No se afirma ausencia de otros vínculos fuera de los insumos limitados.
 
## Reproducción

Solo se distribuyen la transcripción de metadatos (`referencias.tsv`), el resultado (`cruce-49-localizadores.csv`), este documento y el verificador (`generar_cruce.py`). No se incluyen PDFs, extractos de trabajo ni copias de los artefactos fuente. Los tres originales no son requisitos para reproducir el cruce de metadatos.

Ejecutar el verificador desde un checkout Git que tenga disponible localmente el commit `07758c3e0a2faa41903cbebbca98fdd24c1eb8db` (por ejemplo, desde el checkout que contiene esta adenda, con el archivo de script en su directorio de la adenda):

```sh
python3 ruta/de/la/adenda/generar_cruce.py
```

El verificador obtiene los cuatro insumos mediante `git show 07758c3e0a2faa41903cbebbca98fdd24c1eb8db:<ruta-interna-del-repositorio>`. No accede a la red, no cambia de rama y no escribe ni sobrescribe el CSV. También acepta una raíz de checkout o exportación local del corte exacto:

```sh
python3 ruta/de/la/adenda/generar_cruce.py --base /ruta/al/checkout-base
```

Se comprueban los cuatro blobs, el SHA-256 del TSV, los registros de destino, los criterios cotejados de identidad y reserva, los 49 ordinales, los códigos/recuentos y que el CSV regenerado en memoria coincida byte a byte con la versión publicada. Para comprobar además los originales preservados de manera privada puede indicarse una, dos o las tres rutas autorizadas de archivos existentes (sin redescarga):

```sh
python3 ruta/de/la/adenda/generar_cruce.py --base /ruta/al/checkout-base \
  --original-ceur /ruta/privada/original-ceur.pdf \
  --original-tr /ruta/privada/original-tr.pdf \
  --original-aamas /ruta/privada/original-aamas.pdf
```

Estos parámetros solo verifican SHA-256 contra las huellas declaradas; el procedimiento no reconstruye el contexto textual ni garantiza identidad binaria editorial con un ejemplar diferente. Se probó con una exportación local de los cuatro blobs exactos del corte fijado, sin originales, y con los tres originales previamente conservados; ambos controles arrojaron exactamente el CSV y las mismas disposiciones. No se reconsultaron proveedores.
