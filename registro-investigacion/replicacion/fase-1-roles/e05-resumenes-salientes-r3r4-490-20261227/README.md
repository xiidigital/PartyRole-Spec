# E-05 · Lectura preliminar de referencias externas R3 y R4

César Benjamín · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Base [#407](https://github.com/xiidigital/PartyRole-Spec/commit/8a750b10946e8b1dd3d6d0451fa25c44fb12d4de). Acceso a OpenAlex el 26 de diciembre de 2026 entre las 20:41:53 y 20:41:58 de México (27 en UTC).

| Frente | Cotejo preliminar | Reserva de contenido | Índice nulo | Lote retenido | Sin consulta |
|---|---:|---:|---:|---:|---:|
| R3 | 58 | 17 | 86 | 0 | 0 |
| R4 | 17 | 0 | 22 | 100 | 190 |

## Qué conviene comprobar en los originales

En la [criba](criba.csv) las notas son paráfrasis e interpretaciones preliminares. Los números siguientes indican el orden de la cola, desde uno. Las prioridades orientan una lectura posterior y no adjudican elegibilidad.

- **Ocupación y persistencia.** 124 distingue la estructura de roles de su realización por agentes y 130 separa capacidades y asignación. Contrastar con 9, que propone reidentificar una organización por la historia de decisiones de sus miembros. Verificar si cambiar de ocupante modifica el rol o la identidad organizativa.
- **Poder y obligación.** 1 distingue poder, permiso y posibilidad. 19 vincula rol y poder institucional con eventos. 164 plantea el problema de la delegación y 166 distingue actor y foro. Buscar quién está facultado, frente a quién y durante qué intervalo.
- **Contrapartes y compromisos.** 7 y 193 permiten contrastar dirección e interdependencia de las obligaciones. 21 aborda identificación y expiración del compromiso. 170 relaciona expectativas de rol con compromisos sociales. Comprobar si una misma parte puede comparecer en posiciones distintas.

A agrupa 18 candidatos con una distinción directamente pertinente. B reúne 47 contrastes de alcance parcial. C señala diez descripciones insuficientes, editoriales o de correspondencia dudosa. Las 17 reservas preventivas por contexto sensible u operativo quedan sin nota conceptual. Un índice nulo no demuestra ausencia de resumen en otra edición. Sin altas, exclusiones ni traslados al universo de 2.346.

## Identidad e historia

Las 490 W tienen DOI distinto, fecha hasta 2026-12-12 y precisión coincidente con la proyección de los lotes 1–69. No hay coincidencias con las 223 de R1/R2 ni con el lote 70 reservado de esa campaña. Se comprobaron las banderas de alias, coincidencias locales y reservas del corte. historia.json identifica 211 objetos Git con menciones de las W en el inventario histórico de #404 y las incorporaciones hasta #407. Se distinguieron menciones en listas de referencias de objetos propios y peticiones de resúmenes. No se identificó un intento previo del campo propio en los archivos examinados. El cruce por DOI se contrastó además con inventario y catálogo.

## Recepción y límites

Tras GET /rate-limit, tres GET /works con filter=ids.openalex: seguido de las W del lote unidas por barra vertical, per_page=100, page=1, corpus=core y select=id,doi,title,publication_date,publication_date_precision,abstract_inverted_index. Un segundo de pausa tras cada respuesta. Los datos bibliográficos solo permiten contrastar la identidad y fecha con la captura previa. Coincidieron los 200 objetos devueltos, sin alias ni faltantes. No se verificó edición por texto completo. El consumo de 0,0003 USD se descontó de la cuota gratuita.

La tercera petición recibió HTTP 200 y activó la protección preventiva de privacidad. Solo se registraron datos de la petición, estado, longitud y huella de transporte. No se conservó ni examinó el cuerpo, se desconoce el motivo concreto del patrón y no se debe reconstruir. Las posiciones 201–300 quedan retenidas sin reintento. Las posiciones 301–490 no se consultaron. La parada impide extrapolar las proporciones a R4.

La proyección pública omite títulos y resúmenes. El índice de resultado empieza en cero dentro del lote de esta ronda. La huella por registro se calcula sobre el campo en JSON UTF-8 con claves ordenadas y separadores predeterminados de Python, incluido null. Se custodian aparte las dos respuestas originales que superaron el control, las tres rutas sin credenciales y las colas para cotejo. No se publican esos archivos.

## Verificación sin red

Con Python 3.9 o posterior, desde esta carpeta y con RAIZ apuntando al árbol de #407, ejecutar

    sha256sum -c SHA256SUMS
    python3 -B verificar.py "$RAIZ"
    python3 -B pruebas.py "$RAIZ"

Un segundo argumento opcional de verificar.py indica la carpeta privada. Permite comprobar los cuerpos, las posiciones, el contraste de los títulos y las dos colas. Sin ella se verifica la proyección y su integridad documental. La prueba no adjudica contenido ni vuelve a ejecutar la búsqueda histórica.
