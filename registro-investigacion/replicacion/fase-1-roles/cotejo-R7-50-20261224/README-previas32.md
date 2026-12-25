# E-05 · R7: cotejo de 32 referencias anteriores al delta

Base exacta de main: f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b. Se limita a 32 identidades ya registradas en #277 y conciliadas en #279; 34 aristas de origen en 11 páginas. No son nuevas identificaciones, inclusiones automáticas ni parte del saldo histórico 2.346. Los 32 singleton públicos por W exacta dieron HTTP 200 e identidad coincidente (W, DOI cuando existe, título, año y fecha anterior al corte 2026-12-12): 22 índices contiguos y 10 nulos, cuatro DOI ausentes conservados. Se preservan 32 P históricas, 0 E1/E2/I formales. El índice bruto queda fuera del expediente público; se registra paráfrasis propia, no descarga de resúmenes ni reproducciones protegidas. La licencia o versión declaradas por el índice no sustituyen cotejo de edición ni permiso efectivo.

## Procedencia y disjunción

Las 34 aristas se comprueban por W/DOI/año/título, posición, página y semilla contra los blobs públicos de #277 y las aristas y cruce globales de #279. El cruce conserva ausencia de coincidencia exacta anterior, no novedad universal. Verificar también las 97 prioridades anteriores distribuidas en los cuatro archivos de matriz #278, #280 y #281; se separan por W y DOI las 18 prioridades del delta que forman el otro subbloque contemporáneo, registradas por identificador exacto en el manifiesto. La consulta actual no añade citas, obras, búsquedas temáticas, Scopus ni decisiones al piloto; conservar CSV piloto y fuentes sin cambio.

## Gestiones, no decisiones

En las 32 referencias se intentaron ocho fichas: dos verificadas y seis inaccesibles por herramienta (HTTP no expuesto; no intentar de nuevo); las otras 24 fichas no se intentaron. Se intentaron directamente tres rutas PDF con licencia OA Creative Commons declarada y alcance conceptual: una copia editorial exacta CC BY 4.0 comprobada, W3203047360 con HTTP 403 sin entrega y W3108232653 con HTTP 200 que devolvió HTML, no PDF. Los dos últimos son **cierres administrativos del intento específico de texto**, no denegación universal o exclusión. No se suman fallos de ficha ni se reintentan rutas. El acumulado 119 (114 referencias + cinco issues) está documentado en #131 comentario [8051678819](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8051678819); 117 previo + 2 gestiones.

## Candidata I parcial comparativa, aún P formal

W3154360074 (Alessandro Piazza, 2021; DOI 10.3390/su13084363), §4.2.2 pp. 12–14 y §4.2.3 p. 14: el autor adapta la teoría de agencia compartida de Bratman para derivar principios de coordinación interdependiente en redes de gobernanza. Mediante deliberación entre participantes se distribuye la responsabilidad prospectiva colectiva sin estructura central delegante. Es un posible contraste RQ04/RQ06, no adjudicación. No atribuir a Piazza la teoría de Bratman, ni inferir identidad persistente, asignación tipificada, autoridad jurídica, mandato o implementación. El PDF exacto CC BY 4.0 se conserva fuera del expediente público; véase adenda separada con revisión independiente y reproducción. No se adjunta el original ni sus huellas privadas.

## Reproducción offline

Para verificar exclusivamente el subcorte sobre una réplica de archivos de base (sin la alta de la adenda), desde su raíz:
```sh
E=registro-investigacion/replicacion/fase-1-roles/cotejo-R7-50-20261224
python3 "$E/verificar-previas32.py" --expediente "$E" --repo . --self-test
```
El verificador combinado del expediente permite cotejar el subcorte desde el repositorio candidato con los CSV base exactos. Si se ubica el subbloque en otro directorio, cambiar únicamente `E`. Las dos ejecuciones literales sobre archivos de base extraídos byte a byte de main y los cuatro artefactos candidatos fueron idénticas y exitosas. El verificador usa blobs Git calculados de los datos locales, sin Git ni red, y comprueba las cifras, la separación de los dos cierres de texto y seis gestiones de ficha, 97+18 prioridades disjuntas, conservación de P y doce controles negativos. El resultado no demuestra permisos futuros, equivalencia de manifestaciones ni adjudicación científica.
