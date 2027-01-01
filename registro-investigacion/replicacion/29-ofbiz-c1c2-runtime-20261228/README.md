# OFBiz 24.09.09 · fixture runtime C1/C2 · 2026-12-28

Ejecución local aislada vinculada al preflight de [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29). El expediente conserva el alcance del ensayo; no cambia E-05, la cohorte, las inclusiones, las citas ni los recuentos científicos.

## Entorno y versión

- Imagen oficial Apache `ghcr.io/apache/ofbiz:24.09.09`, fijada por índice `sha256:40e78b49325159ce105fa993e33a50dd99ce521c349766a5231c1f15df1e1f7d` y manifiesto `linux/amd64` `sha256:6509a859846710e9d25be95df7013876059ac6002c79651b3e1494d543241fbb`. [Paquete oficial](https://github.com/apache/ofbiz-framework/pkgs/container/ofbiz/1650281329?tag=24.09.09).
- Runtime verificado: imagen `sha256:75067be419284dff4351addd8035af5d60a61e0b5e88282103f5966d14ad583d`, arquitectura `linux/amd64`, Temurin 17.0.21+9; OFBiz `24.09.09`, revisión `71067f24d15fb567b00af4dedba5b6a626d2051b`.
- Un único daemon rootless administrado por este entorno. El contenedor `partyrole-ofbiz-240909-c1c2-20261228` se ejecutó con red `none`, sin puertos publicados, dos CPU, 4 GiB y límite de 2048 procesos. Sus volúmenes de configuración/runtime son propios del contenedor OFBiz; no se montó el checkout ni un directorio de datos del usuario.
- El formulario de WebTools indicaba una cuenta local de prueba. Se usó solo dentro del contenedor; credenciales omitidas. El servidor informó hora UTC. Reinicio del mismo contenedor: 2026-12-28 06:59:58Z; OFBiz informó listo a las 07:00:09Z.

## Trazas de servicios

Las escrituras se hicieron mediante `webtools/control/setSyncServiceParameters` y `webtools/control/scheduleServiceSync`, con `_RUN_SYNC_=Y`, que invoca el dispatcher síncrono real. No se escribieron filas por SQL. Las lecturas se hicieron con el buscador de solo lectura Entity Engine (`webtools/control/entity/find/...`). Los identificadores `ZZZPRT_C1C2_*` y el tipo `PRT_C1C2_20261228` son sintéticos y se verificó su ausencia antes de crearlos.

1. `createPartyGroup`: seis grupos sintéticos A–F (`partyTypeId=PARTY_GROUP`), todos con retorno `success`.
2. `createPartyRole`: A/C/E con `CUSTOMER`; B/D/F con `SUPPLIER`; seis retornos `success`. El lookup de `RoleType` confirmó ambos tipos.
3. `createPartyRelationshipType`: `PRT_C1C2_20261228`, roles válidos `CUSTOMER` → `SUPPLIER`; retorno `success`.
4. **C1 alta:** `createPartyRelationship` A→B con `PRT_C1C2_20261228`, `fromDate=2025-01-10 00:00:00.000`, `thruDate=2025-02-01 00:00:00.000`; retorno `success`.
5. **C1 rectificación solicitada:** `updatePartyRelationship` con las mismas partes, roles, tipo y `thruDate`, enviando `fromDate=2025-01-05 00:00:00.000`. WebTools devolvió HTTP 200, pero el dispatcher reportó: `Error running Groovy method [updatePartyRelationship] ... (Cannot invoke method setNonPKFields() on null object)`. No hubo retorno `success`.
6. **C2:** `createPartyRelationship` C→D para `2025-01-01`–`2025-02-01` y `2025-03-01`–`2025-04-01`; E→F, fixture independiente, para `2025-01-01`–`2025-04-01`. Los tres retornaron `success`. Todas las fechas de entrada se enviaron como `yyyy-MM-dd HH:mm:ss.SSS`; el servidor informó UTC.

## Lecturas conservadas, traza y límites

Las salidas HTML de servicios de la primera corrida y las lecturas anteriores al reinicio quedaron capturadas. Los valores de servicio, respuestas saneadas, filtros efectivos y filas completas relevantes están normalizados en [`trazas.json`](trazas.json); el expediente conserva SHA-256 y tamaños de las 36 páginas fuente. No publica HTML bruto: se retiraron `externalLoginKey`, cookies, credenciales, enlaces de sesión y atributos que pudieran portar tokens. Los mapas de servicio conservan todos los parámetros de transporte y de negocio observados; se omiten solo autenticación y sesión. No se registraron contraseñas. El extracto saneado [`reinicio.log`](reinicio.log) retiene los marcadores temporales de Tomcat/OFBiz y la línea `is started and ready` del proceso que dio soporte al primer reinicio documentado.

Las lecturas previas al reinicio encontraron A→B con `fromDate=2025-01-10`, dos filas C→D y una E→F. Para C→D, la búsqueda por instante devolvió 1, 0 y 1 fila en 15 de enero, 15 de febrero y 15 de marzo de 2025. Las marcas de las filas y sus campos completos se conservaron en la traza.

El resumen operativo de las lecturas tras el reinicio documentado a las 07:00Z existe, pero las respuestas HTML originales de esa lectura no fueron guardadas. No se reconstruyen aquí como si fueran la captura inicial. El 28-XII-2026, a las 07:23:40Z, se volvió a arrancar el mismo contenedor con su volumen intacto y se hizo otra serie, solo de lectura, entre 07:24 y 07:25:27Z. Esa nueva serie encontró cuatro filas del fixture: la original A→B, dos C→D disjuntas y una E→F continua; la consulta de clave C1 corregida no devolvió fila y la consulta de `EntityAuditLog` indicó `No Records Found`. Los intervalos C→D dieron 1/0/1 y el control E→F 1/1/1. Estas son lecturas nuevas y quedan identificadas aparte en la traza. Después se detuvo el contenedor; sus cuatro volúmenes se preservaron.

`python3 verificar_trazas.py` valida los mapas y salidas saneadas, exige filas idénticas para las lecturas antes/después, deriva los conteos temporales C2 y contrasta sus resultados con las capturas. No vuelve a invocar OFBiz. La prueba corresponde únicamente a este fixture sintético: la llamada C1 de actualización produjo una excepción y la fila de clave original persistió; esto no establece una regla universal de rectificación. C2 demuestra almacenamiento y lectura de estos intervalos concretos, no identidad histórica compartida, asignación contextual, facultad, mandato ni ejercicio real. No se ensayaron el servicio especial `createUpdatePartyRelationshipAndRoles`, baja+alta ni las suites de upstream. El expediente no cambia el marcador global de #29: su cobertura comparada permanece pendiente de revisión contra los criterios del issue; no cuenta como cierre ni como saturación.

## Relación con el preflight

El diseño y las fuentes fijadas permanecen en [el preflight del 26-12](../29-ofbiz-c1c2-runtime-20261226/README.md). Esta instancia de 2026-12-28 es evidencia acotada de ejecución, no una suite de integración añadida al upstream. El fixture vive solo en el volumen dedicado al contenedor de esta instancia.

## Verificación de integridad

Desde la raíz del repositorio, ejecutar `python3 registro-investigacion/replicacion/29-ofbiz-c1c2-runtime-20261228/verificar_trazas.py` y `sha256sum -c registro-investigacion/replicacion/29-ofbiz-c1c2-runtime-20261228/SHA256SUMS`. El verificador trabaja solo con las trazas saneadas del repositorio; los hashes de HTML bruto se mantienen como referencia de origen y el material con tokens no se publica.
