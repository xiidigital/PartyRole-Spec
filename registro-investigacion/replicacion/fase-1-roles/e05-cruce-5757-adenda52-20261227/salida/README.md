# E-05 · Cruce offline de SRC-0405 a SRC-0410

27 de diciembre de 2026 UTC · #131 y #76. Base de análisis en la cabeza revisada de #412, 3b5507b787d6cfa843d1ace1bcec9f7a6a1de010. La captura conserva su corte #411. Los maestros de #412 contienen 394 fuentes y 869 registros de piloto, 289 I globales. Cohorte fija intacta, 794/2.346 resueltas y 1.552 pendientes (1.541 P y 11 A). Ninguna consulta adicional ni decisión.

Las 5.758 observaciones producen 5.757 pares. W4386508424 → W3040098638 tiene dos anclas. Contra 19.983 pares distintos de los conjuntos declarados, 16 ya constaban y 5.741 son adicionales. Se cotejaron las 7.202 entrantes reconstruidas según el procedimiento de e05-salientes-231w, Tantra, las aristas del mismo expediente y los pares de #406. La coincidencia de un extremo por sí sola no acredita el par. No se estima saturación.

## Decisiones que siguen pendientes

Las cinco P directas aparecen en R6. Coinciden W, título normalizado y año. Tres tienen DOI confirmado y dos carecen de DOI en ambas capturas. Las cinco citas adicionales aportan contexto para localizar pasajes. Ninguna aporta texto nuevo. No hay A directas. En prioridades.csv constan anclas, seguimiento y evidencia faltante. El orden combina relevancia y posibilidad documental.

1. W2522026380 es la primera prioridad. OPENALEX-ID-06 indica una ubicación PDF de versión publicada. La disponibilidad actual y el contenido de esa copia quedan sin verificar.
2. W4285227395 necesita el capítulo exacto. No consta resumen asignable ni PDF en las ubicaciones archivadas.
3. W45942704 y W4415322676 tienen cierres de acceso acreditados. No repetir rutas.
4. W2266140952 exige atribución individual dentro de las actas. Ya constaban dos citas anteriores a otras semillas.

Diez W distintas comparten título normalizado con la P W4242412395. Todas difieren en DOI y año según R6. Los índices múltiples conservan las diez pistas sin fusionarlas.

## Lectura del ledger

- pares.csv conserva sentido citante → citado. En las anclas, -0 es la lista de referencias y los demás sufijos indican página entrante. El ordinal después de # empieza en 1. Las filas de gestión cuentan encabezado.
- identidades.csv abarca 5.747 contrapartes, incluidas dos semillas. Son 19 fijas por W o censo controlado (17 literales y dos claves SRC), dos semillas, 158 W documentadas adicionales, 20 reservas por indicios y 5.548 W sin antecedente detectado. De estas últimas, 50 solo aparecen como referencia y 2.648 tienen DOI, título, año anterior a 2026 y ninguna pista de colisión. Son candidatas externas sin dictamen. La fecha exacta de 2026 no se deduce del año. Los sumandos por fuente se solapan.
- En #408 hay 48 coincidencias W con los 9.055 resultados exactos y una W7097782552 sin devolución core. Se conservan las ausencias y todas las reservas. El cruce con 394 fichas bibliográficas dio siete W con DOI coincidente entre contrapartes con ficha propia. No trasladar recibos.
- cohorte.csv enumera las 2.346 claves. F remite a piloto congelado e inventario, SEM a respuesta primaria o por ID, VAR a variantes, C278 y C279 a censos, PIL a piloto, CAT a catálogo, EXT a rondas externas, H1915 a fila del cruce ampliado, M a #408, ENT y R a rondas. La conciliación de 96 resuelve claves históricas. El saldo procede de 1.653 menos 101 resueltas.
- indicios.csv conserva por separado vínculos secundarios y coincidencias internas. Los DOI se comparan sin prefijo de resolución y con caja plegada. Los títulos se comparan sin puntuación ni espacios, conservando diacríticos. Una celda vacía de discordancias puede reflejar datos ausentes. Los títulos permanecen en custodia.
- historia.json registra indicios literales en 906 commits y 29.568 blobs de la ascendencia indicada, incluidos ZIP y gzip. Guarda recuento y un objeto testigo. Los patrones DOI son heurísticos. No hay OCR, inferencia de equivalencia, ni garantía de novedad fuera de los índices examinados.

## Reproducción

Desde esta carpeta, con Python 3.11 o posterior y las carpetas originales descomprimidas, ejecutar sin red.

    python3 -B controles.py
    python3 -B cruzar.py RAIZ_412 PUBLICA_SEIS -
    python3 -B cruzar.py RAIZ_412 PUBLICA_SEIS PRIVADA_SEIS
    python3 -B historia.py REPO_GIT PUBLICA_SEIS PRIVADA_SEIS > /tmp/historia-recalculada.json
    cmp historia.json /tmp/historia-recalculada.json

La modalidad pública consume las señales ya proyectadas y el historial fijado por SHA256SUMS. La privada vuelve a derivar las señales, comprueba 65 cuerpos por SHA y contrasta campos con R6. El último par de comandos requiere la ascendencia Git completa y vuelve a calcular los testigos. insumos.json fija las rutas y huellas. Los archivos de captura son dependencias externas. No incluir originales de custodia.
