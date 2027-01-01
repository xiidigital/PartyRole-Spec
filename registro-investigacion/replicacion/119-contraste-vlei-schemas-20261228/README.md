# Esquemas de credenciales vLEI y límites para H-11

**PR-11 · #119 · complemento documental, 28-12-2026 UTC.** Este expediente contrasta únicamente tres JSON Schema del repositorio oficial `GLEIF-IT/vLEI-schema` en el commit inmutable `97850396f504bf8c4e19a42af3290e4b2618f50e`. No incorpora el PDF EGF de 2026, el artículo del proveedor, otras rutas del repositorio ni una traza de producto. Las tres fuentes son versión `1.0.0`; el resultado no determina el flujo completo de la edición normativa de 2026.

## Custodia y reproducción

Los tres esquemas se preservan sin cambios como fuentes públicas canónicas en `ref/pub/`, con los identificadores de fuente SRC-0448–SRC-0450. El `LICENSE` Apache-2.0 se conserva una sola vez en este expediente. El listado de raíz en ese corte contiene `LICENSE` y los tres archivos citados; no contiene `NOTICE`. La procedencia y los SHA de Git se comprueban junto con SHA-256 en [`SHA256SUMS`](SHA256SUMS); el verificador también coteja las filas del catálogo de fuentes.

| ID y copia canónica en `ref/pub/` | `$id` / versión | SHA de blob Git | SHA-256 |
| --- | --- | --- | --- |
| SRC-0448 · [`SRC-0448_gleif-it-ecr-authorization-vlei-credential-v1.0.0.json`](../../../ref/pub/SRC-0448_gleif-it-ecr-authorization-vlei-credential-v1.0.0.json) | `EH6ekLjSr8V32WyFbGe1zXjTzFs9PkTYmupJ9H65O14g` / `1.0.0` | `9bf403fcfcef5445a110e4db34eb9b65f21dcbe4` | `b980ae686d2bc9f8116699204986e311c6c3fc347dd0440270093c6c8bf09850` |
| SRC-0449 · [`SRC-0449_gleif-it-legal-entity-engagement-context-role-vlei-credential-v1.0.0.json`](../../../ref/pub/SRC-0449_gleif-it-legal-entity-engagement-context-role-vlei-credential-v1.0.0.json) | `EEy9PkikFcANV1l7EHukCeXqrzT1hNZjGlUk7wuMO5jw` / `1.0.0` | `d5c6828be1e83db692f3a6b62716ab3dd07123cd` | `8fa4579ada66684eb49a2f91cd0786a91699bb1360fb50e80cbc3a3386618dd0` |
| SRC-0450 · [`SRC-0450_gleif-it-legal-entity-vlei-credential-v1.0.0.json`](../../../ref/pub/SRC-0450_gleif-it-legal-entity-vlei-credential-v1.0.0.json) | `ENPXp1vQzRF6JwIuS-mp2U8Uf1MoADoP_GqQ62VsDZWY` / `1.0.0` | `77996d61ad146681dece66bf90399161c3aa52ea` | `0d6eab3918a945ac66199fb45a506d6ec3db2687aa4498b0672c18a282a5da7a` |
| [`LICENSE`](LICENSE) | Apache License 2.0 | `261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64` | `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4` |

Rutas fuente fijadas: [autorización ECR](https://github.com/GLEIF-IT/vLEI-schema/blob/97850396f504bf8c4e19a42af3290e4b2618f50e/ecr-authorization-vlei-credential.json), [rol ECR](https://github.com/GLEIF-IT/vLEI-schema/blob/97850396f504bf8c4e19a42af3290e4b2618f50e/legal-entity-engagement-context-role-vLEI-credential.json), [credencial de entidad legal](https://github.com/GLEIF-IT/vLEI-schema/blob/97850396f504bf8c4e19a42af3290e4b2618f50e/legal-entity-vLEI-credential.json) y [licencia](https://github.com/GLEIF-IT/vLEI-schema/blob/97850396f504bf8c4e19a42af3290e4b2618f50e/LICENSE). El commit lista las tres fuentes entre sus archivos añadidos. La copia de `LICENSE` conserva los términos originales; este registro no atribuye derechos distintos de los declarados allí.

Con Python 3 y `jsonschema==4.26.0`, ejecutar desde este directorio:

```sh
python3 -m pip install -r requirements.txt
python3 verify_schema_evidence.py
```

El verificador comprueba bytes, SHA de blob Git, SHA-256, identificadores y campos requeridos, alternativas de enlace, y acepta/rechaza ejemplos sintéticos de estructura. No verifica AID/SAID reales, firmas, estado criptográfico, confianza, conformidad ni ejecución.

## Lectura de los esquemas

El esquema de autorización ECR describe una credencial emitida por una entidad legal a un QVI para autorizar la emisión de credenciales ECR. En su bloque `a` expandido, `i` identifica al QVI destinatario de esa autorización, `dt` es la fecha de emisión, `AID` es el destinatario previsto de la ECR, `LEI` la entidad solicitante y `engagementContextRole` el rol solicitado. El emisor superior `i` se describe como AID de la entidad legal emisora. El enlace `e.le` apunta a una credencial de entidad legal.

El esquema ECR de rol identifica en `a.i` a la persona destinataria; incluye `dt` de emisión, `LEI`, nombre y descripción de rol. El bloque `e` tiene dos alternativas: una referencia `auth` a la credencial de autorización ECR (incluye `o=I2I`) o un enlace `le` directo a una credencial de entidad legal. Por tanto, la cadena `auth` no es la única forma estructural admitida. La credencial de entidad legal contiene identidad/LEI de la entidad y una relación con la credencial del QVI.

`d` se define como SAID de **credencial** y `a.d` como SAID del bloque de atributos cuando estos están expandidos. Ninguno se define aquí como identificador persistente de una instancia de adscripción. `dt` se define como instante de emisión, no como inicio efectivo de adscripción. Los objetos expandidos no declaran campos explícitos para ID de adscripción, sus extremos de vigencia, mandato de negocio ni acto ejecutado. Esto se limita a las estructuras de estos tres esquemas; no afirma que una composición externa o una edición normativa diferente no pueda representar esas distinciones.

## Efecto acotado en los escenarios A y B

**A · rectificación frente a baja y reingreso.** El material nuevo da campos para identidad de entidad/persona, LEI, tipo de rol/contexto y emisión, además de SAID de credencial. No ofrece, dentro de los bloques expandidos, una clave de episodio de adscripción o un intervalo efectivo que separe por sí mismo la rectificación de una baja seguida por una nueva instancia. Dos historias pueden compartir la misma credencial y proyección técnica; esa posibilidad es una lectura estructural, no una colisión observada ni una pérdida reproducida. Para discriminar A haría falta una composición que mantenga ID de adscripción, contexto, inicio/fin efectivos, eventos de rectificación/terminación/reingreso y referencias a los mapeos técnicos. Un negativo útil mantendría iguales persona, entidad, rol y decisión técnica mientras cambia la historia o la fecha efectiva; no debería deducirse continuidad solo de `dt`.

**B · autorización para emitir credencial frente a mandato para un acto.** El esquema AUTH sí aporta una relación explícita entidad legal → QVI para la emisión de ECR; el esquema ECR puede enlazarla mediante `auth`, o tomar la alternativa `le`. Esto documenta autorización en el flujo de credenciales, no un mandato del titular para realizar un acto comercial específico. La misma ECR/AUTH y el mismo permiso técnico podrían acompañar dos estados externos distintos: mandato aplicable o ausencia/revocación/fuera de alcance. El esquema no serializa en estos bloques el acto de negocio ni su resultado. Un contraste discriminante necesitaría separar entidad/persona, servicio técnico, autorización de emitir, mandato (principal, agente, acción, alcance, vigencia y revocación), decisión técnica y evidencia del acto, y enlazarlos con referencias explícitas. Un control negativo mantendría iguales credencial y permiso mientras retira, revoca o limita el mandato; no atribuiría autoridad de negocio a la credencial de emisión.

## Resultado y límite

La comprobación es material para precisar el papel documental de vLEI en #119: distingue una autorización de emisión de ECR, la credencial de rol resultante y la credencial de entidad legal. No cambia los seis comparadores base, no añade filas a sus matrices, no reevalúa las 36 celdas `resultado_h11` (continúan ND en el corte integrado), no altera E-05 y no constituye uno de los dos escenarios federados ejecutados que exige la puerta 2. No demuestra una pérdida local (`L`), una regla universal, mandato, acto, interoperabilidad, conformidad ni necesidad de otra especificación. La hipótesis H-11 permanece indeterminada; la falsación todavía requeriría composición/versiones y controles negativos evaluados en los escenarios independientes previstos.

La observación previa sobre los PDF EGF AUTH v1.4 y ECR v1.5 queda como antecedente provisional: este expediente no los reabrió y no los usa para sustentar sus afirmaciones.
