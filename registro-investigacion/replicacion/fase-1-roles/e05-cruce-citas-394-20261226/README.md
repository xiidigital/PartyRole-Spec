# Conciliación documental de citas — corte #394

Seguimiento [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Corte congelado: `b53d5588f8b1ff6db6f89f65f99cc2ea47156aa6` (#394). No hay consultas nuevas, cambios de selección ni resultados de proveedor adicionales. El expediente preserva metadatos, identificadores, referencias a evidencias ya archivadas y decisiones de conservación P; **no reproduce resúmenes, originales ni respuestas crudas**.

## Cruce de los dos conjuntos ya recuperados

- Salientes indexadas de [#363](https://github.com/xiidigital/PartyRole-Spec/pull/363): 1.300 apariciones, 1.241 W distintos; 28 de las 198 I históricas tenían lista localizada (26 no vacías, dos vacías); 170 no tienen campo localizado. El cruce original tenía 7 I y 23 P. En #394 tres de esas P ya son I (W2108234081/SRC-029, W2116046643, W4234309508/SRC-S-1069). Resultado: **10 I, 20 P y 1.211 sin enlace exacto**. Las 20 P se enlazan a orígenes con recibo entrante terminal en el censo 220, lo cual no prueba la completitud de sus listas salientes ni la elegibilidad de sus destinos.
- Entrantes de [#365](https://github.com/xiidigital/PartyRole-Spec/pull/365) y [#367](https://github.com/xiidigital/PartyRole-Spec/pull/367): 181 aristas, 173 W citantes distintos. Cuatro recibos fueron terminales; W2108234081 quedó parcial (100/1.361). Recruce en #394: **13 I, 3 E1, 1 A, 2 P y 154 sin enlace exacto**; las dos P provienen de W2108234081 parcial (W7150830168 y W7170086280).
- Son 1.414 filas por capa, no 1.414 obras nuevas o únicas globales: hay 16 W comunes, 1.398 W en la unión. Sin enlace exacto no equivale a ajeno, excluido o elegible.

El verificador cruza el W exacto en el inventario, clave histórica previamente conciliada y el piloto congelado. Las coincidencias del catálogo se limitan a identificadores en el prefijo de su nota y se presentan como traza documental, no como resolución automática; no se utiliza similitud de títulos. No se mezclan las listas impresas, los recibos entrantes de índice, el histórico de selección y las aristas incidentales.

## Disposición de 22 P

`lote-22-P.csv` congela las **20 P salientes y 2 P entrantes** pendientes de selección. Trece tienen huella de resumen en las adendas archivadas. Los dos frentes offline complementarios (11 + 11) cotejaron antecedentes de gestión, actas y materiales registrados; sus 22 disposiciones conservan P. `disposiciones-22.csv` registra identidad, localizadores, huellas, antecedente y fundamento sin copiar texto bibliográfico sustantivo. Los nombres abreviados de ledger y registros remiten a las capas de seguimiento consultadas en ese cotejo; no se afirma que todos sean nuevos objetos versionados en el corte congelado. Ningún dictamen se eleva a inclusión o exclusión. No repetir rutas terminadas ni lecturas ya efectuadas sin nueva evidencia exacta.

**Cero incorporaciones elegibles nuevas acreditadas en este expediente**, no cero elegibles en la ronda completa. El verificador reproduce el cruce y lote a partir de los archivos congelados exactos, comprueba las huellas y las dos disposiciones contra sus claves, pero no reejecuta el juicio conceptual ni reproduce resúmenes.

## Recibos y parada

El censo histórico 178/198 es inmutable. [#380](https://github.com/xiidigital/PartyRole-Spec/pull/380) atribuyó 182 terminales en el corte de 220 I, 38 sin terminal; en #394 hay 278 I globales, 58 I posteriores sin nuevo terminal acreditado. Resultado de conteo: **182/278 terminales, 96 sin terminal**. Este recuento no reconstruye un censo nuevo fila por fila ni reasigna recibos a versiones distintas. El censo individual actualizado se lleva en su expediente separado. El intento HTTP429 de W50216991 y los ocho objetivos no ejecutados de [#372](https://github.com/xiidigital/PartyRole-Spec/pull/372) no representan cero citas ni se reintentan aquí.

El [protocolo, L106](https://github.com/xiidigital/PartyRole-Spec/blob/b53d5588f8b1ff6db6f89f65f99cc2ea47156aa6/01-protocolo-investigacion/protocolo-investigacion.md#L106) requiere revisar referencias y citas entrantes para los textos elegibles y repetir hasta una ronda completa sin nuevas obras elegibles. La cobertura incompleta, listas no localizadas y candidatos pendientes **impiden acreditar esa parada**. Mantener #3 y #131 abiertos en este aspecto.

## Reproducción offline

Desde un checkout con los blobs históricos disponibles, ejecutar:

```sh
python3 /ruta/al/expediente/verificar.py
```

Por defecto lee `git show <corte>:<ruta>`. Alternativamente proporcionar una materialización exacta del repositorio en ese corte:

```sh
python3 /ruta/al/expediente/verificar.py --base /ruta/al/snapshot
python3 /ruta/al/expediente/verificar.py --base /ruta/al/snapshot --output /ruta/a/salidas
sha256sum -c SHA256SUMS
```

`manifest.json` enumera las once anclas (ruta relativa de repositorio, Git blob y SHA-256) y hashes de tres resultados. El programa regenera las dos tablas de cruce y lote, comprueba igualdad de bytes y valida huella, claves e invariantes de las 22 disposiciones de ambos frentes. Las entradas con frases históricas no se vuelcan a las salidas; solo se utilizan los campos de identidad, localizador y huella.
