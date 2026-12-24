# Cotejo local de citas salientes: 43 inclusiones nuevas

Corte reproducible con evidencia ya versionada en el repositorio y en la rama local de #249. No se consultaron proveedores, índices, bibliotecas ni fuentes nuevas; no se hicieron descargas, no se cambió la selección y no se modificó #249. El expediente no se publica como PR ni declara cerrada E-05 o la fase 1.

## Alcance e identidad

Se cotejan las 43 inclusiones nuevas: 21 de #244, 6 de #246 y 16 de #248. La identidad se toma de `fuentes-43.csv`, congelado desde #249 head `98d86b54fd9ea936cbdb37fbde5b14e67faad0df`, y se enlaza con una sola fila I del piloto en main `8143925a40c3157b96a46313f1eb6dd7de0d78a2` (318 filas, 73 I). Hay 32 identidades con ID OpenAlex y 11 solo con DOI; estas últimas conservan el DOI y no se les inventa ID.

`historicos-30.csv` retiene el corte anterior de 30 recibos. Esas identidades no se tratan como orígenes de estas 43. La tabla histórica usa claves `SRC-*` y no deposita DOI; el verificador comprueba cero intersecciones directas de clave con los IDs OpenAlex de las 43. No infiere equivalencia ni diferencia por título cuando no hay un cruce de identidad versionado. Algunos destinos de las aristas sí pertenecen a esos 30 y se señalan como destinos sin volver a contarlos como orígenes.

## Evidencia saliente

Se mantienen separadas dos capas con dirección explícita **obra citante → obra citada**:

- 44 apariciones incidentales de recibos versionados: 35 desde #244, 9 desde #246 y ninguna desde #248. Los localizadores `R2`, `R4` y `R5` se resuelven contra los JSONL/JSON ya versionados; no son recibos propios completos de esas 43.
- 22 entradas bibliográficas exactas del inventario saliente: 7 de Tinnemeier (2011), 3 de Rumer (2011), 5 de JADE (2008) y 7 de Scala (2008). Se conservan DOI, alias, página de bibliografía y localizador del cuerpo cuando el inventario lo aporta. Las cuatro bibliografías y sus ediciones, rangos y SHA ya constan en `salientes-inventario-20261221.json`; este expediente no copia ni vuelve a abrir sus PDF.

Ocho pares dirigidos están respaldados por ambas capas. Al conciliar por origen y destino exactos, `44 + 22 − 8 = 58` pares únicos: 49 desde #244 y 9 desde #246. Hay traza en 27 de las 43 obras (21 de #244, 6 de #246) y no hay traza local en 16 (todas de #248). «Sin traza» describe únicamente los artefactos inspeccionados; no significa ausencia global de citas.

La etiqueta de cobertura de bibliografía significa: `completa` = sección de referencias documentada de una edición exacta en el inventario (4); `parcial` = solo hay una o más apariciones de recibo y no una lista completa (23); `ausente` = ni bibliografía ni traza local en estos artefactos (16). Completa se refiere a la bibliografía registrada, no a lectura completa de la obra ni a evaluación de cada cita.

## Archivos

- `fuentes-43.csv`: instantánea byte a byte del conjunto de #249.
- `historicos-30.csv`: instantánea del corte histórico, usado solo para conciliación.
- `aristas-incidentes-35.csv`: archivo de #249 con 35 incidencias del grupo #244.
- `incidencias-incidentales-22.csv`: archivo de #249; contiene 9 incidencias de #246 para este corte, no 22 filas.
- `bibliografia-exacta-22.csv`: 22 entradas del inventario con número de línea física de origen.
- `bibliografias-4.json`: edición, URL, rango y hash ya registrados para las cuatro bibliografías.
- `pares-salientes-unicos.csv`: unión deduplicada, manteniendo ambas evidencias cuando coinciden; añade etapa 1/2, ID de coincidencia y duplicado del destino según el piloto cuando la identidad coincide. Esto describe el registro del destino, no adjudica su elegibilidad por citarse.
- `semillas-43.csv` y `cobertura-por-semilla.csv`: corte por obra e identidad, con pendientes explícitos.
- `saldo.json`: balance y límites del corte.
- `construir.py`: reconstruye las salidas derivadas desde los dos commits fijados.
- `verificar.py`: verifica procedencia, identidades, localizadores, dirección y controles negativos.
- `SHA256SUMS`: integridad de los archivos del expediente.

## Reproducción y validación

Desde la raíz del repositorio:

```bash
python registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/construir.py
python registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/verificar.py
python registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/consolidar_post249.py
python registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/verificar_post249.py
python registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/consolidar_entrantes_43.py
python registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/verificar_entrantes_43.py
(cd registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222 && sha256sum -c SHA256SUMS)
```

El verificador falla ante sustitución de ID/DOI, origen duplicado u omitido, cambio de cohorte, sustitución por clave histórica, inversión de dirección, duplicado u omisión de par, y localizador que no apunta al par exacto. Comprueba además que las instantáneas coinciden con sus objetos Git fijados, que las 22 entradas remiten a las líneas físicas correctas del inventario y que el piloto tiene 318 filas/73 I.

## Citas entrantes del corte dirigido

Después de integrar #249 en `d117a831bae1e5917a1c2f6238a41db7457834b7`, se consultó OpenAlex únicamente para las 43 identidades enumeradas en `semillas-43.csv`, con filtro `cites:{ID},to_publication_date:2026-12-12`. Las 32 identidades con ID ya verificado recibieron una consulta cada una; las otras 11 se resolvieron primero por su DOI exacto, sin búsqueda por título, y luego se consultaron por ID solo cuando el DOI de respuesta coincidió. No hubo resolución por título.

Las 43 consultas de citas terminaron completas: 53 páginas HTTP 200 y 1.497 pares entrantes dirigidos; dos semillas requirieron una página adicional. Los pares identifican 1.467 IDs citantes distintos entre semillas. La consulta y sus respuestas quedan en `citas-entrantes-43/`; el JSON guarda solo la URL sin credenciales, hora CDMX, filtro, estado, conteos, cursor opaco omitido y SHA-256 del JSON sanitizado. No se amplió el conjunto de semillas ni se cribaron resultados.

La comparación local por ID exacto encontró 37 IDs citantes que ya figuran en el piloto de 318 filas y 122 que aparecen en artefactos de citas R1–R5; estas categorías se solapan. Quedan 1.345 IDs citantes sin coincidencia exacta en esas tablas. `cruce-identidades-entrantes.csv` registra los 1.467 con su procedencia exacta. Cada uno queda pendiente de cribado o conserva la disposición previa; una cita entrante no prueba elegibilidad ni inclusión. No se usó título ni DOI para deduplicar.

El 1.345 anterior es un subtotal limitado al piloto y R1–R5. Un cruce local posterior amplió la comparación a #247, histórico 364, E-05 y el corte piloto/R1–R5: encontró 136 coincidencias exactas (14 I, 19 E1 de etapa 1, 19 E1 de etapa 2, 1 E2, 1 D y 82 P/históricos, con todas las fuentes solapables) y 1.331 IDs sin coincidencia exacta en esos artefactos. No se cambió ninguna decisión ni se cribó elegibilidad. El expediente completo está en el checkpoint local `036e55dad39c5370912df7b406820b949c4509ae`, fuera de este PR.

Los recibos verifican 43/43 terminales HTTP 200, `has_more=false` y totales concordantes, incluidos los seis resultados cero. Hay diez enlaces a página siguiente (dos semillas multipágina). Los objetos conservados no incluyen el cursor opaco ni una huella de continuidad que lo vincule; por tanto, las páginas sucesivas están ordenadas y completas según el contenido archivado, pero no se afirma verificación criptográfica del cursor.

`cobertura-entrante-43.csv`, `pares-entrantes-43.csv`, `saldo-entrante-43.json`, `consolidar_entrantes_43.py` y `verificar_entrantes_43.py` conservan y verifican el lote. Su ejecución es offline y no repite consultas.

## Lote local posterior a #249

El script `consolidar_post249.py` recompone la capa de salientes de #241 desde cuatro insumos versionados: `referencias-dirigidas.csv` (13), `adenda-12-pares-documentales.md` (12), `adenda-seis-origenes.md` (9) y `adenda-dos-origenes-finales.md` (4). Son 38 pares únicos. El cruce con los 58 pares de las 43 inclusiones da intersección exacta **0** y unión **96**. Solo aplica tres alias expresos del inventario de #241 (`W2038429440 → SRC-0001`, `W7250647378 → SRC-0002`, `W3135634956 → SRC-0003`); no deduplica por título.

La adjudicación de #249 tiene 19 registros. Ocho contienen decisión E1 de etapa 2 con fuente/localizador y no duplican una fila del piloto por ID OpenAlex o DOI exacto. Se formalizan como ocho filas nuevas con etapa 1 P y etapa 2 E1. El instrumento vigente admite E1 en etapa 2: main ya contiene 33 de esas filas, que pasan a 41 en el piloto propuesto. Las 73 I no cambian. Las otras 11 decisiones se preservan en `retenciones-7p-4i.csv` (7 P y 4 I propuestas), fuera del piloto y sin reclasificación.

`piloto-historico-318.csv` fija el piloto de main. `piloto-propuesto-326.csv` añade las ocho filas al final; su prefijo es byte por byte igual al archivo histórico. La tabla `formalizacion-8-e1.csv` enlaza cada decisión con DOI/ID, localizador, motivo y dictamen de etapa anterior. La propuesta de piloto no se escribió sobre el checkout de main.

`verificar_post249.py` reconstruye las 38 relaciones antiguas desde sus fuentes y confirma el cruce, el saldo 318→326, las 73 I conservadas, las 41 E1 de etapa 2 y los 7 P/4 I retenidos. Además reconstruye los pares exactos desde cada recibo localizado y cada fila de bibliografía, coteja origen y destino, y aplica solo los tres alias explícitos heredados de #241. Verifica 44 pares respaldados por recibo, 22 por bibliografía, 8 presentes en ambas capas y 58 en la unión. Sus negativos rechazan sustitución de ID/origen/destino y DOI, duplicación de E1, omisión de arista, solapamiento falso, arista duplicada, etiqueta histórica incorrecta y columna histórica ausente, además del cambio de propuestas retenidas.

La revisión corrigió dos campos de procedencia. `historicos-30.csv` contiene exactamente 30 claves en `openalex_id`; no usa `id_openalex`. Seis destinos se identifican como históricos por esas claves, no por título; 31 aristas se etiquetan hacia esos seis destinos. Los recibos de cita entregan el DOI de la obra citante; ese valor no se copia al destino citado. `destination_doi` se llena solo con DOI explícito asociado al ID citado en el piloto exacto o con una entrada bibliográfica exacta; queda vacío si esas fuentes no lo acreditan. Para W4200230695 → W2130485792 el DOI destino recuperado del registro exacto del piloto es `10.1007/978-3-540-25975-6_10`. El verificador contrasta cada DOI publicado con esos registros exactos y valida la etiqueta histórica por ID. Los controles negativos detectan DOI del origen sustituido como DOI destino, columna histórica ausente y etiqueta histórica incorrecta.

## Lote local posterior a #249

La rama local se rebasó después de integrar #249 (`98d86b54fd9ea936cbdb37fbde5b14e67faad0df`) en `d117a831bae1e5917a1c2f6238a41db7457834b7`. Incluye este expediente y el piloto propuesto de 326 filas con el prefijo histórico de 318 filas byte por byte; las 73 I se conservan. Las nuevas capturas entrantes no cambian el piloto ni adjudican sus resultados.

El siguiente PR de avance reúne las salientes, las ocho filas E1, las 43 consultas entrantes y su cruce exacto. Debe conservar el piloto histórico y ejecutar los comandos de reproducción/verificación indicados arriba desde un checkout limpio; no se fusiona sin revisión y autorización específicas.

La suma 38+58 cubre pares documentales, no lectura exhaustiva de 73 obras. En el corte 43, 27 tienen alguna traza y 16 no. Los 30 históricos de #241 ya tienen al menos una arista en el corte publicado; bajo esta conciliación, son 57/73 orígenes con traza y 16 sin traza local. Esto no completa bibliografías, no prueba rondas sin nuevas obras y no cierra E-05 ni fase 1.
