# Ronda dirigida de 40 W y resolución exacta ECGI

Ronda dirigida E-05 #131/#76 (corte 2026-12-12, autorización expresa 24-XII-2026): de 40 W, 39 recibos terminales (7 ceros reales), 1 parcial W2514588022 con 100/1440 y 1340 no recuperadas. Resolución ECGI SRC-003 discordante: capítulo Cambridge 2019 como DOI primario; cero recibos exactos de esa edición, no cero citas. 560 pares, 538 W, 470 DOI únicos, 68 sin DOI; 39 coincidencias exactas y 499 sin coincidencia exacta provisional tras cruce archivado, no nuevos globales definitivos. 43 solicitudes físicas, incluidas dos recapturas exactas por fallo de custodia local y una resolución DOI; no duplicar pares. De 118 I históricas: 73 recibos previos + 39 terminales por W = 112; 111 inequívocos por edición (W2056265290 discrepante), 6 sin recibo propio terminal W (4 altas posteriores sin consultar, 1 parcial, 1 ECGI) y 7 sin propio inequívoco por edición. 555 decisiones definitivas/2346, 1791 pendientes, 118 I; sin cambio de piloto, fuentes o denominador. No adjudicar candidatos, no cerrar Fase 1 ni iniciar ampliación. La continuación de cursor requiere autorización y acceso legítimo.

## Evidencia y límites

- Base congelada de la ronda: 27b37ab32d269bfdc94c7babc831d74b696d0d12. Base de esta adenda: 11cb3914a394ad66d6d3a86824cf91d189ee451a tras #276. Las cuatro altas posteriores SRC-0223–0226 no se consultaron. Separar cobertura histórica y nueva campaña.
- `raw/G1`: ocho envelopes originales de página simple `page=1`; `raw/G2`, `raw/G3`, `raw/G4`, `raw/G5`: primeras páginas `cursor=*`. G1 y G3 mantienen exactamente envelope/proyección original, G2 conserva archivo canónico con LF; G4 se reconstruyó sin modificación del gzip archivado y G5 conservó texto canónico concatenado. Cada SHA canónica y huella de archivo fijada en manifiesto. No se persisten cursores opacos ni secretos. `has_more` es indicador, no cursor. Una página parcial no es recibo propio terminal.
- G2 W2056265290: primera HTTP200, total=1, fallo local antes de custodia raw/hash/coste; una repetición autorizada íntegra, no dos recibos. DOI archivado 10.3724/sp.j.1001.2009.00041 vs editorial 10.3724/sp.j.1001.2009.03334, no equivalencia VOR. G4 W2010855491: captura inicial truncada localmente; repetición exacta autorizada, hash y total iguales. No otros reintentos ni paginación. Se contabilizan 43 peticiones físicas; no inferir coste de G3 ni de la primera G2 sin header capturado.
- `resolucion-ECGI.json` conserva respuesta saneada y hash; sólo location submittedVersion del DOI 2018, DOI primario y año del capítulo Cambridge 2019. No se ejecutó consulta de citas de ese W ni alternativa. No es cero real.
- [Cruce global](cruce-global.json): tablas de 560 pares y 538 W, 15 partes verificadas; referencias de transporte convertidas a rutas relativas raw, SHA de nota original y archivo saneado separadas. 39 coincidencias exactas provienen de la conciliación independiente con las 2346 identidades canónicas (377+1969), piloto y fuentes, 907 y R6, y aristas R1–R6 archivadas; 499 sin coincidencia exacta provisional, incompletitud de alias reconocida. No se afirma nueva obra elegible. Un título nulo preservado. No se fusionan títulos similares. Verificador comprueba las tablas contra las 40 páginas, identidad W/DOI y trazabilidad de hits ya registrados, no repite lectura de cada histórico ni consulta proveedores.

## Reproducción offline

Desde la raíz del checkout candidato, con piloto y fuentes de la base intactos:

```sh
D=registro-investigacion/replicacion/fase-1-roles/ronda-entrantes-dirigida-40W-20261224
python "$D/verificar.py" --expediente "$D" --repo . --self-test
python "$D/verificar.py" --expediente "$D" --repo . --self-test
```

El verificador es de solo lectura, biblioteca estándar Python; 40 hashes canónicos individuales, 560 pares y 538 W, 15 tablas, diez negativos. `resultado-verificacion.json` conserva ejecución. No se ejecuta ninguna consulta, ni cambia el registro de selección.

## Alcance y proyección de evidencia

Alcance-autorizado.json fija las 40 W y 74 claves históricas (73 I) mediante huella independiente. El verificador calcula recibos W y edición inequívoca desde las claves, terminales y discrepancia DOI; comprueba siete ceros reales y la respuesta DOI, año, tipo y ubicación de ECGI. G1 conserva W/DOI/título/año/nombres; G2 ID/nombre/posición de autor; G3 ID/nombre. G4/G5 conservan el campo bibliográfico authorships original con afiliaciones institucionales, identificadores públicos y demás campos bibliográficos. La evidencia original y sus SHA no se alteran. Las tablas derivadas minimizadas conservan sólo W, DOI, título, año, procedencia y cruce, sin afiliaciones ni direcciones; tienen sus propias huellas, no son los bytes originales. No se incorporan secretos ni cursores opacos.
