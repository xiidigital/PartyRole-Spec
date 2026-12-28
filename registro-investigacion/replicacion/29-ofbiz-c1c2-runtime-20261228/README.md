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

## Lectura persistente y límites

Después de reiniciar el mismo contenedor y volver a entrar en WebTools, Entity Engine encontró una fila A→B con PK `fromDate=2025-01-10`, ninguna fila A→B con `fromDate=2025-01-05`, dos filas C→D y una fila E→F. La lectura anterior al reinicio también mostraba la fila original A→B. La consulta de `EntityAuditLog` por `changedEntityName=PartyRelationship` y clave sintética A no encontró registros.

Para instantes internos a cada tramo, la lectura aplicó `fromDate < instante` y `thruDate > instante`. Resultados después del reinicio:

| Par sintético | 2025-01-15 | 2025-02-15 | 2025-03-15 |
|---|---:|---:|---:|
| C→D, dos tramos disjuntos | 1 | 0 | 1 |
| E→F, tramo continuo de control | 1 | 1 | 1 |

El ensayo documenta la excepción y la fila original conservada para esta solicitud C1; no demuestra una regla universal de rectificación ni que exista una bitácora de auditoría. C2 demuestra que estas entradas sintéticas se almacenaron como filas con esos intervalos y sobreviven el reinicio, y que la consulta temporal distingue los tramos y el hueco. No demuestra identidad histórica común, asignación contextual, autoridad, mandato ni ejercicio real. No se ensayó `createUpdatePartyRelationshipAndRoles`, una baja+alta, ni suites del proyecto upstream. No se cambian recuentos ni estado global de #29; la revisión del issue debe aplicar sus criterios antes de asignar cobertura.

## Relación con el preflight

El diseño y las fuentes fijadas permanecen en [el preflight del 26-12](../29-ofbiz-c1c2-runtime-20261226/README.md). Esta instancia de 2026-12-28 es evidencia acotada de ejecución, no una suite de integración añadida al upstream. El fixture vive solo en el volumen dedicado al contenedor de esta instancia.
