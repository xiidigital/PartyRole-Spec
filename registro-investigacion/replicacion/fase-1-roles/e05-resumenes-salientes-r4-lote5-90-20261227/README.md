# E-05 · R4 · Lote 5 de resúmenes externos

César Benjamín · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Base [#409](https://github.com/xiidigital/PartyRole-Spec/commit/de775649c4c9a0bd2011b89620109a3f6c96888a). Acceso el 26 de diciembre de 2026 a las 20:52:14 de México (27 en UTC).

Una petición de obras devolvió 90 W exactas y distintas, sin alias ni faltantes. Se cotejaron DOI, título, fecha y precisión con la proyección previa. Hay 32 índices nulos y 58 presentes. Se reservaron 20 por cautela ante indicios de contenido operativo o sensible, sin reconstruir sus textos. Las 38 notas de la [criba](criba.csv) son interpretaciones preliminares. Un nulo no prueba ausencia de resumen en otras ediciones.

## Orden provisional de lectura de originales

La prioridad A distingue nueve trabajos por la precisión de la señal conceptual y su relación con las preguntas de investigación. B reúne 22 contrastes indirectos y C siete descripciones que necesitan aclaración. El orden se refiere exclusivamente a este lote. Los números remiten a las posiciones originales.

1. **456 · W2344667314.** Comenzar por la teoría de roles de YAMATO y localizar la definición de portador.
2. **408 · W2137901434.** Comparar el álgebra de relaciones entre roles con la asignación de agentes.
3. **445 · W2322488877.** Examinar cómo el contexto y la atribución colectiva sustentan una función de estatus.
4. **481 · W2766097821.** Contrastar las partes de un contrato de servicio con los participantes de la relación.
5. **469 · W2525391851.** Distinguir los relatores de oferta, acuerdo, obligación y propiedad.
6. **457 · W2395742444.** Contrastar la evolución de competencias personales con la ocupación de un rol.
7. **462 · W2480146640.** Comprobar si se distingue la facultad de los participantes de su ejercicio al cambiar reglas.
8. **449 · W2331510717.** Examinar el límite entre cooperación de dos agentes e institución compleja.
9. **458 · W2402626809.** Identificar qué parte debe reparar un incumplimiento y en qué circunstancias.

Estas preguntas requieren lectura del original y cotejo de edición. No constituyen decisiones de selección. El piloto sigue en 794 decisiones de 2.346, con 1.552 pendientes.

## Trazabilidad y límites

Las posiciones 401–490 son disjuntas de las 400 anteriores, de las 223 de R1/R2 y de las 155 de los lotes de metadatos 71–95. La última lista se pudo verificar directamente con el archivo de #409. Ninguna W del lote 5 aparece en las 2.476 solicitudes de ese conjunto. En la revisión del incremento desde #408 las únicas menciones correspondieron a las tres tablas y listas de cribado R4. Se preservan las 100 reservas del lote 3, las 99 del lote 4 y la reserva de identidad de la posición 328. No se recuperó ningún cuerpo retenido ni se reintentaron peticiones.

Tras la comprobación gratuita GET /rate-limit se esperó un segundo antes del único GET /works de api.openalex.org. Filtro ids.openalex con las W unidas por barra vertical, per_page=100, page=1, corpus=core. Campos id, doi, title, publication_date, publication_date_precision y abstract_inverted_index. Página terminal sin cursor. La comprobación preventiva de privacidad se mantuvo sin cambios. Consumo de la cuota gratuita de 0,0001 USD.

El campo indice de criba.csv comienza en cero dentro de la respuesta. La huella por registro corresponde al campo de resumen en JSON UTF-8 con claves ordenadas y separadores predeterminados de Python, incluido null. La proyección omite títulos y textos originales. La respuesta exacta y la ruta sin credenciales se custodian en privado junto con las listas y los recibos anteriores necesarios para verificar la separación.

## Verificación sin red

Desde esta carpeta con Python 3.9 o posterior y la raíz del árbol de #409 en RAIZ, ejecutar

    sha256sum -c SHA256SUMS
    python3 -B verificar.py "$RAIZ"
    python3 -B pruebas.py "$RAIZ"

El segundo argumento opcional de verificar.py indica la carpeta privada. Permite cotejar los recibos anteriores, cada posición y los campos de la respuesta original. Los controles verifican integridad documental, sin adjudicar la interpretación conceptual.
