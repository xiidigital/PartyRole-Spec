# E-05 · Censo individual de recibos terminales de las 278 I · corte #394

**Seguimiento:** [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3), [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Corte congelado [#394, merge b53d558](https://github.com/xiidigital/PartyRole-Spec/commit/b53d5588f8b1ff6db6f89f65f99cc2ea47156aa6), revisión de cabeza exacta 5cb57d4. No cambia piloto ni catálogo, no incorpora resultados de una nueva ronda, ni se atribuyen nuevas decisiones científicas, original o recibo.

## Conciliación literal

El piloto de ese corte contiene 855 filas de datos y 278 inclusiones de etapa 2. Al enlazar por identidad literal con las 220 filas del [censo previo #380](../e05-censo-recibos-220-20261226/README.md), se preservan los 182 recibos terminales allí acreditados y sus 38 filas sin terminal. Las 58 I restantes proceden de las adendas posteriores:

| PR | I nuevas sin terminal acreditado en el índice |
|---|---:|
| #382 | 1 |
| #383 | 2 |
| #384 | 9 |
| #385 | 5 |
| #387 | 4 |
| #388 | 14 |
| #389 | 9 |
| #390 | 7 |
| #391 | 2 |
| #393 | 1 |
| #394 | 4 |
| Total | 58 |

Resultado al corte: **182/278** terminales y **96 sin terminal acreditado**. Las 182 terminales se componen de las 178 históricas de 198 inclusiones y cuatro del delta registrado en #380. No se reescribe el censo histórico **178/198** ni se usa como denominador de las 278 I actuales de #394. La consulta de citas entrantes se refiere al corte declarado de publicación del índice, no a las bibliografías impresas completas.

Las 278 identidades, los ordinales (cabecera como registro 1) y los estados están en [censo-278.csv](censo-278.csv). [sin-terminal-96.csv](sin-terminal-96.csv) enumera literalmente las 96, incluidas las 38 históricas y las 58 nuevas. Cada alta posterior se enlaza a su adenda y ordinal; los alias W de claves SRC se anclan a la identidad documentada en el dictamen. El W controlado identifica el objeto del índice que sería consultable, no garantiza identidad editorial de todas las manifestaciones. No se atribuyen las citas de un libro a un capítulo, las de un artículo a una tesis ni las de una manifestación relacionada a la edición no comprobada.

## Cola técnica y reservas

| Clase de gestión a ese corte | Cantidad |
|---|---:|
| W propio controlado, sin recibo terminal acreditado ni antecedente parcial, 429 o desconocido registrado en la conciliación | 71 |
| Sin W propio inequívoco (11 sin recibo del censo anterior y 3 sin W exacto de delta) | 14 |
| No ejecutada después de 429 | 8 |
| HTTP 429 | 1 |
| Parcial | 1 |
| Intento antiguo de estado desconocido | 1 |
| Total sin terminal | 96 |

[Cola de 71](cola-w-condicional-71.csv) y [25 reservas](reservas-25.csv) son disjuntas y su unión reproduce las 96. La cola es **condicional**; no es garantía de acceso, instrucción de reintento, ni límite absoluto de citas. Las reservas conservan los límites previos de identidad, parcialidad, intento desconocido y límite de peticiones. La página parcial no se convierte en terminal ni se completa por inferencia. Un W ausente no se interpreta como cero.

El [rastreo suplementario de 58 W](rastreo-indiciario-58.csv) documenta una búsqueda de referencia en GitHub de solo lectura, hasta 20 resultados por W, no una consulta de OpenAlex. Las rutas encontradas permiten reconocer menciones incidentales, cruces bibliográficos, dictámenes, recibos de ruta documental y series propias de otras semillas; no acreditan una nueva respuesta entrante propia. El rastreo es una observación acotada, no un inventario exhaustivo de archivos o una prueba de inexistencia. Su pertenencia literal a las 58 claves se comprueba, pero no se reproduce la búsqueda dinámica en el verificador. No se contabilizan como recibos los PDF, las referencias bibliográficas ni los resultados incidentales de otras consultas.

## Fuentes y reproducción

[manifest.json](manifest.json) fija 16 blobs versionados del merge #394: piloto, catálogo, censo220, inventario, semántica y 11 adendas de inclusiones posteriores. Se verificó cada blob contra el commit de GitHub de solo lectura y se fijaron tamaño, SHA-256 y git blob. No se incluyen originales privados, texto de resúmenes, credenciales ni rutas privadas; no se incorporan respuestas nuevas. La pertenencia y los conteos se pueden verificar sin acceso externo desde una copia local que contenga el commit congelado:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-censo-recibos-278-20261226/verificar.py --repo . --self-test
```

El verificador usa `git show <commit>:<ruta>` de objetos locales. Alternativamente, con un árbol de archivos ya materializado de ese commit, `--repo <raíz> --worktree` lee las rutas y verifica los mismos hashes. No ejecuta una descarga ni consulta; falla si falta un blob. Comprueba los 16 insumos, pertenencia literal y ordinal de las 278 I, traslado exacto del censo220, delta de 58 por adenda, 182 W terminales distintos, alias, DOI históricos, inexistencia de solapamiento literal de W terminal con las pendientes y particiones de las listas. Rechaza alteraciones de identidad, estado, W, procedencia y mezcla de una reserva en la cola. La ausencia de solapamiento en este conjunto no permite concluir inexistencia absoluta de recibo fuera del corte. El archivo [verificacion.json](verificacion.json) registra la ejecución sobre los 16 blobs materializados exactos, con controles negativos.

**Alcance:** el corte #394 sigue congelado. Si una ronda posterior obtiene respuestas nuevas, deberá registrarse en su propio expediente y conciliar por W propio y estado terminal; no modificar retroactivamente esta lista ni sumar dos veces la misma serie. La fase 1 y las incidencias de investigación siguen abiertas; no se acredita saturación.
