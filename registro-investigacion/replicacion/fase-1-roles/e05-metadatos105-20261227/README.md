# E-05 · Metadatos de 105 referencias salientes de SRC-0413 a SRC-0415

El 27 de diciembre de 2026 UTC se cotejaron los 163 pares de #421 sobre [el árbol de #422](https://github.com/xiidigital/PartyRole-Spec/commit/2811d84545f05453845c55cdc190e69bc28be9e5). De 160 contrapartes distintas, 25 tenían una ficha de citante y otras 29 ya tenían metadatos en las 9.055 fichas previas. Entre las 106 restantes, W2039048406 se apartó por antecedente. El [plan conservado](plan.csv) contiene 105 claves. Su etiqueta de consulta pendiente describe el momento anterior a los recibos.

## Antecedentes y captura

Se recorrieron 929 commits y 29.850 objetos de archivo de la historia alcanzable, con rutas, ZIP y gzip. Todas las referencias coinciden con el ordinal de las tres listas, contado desde cero, y su huella de custodia. El control sobre W y tramo numérico localizó otras cinco menciones de W2267176325, W2105265055 y W2010595702. En los cinco casos se trataba de identificadores dentro de listas ajenas. El [detalle](menciones-previas.csv) identifica los objetos y posiciones. No se localizaron consultas propias del campo para las 105 W. Este alcance no demuestra inexistencia fuera del historial examinado.

Una comprobación autenticada confirmó cuota gratuita antes de cinco GET de OpenAlex sobre /works, por ids.openalex disyuntivo exacto, corpus core, página 1 y per_page 25. Solo se solicitaron id, doi, title, publication_date, publication_date_precision, type, is_pulled, is_retracted e is_xpac. El orden y la huella de cada petición sin credenciales constan en [los recibos](recibos.jsonl). Las listas disjuntas de 25, 25, 25, 25 y 5 consumieron 0,0005 USD de cuota gratuita sin cargo real. Pausas superiores a un segundo, sin reintentos. En cada lote la única página agotó el total declarado, sin siguiente cursor ni fusiones señaladas. Los cinco cuerpos originales quedaron separados de la proyección pública.

Se devolvieron 103 W exactas, con 72 DOI distintos y 31 registros sin DOI. W7097959457 y W7124178606 no fueron devueltas por core. Se mantienen pendientes, sin inferir inexistencia. El intervalo de fecha termina como máximo el 12 de diciembre de 2026 para 80 registros (36 de día, 20 de mes, 24 de año). Otros 23 carecen de precisión declarada y se mantienen separados. No se trata la fecha convencional como día acreditado.

## Criba logística por título

El [registro](ledger-105.csv) conserva cada W y el código de motivo del juicio titular manual, fijado por ordinal en verificar.py. Cada posición de respuesta comienza en uno. La huella de título es SHA-256 del valor UTF-8 literal. La criba solo orienta el trabajo posterior.

* DIRECTA (12). La asignación temporal, la delegación de roles, su modelado explícito en agentes o equipos, la interacción mediante roles, la coordinación por obligaciones o la transición entre roles constituyen el objeto anunciado. Las [prioridades condicionales](prioridades-condicionales.csv) tienen W y DOI, intervalo hasta el corte, sin indicio de coincidencia en el segundo rastreo. Ocho proceden de SRC-0413, tres de SRC-0414 y una de SRC-0415. La referencia por una sola obra no acredita linaje independiente.
* POSIBLE (36). Equipos, coordinación, metamodelos, tareas, organización o modelos de agentes ofrecen un contexto plausible, con mecanismo pendiente. El ordinal 53 menciona la función de las obligaciones en la coordinación y requiere distinguirla de un rol de participante.
* AJENA_PROVISIONAL (44). Predomina una técnica general o una aplicación sectorial sin mecanismo relacional explícito en el título. Se conserva sin exclusión científica.
* RESERVA (11). Cuatro alcances aplicados, cuatro dudas sobre unidad o edición, dos indicios textuales pendientes de contraste y una discordancia cronológica. El ordinal 105 corresponde a un volumen fechado en 2010 posterior a la obra que lo referencia. El 48 figura como reseña. Ambas unidades requieren cotejo.
* SIN_DEVOLUCION (2). No se asignó ninguna categoría temática sin ficha.

La falta de ficha y las reservas de alcance, integridad, edición o cronología prevalecen sobre las señales de prioridad. Una señal directa sin DOI o fecha comprobable se retendría. Las categorías posibles y aparentemente ajenas conservan su marca de precisión por separado.

El [rastreo complementario](alias.csv) compara los DOI como subcadenas y títulos reducidos a caracteres alfanuméricos ASCII, sin distinguir mayúsculas. Sus 83 señales de siete W son indicios, no identidades. En particular, el DOI del ordinal 19 aparece como prefijo de otros dos capítulos con sufijos distintos. Los volúmenes 85 y 105 comparten prefijo con capítulos. Los fragmentos de 7, 18, 87 y 95 requieren distinguir mención, coincidencia parcial y posible versión. No se traslada evidencia entre W. La normalización pierde signos y caracteres, y no resuelve por sí sola variantes bibliográficas.

No se pidieron resúmenes ni originales. El corte fijo sigue en 797 decisiones sobre 2.346 y 1.549 P/A. No se adjudicó elegibilidad ni se acreditó saturación.

## Reproducción sin red

Desde esta carpeta, REPO indica el Git completo que contiene #422. La verificación pública usa las proyecciones y 20 insumos. Con la custodia se comprueban además los cuerpos originales, el filtro devuelto, las fechas y las huellas de títulos. Los dos recorridos de historia requieren Git completo. El de alias también usa GNU grep.

    python3 -B verificar.py "$REPO"
    python3 -B pruebas.py
    python3 -B historia.py "$REPO" | cmp - historia.csv
    python3 -B verificar.py "$REPO" "$CUSTODIA"
    python3 -B alias.py "$REPO" "$CUSTODIA" | cmp - alias.csv

Estas instrucciones no ejecutan nuevas consultas. El verificador reproduce las clasificaciones registradas, sin sustituir una segunda lectura.
