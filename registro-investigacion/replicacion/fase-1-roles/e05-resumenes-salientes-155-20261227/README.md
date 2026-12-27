# Destinos salientes de los lotes 71–95 · Criba de índices de resumen

El 27 de diciembre de 2026 se cotejaron las 155 prioridades condicionales del segundo bloque. Entre las 1.916 filas cribadas por título había 169 directas, 14 de ellas ya reservadas. De las 155 restantes se apartaron cuatro antes de consultar. OpenAlex devolvió las 151 identidades pedidas, con 39 índices nulos y 112 de estructura íntegra. Se pudieron formular 105 indicios conceptuales. Siete registros requieren verificación de contenido. Se mantienen las 794 decisiones de 2.346 y las 1.552 pendientes de #408. Ninguna alta, exclusión ni decisión E-05.

## Por dónde empezar la lectura primaria

La letra A de criba.csv marca 15 prioridades. La letra B identifica 49 comparadores, C indica 41 antecedentes indirectos y R señala siete reservas de lectura. Las letras son locales y no modifican el piloto. Las preguntas siguientes son hipótesis de lectura.

1. ¿Cómo se distingue al colectivo de sus integrantes? Contrastar la agencia del grupo en W4252316183 con su constitución en W2995757816 y la relación entre partes y todo en W4253147725. Comprobar cuándo la atribución de deberes y responsabilidad recae en el grupo o en cada persona en W4235108137 y W4231787027.
2. ¿Cómo se vinculan rol, posición y responsabilidad? Cotejar W3213705313 y W4220821261 sobre estructura y conflicto de fines. Examinar en W2944622089 cómo se distingue la responsabilidad de rendir cuentas. Para vínculos con más de dos participantes, contrastar el patrón relacional W2990322497.
3. ¿Qué cambia cuando nace o termina una obligación? Leer primero W4231484799 sobre revocación y W585659341 sobre las expectativas de la contraparte. Comparar las plantillas de W326827024 con los estados contractuales de W3040098638, el control temporal de W7124148337 y las consultas de vigencia de W7124159000.

La evidencia alcanza el índice del resumen suministrado por OpenAlex. No se examinó texto completo. Una secuencia íntegra puede ser un prólogo, una repetición del título o un pasaje editorial. Un índice nulo no prueba ausencia de resumen en otras manifestaciones. Las paráfrasis son provisionales. Desde y hasta indican posiciones inclusivas desde cero dentro del índice y delimitan una zona de contraste con el contexto. La fila de la respuesta también comienza en cero. Términos cuenta claves. Posiciones cuenta todas sus apariciones. La huella se calcula sobre JSON UTF-8 con claves ordenadas, sin espacios añadidos ni salto final.

## Identidad e historial

Sobre el historial disponible hasta 213b5c8cf1b9898c1d9b85dbdf78455d4f577ac7 se verificaron 29.454 blobs, 899 commits y el estado local limpio. Los rastreos incluyeron ZIP y gzip. historia.csv contiene coincidencias de W y prefijos DOI. titulos.csv incluye coincidencias literales parciales con plegado ASCII. Las rutas son representativas por objeto. La revisión no cubre reconocimiento óptico, todas las variantes ortográficas ni archivos ajenos al historial y materiales disponibles.

Las menciones de W en JSON corresponden a planes, referencias y destinos. La proyección y los recibos de #408 aportan metadatos sin el campo de resumen. Las menciones de Group Agency y Collective Responsibility como partes de textos más largos no identifican las obras. El DOI del libro W4249152644 es prefijo de un capítulo con DOI propio. Se mantienen separados. Se reservaron W4317369380 de crossref-metadatos.csv, W2940627813 de crossref-07.csv, W3090222160 de crossref-02-excedente.csv y W4392409079 de crossref-03-excedente.csv por fichas anteriores con DOI exacto y alcance incierto. No se halló otro intento propio del campo en la evidencia revisada.

Se comprobó la disjunción con las colas de 223 y 490 y los recibos de los lotes 1–70, incluida la reserva preventiva. Se cotejaron las 25 páginas terminales de metadatos y se verificó el corte documental del 12 de diciembre de 2026. Se revisaron posibles duplicados por título normalizado y DOI entre los bloques. La consulta nueva cotejó W, DOI, título, fecha y precisión literales, sin aceptar alias. Los dos GET de 100 y 51 identificadores costaron 0,0002 USD de cuota gratuita y no hubo reintentos. El saldo pasó de 0,9800 a 0,9798. El filtro de privacidad no se activó. Ningún índice activó la reserva temática preventiva.

## Verificación sin red

Desde la carpeta que contiene public, ejecutar Python 3 sin optimización.

    python public/verificar.py

Los controles negativos necesitan los insumos. Para el cotejo completo, colocar junto a public la carpeta private y los cinco ZIP de manifest.json en orden, llamados in0.zip a in4.zip. Corresponden al plan 155, metadatos 71–95, plan 490, plan 223 y metadatos 1–69. La captura original archivada en private se conserva como registro metodológico y no debe ejecutarse de nuevo.

    python public/verificar.py --privado

Para reproducir el rastreo histórico, extraer in0.zip en la raíz e in1.zip en meta. Ejecutar public/preparar_titulos.py y después historia.py, titulos.py y atribucion.py desde public con el directorio de trabajo en la raíz y la ruta del repositorio como argumento. La salida estándar contiene los informes. Se requieren las mismas referencias y árbol limpio. Los controles verifican integridad y localización. Las interpretaciones requieren revisión humana.
