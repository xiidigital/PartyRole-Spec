# E-05 · Citas propias de la I de OBAA++ W7124211771

[Por #440](https://github.com/xiidigital/PartyRole-Spec/pull/440) esta identidad se incluye parcialmente en etapa 2. La captura autenticada del 27-12-2026 UTC, sobre cuota gratuita comprobada, recuperó **8 referencias salientes indexadas** y un **recibo entrante propio terminal de cero** al corte 2026-12-12 (una página HTTP 200, total cero, cursor final nulo). Tres solicitudes incluida la cuota; coste de cuota gratuita 0,0001 USD, sin cargo adicional ni reintentos. Identificador de índice W7124211771, DOI del índice 10.65109/ahjm1476, título y año 2014; esos metadatos no autentican la edición de autor ni transfieren DOI a su manifestación.

En los ocho pares dirigidos, uno `W7124211771 → W2039048406` es exacto en [R6](https://github.com/xiidigital/PartyRole-Spec/blob/826783a76a406978c77278b7c9c72c1c0920b987/registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/pares-entrantes-43.csv#L830); no se recuenta. Los otros siete no aparecen en los 14 insumos de #439 ni sus 1.417 pares, sin inferir novedad global. Son referencias indexadas, no bibliografía impresa ni elegibilidad. El cero se refiere estrictamente a la consulta de citas con fecha de corte, no a inexistencia general de citas. Los [recibos sin datos de cuenta](recibos.jsonl) y [capturas seleccionadas](capturas.jsonl) permiten comprobar los hashes de custodia. Los cuerpos HTTP originales se representan mediante huella histórica; no se guardan credenciales ni URL autenticada. Datos del índice CC0, [documentación oficial](https://help.openalex.org/api/).

El #439 acreditó 285/302 recibos y 286/302 listas; después de #440, 303 I. Si se integra esta adenda, **286/303 entrantes y 287/303 salientes**. No cambia selección científica ni maestro de aristas. No es una ronda completa ni evidencia de saturación.

Reproducción offline desde la raíz de un checkout que contenga #439 y sus blobs fijados:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-obaapp-20261227/verificar.py --repo . --pruebas
```

Valida ambas capturas, recibos, dirección y ordinales, cero terminal y coincidencia histórica; dos controles negativos. Para cotejar copias locales de los 14 blobs usar `--historicos` y `--anterior` apuntando al expediente aprobado de #439. `capturar.py` conserva el procedimiento autenticado; **no volver a ejecutarlo en el repositorio** ni repetir esta captura. No consulta ni obtiene originales protegidos.
