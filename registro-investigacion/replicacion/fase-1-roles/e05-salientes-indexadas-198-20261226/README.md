# Censo de salientes indexadas del corte de 198 inclusiones

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). No sustituye la bibliografía impresa ni los recibos propios de citas entrantes. El censo de 198 I se mantiene en el snapshot `26ddc1c0994ca30b9bcaedaebbaf01202df45b04`. Los estados se leen del corte fuente y no se trasladan a decisiones posteriores.

La [conciliación ampliada](README-full-intersection-v2.md) confirma 28 listas fuente explícitas (26 no vacías, dos vacías), 170 sin campo localizado, 1.300 apariciones y 1.241 W distintos. Los 30 enlaces exactos a la cohorte fija se desglosan en 7 I y 23 P. Los 1.211 W sin alias acreditado no se llaman ajenos, irrelevantes o elegibles. La [adenda documental](README-p23-local-audit.md) coteja 14 abstracts exactos ya archivados y corrige la interpretación temporal de 12 indicadores del inventario; no demuestra texto íntegro. El cotejo de la tesis SRC-029 posterior al corte se documenta en su expediente por separado.

## Reproducción

Ejecutar en copia de trabajo del snapshot fuente, con Python 3 y los objetos congelados disponibles:
```sh
python3 build.py --snapshot-dir RUTA_SNAPSHOT_26DD
python3 build_full_intersection.py --snapshot-dir RUTA_SNAPSHOT_26DD
python3 verify.py --snapshot-dir RUTA_SNAPSHOT_26DD
python3 build_full_intersection_v2.py --snapshot-dir RUTA_SNAPSHOT_26DD
python3 make_p23_priority.py --snapshot-dir RUTA_SNAPSHOT_26DD
python3 verify_full_intersection_v2.py --snapshot-dir RUTA_SNAPSHOT_26DD
python3 p23_local_abstract_audit.py --snapshot-dir RUTA_SNAPSHOT_26DD
python3 verify_p23_local_abstract_audit.py --snapshot-dir RUTA_SNAPSHOT_26DD
sha256sum -c SHA256SUMS
```

El manifiesto `inputs-sha256.json` restaura las 35 anclas del censo inicial; `inputs-sha256-v2.json` añade las anclas del cruce integral. `piloto-congelado-572.csv` conserva el blob exacto ya versionado y `pilot-frozen-568-derived.csv` muestra el recorte reproducible de las cuatro filas externas; no son pilotos nuevos. Las dos capas de cruce se conservan por trazabilidad; la ampliada v2 resuelve la limitación de la primera. El verificador de la adenda coteja los JSON y sus punteros. No se vuelven a publicar las respuestas crudas ni textos completos.

Reproducción comprobada con las 35 anclas exactas de 26dd, el piloto congelado y los objetos de la adenda de abstracts: se regeneraron las tablas y se comprobaron todas las huellas y los controles negativos.

Las claves de las tablas y códigos de estado (EXPLICIT_NONEMPTY_LIST, UNMATCHED_NO_EXACT_ALIAS, entre otros) son identificadores técnicos estables de los verificadores. Los títulos y frases literales se conservan en su idioma original; notas, valoraciones, límites, mensajes interpretativos y fundamentos del cruce se redactan en español.
