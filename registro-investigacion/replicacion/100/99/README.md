# Réplica del control SKOS para #99

Este paquete conserva el instrumento y las corridas de #99. Es una simulación finita de reglas SKOS citadas en la ficha local, no un razonador completo ni una lectura nueva de la Recomendación. La fuente primaria exacta no está guardada localmente; la procedencia disponible está en [`perfiles.md`, “Evidencia directa” y “Prueba manual”](../../../../02-bibliografia/perfiles.md#evidencia-directa). El ensayo no consultó red ni descargas.

## Base de captura

- Repositorio/branch: `xiidigital/PartyRole-Spec`, `work`.
- HEAD al iniciar la corrida: `bd806c2d613c9d2fbe4c9cf3537d58d534f62fb4`.
- Plataforma observada: Linux `6.18.64 x86_64`.
- Intérprete: Python `3.12.14`; solo biblioteca estándar, sin paquetes externos.
- Reglas y fixtures: literales contenidos en [`control.py`](control.py), mismos que el bloque `python` de [`borrador-pr10-reclamo-99.md`](../../../../02-bibliografia/borrador-pr10-reclamo-99.md#instrumento-efímero). Las cinco pruebas incluyen un par de relaciones exactas en cadena, dos relaciones close separadas, broad/narrow inversas, conceptos con etiquetas iguales sin mapeo, y dos asignaciones distintas que apuntan a conceptos vinculados.
- Fuente de las reglas utilizadas: resumen previamente cotejado de SKOS Reference 2009, §§5, 10, S41–S46, en [SRC-0074](../../../../02-bibliografia/perfiles.md#evidencia-directa). La ficha local indica que `exactMatch` es simétrica, transitiva y subpropiedad de `closeMatch`; no atribuye transitividad a `closeMatch`; anota `broadMatch`/`narrowMatch` como inversas y `relatedMatch` como simétrica. No se incorporaron axiomas adicionales.

## Corridas conservadas

Las salidas y errores originales no se sobrescriben. Las primeras tres corridas fallaron por problemas del propio control de prueba, corregidos antes del resultado final:

| Corrida | Código exacto | Código de salida | Resultado registrado |
|---|---|---:|---|
| 01 | [`run-01-control.py`](run-01-control.py), SHA-256 `580b8d289e784101b1d5173464d3f44d898612d54478a0aefb0b5b4598340818` | 1 | [`stdout`](run-01-stdout.txt) vacío; [`stderr`](run-01-stderr.txt) muestra el fallo al contar pares exactos. La transposición de predicado en el triple inferido no coincidía con la forma `(sujeto, predicado, objeto)`. |
| 02 | [`run-02-control.py`](run-02-control.py), SHA-256 `9bb9c6527196de46236b44d19e4749b848b2e510ddc986566df8f30e75d0f1bf` | 1 | Misma estructura de triple incorrecta; [`stderr`](run-02-stderr.txt) registra que el cierre no alcanzó los nueve pares esperados. |
| 03 | [`run-03-control.py`](run-03-control.py), SHA-256 `f8f520307fff1293b3d76b8236f4adec5574dc0342c25516c49b1078a520d563` | 1 | La inferencia de triples ya estaba corregida y los dos primeros casos pasaron; [`stdout`](run-03-stdout.txt) y [`stderr`](run-03-stderr.txt) muestran una discrepancia solo en el formato esperado de la salida broad/narrow. |
| 04, réplica final | [`control.py`](control.py), SHA-256 `d5eb9c62eaee13585e26163abea1bd9da01c8c7036c13308c9ecec846f52cd44` | 0 | Cinco casos pasan; [stdout completo](run-04-stdout.txt), [stderr vacío](run-04-stderr.txt), [exit code](run-04-exit-code.txt). Cada caso reporta valor esperado y observado. |

Los scripts archivados `run-01` a `run-03` son las entradas exactas que produjeron las corridas fallidas. La entrada final está duplicada de modo verificable en el bloque fenced del borrador y en `control.py`.

## Comando de reproducción

Desde la raíz del repositorio, ejecutar la versión final:

```sh
python3 registro-investigacion/replicacion/99/control.py > registro-investigacion/replicacion/99/run-04-stdout.txt 2> registro-investigacion/replicacion/99/run-04-stderr.txt; rc=$?; printf '%s\n' "$rc" > registro-investigacion/replicacion/99/run-04-exit-code.txt; exit "$rc"
```

La captura `run-04` incluida corresponde a ese comando. Para que las cuatro corridas históricas permanezcan intactas, una nueva ejecución debe usar nombres nuevos y anotarse como otra réplica; no reemplazar archivos existentes.

## Interpretación y límites

En el fixture de exactitud hay dos pares declarados entre R, S y T. El cierre acotado calcula nueve pares dirigidos en total: siete derivados, incluidos R/R, S/S y T/T dentro del componente conectado por la combinación de simetría y transitividad. Eso no convierte los tres recursos en una misma URI ni enlaza las asignaciones A1 y A2. En el control close, la regla implementada no deriva la relación entre los extremos; esa falta de derivación no se presenta como falsedad en un mundo abierto. La cadena broad produce la inversa narrow, no equivalencia exacta.

La corrida implementa solo las reglas resumidas en la ficha local; no prueba consistencia global, axiomas no citados, imports, aplicación del cierre a otro grafo, equivalencia de clases/propiedades ni identidad de objetos. Para cambiar atribuciones de la norma hace falta disponer del texto primario exacto y verificar sus pasajes antes de actualizar el registro canónico.
