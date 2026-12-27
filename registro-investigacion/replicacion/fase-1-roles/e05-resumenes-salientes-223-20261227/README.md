# Destinos salientes · Lectura provisional de índices de resumen · 27 de diciembre de 2026

La cola contiene 223 destinos externos. Se reservaron 13 antes de consultar y se recibieron 210 resultados exactos. Hay 98 valores nulos, tres señales de alcance sin lectura, seis reservas documentales y 103 indicios conceptuales. El balance en #406 permanece en 794 decisiones de 2.346 y 1.552 pendientes P/A. Sin adjudicación E-05, ampliación de universo ni alta de fuentes.

## Preguntas para lectura primaria

Las letras en criba.csv ordenan la lectura. Son independientes de las etiquetas del piloto. A identifica 16 mecanismos que conviene contrastar primero. B reúne 44 comparadores y C reúne 43 antecedentes de alcance más indirecto o evidencia limitada. R señala seis problemas de atribución, edición o calidad. Una posición completa en el índice acredita estructura, pero puede contener navegación, texto ajeno o un extracto. La ausencia de índice no determina exclusión.

1. ¿Qué diferencia una aptitud de una asignación efectiva? Confrontar W2170560691 y W2153234934 con W2032470582 sobre afiliación. Verificar en la fuente si la pertenencia es previa al desempeño.
2. ¿Cómo persiste el objeto cuando cambian sus roles? Comparar W1965695377 y W2053390960 con W2171156193, W1966642491 y la definición de W2097916885. Identificar si la transición cambia el objeto, su vínculo o ambos.
3. ¿Cuándo un vínculo requiere identidad y tiempo propios? Contrastar W2396869151, W2093823648 y el caso editorial W2054509941. Buscar argumentos sobre duración y simultaneidad.
4. ¿De dónde proceden las facultades y obligaciones? Verificar W2013685198, W2134804162 y W1984175529. Examinar en W2146138641 y W1895744757 qué eventos modifican los compromisos.

Son preguntas de lectura derivadas de indicios del índice. No se consultó texto completo. La columna lectura contiene paráfrasis provisionales. Las anclas desde y hasta incluyen ambos extremos y empiezan en cero, como fila_desde_0 dentro de results del lote. Señalan la zona de contraste y pueden requerir contexto del título y del resto del índice. La huella del índice se calcula sobre JSON UTF-8 ordenado por término, sin espacios añadidos ni salto final. Se comprobaron posiciones enteras sin repetición, contiguas desde cero. No se proporciona texto reconstruido.

## Antecedentes y reservas

Git completo hasta #406, árbol local limpio, 29.393 blobs, 895 commits, ZIP y gzip. historia.csv recoge coincidencias de W y prefijos DOI, incluso falsos positivos por capítulo o sufijo. titulos.csv conserva coincidencias literales sin distinguir mayúsculas ASCII. Las rutas son representativas de cada objeto. No se hizo reconocimiento óptico, ni se cubren documentos ajenos al repositorio y los insumos disponibles. Las W en JSON remiten a referencias, obras relacionadas y destinos, según atribucion.txt. Las tablas de W son aristas e intersecciones. Las menciones en bibliografías y referencias Crossref no acreditan un resumen propio. La entrada de manual W4237746283 no hereda datos de capítulos. W1574597100 coincide con parte de un título distinto. W153104621 se considera exclusivamente tesis.

Se apartaron cinco GET previos por DOI de resolucion-10doi.json, incluido un 429, y tres fichas de crossref-03-excedente.csv por precaución. Esto no prueba la existencia de ocho resúmenes. Se reservaron tres títulos normalizados repetidos al cruzar los metadatos de 69 lotes y 71–95, una coincidencia de título de citante y la posible confusión IAT/DALT. El motivo individual figura en PREVIA. Las parejas de versiones detectadas durante la lectura se mantienen separadas. No se transfiere evidencia entre W. Sin señal propia anterior de intento del campo entre las 210 consultadas en el material revisado.

## Captura y reproducción

El preflight gratuito empezó a las 02:40 UTC, tras el cierre de 71–95 a las 02:34 y con el mismo saldo de 0,9806 USD. Los tres GET exactos dejaron 0,9803 USD. No se reintentó. La cadena literal de petición sin cabeceras figura en verificar.py. Se comprobó pertenencia por W y coincidencia literal de DOI, título, fecha y precisión, sin alias ni páginas adicionales. Se aplicó el corte documental del 12 de diciembre de 2026 sin retrotraer la fecha de consulta.

Descomprimir conservando public y ejecutar desde su directorio padre con Python 3 sin optimización.

    python public/verificar.py

Para el cotejo completo, descomprimir también private y colocar los tres insumos de manifest.json en el orden indicado como in0.zip, in1.zip y extra1.zip. Mantener private fuera de toda publicación. Incluye las respuestas originales filtradas por privacidad, sin cabeceras, con tres señales sometidas a reserva de alcance. No extraer ni interpretar su contenido. La captura queda como constancia y no debe repetirse.

    python public/verificar.py --privado

Para repetir el censo, extraer in0.zip en la raíz y in1.zip en meta. Crear titulos con un título por línea en orden de proyección para las W de la cola mediante preparar_titulos.py. Ejecutar historia.py, titulos.py y atribucion.py con la ruta del repositorio como único argumento desde la raíz. Los dos primeros generan CSV por salida estándar. Se necesitan las mismas referencias Git y un árbol limpio. La clasificación conceptual requiere revisión humana.
