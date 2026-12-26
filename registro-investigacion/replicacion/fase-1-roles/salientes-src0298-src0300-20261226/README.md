# Citas salientes de SRC-0298 y SRC-0300

Este expediente contiene la extracción de las 34 entradas numeradas de cada uno de los dos PDF CC BY ya versionados en `main` `3216065e3304241f4d1c43ae3d82985fe0a4ccc7`. Los PDF no se copian aquí: el paquete se refiere a sus rutas originales `ref/pub/SRC-0298_toyoshima-jansen-malfunctioning-artifacts.pdf` y `ref/pub/SRC-0300_sartor-francesconi-wyner-legal-rule-ontologies.pdf` y a sus SHA-256 fijados abajo.

Cada fila conserva el texto completo citado, ordinal y página física PDF. El par de bibliografía es dirigido desde el origen al destino citado; no prueba que la obra se mencione en el cuerpo, no convierte un destino en candidato elegible y no cambia una decisión E-05. Si una cita carece de DOI se preserva título y datos bibliográficos; no se inventa W. La ref. 11 de SRC-0298 conserva su incertidumbre de “forthcoming”.

Resultado reproducible: 68 apariciones, 34+34; 68 pares bibliográficos dirigidos. Se preservan por separado SRC-0298:8 y SRC-0300:19, que aparentemente citan la misma obra UFO 2022; 67 destinos es subtotal provisional, sin fusionar ediciones automáticamente. El cruce exacto de DOI contra catálogo y pares salientes previos no da coincidencias. No se toca ningún maestro/archivo compartido ni registros de selección.

## Reproducción y verificación

```sh
python3 extraer.py
python3 verificar.py
sha256sum -c SHA256SUMS
```

`extraer.py` reconstruye `referencias.csv` leyendo los dos archivos desde `ref/pub/`; `verificar.py` exige 34 entradas por fuente, 68 locators únicos y el par común conservado, y rechaza negativos sintéticos de omisión y duplicación.

SHA-256 de los originales en main:

- SRC-0298: `6bd8dadda297052dae70d84149a81578f4bfd87b6cef3142aef4aab9be358a03`
- SRC-0300: `3bc3124a5b39562038dccf0dd6aa5adc444366d8b9251897e41998884148a23a`

No se copia ningún original al PR.
