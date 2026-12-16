# OMG Commons y la identidad de una situación

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Mapa](estandares.md#pruebas-comparativas) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Consultas S-0070–S-0076](../registro-investigacion/bitacora-busquedas.csv)

## Edición y alcance

El [catálogo OMG, SRC-0027](https://www.omg.org/spec/Commons) registra Commons Ontology Library 1.3 en junio de 2026. La sección Normative Machine Readable Documents identifica los módulos Turtle con versión 20250801. Ese identificador no es la fecha de publicación. Se cotejaron el 2026-12-13 los cuatro módulos indicados abajo, por término y línea del texto servido. No se obtuvo el PDF 1.3 ni la serialización RDF/XML de PartiesAndSituations. La prueba se limita a los axiomas indicados, sin resolver todo el cierre de importaciones ni ejecutar un razonador OWL.

## Evidencia normativa

- **RQ-03 · Parte y rol.** [SRC-0048, PartiesAndSituations](https://www.omg.org/spec/Commons/20250801/PartiesAndSituations.ttl), líneas 96–143. Party es subclase de Agent. La descripción de persona u organización es una anotación. PartyRole especializa AgentRole y por esa vía Role. Los mínimos cualificados para isPlayedBy respecto de Party y hasApplicablePeriod respecto de DatePeriod son cero. No exigen portador conocido ni periodo explícito. [SRC-0049, RolesAndCompositions](https://www.omg.org/spec/Commons/20250801/RolesAndCompositions.ttl), 93–103 y 125–132, fija mínimo cero para isPlayedBy y la inversa playsRole.
- **RQ-04 · Contexto.** SRC-0048, 144–168 y 290–318. Situation exige por lo menos un hasSubjectRole de clase Role. No exige exactamente uno ni que sea PartyRole. Para hasObjectRole de clase Role el mínimo es cero. hasParty tiene rango Party y hasPartyRole tiene rango PartyRole. La nota sobre relaciones reificadas orienta la interpretación. No define una clave de participación.
- **RQ-05 · Tiempo.** SRC-0048, 144–162 y 328–334. holdsDuring tiene rango DatePeriod y es subpropiedad de hasApplicablePeriod. Su mínimo cualificado en Situation es cero. [SRC-0050, ContextualDesignators](https://www.omg.org/spec/Commons/20250801/ContextualDesignators.ttl), 113–120, vincula hasApplicablePeriod con isApplicableIn y hasDatePeriod. [SRC-0051, DatesAndTimes](https://www.omg.org/spec/Commons/20250801/DatesAndTimes.ttl), 78–100 y 283–293. DatePeriod especializa TimeInterval. Por periodo hay como máximo un inicio y un fin de clase Date y una duración de clase Duration. La nota sobre intervalos finitos no obliga a escribir los extremos.
- **RQ-06 · Identidad.** En SRC-0048 no se encontró owl:hasKey. El máximo temporal anterior restringe cada periodo. No asigna una clave a la situación ni fija cuántas situaciones corresponden a una terna de partes y función.

## Prueba reproducible

Se reutiliza el [caso de enero y marzo](episodios.md#caso-y-criterio), con P y O como Party y R como el mismo individuo PartyRole en ambos episodios. Se declara que P desempeña R mediante isPlayedBy desde R hacia P. Para cada situación se afirma hasParty hacia P y O y hasSubjectRole hacia R. Así se identifica el contexto de O sin atribuirle una función específica. E y M son DatePeriod distintos para enero y marzo de 2026. Cada uno tiene su propio inicio y fin de clase Date. La identidad de las partes y la interpretación de las fechas son premisas del ensayo.

| Ensayo | Datos y operación | Resultado esperado y observado por inspección de las restricciones |
|---|---|---|
| Positivo | S1 holdsDuring E y S2 holdsDuring M. Afirmar S1 owl:differentFrom S2. | Dos situaciones forzosamente distintas con el mismo testigo R para la restricción existencial. No se requieren dos individuos de rol. |
| Contraejemplo de identidad | Retirar solo la desigualdad de situaciones. Interpretar S1 y S2 como un único individuo S con ambos periodos. | S sigue teniendo R y los máximos de inicio se evalúan en E y M por separado. Tanto uno como dos referentes satisfacen el fragmento. Dos nombres no bastan para contar dos situaciones. |
| Contraejemplo temporal | Afirmar para M dos inicios de clase Date, día 1 y día 2 de marzo, explícitamente distintos. | Dos valores distintos superan el máximo uno. Sin desigualdad, el máximo fuerza igualdad de esos valores. Sustituir el primero por el segundo restaura el límite, sin decidir la identidad histórica de M. |
| Información incompleta | Omitir el arco explícito hasSubjectRole manteniendo Situation. | El existencial exige algún testigo, que puede ser anónimo. La omisión no demuestra inconsistencia. Exigir cero roles de sujeto además del existencial sí sería contradictorio. |

**Reproducción manual.** Probar primero las dos particiones de los nombres S1 y S2, juntos o separados. Unir los arcos de los nombres agrupados. Descartar la partición que viole una desigualdad, comprobar que cada situación tiene un testigo Role y contar los inicios distintos por periodo. En el primer ensayo queda una partición y en el segundo quedan dos. En el tercero el recuento de inicios de M pasa de uno a dos y vuelve a uno tras sustituir. Son modelos parciales de las restricciones seleccionadas.

**Inferencia del proyecto.** Un solo periodo enero–marzo representa la alternativa continua. Dos intervalos separados no excluyen por sí solos otro periodo en febrero. Para acreditar la interrupción se necesita cobertura completa. Para contar episodios como participaciones independientes hace falta una convención de individuación, por ejemplo una situación distinta por episodio, y reglas externas de solapamiento y rectificación. La ontología examinada no establece una clave física.

## Contraste acotado

- [ORG y PROV-O](episodios.md#membresía). ORG declara funcionales el miembro y la organización por membresía. En Commons el testigo exigido es un rol de sujeto. PROV-O permite cualificar la asociación con una actividad. Fechar la actividad no fecha automáticamente la situación.
- [Semillas](semillas.md#matriz-rq-03-rq-06). Con Steimann se compara la repetición del participante, sin identificar el tipo de Lodwick con el individuo R del ensayo. La exigencia de un rol de sujeto no prueba la fundación de un concepto social de Masolo. Vincular O como contexto tampoco demuestra cumplimiento de una especificación ni capacidad en el sentido de Toyoshima.

## Próximos grupos

1. **Procesos y transacciones.** BPMN, Open-edi e ISO/IEC 15944-4. Localizar Participant, escenarios y agentes en ediciones oficiales. Separar la función de proceso de la parte persistente.
2. **Intercambio e identificación.** UN/EDIFACT, CCTS, ISO 20022, GS1 y GLEIF. Fijar directorio, mensaje y esquema identificador antes de conciliar partes.
3. **Tiempo y validación.** OWL-Time y SHACL. Separar semántica de intervalos de validación de datos completos. La verificación XML de UBL sigue requiriendo los esquemas y las reglas del perfil.
4. **Productos y modelos empresariales.** [SID y renovaciones](renovaciones.md#control) requieren edición confirmada y, para comprobar escritura, instalaciones autorizadas. Estos límites no impiden el primer grupo.
