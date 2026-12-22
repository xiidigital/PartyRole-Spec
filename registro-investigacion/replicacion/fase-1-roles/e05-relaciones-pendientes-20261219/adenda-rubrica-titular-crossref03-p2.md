# Adenda · relectura homogénea de Crossref-03 p2

## Estado y alcance

Esta adenda aplica una rúbrica titular única a las 100 filas ya guardadas de Crossref-03 p2 (ordinals de fuente 101–200). No consulta índices ni documentos. La entrada `datos/crossref-03.csv` permanece intacta y con su huella fijada por el generador.

La primera lectura conserva el corte histórico **7 P / 83 D / 10 A**. El nuevo dictamen titular, aplicado de forma homogénea, es **11 P / 44 D / 45 A**. Bajo E-05, 11/100 no cumple la parada de “menos de 10 %”; si este dictamen se adoptara, p2 no sería parada y la secuencia podría continuar. Esta adenda no sustituye etiquetas históricas, recibos ni parada registrada y no autoriza ni ejecuta p3. El cambio formal de estado queda pendiente de adjudicación del responsable del protocolo.

## Rúbrica fijada antes del recuento

Se lee solo el título, ignorando resúmenes, pasajes y conclusiones de texto completo.

- **P (pasa a lectura posterior):** el título nombra por sí mismo un mecanismo formal/técnico que organiza o conecta agentes/participantes mediante un modelo organizativo, estructura, jerarquía, workflow/composición, coordinación, negociación, incentivos o control. Que aparezca “agent”, “multi-agent”, “organization” u “ontology” por sí solo no basta.
- **D (dudoso):** el título es cercano a agentes, organización u ontología, pero no deja visible ese mecanismo. La duda permanece abierta; D no significa exclusión.
- **A (ajeno por título):** el título centra una aplicación, artefacto, dominio o tema social/fenomenológico sin estructura de participantes, relación de roles ni mecanismo de participación transferible visible.

No se diseñó la regla para alcanzar un umbral. Se enumeró el mecanismo que el título declara y se aplicó la misma pregunta a las 100 filas.

## Rastro del numerador

| Grupo | Ordinales p2 | Dictamen por título | Motivo resumido |
|---|---|---|---|
| P que se sostienen de los siete originales | 169, 183 | P | Workflow y composición dinámica de procesos; ontología de coordinación en decisión distribuida. |
| P originales que no se sostienen | 147, 155, 156, 164, 184 | D | Títulos de ingeniería, entorno operativo, modelado de servicios, diagnóstico empresarial o ingeniería de dominio/aplicación, sin relación explícita de participantes/roles. La evidencia textual reportada para #147 no modifica su decisión titular. |
| D→P que se sostienen de las diez propuestas previas | 115, 126, 127, 130, 191, 196, 200 | P | El título explicita modelo contractual organizativo, estructura, jerarquía/interacción, control de ejecución, negociación organizativa o control multiagente. |
| D→P que no se sostienen de las diez propuestas previas | 118, 190, 199 | D | “Principles”, “approach” y “adaptive changes” no precisan por sí solos un mecanismo de roles, asignación, coordinación o control. |
| P titular adicional detectado al revisar todas las filas | 189, 194 | P | El título declara negociación multiagente y mecanismos de incentivos en sistemas organizativos multiagente. |

La matriz `dictamen-titular-crossref03-p2.csv` contiene una razón específica en cada una de las 100 filas, con título, ID, DOI, etiqueta original y dictamen uniforme. Registra “texto completo usado = no” en todas ellas.

## Separación de etapas

Las comprobaciones citadas en comentarios se conservan como contexto de texto completo, no como puntos del numerador titular: #147 tiene un cotejo textual reportado; #190 y #196 tienen pasajes reproducidos; el pasaje de #115 no se reprodujo al reabrirlo; #118 y #126 tienen resúmenes; las demás comprobaciones textuales equivalentes no se reportaron. Ninguna de estas observaciones cambia por sí sola P/D/A por título.

La propuesta anterior de sensibilidad de 17 localizadores era una lista parcial para comparar. Este dictamen la reemplaza como comparación homogénea de p2, sin borrar el archivo previo ni los originales. El numerador del nuevo dictamen cuenta 11 filas de título sobre 100; las etiquetas y el 7/100 histórico continúan registrados por separado.

## Reproducción

Desde esta carpeta:

```sh
python3 -B regenerar_dictamen_crossref03_p2.py
python3 -B verificar_22.py
python3 -B probar_verificador_lectura.py
```

El generador exige la huella original de la entrada, 200 filas en la celda y 100 filas p2 con ordinales 101–200; verifica las etiquetas de origen 7/83/10. La prueba de proceso regenera dos copias y compara bytes, conserva la entrada y ejecuta controles negativos de omisión, duplicado y etiqueta modificada.
