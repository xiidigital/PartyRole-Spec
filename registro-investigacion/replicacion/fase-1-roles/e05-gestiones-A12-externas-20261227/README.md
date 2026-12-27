# E-05 · Recuperación de 12 prioridades A externas

Saldo de la criba de resúmenes de las 25 y 8 directas externas: 10 + 2 prioridades A, tres bloques disjuntos de cuatro, 12 identidades W/DOI distintas. Este expediente no es una nueva adjudicación y no modifica el universo fijo de 2.346 ni piloto, catálogo, recibos o STATUS. No declara saturación.

## Resultado

- 4 originales editoriales exactos recuperados (HTTP 200): sus huellas, tamaños y páginas se cotejaron a partir de los tres paquetes privados rematerializados. No se incluye ningún PDF, ruta privada, identificador de custodia o texto protegido.
- 2 gestiones PDF con HTTP terminal (403 y 503), sin original. No repetir.
- 6 sin original: fichas institucionales/autoriales o DOI sin PDF abierto, incluyendo fallos de herramienta sin código HTTP exacto acreditado. No equivale a inexistencia del texto.
- 2 propuestas de I parcial externa ratificadas por segundo lector sobre originales exactos: W2128189640 y W2042468128. **No integradas; no se cuentan como inclusiones nuevas hasta formalización separada.**
- 10 P conservadas, incluidas W2105424223 (original con licencia CC BY 4.0, reserva de alcance) y W2941254090 (original editorial ACM, comparador cuyo aporte operacional no acredita nueva estructura conceptual). El acceso a un original no equivale a I o E.

La proyección evita reproducir trabajos, títulos sensibles y procedimientos. La relación de autores y antecedentes no acredita independencia: se conservan las diferencias de faceta del rol, portador, posición, contexto, relación y asignación, sin afirmar mandato, autoridad jurídica, ejercicio efectivo o identidad persistente.

## Archivos y control

- `disposiciones.csv`: cada W, DOI, ancla del citante y hash de resumen indexado, estado de recuperación, código HTTP si acreditado, estado de manifestación/permiso, huella de original y propuesta condicionada; cero delta fijo.
- `anclas.json`: hashes de los dos archivos de cribado (25 y 8), proyección metadata-only de las doce prioridades A, hashes de los tres ledgers de gestión, cuatro huellas de originales privados rematerializados. No contiene originales ni registros de custodia identificables. Los DOI provienen de la metadata exacta archivada; el control de anclas no sustituye el cotejo bibliográfico o textual.
- `verificar.py`: comprueba la unión disjunta de las A en ambas criba.csv congeladas, consistencia de los 12 W/DOI/anclas/hash, cobertura de tres grupos y decisiones condicionadas, no incremento fijo. Para reproducir, proporcionar las dos tablas exactas por sus hashes del manifiesto; no requiere red o acceso a textos privados.

    python3 verificar.py --criba25 /ruta/criba-25.csv --criba8 /ruta/criba-8.csv

Se conservan los recibos y originales en custodia privada separada. No reproducir ni trasladar los originales a un árbol público o una edición diferente; la licencia de cada manifestación es independiente de su mérito.
