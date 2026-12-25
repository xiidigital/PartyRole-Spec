# E-05 · Recibo DataCite exacto, una gestión administrativa adicional y conciliación D41

Base integrada [#303](https://github.com/xiidigital/PartyRole-Spec/pull/303), `4ba89681500aeb9fd935d31e01c97c076476d7ed`. Saldo histórico fijo 2.346, 594 definitivas, 1.752 pendientes. No se realizan cambios al piloto ni catálogo.

## DataCite: W2977390934, DOI exacto Cambridge

[Recibo sanitizado](recibo-datacite.json): una consulta metadata sin credenciales a 10.17863/cam.101505, HTTP200, DOI/título exactos, capítulo *Transparency: Motivations and Challenges*, resumen recuperado. Raw OpenAlex ID-08 ordinal0 3 sin resumen; no sustituir el DOI arXiv diferente que figura como otra ubicación. Derechos declarados All rights reserved y open.access; no se reproduce texto ni se presume permiso de redistribución. Respuesta privada con huella y puntero exactos. La revisión de objeto e intereses divergentes de agentes confirma potencial vínculo conceptual, no un modelo PartyRole, por lo que conserva P. Única ruta pública Cambridge indicada por el metadato no accesible mediante herramienta; no se acredita código HTTP editorial ni cuerpo. Sin reintento ni sustitución. [Cierre documental registrado](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8058128290).

[Registro202→203](cierres-administrativos-203.csv): prefijo íntegro, una gestión adicional terminada con límite. [Partición disjunta](saldo-historico-1752.csv) conserva las 1.752 claves, sólo traslado NO_ASIGNABLE→ADMIN. Balance: 13 A,203 ADMIN,986 MATRIZ,324 NO_ASIGNABLE,57 ASIGNABLE_SIN_MATRIZ,169 OTRAS. ADMIN no equivale a exclusión científica, ni el DOI recuperado acredita lectura íntegra.

## 41 decisiones D históricas que no son duplicados protocolarios

[Conciliación exacta](conciliacion-D41.csv) de las 41 identidades con categoría D_PRESERVADO_NO_CONSULTAR del inventario, todas en OTRAS del balance. El [consolidado-907](../consolidado-907-propuestas-20261222/adjudicacion-final.csv) conserva `estado_base=D_INSUFICIENCIA_PENDIENTE` en las 41: 37 `D_conservada` y cuatro `retener_a_D` (SRC-041, SRC-S-0283, SRC-S-0344, SRC-S-1051). Las cuatro restauran el estado histórico porque no se confirmó la E1 propuesta; no se trata de un nuevo dictamen de duplicación.

El [protocolo](../../../../01-protocolo-investigacion/protocolo-investigacion.md), «Registro de decisiones», define D formal como duplicado con `duplicado_de` directo a fila retenida y cotejo de versiones. Cotejo por ID/W/DOI exactos contra piloto/catálogo de la base: cero coincidencias que acrediten un target directo. No se infiere equivalencia por título ni se reabre búsqueda. **Cero D adicionales formalizables; las 41 siguen pendientes históricas**. Esto aclara la etiqueta de insuficiencia anterior, no altera las 3 D formales ya integradas ni la política de selección. No se transforman D históricas en E ni se deducen del saldo.

Saldo científico y cobertura intactos: 594/2.346,1.752 pendientes,614 definitivas globales/145 I/453 E1/13 E2/3 D/13 A; 627 filas piloto,240 fuentes y 144/145 inclusiones con recibo propio terminal por W. No se declara saturación.

Verificar `python registro-investigacion/replicacion/fase-1-roles/datacite-cam-y-d41-20261225/verificar.py --raiz .`.
