# Censo complementario de referencias salientes (22 inclusiones entre #363 y #380)

Proyección del censo de 278 de #394, el histórico de 198 de #363, y la auditoría posterior de 58 inclusiones. Las 22 filas son la diferencia literal entre los cortes 198 y 220, no la diferencia de recibos entrantes. Se examinó el JSON ya materializado, sin proveedor ni descargas. No se analizó contenido operativo o bibliografía impresa.

Dos listas propias no vacías, W3003391406 (32 entradas) y SRC-029/W2108234081 (219 entradas), aparecen en ambas búsquedas conceptuales de 18 dic, `$.results[32]` y `$.results[28]`. Las dos listas de cada W concuerdan en orden y contenido. Los objetos identifican el W y título exactos y no declaran DOI; el enlace a la identidad de piloto se establece por el W controlado, sin extender equivalencia a otra manifestación. Los raws exactos, localizadores y huellas se registran en el censo, y las listas se proyectan sin replicar los raws. Las 251 parejas son distintas por origen/destino, 249 W destinos distintos. Cinco parejas constan en las tablas históricas entrantes locales examinadas; seis destinos son I del censo actual (uno de sus pares no está localizado en dichas tablas, sin afirmar novedad global). La tabla de coincidencias usa los W literal, sin búsqueda externa ni ampliar elegibilidad.

Diez filas tienen objeto exacto con campo ausente en raw de metadatos y siete solo evidencia proyectada disponible en la revisión local; tres carecen de W propio inequívoco. El estado de campo ausente no equivale a cero ni a lista vacía. Los siete registros de proyección son observaciones locales, no raws versionados; no pueden reproducirse únicamente desde la ruta de proyección consignada. Las rutas y huellas de los raws de las dos listas son las mismas que ya se fijaron en el expediente de 58. La clasificación es limitada a artefactos materializados, no inventario completo de toda posible custodia.

Censo total: 198+22+58=278. Hay 29 listas no vacías y tres vacías explícitas, 246 filas sin lista localizada. 14 carecen de W propio, 232 tienen W controlado y no lista. W50216991 y W4381888725 se excluyen de la nueva cola por sus antecedentes de 429 e intento desconocido, respectivamente. W2108234081, con recibo entrante parcial, ya dispone de lista saliente archivada y no se consulta. Quedan 230 W candidatas condicionales a una consulta saliente propia; esto no implica autorización ni ejecución, y no cambia los recibos entrantes ni decisiones científicas.

`censo-22.csv`, `aristas-251.csv`, `censo-salientes-278.csv` son proyecciones de metadatos, no publicaciones ni nuevos recibos. No infieren equivalencia editorial, cierre o saturación.

La cola literal de 230 W, `cola-230.csv`, mantiene el hash del censo congelado y excluye las listas explícitas, las dos reservas con W y las 14 de identidad. `delta-402.csv` registra la nueva inclusión W3135312249 separadamente (raw exacto preexistente, campo ausente), candidata adicional número 231 sin alterar la población congelada de 278. Sin nueva consulta.

## Reproducción portable

El manifiesto fija 17 insumos por Git commit, ruta, blob SHA-1, bytes y SHA-256. El censo de 278 se verifica con #401, los cortes 198 y raws con #394, y las adendas 170/58 y nueva fila de piloto con #402. Desde esta carpeta:

    python verificar.py --repo /ruta/al/checkout --self-test
    sha256sum -c SHA256SUMS

O, con una materialización exacta ordenada por `REF/RUTA_REPO`:

    python verificar.py --base /ruta/a/insumos --self-test

Las 22 identidades, 251 aristas ordenadas, 278 filas y 230 W de cola se contrastan con fuentes versionadas exactas. El cruce de inventario es estrictamente el archivo de 1969, no un censo universal; cinco pares anteriores se cotejan en tres tablas versionadas (R1, R2 y tanda de cinco). Para siete observaciones de proyección local, la validación estricta verifica identidad desde el censo y marca expresamente que el contenido de la proyección es no versionado. Una comprobación opcional adicional exige `--projection /ruta/a/projection.json`, cuya huella se fija en manifest.json. En ambos modos se conserva el carácter acotado de la ausencia de lista localizada. No se incorporan raws privados ni rutas de equipo al paquete. Los dos ensayos estrictos materializados produjeron resultados idénticos; además se comprobó la proyección local exacta y cuatro controles negativos rechazados.  
