# Auditoría documental de rutas OTRA (126 combinaciones / 122 claves)

Corte fijo de fase 1, estado maestro no modificado. Clasificación logística de rutas en la auditoría de 1552 pendientes: filtro tipo `OTRA`, 126 combinaciones y 122 claves. Se contrastaron 16 archivos raw autorizados por huella y puntero exacto; las rutas literales se sustituyeron por dominio y SHA-256 (las referencias Git se presentan como anclas internas). No hay originales ni identificadores privados en este paquete.

## Resultado de la cola estricta
- **W2538601868:** un GET exacto institucional, HTTP 403 sin original. Cierre de esa ruta, no reintentar, P conservada.
- **W3006834538:** un GET exacto institucional, HTTP 200, tesis íntegra privada de 189 páginas, SHA-256 y tamaño registrados. I parcial conceptual ratificada y **no integrada**; la evidencia científica y la actualización eventual de maestro pertenecen a otra adenda. El capítulo relacionado W1666452064 no se fusiona ni se transfiere entre ediciones.
- **SRC-S-0687:** original previo y lectura P documentados; no repetir.
- **W2522026380:** original reciente, P por reserva de manifestación relacionada con W1564001577; no doble inclusión ni D automática.

La marca OA y la etiqueta de versión o licencia de los metadatos no garantizan acceso actual, derecho de redistribuir ni VOR. Las 97 rutas con licencia vacía no autorizan inferir permiso de lectura/republicación. En otras categorías se mantienen las reservas y los cierres, sin nueva gestión. No se reproducen contenidos de los originales.

## Archivos
- `rutas-126.csv`: una fila por combinación, huellas, anclas y antecedentes saneados, estado documental y propuesta científica separadas.
- `recibos-2.json`: recibos saneados de las dos gestiones, con SHA de la ruta y del recibo privado, HTTP, tiempos y evidencia de la copia sin incluirla.
- `manifest.json`: recuentos reconciliados y huellas.
- `verificar.py`: verificación reproducible offline del expediente y controles de privacidad, sin dependencias externas.
- `preparar.py`: script de proyección desde el ledger privado (no incluido).
- `SHA256SUMS`: huellas del paquete.

Ejecutar `python verificar.py` en el directorio extraído. No integra, no publica ni consulta red. La verificación comprueba estructura/huellas de esta proyección; no sustituye la auditoría de los raw ni la revisión científica de originales.
