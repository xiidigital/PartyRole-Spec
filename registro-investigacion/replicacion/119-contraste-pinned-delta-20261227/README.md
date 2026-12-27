# #119 / PR-11 · Delta documental fijado OPA, SPIFFE/SPIRE y Keycloak

Base main #403, commit baf9f10286eefe51b5bfd8a7e803270cad05941c. Nuevo cotejo documental distinto de las observaciones web dinámicas de #400; esas observaciones siguen no reproducibles y no se les atribuyen bytes nuevos. Se preservan la matriz original y sus 18 ND como antecedente. Sólo se proponen nuevas conclusiones documentales para estas tres familias, no para CloudEvents, OpenFeature u OpenFGA. No hay ejecución, escenario, prueba H-11, candidatura, diseño ni cambio de piloto E-05.

## Copias exactas y licencias

47 archivos completos, 511.572 bytes, cuatro repositorios upstream. El manifiesto fija URL, commit, versión si aplica, ruta, Git blob, SHA-256, tamaño y licencia del mismo commit. Los archivos se conservan sin modificar.

- OPA v1.23.3 resuelve 709b0ad609bf523d997db014361069a2e2ba56c2: sólo README raíz y LICENSE Apache-2.0. Los cinco archivos de docs permanecen fuera de este paquete: package.json declara ISC mientras raíz Apache-2.0, sin acreditación del alcance exacto de licencia para los Markdown. No se usan como evidencia. NOTICE raíz no encontrado en comprobación del frente, no afirmar ausencia universal.
- SPIFFE spec: commit independiente 14c9d4ff5094a8a6bd1613136bba3d4e46a799f7 resuelto desde main; no se llama release v1.17.0. SPIRE v1.17.0 resuelve 9c577f6cb826388680b29c2fdda46b8206caa313. Se conservan seis archivos de spec y cuatro de SPIRE, ambos LICENSE Apache-2.0 exactos, README/avisos originales. NOTICE raíz no devuelto por conector; no asumir inexistencia de aviso en otra ruta, dependencia o distribución. No se prueba conformidad entre software y revisión spec.
- Keycloak 26.8.4 resuelve 25276dfef2cd63ca74882346ba44a4d90cf31488. 35 archivos originales de documentación y anclas de versión/licencia. LICENSE.txt Apache-2.0 y README de documentación atribuye explícitamente esa licencia; POM conserva avisos originales. NOTICE/NOTICE.txt en raíz y docs/NOTICE.txt, docs/documentation/NOTICE.txt devolvieron 404; no se inventa aviso ni se infiere ausencia universal. No HTML renderizado, imágenes enlazadas ni binario.

Atribución a los proyectos upstream y sus contribuyentes, sin aprobación ni patrocinio implícitos. Licencias y avisos se mantienen con los originales; no se distribuyen materiales OPA de licencia reservada. Estos son artefactos documentales, no recomendaciones de implementación.

## Matriz delta

| Dimensión | OPA | SPIFFE/SPIRE | Keycloak |
|---|---|---|---|
| Identidad técnica | ND | C | C |
| Contexto y temporalidad | ND | C | C |
| Permiso | C | ND | C |
| Asignación / rol | ND | ND | C técnico |
| Responsabilidad / mandato | ND | ND | ND |
| Acto / ejercicio | ND | ND | C sólo representación de auditoría técnica |

8 C acotadas, 10 ND, 0 NA, 0 L. H11 ND en las 18 filas. Como criterio de #400, la representación declarativa de ocurrencias técnicas por CE/OF y ahora Keycloak puede recibir C documental sólo en ese ámbito; no afirma acto de negocio, ejercicio de rol ni imputación. OPA README documenta evaluación y enforcement separado, pero no representa una ocurrencia del sujeto: acto permanece ND. El diseño de credenciales de SPIFFE/SPIRE no acredita permiso de recurso o asignación de rol institucional: ambos ND. No convertir falta de evidencia en incapacidad, inexistencia, brecha o equivalencia jurídica.

## Catálogo y reproducción

El catálogo de #403 contiene 380 filas, último ID SRC-0397; cotejo exacto de título/URL no encuentra las nuevas familias. Coordinación reservó SRC-0398–0401 para las cuatro fuentes complementarias. catalog-addendum.csv contiene exclusivamente las cuatro altas; fuentes.csv candidato conserva el prefijo exacto de 380 filas y contiene 384. No cuentan en E05, no son nuevas I; no se modifica ni se incluye piloto, STATUS o bitácora. Antes de integrar, verificar que el catálogo base sigue en el blob comprobado.

Desde el directorio expediente, ejecutar python verificar.py con el commit #403 en un clon. Alternativamente --base <materialización exacta #403>. Comprueba los dos blobs base (#400 matriz previa y catálogo #403), 47 copias por tamaño/SHA/Git blob, licencias incluidas, ausencia de rama docs reservada de OPA, rangos de línea, matriz delta y SHA256SUMS. Sin red ni ejecución de las herramientas estudiadas.

El expediente está situado en registro-investigacion/replicacion/119-contraste-pinned-delta-20261227/ y las copias en ref/pub de la raíz del repositorio. El verificador identifica esa raíz por la ruta del script o acepta --candidate explícito. El catálogo candidato se compara byte por byte con base fijada más el apéndice de datos.
