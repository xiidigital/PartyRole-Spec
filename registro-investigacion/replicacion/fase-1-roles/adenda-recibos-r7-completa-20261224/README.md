# E-05 · R7: finalización de recibo parcial y cuatro recibos propios
Corte 2026-12-12, autorización expresa histórica del 24-XII-2026. Base de preparación ebf31eebc0e4631a877f4edbe464ae4749956e61; base posterior a #278 524f6a54e6bac5149664808f49d2f5d6e33eb23a. No se cambia piloto, fuentes, selección, protocolo, denominador ni se declara cierre de fase. El saldo oficial anterior sigue intacto: 118 I, 555 decisiones definitivas de 2346, 1791 pendientes.

## Recibos
W2514588022: nueva serie desde cursor inicial, 15 páginas HTTP200 (14×100 +40), total estable 1440, sin duplicados, terminal sin cursor. Los 100 primeros son exactamente los 100 ya registrados como parcial en el [corte anterior](../ronda-entrantes-dirigida-40W-20261224/README.md), mismo orden W/DOI y SHA canónica; no se modifica su snapshot histórico. 1340 pares añadidos. Cuatro I posteriores de #276, W4397028772/W7111828212/W7134024130/W7160988562, 6/1/3/10 pares, cuatro páginas terminales, 20 pares adicionales. 19 peticiones bibliográficas físicas a coste gratuito USD0.0019, más verificación de activación/presupuesto por separado (no petición bibliográfica). Cursores siguientes sólo en memoria, continuidad procedimental, no persistencia ni prueba criptográfica de cursor. Sin nuevas consultas en la construcción local.

## Balance
1460 pares capturados; 1360 aristas delta sin doble contar los 100 previos; 1920 pares R7 únicos y 1897 W distintos, 1685 DOI no vacíos únicos, 212 sin DOI. La [conciliación histórica independiente](cruce-candidatos-R7.json) documenta 39 W con coincidencia exacta y 1858 provisionales sin match exacto (no admisibilidad ni novedad global definitiva). No sumar al denominador. De 118 I, 73 recibos propios previos +39 terminales #277 +5 terminales de este bloque =117 por W, 116 inequívocos por edición; ECGI sólo resolvió otra edición, sin recibo propio; W2056265290 conserva discrepancia DOI.

## Reproducción offline
Desde la raíz del checkout candidato:
```sh
D=registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224
python "$D/verificar.py" --expediente "$D" --repo . --self-test
python "$D/verificar.py" --expediente "$D" --repo . --self-test
```
Las 19 páginas saneadas conservan bytes y huellas originales; dos esquemas de captura explicitados en manifiesto. Las tablas de aristas delta/global R7 usan índices W, DOI y origen de página, no textos protegidos, ruta privada ni credenciales. Verificador exige blobs exactos del piloto/fuentes, siete tablas previas #277, hash de archivo/canónico, alcance, total, secuencia, terminal, comparación exacta de primera página previa, no duplicación y ocho negativos (incluida mutación base). El cruce histórico usa evidencia archivada de la reconciliación independiente; el verificador coteja los recuentos y aristas delta, sin repetir lectura íntegra de los instrumentos históricos. No ejecutar una nueva consulta para reproducir el paquete.
