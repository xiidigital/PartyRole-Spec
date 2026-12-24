# Cobertura de recibos y salientes: corrección consolidada

La conciliación anterior de 22 filas atribuyó cinco recibos históricos al bloque #246. Esa atribución fue incorrecta. `auditar.py` selecciona ahora las seis altas exactas de #246 —W2272042402, W2740307432, W4405775388, W4390048845, W4415421906 y W4405931524— y las 16 I de #248. Las seis altas #246 no tienen recibo propio en R1–R5. Las cinco obras W4311858218, W4385073874, W4387492937, W4400020954 y W4405376743 pertenecen al corte histórico de 30, no son altas nuevas.

La regeneración actualiza `cotejo-22-recibos-y-salientes.csv` y `../consolidado-cierre-e05-20261222/matriz-22-corregida.csv` con el mismo esquema y contenido. Comprueba el generador y la identidad de las 22 filas con el verificador del paquete hermano; no vuelve a clasificar citas ni decide inclusión.

La lectura completa y reproducción están en [`consolidado-cierre-e05-20261222`](../consolidado-cierre-e05-20261222/README.md). La conciliación exacta de los 35 pares incidentales de #244 y el saldo 30/73 están documentados en [#131, comentario 7968034817](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7968034817). `W2998269553` queda fuera de I. No hubo llamadas externas.
