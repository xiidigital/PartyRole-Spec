# E-05 · Apéndice de criba titular SRC-0411

Este apéndice complementa el cruce general ya existente (5757 + 52). No crea un segundo registro de pares: localiza las 52 identidades asociadas a SRC-0411 en su proyección exacta (19 referencias salientes y 33 citantes entrantes), y aporta la prioridad titular y una cola de consulta estricta, **sin ejecutar consultas**. No se incorpora ninguna al universo histórico de 2346 ni se asigna decisión E-05.

- 33 citantes: 14 DIRECTA, 11 POSIBLE, 6 RESERVA y 2 AJENO_PROVISIONAL. Clasificaciones logísticas; no son exclusiones ni inclusiones.
- De las 14 directas, nueve tenían evidencia potencialmente nueva; se retienen ocho candidatas estrictas anteriores a 2026 con W, DOI top-level y título exactos. Una queda en reserva sin DOI. Tres gestiones anteriores tienen barrera HTTP documentada, no reintentar. Dos identidades del saldo histórico ya se resolvieron (D e I); no transferir mérito ni recibos.
- No solapamiento W/DOI/título de las nueve directas candidatas en los recibos de las seis fuentes anteriores, ni W/DOI con cola63. El DOI top-level no demuestra edición editorial, licencia ni identidad de bytes.
- No se publica ningún título, resumen, URL de acceso ni original privado. Se conservan SHA-256 de título literal recibido en las 33 entradas y anclas exactas por orden de respuesta; las 19 referencias sin título en esta respuesta no reciben criba titular nueva. No contar menciones o pares como decisiones.

## Reproducción

El verificador independiente recibe los archivos exactos conservados por el expediente principal; no están duplicados aquí. Ejecútese:

    python verificar.py --proyeccion /ruta/proyeccion.json --adenda /ruta/adenda/identidades.csv --seis-identidades /ruta/salida/identidades.csv --queue63 /ruta/queue63.csv

Comprueba hashes de los insumos, direcciones, ordinales, 52 identidades, clasificación y cola8 disjunta. Para revisión autorizada de metadatos privados exactos, añadir las opciones --raw-entrantes, --raw-salientes y --seis-raw-dir (las dos primeras apuntan a las respuestas SRC0411, la última al directorio privado de las seis fuentes). Se verifica el hash de los títulos sin mostrar los textos ni copiar los originales al paquete. El control muestra claramente si se efectuó el segundo nivel privado. Los hashes de todos los insumos del cruce histórico y de la cola constan en manifest.json; la ausencia de coincidencia es relativa a esos insumos, no universal.
