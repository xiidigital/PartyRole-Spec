# RQ-04 · ¿Qué delimita la vigencia del vínculo? Bloque B

**Al retirar PRO aún queda un ejemplo de lapso explícito de tenencia del rol.** En SDHSS, el lapso corresponde al hecho de tener una función en un grupo. MACODO aporta, por otra vía, los límites del vínculo contractual. Ninguno de estos pasajes resuelve la identidad bajo igualdad de intervalo, rectificación o reingreso. La variación respecto de [#431, prueba V](../rq04-instancias-sensibilidad-20261227/README.md) concierne a la sensibilidad de la conclusión al retirar fichas. El panel original permanece intacto.

## Alcance y selección

Extensión exploratoria del 27 de diciembre de 2026, Fase 1, [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). Se aplicaron las [pruebas T/O/V/D/R/G](../rq04-instancias-sensibilidad-20261227/diseno.md) manteniendo portador, contexto y tipo, y además el intervalo en D. Se conserva la distinción entre S, soporte suficiente local, L, mecanismo próximo limitado, y ND, sin decisión en el pasaje.

En [claves de #432](../e05-rq218-trazas-20261227/claves.csv), tal como se conserva en #433, se seleccionaron las filas con RQ-04 en ficha o dictamen, sin esa pregunta localizada y sin fuente del panel inicial. De 132 se contrastaron exclusivamente las últimas 66 en orden, 51 de a139 y 15 de a20. El [control de claves](bloque.csv) enlaza cada lectura por línea física del piloto y huella del motivo de etapa 2. Se cotejaron los dictámenes de #431 con esas huellas. La etiqueta por sí sola carece de valor probatorio. Se dejaron fuera los 16 usos localizados y el frente posterior de 74. No se repuntuaron sus fichas. La coincidencia de título de SRC-0327 con SRC-0310 se mantuvo separada por edición, sin trasladar la lectura CEUR al diseño arXiv y sin computar aporte.

Se retienen [dos mecanismos y una prueba de unicidad](candidatos.csv). Las otras 63 filas con `sin_delta` solo registran revisión sin cambio material identificado. No se han convertido en negativos ni en observaciones de ausencia. Este ensayo no actualiza E-05, F-0001, elegibilidad ni el corte. No estima frecuencias ni acredita saturación.

## Dos maneras de delimitar una tenencia

**SRC-0251 · Beretta, SDHSS, 2024.** En el [capítulo editorial preservado](../../../../ref/pub/SRC-0251_beretta-2024.pdf#page=25), §5.5 pp. 96–97, en particular p. 97, la clase sdh-so:C13 Social Role Embodiment, subordinada a sdh-so:C27 Legal Connotation, representa tener una función en un grupo durante un lapso. El ejemplo distingue la titularidad de una cátedra, enseñar y la mención en un programa anual. Véanse también §5.3 pp. 81–82, [ficha](../../../../02-bibliografia/SRC-0251.md) y [dictamen](../../../piloto.csv#L623). Se distinguen la función, la persona y la tenencia contextual. El lapso califica a esta última. Se admite V por la semántica explícita de la clase, sin suponer un atributo funcional, una clave ni una implementación.

**SRC-0211 · Weyns, Haesevoets y Helleboogh, MACODO.** El [registro de lectura](../cotejo-45-diez-i-20261224/datos.json#L62-L73) del manuscrito provisional de 2009 vinculado al artículo de 2010, §§3.1.2, 3.2.1 y 3.2.2, distingue posición vacante, agente y contrato de rol. La unidad que empieza y termina es el vínculo contractual. Así se obtiene V por límites de vigencia. Contar posiciones disponibles sería contar otra cosa. El [dictamen](../../../piloto.csv#L547) no acredita que se guarde un intervalo como tal. La terminación permite formular G, pero no fija si un retorno a la posición recupera el contrato anterior. No se equiparó el manuscrito a la edición final.

## Qué cambia al retirar evidencia

La comparación parte de [AHMC en #431](../rq04-instancias-sensibilidad-20261227/sensibilidad.csv). Se evalúan las adiciones por separado, sin sumar otras ampliaciones. PRO incluye su reutilización en Ahmed. La separación de SDHSS es documental, sin afirmar independencia genealógica.

| Condición sobre V | Al retirar PRO del panel inicial | Al considerar además los dos pasajes |
|---|---|---|
| Se admiten límites de ocupación | Queda Odell, SRC-0406 | Al retirar también Odell, quedan MACODO y SDHSS. Incluso agrupando los ejemplos de agentes y retirándolos juntos, queda SDHSS. |
| Se requiere lapso de la tenencia expresamente modelado en la definición | Sin testimonio en ese panel | Queda solo SRC-0251. Al retirarla también se pierde ese soporte. |
| Se exige además verificar una propiedad de intervalo en axiomas formales | El ejemplo aplicado y la definición textual no sustituyen al axioma | El pasaje de SDHSS no aporta aquí esa verificación. El cambio anterior depende del umbral. |

**Contraprueba de D.** Construcción analítica. Dos programas que consignan al mismo profesor en la misma universidad, función y periodo son compatibles con una sola cátedra documentada dos veces. Por tanto, dos rastros no fuerzan dos tenencias. Tampoco se deriva unicidad. En [SRC-0234](../../../../02-bibliografia/SRC-0234.md#L5), Román Gallego, tesis USAL 2015, §2.5.2 pp. 39–40, se restringe a un rol por miembro en una comunidad. Para deducir unicidad de instancia haría falta acreditar que la regla cuenta adscripciones individuales y no solo papeles. El [dictamen](../../../piloto.csv#L581) no fija esa unidad ni el intervalo. No se refuta la distinción local por índice de Ward, SRC-0413. Sumar su índice al lapso de SDHSS combinaría premisas de modelos distintos.

**R y G.** Corregir el año en un programa no permite decidir qué persiste al enmendar la fecha de la tenencia. La ausencia de un programa intermedio tampoco prueba baja. Aun postulando cese y nueva incorporación, falta una regla que decida continuidad. Estos son límites del contraste. No se deducen ejercicio, mandato o autoridad de tener un rol.

## Reproducción sin red

Desde esta carpeta ejecutar `python3 verificar.py /ruta/PartyRole-Spec` con los commits de [insumos](insumos.csv). Si solo está disponible el historial hasta #431, añadir `--claves /ruta/claves.csv` con los bytes exactos del índice de #433. El verificador coteja blobs y SHA-256, selección, líneas, motivos, coincidencias literales de título, DOI y URL en el catálogo, matriz acotada, base de sensibilidad y diez mutaciones en memoria. Las pruebas controlan la transcripción y las restricciones declaradas. La interpretación exige contrastar los localizadores. Solo se usaron registros versionados y las páginas públicas ya señaladas. No se incluyen originales ni se reabrieron custodias privadas.
