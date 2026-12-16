# Identidad digital, credenciales y representación

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Consultas S-0097–S-0103](../registro-investigacion/bitacora-busquedas.csv)

## Evidencia por función

Lectura dirigida del 2026-12-13 para RQ-03–RQ-06. Se distingue la semántica de los documentos de las decisiones locales del ensayo.

| Documento oficial y localizador | Evidencia | Límite para el caso |
|---|---|---|
| [SRC-0041 · W3C DID Core 1.0](https://www.w3.org/TR/2022/REC-did-core-20220719/), 19 de julio de 2022, §§5.1.1–5.1.2 y ejemplo B.9.2 | El DID identifica a un sujeto. El método determina cómo se autoriza al controlador para modificar el documento DID. Sujeto y controlador pueden diferir. | Controlar el documento de una empresa no demuestra poder para contratar por ella. |
| [SRC-0030 · W3C Verifiable Credentials Data Model 2.0](https://www.w3.org/TR/2025/REC-vc-data-model-2.0-20250515/), 15 de mayo de 2025, §§1.2, 4.7 y 4.8 | El emisor formula afirmaciones sobre uno o más sujetos. El titular conserva credenciales y puede generar presentaciones. Puede ser distinto del sujeto. | Hay que examinar la afirmación concreta y la confianza otorgada al emisor. Una certificación de formación no acredita representación. |
| [SRC-0038 · IETF RFC 7643](https://www.rfc-editor.org/rfc/rfc7643.html#section-4.1.2), septiembre de 2015, §§3.1, 4.1.2 y 4.2 | El id identifica un recurso en el proveedor. User distingue groups y roles. Group tiene miembros. El proveedor define las consecuencias de la pertenencia. | Vincular cuenta, DID y sujeto de credencial exige evidencia de correspondencia. La pertenencia no especifica por sí misma qué operación se autoriza. |
| [SRC-0063 · IETF RFC 7644](https://www.rfc-editor.org/rfc/rfc7644.html#section-3.5.2), septiembre de 2015, §§2 y 3.5.2 | El protocolo describe la modificación parcial de recursos mediante PATCH y deja fuera la selección de métodos específicos de autenticación y autorización. | Actualizar los miembros del grupo es una operación de aprovisionamiento. Su efecto en otra aplicación depende de la política local. |
| [SRC-0064 · NIST RBAC, preguntas frecuentes](https://csrc.nist.gov/projects/role-based-access-control/faqs), General, What Is Role Based Access Control? y How Are Roles Different From Groups? | El modelo explicado asigna permisos a roles y condiciona las transacciones a los roles y restricciones del sujeto. Un grupo reúne usuarios. | Fuente explicativa histórica recuperada mediante índice oficial, sin edición numerada comprobada. No se cotejó el texto de INCITS 359. La correspondencia grupo–rol es una decisión local. |
| [SRC-0065 · NIST SP 800-162](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-162.pdf), actualización del 2 de agosto de 2019, resumen y §2.2 | ABAC evalúa atributos del sujeto, objeto y operación y, cuando corresponde, condiciones del entorno frente a políticas. | El sujeto de la petición es quien solicita la operación. El vínculo con el sujeto de la credencial y la selección de atributos requieren reglas explícitas. |
| [SRC-0066 · OASIS XACML 3.0](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html), estándar del 22 de enero de 2013, §7.17 | El punto de decisión evalúa la petición según políticas y algoritmo de combinación. Los resultados posibles son Permit, Deny, NotApplicable e Indeterminate. | La respuesta concierne a la petición evaluada. No constata la ejecución ni la validez jurídica de un mandato. |

## Prueba manual

En el [caso de compras](procesos.md#prueba-reproducible), C es la empresa compradora. P desempeña la función de gestora de compras y solicita consultar el expediente de C por cuenta de esta. La entidad E emite una credencial de formación sobre P. P es también titular y la presenta al verificador V. D controla el DID de C. La cuenta U de P pertenece al grupo G. Se estipulan la correspondencia de U con P y la verificación de la credencial. La credencial no contiene mandato.

**Reglas sintéticas.** La política A vincula G con un rol de lectura activo que concede la consulta. La política B incorpora una condición de ámbito: el expediente debe pertenecer a la empresa asignada a U. Para este ensayo esa empresa es Z, distinta de C. B dispone denegación expresa si no coincide. Ninguna política consulta el expediente del mandato. Son hipótesis de contraste, sin prescripción de arquitectura.

| Variante | Política | Evidencia externa sobre la representación | Resultado manual | Qué queda respaldado |
|---|---|---|---|---|
| Base | A | Constancia que abarca la consulta por P en la fecha dada | Permit | Acceso según A y evidencia documental separada |
| Cambio de política | B | Misma constancia | Deny | La constancia se conserva. La condición de ámbito falla. |
| Cambio de facultad | A | Constancia sustituida por otra que solo abarca pedir cotizaciones | Permit | El permiso se conserva. La nueva constancia no cubre esta consulta. |
| Ausencia de constancia | A | Sin documento disponible | Permit | La facultad queda sin determinar. |

**Reproducción.** Fijar E, P, C, D, V, U, G, Z, la credencial, el recurso y la operación. Primero verificar la condición de lectura y, solo con B, comparar Z con C. Después examinar por separado si la constancia cubre persona, empresa, fecha y acto. Se obtienen tres permisos y una denegación. La falta de documento no genera automáticamente Indeterminate porque no es entrada de estas políticas. Tampoco equivale a una revocación. No se ejecutaron políticas XACML, operaciones SCIM ni verificaciones criptográficas o jurídicas.

## Cobertura pendiente

- **Políticas y delegación.** Se cotejaron las funciones en ODRL. El cotejo de INCITS 359 requiere acceso autorizado al texto de la edición elegida.
- **Organización y semántica.** Se cotejaron tres vocabularios SEMIC. Separar vocabularios de descripción y reglas de identificación.
- **Dependencias documentales.** Persisten las cláusulas ISO de Open-edi, la edición SID, los esquemas de UBL y el informe definitivo del mensaje de pagos. Los resultados de escritura en productos exigen instalaciones autorizadas.

[PR-10 · Trámite, permiso y representación en SEMIC y ODRL](tramite.md#prueba-manual).

[Matriz PR-10 · permiso y mandato](matriz-contrastes.md#permiso-y-mandato).
