# OFBiz #29: relación sintética y lectura tras reinicio

## Observación

El 31-XII-2026 se registró una llamada a `createUpdatePartyRelationshipAndRoles` en Apache OFBiz 24.09.09 con IDs sintéticos. Al momento de la llamada, la fila estaba dentro de su intervalo efectivo. El servicio respondió HTTP 200 / `success`. La lectura normalizada antes y después de la llamada devolvió la misma fila: `fromDate=2026-12-31 06:11:18.000` y `thruDate=2026-12-31 06:22:18.000`; la solicitud envió `fromDate=2026-12-31 06:14:18.000`.

Después de detener y volver a iniciar una vez el contenedor de prueba, una consulta GET, sin repetir la llamada de actualización, devolvió HTTP 200 y la misma fila. El inicio del contenedor fue `2026-12-31T06:35:21.327312596Z`, después de `thruDate`. Por ello, el resultado de esa lectura es que la fila persistió en el registro consultado; no se afirma que siguiera vigente al momento posterior.

El par sintético negativo no devolvió filas antes ni después de la llamada y tampoco después del reinicio. El registro fuente informa que durante el arranque se vio `UnknownHostException`; también informa que Tomcat quedó listo y las dos lecturas GET posteriores respondieron HTTP 200. No se conservan logs brutos en este expediente.

## Contraste con #461 y #462

- [PR #462](https://github.com/xiidigital/PartyRole-Spec/pull/462), head `3ca52fb84e1b9b34cfdc79a7e21490f3ca1ffdce`: `createUpdatePartyRelationshipAndRoles` respondió HTTP 200 / `success` sobre una relación vencida respecto al reloj del runtime. La lectura registró dos filas, con inicios 2025-01-05 y 2025-01-10, ambas terminadas el 2025-02-15. Este contraste usa la traza ya integrada al PR; no se repitió.
- [PR #461](https://github.com/xiidigital/PartyRole-Spec/pull/461), head `072140de9d6e736a5938fc1d0aa324d250ac6d40`: la excepción descrita corresponde a `updatePartyRelationship`, un servicio distinto. No se atribuye a la llamada compuesta.

Son fixtures y ejecuciones separados, no una comparación pareada de todos los datos. Las observaciones no establecen una regla universal de OFBiz, una regla general sobre cambio de clave ni persistencia más allá del reinicio observado. No acreditan identidad de adscripción, autoridad, mandato o acto real. #29 sigue abierto; no se cambia E-05 ni su cobertura integrada.

## Entorno declarado

OFBiz 24.09.09, revisión `71067f24d15fb567b00af4dedba5b6a626d2051b`; el pin de referencia y `image_index_digest` identifican el índice OCI, `image_platform_digest` identifica el manifiesto linux/amd64 y `image_config_digest` coincide con el primer elemento de `image_inspect` (`docker image inspect .Id`). Son objetos distintos del mismo pin; el registro no sustituye el índice por el config digest. El índice OCI `sha256:40e78b49325159ce105fa993e33a50dd99ce521c349766a5231c1f15df1e1f7d` y manifiesto linux/amd64 `sha256:6509a859846710e9d25be95df7013876059ac6002c79651b3e1494d543241fbb`. El registro declara `network=none`, sin puertos publicados, sin SQL y solo datos sintéticos. Se omiten el inventario local, IDs de contenedor y volumen, rutas del host, cookies, cuerpos HTML y referencias privadas de Library.

## Archivos y verificación

`evidence.json` contiene la secuencia de servicios, las filas normalizadas, el reloj y las referencias públicas a #461/#462. `verify_evidence.py` valida el registro de forma local, sin red, Docker ni llamadas a OFBiz. `run_active_fixture.py` conserva una ruta de reproducción futura para la llamada sintética inicial y exige confirmación explícita; no reproduce automáticamente la lectura posterior al reinicio. El runner no se ejecutó al preparar este expediente.

El control de runtime distingue los tres digests del mismo pin: el `image_ref` y `image_index_digest` nombran el índice OCI; `image_platform_digest` es el manifiesto linux/amd64; `image_config_digest` es el config digest. El primer elemento de `image_inspect` debe ser el config digest (`docker image inspect .Id`). Un fixture negativo sustituye ese valor por el índice y el verificador lo rechaza sin Docker.

```sh
python3 verify_evidence.py
python3 -B run_active_fixture.py --help
sha256sum -c SHA256SUMS
```

`--help` solo muestra opciones. Una ejecución futura requiere un contenedor de prueba dedicado, los digests fijados, red `none`, sin puertos, sin montajes bind del host y con volúmenes de fixture dedicados que usen el prefijo `partyrole29-synthetic-`; no debe usarse con datos reales, el contenedor original ni volúmenes de pruebas anteriores.

## Derechos y alcance de publicación

No se redistribuyen imágenes, PDFs, páginas web, HTML de respuestas ni código fuente de OFBiz. Los archivos incluidos son una traza sintética saneada, documentación y scripts de acompañamiento. No se redistribuye material de terceros. La procedencia de ejecución se resume solo al nivel necesario para entender el resultado; el paquete no incluye datos locales del Mac.


## Alcance acumulado de la rama

El head publicado de #477 es `e24a8c8fd25bed44b261c6deddd0939df0c4619a`; conserva en su historia el #476 publicado `0d3fe3cb…` y el head original de #477 `f60b5926…`. El predecesor local corregido de #476 es `7db749368f6470c7abb3cf3b01070f020568cf50`; no se atribuye a ese head publicado una ascendencia que no tiene. El merge local `3d8401df2ff432474521691d1d182a622b14ad9a` tiene como padres, en orden, el candidato local #476 y el head publicado #477.

La vista acumulada de la rama publicada puede mostrar expedientes heredados de #469–#476 antes de integrar esos predecesores. Al integrarlos en orden con `Create a merge commit`, el diff de #477 se reduce al expediente OFBiz #29 propio. La corrección de `image_inspect` y esta nota de alcance no cambian E-05 ni el catálogo.
