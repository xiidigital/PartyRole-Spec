# Ensayo OFBiz C1/C2 con P/O/R iguales

**Issue:** [#29 · PR-10](https://github.com/xiidigital/PartyRole-Spec/issues/29)

**Base del expediente:** `58914a5579c52c296058e235e3d99fda1e71f4d9`

**Ejecución:** 28-XII-2026, Apache OFBiz 24.09.09

## Pregunta y diseño

El ensayo contrasta dos comportamientos acotados del fixture OFBiz. C1 cambia primero un atributo que no es clave conservando la clave original y, en una llamada separada, usa `createUpdatePartyRelationshipAndRoles` con un nuevo `fromDate`. C2 compara dos intervalos disjuntos con uno continuo. Las dos alternativas C2 usan los mismos grupos sintéticos A/B, roles `CUSTOMER`/`SUPPLIER`, tipo `PRT_C1C2_20261228` y puntos de lectura del 15 de enero, febrero y marzo de 2025.

Se usó la imagen local fijada para OFBiz 24.09.09: índice OCI `sha256:40e78b49325159ce105fa993e33a50dd99ce521c349766a5231c1f15df1e1f7d`, manifiesto amd64 `sha256:6509a859846710e9d25be95df7013876059ac6002c79651b3e1494d543241fbb` e ID local `sha256:75067be419284dff4351addd8035af5d60a61e0b5e88282103f5966d14ad583d`. La revisión fuente indicada por el propio runtime es `71067f24d15fb567b00af4dedba5b6a626d2051b`. No se descargó la imagen.

Cada copia tuvo un contenedor de prueba secuencial, `network=none`, sin puertos publicados, con límites de 2 CPU, 4 GiB y 2048 procesos. Solo se montaron los cuatro volúmenes de esa copia. Las mutaciones pasaron por el dispatcher síncrono de WebTools; no se escribió SQL. El contenedor original permaneció detenido, con sus volúmenes fuente sin montar en los ensayos. Al terminar se retiraron únicamente los contenedores de prueba con `docker rm` sin `-v`; los doce volúmenes preparados continúan presentes.

## Resultados observados

**C1.** La relación inicial A→B tenía `fromDate=2025-01-10` y `thruDate=2025-02-01`. `updatePartyRelationship`, con la clave original intacta, cambió `thruDate` a `2025-02-15` y devolvió HTTP 200 / `success`; la lectura mostró una fila con inicio `2025-01-10`. Después, `createUpdatePartyRelationshipAndRoles` con `fromDate=2025-01-05` también devolvió `success`, y la lectura mostró dos filas, con inicios `2025-01-05` y `2025-01-10`, ambas con fin `2025-02-15`. La lectura completa después del reinicio coincidió con la lectura posterior al servicio.

Los valores C1 son históricos frente al reloj del runtime (2026-12-28). Por ello, el resultado demuestra lo que hizo esta llamada con estas filas vencidas; no demuestra una regla general sobre cambios de clave ni el comportamiento con una relación vigente.

**C2.** En la copia disjunta se encontraron las filas `2025-01-01–2025-02-01` y `2025-03-01–2025-04-01`. Las consultas históricas del 15-ene, 15-feb y 15-mar devolvieron **1/0/1**, tanto antes como después de reiniciar. En la copia continua se encontró una fila `2025-01-01–2025-04-01`; las mismas consultas devolvieron **1/1/1**, y la fila completa después del reinicio coincidió con la lectura anterior. No se consultaron los límites de los intervalos; los tres puntos están dentro de un tramo o en la brecha.

En las consultas de `EntityAuditLog` registradas no aparecieron filas. Esto describe la respuesta de esa consulta; no demuestra que el registro de auditoría esté activado ni que no exista otra fuente de auditoría.

## Trazabilidad y reproducción

[`evidence.json`](evidence.json) conserva los parámetros completos de servicio y lectura, los códigos HTTP, los mensajes de servicio, las filas normalizadas y los tamaños/hash SHA-256 de cada respuesta capturada. Incluye también dos clases de intentos no usados para inferir resultados: consultas puntuales iniciales que heredaron comparadores de formulario no aptos para cobertura temporal y lecturas 401 tras el reinicio de C2-cont, repetidas solo después de autenticar de nuevo.

Los scripts en [`scripts/`](scripts/) son los helpers usados para registrar llamadas y lecturas. Aceptan una ruta local de cookie como argumento, pero no incorporan credenciales. Las respuestas HTML, los encabezados HTTP, las cookies y los logs íntegros quedan en custodia local privada; no están en este expediente. El manifiesto público cubre los archivos versionados de esta carpeta.

Verificación local:

```sh
python3 verify_evidence.py
```

## Límites y siguiente paso

Los grupos, relaciones, IDs y roles son sintéticos. El ensayo no observó una asignación a un actor real, facultad, mandato ni acto. Las adendas de seguimiento en `STATUS.md`, el índice y la bitácora registran el resultado como expediente pendiente de revisión; no cambian la cobertura global ni el estado integrado de #29, que permanece abierto.

El siguiente paso es la revisión exacta independiente de la cabeza corregida de [PR #462](https://github.com/xiidigital/PartyRole-Spec/pull/462). Solo si esa revisión acepta la traza y aún hace falta distinguir el comportamiento de la rectificación sobre una relación vigente, proponer otro ensayo con una copia aislada disponible y fechas efectivas en el intervalo del runtime. Las tres copias de este ensayo ya contienen sus datos sintéticos y no se reutilizan como si fueran limpias.
