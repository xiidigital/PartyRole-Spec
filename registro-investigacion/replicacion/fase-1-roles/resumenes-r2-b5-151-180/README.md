# R2 B5: ordinales 151–180

Paquete autónomo para #131 que documenta este tramo consecutivo sin modificar exportaciones, protocolo ni decisiones formales.

## Corte y duplicación

- Fuente: #184, head `465404299015010c2c24b6c63ab327fb311614a5`, base `525fe2c770ea42ffb46386883edc3d9c81fa900b`.
- CSV: `registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-04.csv`, blob Git `b31df62a4bf27acb0f64be1fcd2a60465ff2d73b`; se extrajeron solo las filas canónicas 151–180.
- 30 filas; 30 decisiones de etapa 1 `P` preservadas; cero inclusiones formales decididas.
- Comparación por OpenAlex ID y DOI normalizado frente a B1 y #193–#197: 180 filas previas, cero coincidencias exactas. `prior-sources.json` y `prior-keys.jsonl` permiten repetir el cruce.

## Cotejo de contenido

Se consultaron abstracts, fichas o pasajes públicos para ordinales 154, 155, 156, 165, 170, 171 y 178. Para 155 se cotejaron solo las secciones 1–2 del texto de IJCAI enlazado desde el registro oficial; no es lectura completa. Los otros 23 quedan como metadatos únicamente. Los niveles, versiones, localizadores, observaciones y límites están en `records.jsonl`; un resumen no se convierte en texto completo.

Para la posible identidad 150/178, la URL PDF de 150 contiene el mismo DOI de capítulo explícito que la fila 178; el índice Springer coincide en título, autores y páginas. El cruce automático solo compara los campos OpenAlex ID y DOI normalizado: no extrae DOI de `source_url`, ni compara títulos, autores o páginas. Por ello el cruce de claves no detecta ese vínculo. Un control negativo acotado copia la clave previa 150, añade a esa copia el DOI extraído de su URL y comprueba que el cruce señale solo 178; no altera claves ni filas originales. Esto apoya identidad bibliográfica del capítulo, no igualdad binaria/versional ni transferencia de evidencia. Se conservan ambas filas y decisiones.

```mermaid
flowchart LR
  A[#184 CSV 151–180] --> B[30 filas con procedencia]
  B --> C[7 con abstract, ficha o pasaje consultado]
  B --> D[23 solo metadatos]
  C --> E[P preservado; inclusión formal no decidida]
  D --> E
  F[Ordinal 150] -. DOI en URL Springer .-> G[Ordinal 178]
  G --> H[Relación de obra probable; versión/binario sin conciliar]
  H --> E
```

## Reproducir

Desde la raíz del clon:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b5-151-180/verify_package.py
cd registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b5-151-180
sha256sum -c SHA256SUMS
```

El verificador valida intervalo, número de filas, preservación de decisiones, duplicados internos y cruce de identidades exactas. No descarga fuentes ni consulta APIs.

