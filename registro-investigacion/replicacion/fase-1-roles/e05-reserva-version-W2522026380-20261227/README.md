# E-05 · Recuperación exacta W2522026380 y reserva de versión 2007/2008

El registro histórico W2522026380 (R6/L09, P) corresponde a un documento de congreso de 2007; se recuperó por la ubicación PDF primaria Lirias (1 GET, HTTP 200, application/pdf, 925.478 bytes, 18 páginas). El índice identifica el congreso Engineering Environment-Mediated Multiagent Systems, Dresde, 1–5 de octubre de 2007, y la ubicación como publishedVersion / other-oa. El título y seis autores coinciden exactamente con el documento; año, congreso, DOI, folios editoriales y licencia CC no constan impresos. No se afirma VOR ni autorización a redistribuir. El original permanece privado.

La lectura de §§3, 3.1–3.3 (PDF4–6, 8) confirma una estructura conceptual propia que distingue organización, posición abierta/cerrada o vacante, rol que realiza funcionalidad, agente que puede portar varios roles y contexto. La creación inicial de organizaciones y las relaciones entre roles se declaran fuera del alcance del modelo. No se extrapola a identidad persistente, mandato, autoridad jurídica o ejercicio.

Existe una I parcial previamente formalizada, W1564001577 / SRC-0369 (DOI 10.1007/978-3-540-85029-8_12, Springer 2008, EEMMAS 2007, LNAI 5049 pp166–186). Los autores son los mismos y en el mismo orden, pero los títulos, rutas institucionales, paginación y huellas son diferentes. La comparación de los dos originales conservados documenta semejanza de estructura conceptual (2007 §3.1 PDF5; 2008 §3.1 PDF5–6). La versión de 2007 no acredita una diferencia conceptual adicional respecto de la I previa. El índice y la coincidencia conceptual no prueban igualdad de manifestaciones ni identidad binaria. No se cuentan dos contribuciones independientes, no se traslada el mérito ni se adjudica D.

**Resultado:** P por reserva de versión relacionada con una I. Sin alta de catálogo, fila de piloto, dictamen I/D/E, cambio de recibos o decisiones definitivas del universo fijo. Este expediente no reabre accesos ni modifica maestros; no declara saturación.

## Reproducción offline

El [ledger](ledger.csv) y [manifest](manifest.json) contienen solo metadatos, localizadores y huellas. El verificador comprueba las huellas del raw y catálogo congelados si se le proporciona `--base`, o los lee desde `git show` en el commit de anclaje. Con `--pdf2007` y `--pdf2008` opcionales y Poppler instalado, verifica tamaño, huella y páginas, y calcula el contraste mediante tokens normalizados, uniendo palabras cortadas por guion al final de línea, minúsculas y expresión `\w+`. El resultado de similitud es descriptivo, no criterio automático de duplicidad o adjudicación; incluye diferencias de presentación y folios en la extracción de §§3.1. No se muestran ni guardan palabras o pasajes de los originales. El resultado sin PDFs verifica sólo los insumos versionados y metadatos, no reproduce la lectura privada.

    python3 verificar.py --base /checkout
    python3 verificar.py --base /checkout --pdf2007 /archivo2007.pdf --pdf2008 /archivo2008.pdf

No se redistribuyen originales, cuerpos de respuesta, rutas privadas ni identificadores de custodia.
