# E-05 · Listas de referencias salientes y recibo entrante de W3135312249

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Base [#402](https://github.com/xiidigital/PartyRole-Spec/commit/d953011b64d44888d5013fecb64ba4bb2c3372fb). Lectura de metadatos del índice. La selección se mantiene en 791 decisiones definitivas de 2.346 y 1.555 pendientes, con 279 I globales.

## Control de las semillas

La [proyección de 278 I](../e05-entrantes-8w-20261227/proyeccion-278.csv) y los censos de salientes permiten reconstruir las 230 W indicadas en el orden recibido. Se excluyeron previamente las 32 listas documentadas, las 14 identidades sin W propia y los dos impedimentos W50216991 y W4381888725. W2108234081 cuenta entre las 32 y conserva su serie entrante parcial de 100/1.361.

La huella comunicada para la cola original fue `62b580226160a768f03dd0ad33ec70e2d71dab3cbfe1f2daeb4d36605e7c5831`. No se dispuso del archivo original para cotejar sus bytes. La transcripción [cola.txt](cola.txt) de 230 W, una por línea con LF final, tiene SHA-256 `6f69f423ce950c0c960884b8b3f0845398935516324afaf57a2a98a85f12ca74`. El verificador exige igualdad literal y de orden entre la lista transmitida y la reconstrucción documental.

El barrido de objetos JSON, JSONL y NDJSON versionados buscó la clave exacta `referenced_works` y comprobó la identidad del objeto que contiene cada vector. Se examinaron 63 archivos con la cadena y se aislaron 42 apariciones de listas para 34 W de interés. Las representaciones repetidas de una misma W coincidían en secuencia. El [índice de antecedentes](antecedentes.csv) indica ruta, puntero al objeto, DOI y huellas. Dos listas no incluidas en el recuento inicial de 32 se recuperaron localmente con W y DOI coincidentes en ambas grafías de la consulta histórica del 18 de diciembre.

| W | Clave | Localizador en ambas respuestas | Destinos |
|---|---|---|---:|
| W3029173285 | SRC-097 | Página 2, `$.results[42]` | 28 |
| W1972567977 | SRC-059 | Página 1, `$.results[78]` | 13 |

Ninguna de las dos se volvió a consultar. Quedaron 228 W de la lista inicial. Se añadió exclusivamente W3135312249, SRC-0397, preprint arXiv de Shreekanth M. Prabhu con DOI 10.48550/arXiv.2102.04206. Su objeto archivado en OPENALEX-ID-08 no contenía el campo. Su presencia como citante previo de otras semillas no constituía recibo propio.

### Adenda de comprobación del corte #403

La [cola original de #403](../e05-salientes22-cola230-20261227/cola-230.csv) está disponible desde [baf9f102](https://github.com/xiidigital/PartyRole-Spec/commit/baf9f10286eefe51b5bfd8a7e803270cad05941c). Se comprobó su SHA-256 `62b580226160a768f03dd0ad33ec70e2d71dab3cbfe1f2daeb4d36605e7c5831` y se compararon las 230 celdas de la columna W con las líneas de `cola.txt`. Los valores son únicos y coinciden uno a uno en el mismo orden. Cada huella corresponde a su formato. El resultado complementa el corte histórico #402 y conserva sus 118 insumos y todas sus observaciones.

El piloto de #402 permite distinguir 87 P y una A previa entre las 88 claves pendientes. W3206217478 consta como A de etapa 2 y mantiene su reserva. Las listas sirven para cotejo bibliográfico. La ronda deja abierta la evaluación de saturación.

## Captura y límites

El 27 de diciembre de 2026 entre 01:59:23 y 02:00:54 UTC, 26 de diciembre en Ciudad de México, se obtuvieron 230 respuestas HTTP 200 sin reintentos. La comprobación de capacidad autenticada precedió a la captura. La cuota gratuita pasó de 0,9905 a 0,9904 USD. Las 229 consultas individuales tuvieron coste declarado cero. La única petición de lista entrante consumió 0,0001 USD de cuota gratuita.

- Salientes. Una consulta `GET https://api.openalex.org/works/<W>?select=id,doi,title,publication_year,referenced_works` por W. Se conservó la lista completa del índice tal como se observó, sin aplicar al vector la fecha de corte de los citantes. Las 229 W coincidieron exactamente. Se obtuvieron 224 listas no vacías y cinco vacías. No hubo campos ausentes ni inválidos en las consultas nuevas. Los estados de ausencia de campo, vector vacío, reserva y falta de W se tratan por separado.
- Entrantes. Solo [W3135312249](entrante-tantra.csv), después de comprobar la W y el DOI. Recurso `GET https://api.openalex.org/works`, filtro `cites:W3135312249,to_publication_date:2026-12-12`, campos `id,doi,title,publication_year,authorships`, 100 filas por página y cursor inicial `*`. Una fila observada de una declarada, W4393315877, cursor siguiente nulo. Recibo terminal limitado al índice y corte de esa W. La propia lista saliente de W3135312249 contiene 11 referencias.
- Ediciones. Se cotejaron DOI históricos y, en columnas separadas, candidatos de catálogo. El [censo](censo-279.csv) distingue los DOI del índice de las manifestaciones. Se conservaron las discrepancias de W2056265290, W4386998813 y W7124251163 y los DOI de concepto frente a versiones de W7168253532 y W7203450224. El cómputo es por W. Tampoco se atribuye a una versión numerada el recibo del preprint de Tantra.

## Resultado documental

| Procedencia | Listas | Pares dirigidos |
|---|---:|---:|
| Documentadas inicialmente | 32 | 1.555 |
| Recuperadas en los archivos históricos | 2 | 41 |
| Consultadas en esta ronda | 229 | 11.338 |
| Total | 263 | 12.934 |

Las 263 listas comprenden 255 no vacías y ocho explícitamente vacías. Quedan 16 I sin lista, incluidas las 14 sin W propia. La cobertura entrante proyectada pasa de 261 a **262/279**, con 17 reservas. Ningún recuento de listas del índice demuestra cobertura de las bibliografías impresas ni saturación.

[Aristas](aristas.csv) mantiene origen citante, destino citado y ordinal desde 1. Hay 12.934 pares distintos. De ellos, 312 figuraban en los 7.202 pares de las series entrantes históricas cotejadas, comparando ambos sentidos de registro sobre la misma relación. [Destinos](destinos.csv) reúne 9.855 W. Las nuevas consultas aportan 8.725 destinos diferentes, de los cuales 8.351 no figuran en las 34 listas previas examinadas.

El cruce por W, identidades controladas y respuestas con DOI primario exacto identifica 161 destinos en la cohorte fija y 82 en el piloto, con solapamiento. Hay [88 claves pendientes](cotejo-pendientes.csv), 67 vinculadas a destinos que aparecen exclusivamente en las listas recién consultadas. Los 9.687 destinos sin enlace exacto a cohorte o piloto quedan abiertos para cotejo. Estos enlaces no adjudican elegibilidad ni novedad científica. No se consultaron los destinos.

## Verificación sin red

En una copia Git con los commits de #402 y #403, desde esta carpeta y con Python 3.10 o posterior, ejecutar los siguientes controles documentales.

    sha256sum -c SHA256SUMS
    python3 -B verificar.py
    python3 -B pruebas.py

Con los 118 insumos de `insumos.json` y el CSV adicional de #403 materializados bajo sus rutas relativas, ejecutar `python3 -B verificar-materializado.py --base RUTA_RAIZ`. El modo Git repite además la búsqueda en el árbol completo. Ambos modos cotejan huellas y resultados byte a byte. `verificar.py --destino CARPETA_NUEVA` reconstruye tablas e informes. El verificador materializado también ejecuta 14 controles negativos de alcance, integridad y campos.

Las proyecciones bibliográficas y las trazas fechadas en `peticiones.jsonl` omiten datos de autenticación, afiliaciones y contactos. Los 230 cuerpos saneados y los 230 registros de inicio permanecen separados en custodia privada. No hubo cursores de continuación. Las 230 huellas de origen coinciden con los cuerpos conservados. La opción `--custodia RUTA` permite comprobar los originales, las proyecciones, los filtros y las identidades. Los módulos de captura se conservan para documentar la ejecución única y no se ejecutan para verificar.
