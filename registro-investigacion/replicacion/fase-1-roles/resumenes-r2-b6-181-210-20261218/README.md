# R2 B6: ordinales 181–210

Este paquete registra un tramo consecutivo de 30 filas de la cohorte batch-05 (181–240) de #184. Preserva las 30 decisiones P y `formal_inclusion=not decided`. No reescribe la recuperación ni E-05/E-06/E-08, no presenta estas filas como inclusión formal, agotamiento o saturación.

## Identidad, duplicados y alcance

Fuente fijada: #184, head `465404299015010c2c24b6c63ab327fb311614a5`; archivo batch-05 blob `1bda246b89e0cc440745881443870afec27c5ff2`. La comparación exacta usa 180 claves ya versionadas en #198 (`prior-keys.jsonl`, blob `88c4a696146785a9e2bc64404e415cd576334fda`), incluidas B1 y B2–B5. La clave de ID OpenAlex o DOI normalizado se usa para hallar duplicados; un título semejante no fusiona obras. Resultado: 0 intersecciones por ID/DOI.

## Nivel de lectura

Se cotejó el resumen editorial de la obra 193; la ficha editorial de la 206 solo confirma metadatos; y el resumen institucional de la 209. Las otras 27 se mantienen en nivel título/metadatos preservados. Las 30 conservan P: no se transforma pertinencia plausible o duda en descarte, y una ficha/resumen no equivale a lectura completa.

## Registro adicional de fuentes

`source-controls.json` fija tres cotejos complementarios sin modificar filas ni conteos: (a) relación de versión para los ordinales 150/178, preservando ambos registros y sin afirmar igualdad binaria; (b) el postprint institucional de Werner et al. del ordinal 146, que trata sincronización de modelos de software; y (c) la versión alojada por autor para el ordinal 126, donde se distingue la bibliografía de una ocurrencia de cita en el texto. No se guardan PDF, copias, capturas ni texto sustancial.

## Adenda de seguimiento

La prosa analítica nueva de `records.jsonl` y las descripciones del manifiesto están en español; se preservan títulos originales, claves, identificadores, estados, conteos y artefactos de ejecución. Esta nota de seguimiento permanece dentro del paquete para no competir con #206 por `STATUS.md` y `registro-investigacion/bitacora-sesiones.md`. Después de integrar #206, habrá que conciliar el enlace de B6 en esos registros desde la base vigente; esta adenda no afirma que ya estén actualizados.

[Detalle de seguimiento](seguimiento.md).

## Reproducir

Desde una copia de este directorio:

```sh
python3 verify_package.py
sha256sum -c SHA256SUMS
```

El verificador comprueba intervalo, cardinalidad, preservación de decisiones, integridad de IDs/DOI frente a 180 claves previas y los tres controles. No consulta índices ni sustituye lectura o selección metodológica.

```mermaid
flowchart LR
  A[Fuente #184<br/>batch-05, 181-240] --> B[Recorte exacto<br/>181-210, 30 filas]
  C[#198<br/>180 claves previas] --> D[Comparación exacta ID/DOI]
  B --> D
  D --> E[0 cruces exactos<br/>30 P conservados]
  F[Fuentes públicas ya localizadas] --> G[Registro acotado<br/>150/178 · 146 · 126]
  G -. sin editar estado ni recuperar binarios .-> E
```
