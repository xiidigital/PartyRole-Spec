# Quién interviene en el trámite y quién puede leer el expediente

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Consultas S-0104–S-0108](../registro-investigacion/bitacora-busquedas.csv)

## Entidades y relaciones

Lectura dirigida del 2026-12-13, RQ-03–RQ-06. Se consultaron las definiciones y propiedades publicadas en las siguientes recomendaciones SEMIC. Las versiones se fijan para reproducir el contraste.

| Documento y localizador | Evidencia del vocabulario | Aplicación y límite |
|---|---|---|
| [SRC-0067 · Core Person Vocabulary 2.1.2](https://semiceu.github.io/Core-Person-Vocabulary/releases/2.1.2/), 2026-05-12, Introduction y Person → identifier | Describe a la persona natural con independencia de los papeles que desempeña. Admite de cero a varios identificadores estructurados. | P conserva su identidad al intervenir en trámites diferentes. Esa continuidad se presupone en el caso. Un nombre coincidente no basta para conciliar registros. |
| [SRC-0068 · Core Business Vocabulary 2.1.0](https://semiceu.github.io/Core-Business-Vocabulary/releases/2.1.0/), 2023-05-15, Legal Entity → legal identifier, legal name y registration date | El alcance se restringe a entidades legales registradas. Distingue referencia de la autoridad registral, nombre legal y fecha de registro. | C es una empresa registrada. La fecha de registro de C no establece desde cuándo P puede actuar por ella. |
| [SRC-0035 · Core Public Organisation Vocabulary 2.00](https://semiceu.github.io/CPOV/releases/2.00/), 2022-04-01, Organizational Unit → unit of y Public Organisation → has unit | La nota de uso describe una unidad operativa dependiente de su organización matriz. Las propiedades permiten describir la relación en ambas direcciones. | U tramita el expediente dentro del organismo O. La relación jerárquica no acredita personalidad jurídica separada de U ni competencia para otorgar permisos. |

## Política y alcance

- [SRC-0042 · W3C ODRL Information Model 2.2](https://www.w3.org/TR/2018/REC-odrl-model-20180215/), Recomendación del 2018-02-15, §§2.1.3 y 2.3. En Agreement se exige un assigner, quien otorga las reglas, y un assignee, destinatario de ellas. Son funciones en esa política.
- **SRC-0042, §2.6.1.** Permission especializa Rule. La regla atómica tiene un activo objetivo (target). El ejercicio de la acción depende de los refinamientos, restricciones y deberes aplicables. Distinguir la cardinalidad del acuerdo de la de cada regla evita exigir la repetición de las partes en cada permiso.
- [SRC-0069 · W3C ODRL Vocabulary & Expression 2.2](https://www.w3.org/TR/2018/REC-odrl-vocab-20180215/), Recomendación del 2018-02-15, §§4.4.35, 4.4.22 y 4.4.29. read permite obtener datos. grantUse contempla conceder uso a terceros. Su nota recomienda acordar una política posterior y utilizar restricciones temporales. nextPolicy designa la concesión de una política específica a un tercero. El §3.12.2 reserva transfer para la transmisión permanente de la propiedad del activo.

**Inferencia acotada.** Una regla limitada a read no documenta por sí sola grantUse, una política posterior ni un mandato. La ausencia de una concesión en el conjunto examinado tampoco demuestra una prohibición universal. Conceder uso, transmitir propiedad y representar a C son cuestiones distintas.

## Prueba manual

Caso sintético. La empresa C solicita un trámite. La persona P presenta la solicitud por C ante la unidad U de O. El activo X es una copia del expediente. Se presupone que O puede otorgar permisos sobre X. La constancia M identifica a P, C, el acto de presentación y su fecha. No se modela delegación administrativa de O a U. Se mantiene la separación entre [decisión de acceso y respaldo documental](autorizacion.md#prueba-manual).

| Variante independiente | Reglas y expediente | Resultado al cotejar partes, acción y activo | Representación documentada |
|---|---|---|---|
| Base | O otorga a P read sobre X. Consta M. | P aparece como destinataria de lectura sobre X. El permiso no cubre por sí mismo otro expediente Y. | M respalda presentar por C. |
| Sin constancia | Misma regla. Se retira M. | La lectura documentada para P permanece igual. | Indeterminada. No se prueba revocación. |
| Cambio de destinatario | O otorga a C read sobre X. Consta M. | La regla nombra a C. No aparece una concesión directa a P. | M sigue respaldando la presentación, sin extender su objeto a lectura. |
| Uso por terceros | O otorga a C grantUse sobre X. Consta M. | Se documenta la posibilidad de conceder uso. Falta una regla posterior que designe a P. | No cambia el alcance de M. |

**Reproducción.** Para cada fila reconstruir un único Agreement con el otorgante y destinatario indicados, una Permission y el target X, sin reglas adicionales. Buscar primero una concesión directa a P de read sobre X y luego comprobar por separado la presencia de M. En las cuatro filas se obtienen respectivamente sí, sí, no, no para la primera pregunta y sí, no, sí, sí para la segunda. Son comprobaciones de contenido. No se ejecutó un evaluador ODRL ni se verificó la validez jurídica de documentos.

## Cobertura pendiente

Con fuentes abiertas se puede contrastar la pertenencia de personas y organizaciones en FOAF y Schema.org y delimitar la función de SKOS al clasificar roles. El cotejo normativo de INCITS 359 y las cláusulas ISO de Open-edi exige obtener los textos correspondientes. Siguen sin resolverse la edición SID, la validación de esquemas de intercambio y el informe aprobado de pagos.

[Matriz PR-10 · permiso y mandato](matriz-contrastes.md#permiso-y-mandato).
