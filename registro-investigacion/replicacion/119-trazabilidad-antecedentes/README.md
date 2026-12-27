# PR-11 · #119 — trazabilidad documental de antecedentes

**Corte documental fijo:** [`f8fe5edabc2987787e81c74a843a035237c96cc7`](https://github.com/xiidigital/PartyRole-Spec/tree/f8fe5edabc2987787e81c74a843a035237c96cc7). Esta selección de una revisión verificable de `main` es una base reproducible, no una afirmación de que sea el HEAD más reciente. Se cotejaron 14 archivos de esa revisión y sus blobs Git; se conservaron huellas SHA-256 de sus bytes. Los datos de fuente se consultaron **solo en el repositorio de PartyRole-Spec**; no se volvieron a consultar los emisores externos, ni se recopilaron copias de productos.

## Alcance

[PR-11/#119](https://github.com/xiidigital/PartyRole-Spec/issues/119) y [alcance integrado por #120](https://github.com/xiidigital/PartyRole-Spec/pull/120) establecen una evaluación separada y falsable, no una candidatura ni diseño de especificación. Este paquete ordena **antecedentes ya versionados de PR-10/#29**, preservando el nivel de comprobación anterior y lo que no se puede inferir. No repite escenarios, no crea un escenario nuevo y no reabre la investigación de #29.

- [Matriz](matriz-trazabilidad.csv): nueve antecedentes de referencia, seis candidatos ND. Las nueve filas no son nueve ensayos independientes: A01/A02 comparten el contraste #38; A09 sintetiza antecedentes; ninguna cuenta como escenario H-11.
- [Fuentes fijadas](fuentes-fijadas.csv): claves usadas en los localizadores de la matriz, rutas, revisión, SHA-1 de blob, SHA-256 de bytes, longitud y líneas. Las líneas son las del archivo UTF-8 exacto del corte, no las de una edición exterior.
- [Verificador](verificar.py): comprobación documental, no ejecución de estos ensayos ni de productos. Los archivos de entrada son los del checkout de la revisión indicada, **no se agregan copias a este paquete**.

## Evidencia utilizable y límites

| Antecedente | Nivel que se conserva | Distinción relevante para preparar H-11 |
|---|---|---|
| #38, DID/VC/SCIM y RBAC/ABAC/XACML | Pasajes normativos registrados, fuentes explicativas distinguidas; cuatro variantes manuales (3 Permit, 1 Deny). | Sujeto/controlador/titular/cuenta y permiso técnico frente a mandato. Sin operación SCIM ni evaluación ejecutada de XACML. |
| #35 y #37 | Control manual por esquema identificador y comparación de ocho validaciones sintéticas ya documentadas. | Referente de la clave y temporalidad del episodio, no identidad jurídica ni vigencia acreditada. |
| #61, PROV-DM/O | Cierre OWL-RL previo sobre grafos sintéticos, conserva extremos/contexto cualificado. | La proyección directa pierde actividad, no prueba que el estándar sea incapaz. |
| #56, EPCIS/CBV | Control sintético previo; validación JSON de 4 documentos con 0/0/0/1 errores. | Distinción entre propiedad, posesión, lugar, hecho y registro; conformidad estructural no equivale a continuidad o entrega. |
| #160 | Dos salidas JSON archivadas coinciden byte a byte en el corte. | Pérdidas locales muchos-a-uno al descartar datos de origen. Se puede reparar conservando referencias; no normativas ni transversales. |
| #173 | Dos salidas JSON archivadas coinciden byte a byte; 7 casos, 13 mutaciones PASS. | Distingue designación, declaración documental, acto, ejercicio y autoridad/mandato; registros de #169 no archivados ni reproducidos aquí. |
| #29 | Matriz transversal y síntesis de dependencias. | No duplicar recuentos de evidencia. El estado de #29 permanece abierto, no se modifican sus criterios de cierre. |

Estos antecedentes calibran, no resuelven, las distinciones mínimas de [#119, comentario 8052105167](https://github.com/xiidigital/PartyRole-Spec/issues/119#issuecomment-8052105167): identidad persistente/identificador local/correspondencia; tipo de rol/portador/identidad de asignación; contexto, episodio, vigencia e historia; permiso y alcance técnico; instrumento de representación/responsabilidad; y acto observado con enlace a parte, asignación y contexto. El comentario fija categorías C (conservación), L (pérdida local bajo transformación especificada), ND (no demostrada), NA (fuera de ámbito justificado). **Todas las filas tienen `resultado_h11=ND`**: la evidencia de calibración no es evidencia de comportamiento de los comparadores. L en un antecedente no acredita brecha de arquitectura.

El [comentario 8059186648 de #119](https://github.com/xiidigital/PartyRole-Spec/issues/119#issuecomment-8059186648) ya describe un contraste declarativo de recepción tardía y vigencia efectiva de retiro. No se vuelve a construir, ejecutar ni contabilizar aquí. El comentario no es un artefacto Git inmutable; su localizador se conserva solo para coordinación. Queda pendiente tanto la reproducción con versiones y correlaciones verificables como el segundo escenario independiente; no se infiere ejecución de servicios.

## Comparadores: ND, no evaluación de capacidad

CloudEvents, OpenFeature, OpenFGA, OPA, SPIFFE/SPIRE y Keycloak aparecen como candidatos en la puerta 1. No se ha acreditado en este inventario primario versionado una edición concreta ni resultados técnicos para ninguno. Menciones en el debate previo o corpus académico no son documentación normativa del producto; por tanto no se les atribuye cobertura, carencia, equivalencia ni interoperabilidad. Tampoco se extrapolan las evidencias SCIM/XACML/PROV a IAM, OIDC o ReBAC en implementaciones concretas.

## Puertas de decisión y dependencia

| Puerta | Estado en este paquete | Falta para evaluar |
|---|---|---|
| 1 · Contraste técnico | **ABIERTA / ND** | Inventario de fuentes oficiales versionadas de los seis y ámbitos restantes; comprobar escenarios relevantes, comparables y sus composiciones. |
| 2 · Necesidad de especificación | **ABIERTA / CONDICIONADA** | No avanzar mientras no exista evidencia reproducible de al menos dos escenarios distribuidos/federados distintos, evaluadas alternativas de composición, perfiles y conservación de referencias. Una pérdida local no basta. |
| 3 · Vía institucional | **ABIERTA / CONDICIONADA** | Solo tras justificación de puerta 2; requisitos oficiales vigentes fechados de CNCF/Sandbox y comparación institucional. Ninguno consultado aquí. |

**H-11 indeterminada.** El resultado negativo (composición existente suficiente en la cobertura estudiada) es admisible y no se descarta. Esta documentación prepara la investigación, no completa ninguno de los cinco entregables de #119. La línea E-07 es independiente y permanece exploratoria en fase 0; no altera E-05/E-06, RQ-01–09, el piloto académico, inventario, selección ni los conteos de Fase 1. Las síntesis RQ de Fase 1 son antecedentes para delimitar necesidades y juzgar la brecha, no un requisito mecánico para cotejar documentación primaria. No se declara Fase 1 cerrada, necesidad de especificación, elegibilidad de fundación, ni se inicia implementación, conformidad, candidatura o contacto.

## Reproducción de trazabilidad (offline)

Utilizar un checkout disponible en la revisión indicada (o materializar exclusivamente los archivos de `fuentes-fijadas.csv` desde ese commit). Ejecutar:

```sh
python3 verificar.py --source-root /ruta/al/checkout
```

El programa compara el contenido original con ambas huellas por archivo, comprueba rutas y límites de líneas, igualdad exacta de salidas versionadas de #160/#173 y cifras explícitas; no ejecuta sus test suites, no instala dependencias, no consulta red. Una diferencia falla; no se corrigen fuentes. En esta copia se verificaron blobs entregados por GitHub y las dos parejas de artefactos. No se redistribuyen ejemplares externos ni se acredita su licencia; cuando se haga el inventario técnico se deberá registrar condición de uso y nivel de consulta de cada fuente.
