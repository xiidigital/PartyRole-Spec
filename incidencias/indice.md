# Índice y seguimiento de issues

Este índice conecta el trabajo documental con las discusiones particulares en GitHub. `STATUS.md` es la vista dinámica de progreso; aquí se conserva el registro maestro y el vínculo entre identificador local e issue remoto.

[Track](../README.md#track) es de lectura pública. Solo las personas autorizadas pueden editarlo. Consultar [incidencias abiertas por prioridad y tamaño](https://github.com/orgs/xiidigital/projects/1/views/3) y [asignaciones abiertas](https://github.com/orgs/xiidigital/projects/1/views/6). El tamaño expresa esfuerzo relativo. Mantener `Estimate` vacío mientras falte una escala acordada y evitar conversiones a horas. [Criterio de seguimiento de OPS-01](../CALENDARIO.md#cronología-real) · [#5](https://github.com/xiidigital/PartyRole-Spec/issues/5).

## Reglas de trazabilidad

- Usar un issue por tema sustantivo; separar preguntas independientes.
- Registrar avances, decisiones, evidencia, desacuerdos y bloqueos como comentarios cronológicos en el issue.
- En el cuerpo del issue mantener problema, objetivo, alcance y criterios de cierre; actualizarlo si cambia el alcance.
- Cada issue debe apuntar a documentos, fuentes `SRC-*`, preguntas `RQ*` y hallazgos `F-*` pertinentes.
- Los documentos deben enlazar al issue. `STATUS.md` refleja estado y siguiente paso; `CHANGELOG.md` resume solo hitos consolidados.
- El número y URL remotos se incorporan únicamente después de confirmar el issue creado y su atribución a la cuenta del usuario. Hasta entonces se usa el ID local `PR-*` y se marca «pendiente de apertura».
- No realizar commits ni publicar contenido bajo una identidad distinta de la del usuario.

## Registro maestro

| ID local | Tema | Estado | Issue GitHub | Responsable | Actualizado | Próxima acción / bloqueo |
|---|---|---|---|---|---|---|
| <a id="pr-01"></a>[PR-01](../STATUS.md#pr-01) | Consolidación de antecedentes | Cronología cotejada parcialmente | [#4](https://github.com/xiidigital/PartyRole-Spec/issues/4) | César Benjamín | 2026-12-13 | [Detalle de julio y pendientes de procedencia y cronograma](../00-proyecto/discusiones-previas.md#detalle-julio). [Cotejo del 11 y 14 de noviembre](../00-proyecto/discusiones-previas.md#cotejo-noviembre). [Cotejo de marzo–mayo y pendientes](../00-proyecto/discusiones-previas.md#cotejo-marzo-mayo). [Evidencia](../00-proyecto/discusiones-previas.md#seguimiento-pr-01). |
| <a id="pr-02"></a>[PR-02](../STATUS.md#pr-02) | Protocolo metodológico | Piloto contrastado; E05 vigente; E06 propuesta; 4 pases incluidos | [#2](https://github.com/xiidigital/PartyRole-Spec/issues/2) | César Benjamín | 2026-12-13 | Niji debe entregar: texto completo de SRC-0005, resumen o texto de Fales (1977) y textos de Trubina, Natanson y Witt. [Pases](../02-bibliografia/pases-piloto.md). [Balance](../registro-investigacion/balance-piloto.md). [Evidencia](../registro-investigacion/balance-piloto.md#seguimiento-pr-02). [Enmienda E06](../01-protocolo-investigacion/enmiendas.md#e06--cotejo-con-las-guías-sms-y-ajustes-previos-a-la-ampliación-del-cribado). |
| <a id="pr-03"></a>[PR-03](../STATUS.md#pr-03) | Fundamentos y teoría de roles | Lectura dirigida de siete obras | [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) | César Benjamín | 2026-12-13 | [Inventario de recuperación](../02-bibliografia/registro-fuentes.md#recuperación-de-textos-sobre-roles). [Fichas y matriz](../02-bibliografia/semillas.md#matriz-rq03rq06). [Cuatro complementos](../02-bibliografia/complementos.md#toyoshima). [14 referencias](../02-bibliografia/rastreo-semillas.md#referencias). Donnelly, Bird, Vieu et al. y Barton et al. cotejados; Turner (2011) y Mizoguchi et al. (2015) en acceso pendiente. [Salientes](../02-bibliografia/salientes-prioritarias.md). [Originales](../02-bibliografia/originales-rastreo.md). [Evidencia](../08-vacios-investigacion/registro-hallazgos.md#seguimiento-pr-03). |
| <a id="ops-01"></a>[OPS-01](../STATUS.md#ops-01) | Planificación de iteraciones | Conciliación verificada | [#5](https://github.com/xiidigital/PartyRole-Spec/issues/5) | César Benjamín | 2026-12-13 | 11 asignaciones verificadas. Cotejar altas y cierres en la [cronología](../CALENDARIO.md#cronología-real). [Evidencia](../CALENDARIO.md#seguimiento-ops-01). |
| <a id="ops-02"></a>[OPS-02](../STATUS.md#ops-02) | Atribución de commits | Control de publicación | [#7](https://github.com/xiidigital/PartyRole-Spec/issues/7) | César Benjamín | 2026-12-12 | Comprobar autor y confirmador en GitHub tras cada publicación. [Evidencia](../AGENTS.md#seguimiento-ops-02). |
| <a id="pr-04"></a>[PR-04](../STATUS.md#pr-04) | Ontologías fundacionales | Contraste de tres artefactos | [#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) | César Benjamín | 2026-12-14 | [Contraste BFO/gUFO](../02-bibliografia/SRC-0007.md) y [DOLCE-Lite/DnS](../02-bibliografia/dolce.md#seguimiento-pr-04) completos. Revisar F-0001 con PR-03. |
| <a id="pr-05"></a>[PR-05](../STATUS.md#pr-05) | Modelos empresariales y estándares | Caso verificado | [#9](https://github.com/xiidigital/PartyRole-Spec/issues/9) | César Benjamín | 2026-12-12 | [Caso OCDS verificado](../02-bibliografia/SRC-0008.md). Véase PR-07. [Evidencia](../02-bibliografia/SRC-0008.md#seguimiento-pr-05). |
| <a id="pr-06"></a>[PR-06](../STATUS.md#pr-06) | Ontologías semánticas y modelos sectoriales | Relevo analizado | [#12](https://github.com/xiidigital/PartyRole-Spec/issues/12) | César Benjamín | 2026-12-12 | [SRC-0009](../02-bibliografia/SRC-0009.md). Conservar el caso para validación. [Evidencia](../02-bibliografia/SRC-0009.md#seguimiento-pr-06). |
| <a id="pr-07"></a>[PR-07](../STATUS.md#pr-07) | Identidad, temporalidad y relaciones | Casos verificados | [#10](https://github.com/xiidigital/PartyRole-Spec/issues/10) | César Benjamín | 2026-12-12 | [Resultados](../02-bibliografia/SRC-0008.md). Queda fuera del ensayo la verificación registral real. [Evidencia](../02-bibliografia/SRC-0008.md#seguimiento-pr-07). |
| <a id="pr-08"></a>[PR-08](../STATUS.md#pr-08) | Implementaciones existentes | Claves verificadas | [#13](https://github.com/xiidigital/PartyRole-Spec/issues/13) | César Benjamín | 2026-12-12 | [SRC-0010](../02-bibliografia/SRC-0010.md). Retomar correcciones de inicio en fase 5. [Evidencia](../02-bibliografia/SRC-0010.md#seguimiento-pr-08). |
| <a id="pr-09"></a>[PR-09](../STATUS.md#pr-09) | Convención documental | Verificada | [#14](https://github.com/xiidigital/PartyRole-Spec/issues/14) | César Benjamín | 2026-12-12 | [Criterios satisfechos](borradores/PR-09-convencion-nombres.md). Mantener las rutas en futuras ediciones. [Evidencia](../incidencias/borradores/PR-09-convencion-nombres.md#seguimiento-pr-09). |
| <a id="pr-10"></a>[PR-10](../STATUS.md#pr-10) | Estándares y modelos empresariales | Contraste de episodios | [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) | César Benjamín | 2026-12-13 | [Mapa por familias](../02-bibliografia/estandares.md). [Dos episodios](../02-bibliografia/episodios.md). [Renovaciones](../02-bibliografia/renovaciones.md#evidencia-y-límites). [Commons 1.3](../02-bibliografia/commons.md#prueba-reproducible). [Compras y representación](../02-bibliografia/procesos.md#prueba-reproducible). [NAD, GLN y LEI](../02-bibliografia/identificacion.md#prueba-manual). [CCTS y pago V11](../02-bibliografia/pagos.md#prueba-manual). [Ocho validaciones](../02-bibliografia/tiempo.md#ensayo-ejecutado). [Credenciales y autorización](../02-bibliografia/autorizacion.md#prueba-manual). [ODRL y SEMIC](../02-bibliografia/tramite.md#prueba-manual). [Perfiles, episodios y correspondencias SKOS](../02-bibliografia/perfiles.md#prueba-manual). [Cliente y proveedor en Odoo y ERPNext](../02-bibliografia/empresa.md#prueba-manual). [Responsabilidad y eventos](../02-bibliografia/conceptos.md#prueba-manual). [Facturas CII y UBL](../02-bibliografia/facturas.md#prueba-manual). [Beneficiario y cuenta](../02-bibliografia/cobro.md#ensayo-reproducible). [Dos facturas CII validadas](../02-bibliografia/instancias.md#resultados). [Acuerdos y conversaciones ebXML](../02-bibliografia/ebxml.md#prueba-manual). [Clave ARTS y controles TMF](../02-bibliografia/asignaciones.md#ensayo-sin-conexión). [Matriz de cuatro preguntas](../02-bibliografia/matriz-contrastes.md) y [límites](../02-bibliografia/matriz-contrastes.md#dependencias-de-prueba). [Asignaciones BIM en IFC 4.3 ADD2](../02-bibliografia/ifc.md#ensayo-reproducible). [Recurrencia en LADM](../02-bibliografia/ladm.md#dos-episodios). [Vigencia por ubicación en FHIR R5](../02-bibliografia/fhir.md#dos-ubicaciones). [Relevo ORG y Popolo](../02-bibliografia/relevo.md#resultados). [Proveedor y destinos OCDS](../02-bibliografia/proveedor.md#seis-controles). [Custodia y titularidad en EPCIS con JSON Schema](../02-bibliografia/epcis.md#validación-json). [Matrículas y rol en OneRoster](../02-bibliografia/oneroster.md#dos-episodios). [Tarjetas de grupo y reingreso](../02-bibliografia/tarjetas.md#un-contacto-y-dos-historias). [BSP y CII, UN/CCL pendiente](../02-bibliografia/bsp.md#ocho-identificadores). [Delegación y mandato en PROV](../02-bibliografia/delegacion.md#control-de-contexto). [Oracle Fusion y solapamiento](../02-bibliografia/fusion.md#cinco-controles). [FIX · unicidad por grupo](../02-bibliografia/fix.md#control-local). [TMF669 · herencia en PartyRef](../02-bibliografia/asignaciones.md#control-de-herencia) y [diez controles de tipo](../02-bibliografia/asignaciones.md#tipo-de-referencia-y-tipo-referido). [DDEX · cuatro controles de créditos musicales](../02-bibliografia/ddex.md#cuatro-controles-locales). Pendientes cláusulas ISO, [modelo fuente de SID 25.5 y 26.0](../02-bibliografia/sid.md#procedencia-de-los-informes) y [XSD de UBL 2.1](../02-bibliografia/instancias.md#control-de-procedencia-ubl). [Índice](../incidencias/indice.md#pr-10). |

## Antecedentes locales de las incidencias

- [PR-01 — Consolidar antecedentes](borradores/PR-01-antecedentes.md)
- [PR-02 — Refinar protocolo](borradores/PR-02-protocolo.md)
- [PR-03 — Analizar teoría de roles](borradores/PR-03-teoria-de-roles.md)

El registro maestro enlaza las discusiones vigentes.

## Enlaces entre documentos e incidencias

Cada fila tiene un ancla estable formada por su identificador local en minúsculas. El índice y el estado se enlazan por esa ancla. La sección de evidencia devuelve al issue y a ambas filas. En GitHub se usan enlaces absolutos al archivo y al ancla; entre documentos, rutas relativas. Una discusión que abarque varios bloques enlaza el PR de GitHub por número y las incidencias por separado.

### Seguimiento de OPS-01

[Plan y fechas efectivas](../CALENDARIO.md#cronología-real)

```mermaid
flowchart LR
  I01[I01] --> A[4 incidencias]
  I02[I02] --> B[7 incidencias]
```
