# Conciliación E-05: recibos, citas y adjudicación local

Paquete derivado de artefactos ya versionados. Base exacta `8143925a40c3157b96a46313f1eb6dd7de0d78a2`; conserva el bloque `dd482dd49bd0cccf537418b80891956ba22f4c37` y reutiliza `27ed3efc06e51a06726cc9e882ba6aeababb1c45`. No hubo llamadas a proveedores, nuevas búsquedas ni rondas de citas.

## Recibos propios y universo de 73 I

El piloto de la base contiene 318 filas y 73 I. La conciliación exacta publicada en [#131, comentario 7968034817](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7968034817) deja 30 identidades históricas con recibo propio íntegro y 43 sin recibo propio. `historicos-30-recibo-propio.csv` preserva la lista de 30; `43-sin-recibo-propio.csv` enumera el complemento sin interpretar falta de recibo como cero citas globales.

Las 43 se separan por procedencia: 21 I de #244, seis altas efectivas de #246 y 16 de #248. Las seis de #246 son W2272042402, W2740307432, W4405775388, W4390048845, W4415421906 y W4405931524. `matriz-22-corregida.csv` conserva esas seis y las 16 de #248. Las cinco identidades W4311858218, W4385073874, W4387492937, W4400020954 y W4405376743 pertenecen al conjunto histórico de 30 y no se vuelven a sumar como altas.

`aristas-incidentes-35.csv` contiene los 35 pares exactos dirigidos de las 21 I de #244 (R4: 21, R2: 11, R5: 3), con semilla, página y ordinal. Son apariciones incidentales en recibos de otras semillas, no recibos propios. `incidencias-incidentales-22.csv` resume las apariciones incidentales existentes para el conjunto correcto de seis #246 + 16 #248; el total es siete en seis identidades. No se suman como entradas nuevas.

De las 43 sin recibo propio, 32 tienen ID OpenAlex exacto ya versionado; 11 conservan una clave DOI/proveedor sin ID OpenAlex verificado. El mínimo por fila para completar el cotejo sería 43 solicitudes `cites` y, para las 11 claves DOI, 11 resoluciones de identidad previas: 54 solicitudes si se resuelve una por registro. No se ejecutó ninguna.

## Dossier local de 19 filas

`adjudicacion-19.csv` incorpora el cotejo ya documentado de ocho exclusiones E1 de etapa 2, siete P conservadas y cuatro I que siguen como propuestas retenidas. Las ocho E1 tienen localizador y motivo específico en el registro fuente; ninguna se decidió por ausencia de acceso. Las cuatro I no se formalizan: 0704 conserva el impedimento de huella tras el 403, 0774 y 0779 tienen solo pasajes puntuales sin huella de binario, y 0894 carece de fecha exacta de publicación. SRC-029/W2108234081 permanece P con resumen reportado y texto pendiente. Trubina y Witt quedan como notas de procedencia histórica, no como decisiones nuevas.

## Cruce 364

El directorio hermano `cruce-historicos-364-20261222/` conserva el cotejo reproducible por ID/DOI con la base 814392. Son 364 registros de #193–197, #199 y #200, sin duplicados internos. La intersección con el piloto actual es 30 por ID OpenAlex exacto y cero adicionales por DOI; con el bloque de #247, una coincidencia (SRC-029/W2108234081, P). Los candidatos no sustituyen decisiones y no amplían el corpus.

## Límites y reproducción

W2998269553 es una semilla/comparador contextual y no forma parte de I ni de los recibos propios. Las relaciones dirigidas y la falta de coincidencia se limitan a los archivos R1–R5 y salientes versionados; no describen el universo bibliográfico completo ni demuestran saturación. El piloto histórico de 318 filas se conserva byte por byte.

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/consolidado-cierre-e05-20261222/verificar.py
python3 -B registro-investigacion/replicacion/fase-1-roles/cruce-historicos-364-20261222/verificar.py
(cd registro-investigacion/replicacion/fase-1-roles/consolidado-cierre-e05-20261222 && sha256sum -c SHA256SUMS)
```
