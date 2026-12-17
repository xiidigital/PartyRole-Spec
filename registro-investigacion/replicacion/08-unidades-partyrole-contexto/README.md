# Tres unidades al traducir un PartyRole

**Candidato aislado para #8.** `main` verificado: `12e87523fd4d682a8de43c349c8c1b42f3e84889`. Los datos y el programa aquí son sintéticos; no modifican `PartyRole-Spec`, `work`, issues ni PR.

## Hallazgo de no duplicación

#8 ya distingue tres lecturas ontológicas: en BFO, rol como continuante específicamente dependiente de un portador; en gUFO, `Role`/`RoleMixin` como tipos antirrígidos; en DnS, rol como concepto definido por una descripción, relacionado con un endurante por `plays`/`played-by`. La [ficha DOLCE](https://github.com/xiidigital/PartyRole-Spec/blob/12e87523fd4d682a8de43c349c8c1b42f3e84889/02-bibliografia/dolce.md) ya advierte que no son unidades equivalentes y que `played-by` no lleva índice temporal.

#29 ya distingue en [ARTS ODM](https://github.com/xiidigital/PartyRole-Spec/blob/12e87523fd4d682a8de43c349c8c1b42f3e84889/02-bibliografia/asignaciones.md#clave-declarada-en-arts) el `PartyRoleTypeCode` de la fila `PartyRoleAssignment`, con `PartyRoleAssignmentID`, `PartyID`, fechas efectiva/expiración y contexto; y en [TMF669](https://github.com/xiidigital/PartyRole-Spec/blob/12e87523fd4d682a8de43c349c8c1b42f3e84889/02-bibliografia/asignaciones.md#contratos-fijados) una entidad PartyRole con `engagedParty`, `role`, `partyRoleSpecification`, `relatedParty`, `status` y `validFor`. El [contraste de episodios](https://github.com/xiidigital/PartyRole-Spec/blob/12e87523fd4d682a8de43c349c8c1b42f3e84889/02-bibliografia/episodios.md) ya examina periodos distintos para una misma parte y función.

No encontré en esos pasajes el caso combinado que sigue: dos portadores con la misma especificación y una segunda asignación del mismo portador a un contexto distinto. El candidato se limita a este borde y a la pérdida de identidad bajo dos proyecciones; no repite la síntesis de #29 ni declara equivalencia entre marcos.

## Correspondencia acotada

| Unidad comparada | Evidencia integrada y localizador | Qué distingue en el caso | Fuerza y límite |
|---|---|---|---|
| **Tipo de rol / especificación** | SRC-0007, evidencias E7.1–E7.2: `Role` y `RoleMixin` son tipos antirrígidos, con distintos principios de identidad. TMF669 v5.0.0, [`PartyRole`](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4737-L4805) (esquema en SRC-0045): `role` es texto que precisa la especificación o puede definir el rol si no hay `partyRoleSpecification`; la referencia a especificación es un campo separado. | Los tres registros comparten `SPEC-VENDOR`/`VENDOR`, por lo que la proyección por tipo da una unidad. | La separación del campo/referencia es formal en el esquema; igualar una etiqueta textual a identidad de una especificación es una decisión de mapeo, no un hecho demostrado. gUFO no se equipara con TMF. |
| **Instancia dependiente del portador** | SRC-0006, E6.1–E6.2: la explicación textual de BFO vincula el rol con un único portador; la clasificación axiomatizada no incluye una cardinalidad local para esa explicación. SRC-0007, E7.1: un tipo compartido puede clasificar a más de un individuo. | P1 y P2 comparten tipo, pero no son el mismo portador. El tipo común no identifica dos roles particulares como uno. | La dependencia de un portador está respaldada por la explicación de BFO; que una implementación OWL rechace múltiples portadores no está probado por esta lectura. Tampoco se resuelve si P2 en C1 y C2 mantiene un mismo rol dependiente o tiene instancias distintas. |
| **Relación/asignación en contexto** | SRC-0111–0112, `Clave declarada en ARTS`: tipo `PartyRoleTypeCode` separado de `PartyRoleAssignmentID`, con FKs de parte/tipo y atributos de estado/fechas; TMF669, `PartyRole`: entidad de contexto con ID y `engagedParty`, más especificación, relación, estado y periodo. DnS E8.1–E8.3 usa `plays`/`played-by` para conectar endurante, rol y descripción contextual. | P1/VENDOR/C1; P2/VENDOR/C1; y P2/VENDOR/C2 son tres filas de asignación (IDs sintéticos diferentes), aunque haya un solo tipo y dos portadores. | Con claves distintas del esquema ARTS, la pérdida de una fila al colapsar IDs es formalmente demostrable para este modelo de registros. En TMF, el ID de PartyRole y `engagedParty` son distinguibles; no se demuestra que una tabla contextual externa se corresponda uno-a-uno con `PartyRole`, ni que DnS `plays` sea la misma relación. DnS tampoco representa aquí el índice temporal. |

### Caso discriminante sintético

Los tres registros de [`registros.json`](registros.json) conservan un mismo tipo y estas asignaciones: `ARTS-A-101 (P1, C1)`, `ARTS-A-102 (P2, C1)` y `ARTS-A-103 (P2, C2)`. La etiqueta VENDOR es igual en todas. C1/C2 y las claves de asignación son identificadores de prueba; no son una extensión afirmada de TMF669. Cada registro incluye un identificador técnico de PartyRole TMF y otro de PartyRoleAssignment ARTS; `ontological_instance_id` queda explícitamente nulo. El verificador exige que los dos espacios de IDs técnicos sean disjuntos y que no se invente ni copie un ID técnico como ID ontológico.

| Proyección | Filas distintas | Información que pierde |
|---|---:|---|
| Tipo `SPEC-VENDOR` | 1 | Los portadores, los tres IDs de instancia/recurso y de asignación, los contextos y sus periodos. |
| Par portador–tipo | 2 | Al agrupar P2/VENDOR, fusiona las filas C1 y C2; pierde sus IDs/contextos/periodos. |
| Asignación contextual identificada | 3 | No colapsa filas; conserva vínculo con P, tipo, contexto e intervalo. |

```mermaid
flowchart TB
  subgraph T["Unidad tipo"]
    T1["SPEC-VENDOR / etiqueta VENDOR"]
  end
  subgraph B["Unidad dependiente del portador · lectura BFO"]
    B1["P1: rol particular dependiente"]
    B2["P2: rol particular dependiente"]
  end
  subgraph A["Unidad de asignación contextual · fixture ARTS/TMF separado"]
    P1["P1"] --> A1["A-101"] --> C1["C1"]
    P2["P2"] --> A2["A-102"] --> C1
    P2 --> A3["A-103"] --> C2["C2"]
  end
  subgraph D["DnS · unidad conceptual y relación plays/played-by"]
    D1["concepto definido por descripción"]
    D2["relación contextual anotada; sin índice temporal"]
  end
```

El diagrama expresa el fixture y los términos reportados en las fichas, no una correspondencia ontológica. En particular, el hecho de que P2 aparezca en dos contextos no decide si hay continuidad temporal de un rol BFO ni si las asignaciones son el mismo evento en TMF.

## Reproducción y manifiesto

Desde este directorio, con Python 3 y sin dependencias externas:

```sh
python3 verificar.py < registros.json
```

El verificador calcula tres proyecciones y asegura los recuentos 1/2/3 y el caso P2/C1+C2. Dos ejecuciones produjeron salidas byte a byte idénticas (`run-1.json`, `run-2.json`; comparación `cmp`). No valida un grafo OWL ni una instancia real del API. [`manifest.json`](manifest.json) fija el `main` consultado, los SHA de blob de GitHub para cada evidencia y las huellas SHA-256 del fixture y su resultado.

## Decisión que cambia y pregunta abierta

El caso hace explícita una pérdida al usar el tipo como identificador de la asignación, y otra al usar solo el par portador–tipo para dos contextos. Esto cambia el criterio de lectura de registros: comparar solo etiquetas o personas no preserva todas las asignaciones contextualizadas. No cambia la conclusión ontológica general de #8; no prueba que las ontologías sean incompatibles, que todas exijan tres objetos, ni qué identidad temporal tendría el rol particular de P2. La próxima decisión para #8 es si esta prueba de pérdida por proyección añade valor frente a los pasajes ya cotejados o queda como anotación de cobertura.
