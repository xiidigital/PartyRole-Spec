# F-0001 · Homonimia contextual: definición frente a reutilización declarada

**Prueba conceptual sintética y reproducible.** Corte: 25-12-2026, America/Mexico_City. Base de evidencia previamente integrada: `e28a2fb84baf4e496614e932b96afcaa46c3fc54`. Complementa el [caso H en #3](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-8057985974) y la [matriz de cuatro pruebas de F-0001](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-8058816165). F-0001 conserva carácter provisional.

## Pregunta concreta

¿Coincidir portador, etiqueta y referencias contextuales basta para saber si dos descripciones declaran dos conceptos de rol o reutilizan explícitamente uno? No. Se contraponen dos registros locales con proyección observacional idéntica, pero diferente enlace declarativo. La unidad de conteo es el concepto identificado **dentro del conjunto sintético**, no un particular de rol ni una asignación probada.

En ambos casos, P-17 figura con el rótulo «revisor» en las descripciones D-A y D-B, asociadas a ORG-A y ORG-B respectivamente. Los identificadores de descripción, el portador, la etiqueta y los contextos permanecen constantes; sólo cambia el enlace declarado de D-B. No se presupone que contextos distintos impongan conceptos distintos, ni que una descripción reutilizadora no pueda imponer requisitos contextuales propios.

| Caso | D-A | D-B | Conceptos explícitamente definidos observados | Conteo local resuelto | Referencias contextuales |
|---|---|---|---:|---|---:|
| H1 | Define C-A | Define C-B | 2 | 2 | 2 |
| H2 | Define C-A | Reutiliza C-A | 1 | 1 | 2 |
| HN | Define C-A | Sin vínculo declarado | 1 | ND | 2 |

La última columna cuenta filas contextuales en el ejemplo, no relaciones de membresía, desempeño o ejercicio real. HN conserva la definición observada de C-A, pero no establece el número total de conceptos referidos porque el enlace de D-B no está acreditado. ND significa no determinado por la evidencia disponible; no es cero ni un concepto adicional.

```mermaid
flowchart LR
  A1["H1 · D-A en ORG-A"] -->|"define"| CA1["C-A"]
  B1["H1 · D-B en ORG-B"] -->|"define"| CB1["C-B"]
  A2["H2 · D-A en ORG-A"] -->|"define"| CA2["C-A"]
  B2["H2 · D-B en ORG-B"] -->|"reutiliza"| CA2
  A3["HN · D-A en ORG-A"] -->|"define"| CA3["C-A"]
  B3["HN · D-B en ORG-B"] -. "sin vínculo acreditado" .-> ND["ND"]
  A1 & B1 & A2 & B2 & A3 & B3 -. "proyección" .-> P["P-17, revisor, ORG-A / ORG-B<br/>dos referencias en cada caso"]
```

## Anclajes y diferencia respecto de pruebas anteriores

- [SRC-0142/0143 · DOLCE-Lite y ExtendedDnS v397, evidencia E8.1–E8.3](https://github.com/xiidigital/PartyRole-Spec/blob/e28a2fb84baf4e496614e932b96afcaa46c3fc54/02-bibliografia/dolce.md): líneas 468–497, 920–968, 2235–2245 y 1525–1535; el cotejo integrado distingue concepto, descripción, clasificación y contexto. E8.1 expresa la dependencia de una descripción, no la regla de conteo ni identidad global de este fixture.
- [SRC-0145 · Vieu, Borgo y Masolo (2008), §§3.1–3.2](https://github.com/xiidigital/PartyRole-Spec/blob/e28a2fb84baf4e496614e932b96afcaa46c3fc54/02-bibliografia/salientes-prioritarias.md#vieu-borgo-y-masolo-2008-concepto-reificado-y-qua-entidad), DOI 10.3233/978-1-58603-923-3-121. El cotejo de §3.1 documenta el carácter intensional y convencional del concepto y la definición mediante una descripción. Aquí se representa la alternativa de reutilización declarada como un dato local, no como un axioma citado de esa fuente. No se reproduce su texto ni se trasladan compromisos multiplicativistas de §3.2 a los demás marcos.
- [#156](https://github.com/xiidigital/PartyRole-Spec/pull/156) cuenta un tipo fijado, pares portador–tipo y filas de asignación contextual; [#160](https://github.com/xiidigital/PartyRole-Spec/pull/160) prueba pérdidas de traducción con el tipo/rótulo fijado; [#166](https://github.com/xiidigital/PartyRole-Spec/pull/166) recupera el conjunto de filas de procedencia por enlace explícito. Ninguno varía aquí el modo «define»/«reutiliza» manteniendo invariables las dos descripciones.
- [#201](https://github.com/xiidigital/PartyRole-Spec/pull/201) trata cualificación, asignación, facultad y acto; [#209](https://github.com/xiidigital/PartyRole-Spec/pull/209), fin de asignación y revocación; [#221](https://github.com/xiidigital/PartyRole-Spec/pull/221), parte colectiva e integrante ejecutor. No se duplican esos controles.
- Vacancia y falta de ejercicio ya están en el [fixture específico de #8](https://github.com/xiidigital/PartyRole-Spec/blob/e28a2fb84baf4e496614e932b96afcaa46c3fc54/registro-investigacion/replicacion/08-cobertura-vacancia-ejercicio/README.md); los dos episodios y rectificaciones en [#32](https://github.com/xiidigital/PartyRole-Spec/pull/32) y [#47](https://github.com/xiidigital/PartyRole-Spec/pull/47). El alcance aquí se limita a H1/H2/HN.

## Controles

La salida se calcula mediante `verificar.py`, sólo biblioteca estándar Python, sin red. El programa calcula la proyección a los campos `portador`, `etiqueta`, `contexto` y cuenta conceptos por identificador enlazado. Sólo dentro del pequeño universo declarado exige una definición acreditada única por identificador; todos los enlaces explícitos de reutilización deben resolver a alguna definición del conjunto para acreditar el conteo completo. No se infiere una referencia ausente a partir de etiquetas o contexto.

| Control | Condición comprobada |
|---|---|
| C1 | Las proyecciones H1 y H2 coinciden. |
| C2 | Conteos locales resueltos 2 y 1, respectivamente. |
| C3 | Dos referencias contextuales en los dos casos. |
| C4 | Permutar las filas de H2 conserva el resultado. |
| N1 | Omitir el vínculo de D-B conserva la proyección y produce ND. |
| N2 | Reutilizar un identificador sin definición acreditada produce ND. |
| N3 | Cambiar el contexto rompe la igualdad de las proyecciones. |
| N4 | Rechazar dos definiciones del mismo identificador dentro de este universo sintético. |
| N5 | Rechazar una clase de enlace no admitida. |
| N6 | Rechazar identificador duplicado de descripción. |

N4 y N6 son controles de consistencia de esta entrada, no restricciones universales de DnS. Cada mutación se aplica a una copia independiente; no altera el caso fuente.

## Reproducción y estado de las salidas

`salida-esperada-previa.json` se escribió a partir de la tabla y los controles especificados **antes de ejecutar el verificador**, no es una traza. `salida-observada.json` y `salida-observada-repeticion.json` son los resultados realmente obtenidos al ejecutar con Python 3.12.16. Las dos ejecuciones superaron 10/10 controles; las tres salidas coinciden byte por byte.

Desde este directorio:

```sh
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
python3 verificar.py casos.json > "$tmpdir/run-1.json"
python3 verificar.py casos.json > "$tmpdir/run-2.json"
cmp "$tmpdir/run-1.json" "$tmpdir/run-2.json"
cmp "$tmpdir/run-1.json" salida-observada.json
cmp "$tmpdir/run-2.json" salida-observada-repeticion.json
cmp salida-esperada-previa.json salida-observada.json
sha256sum -c SHA256SUMS
```

## Límites

Evidencia y lógica acotadas: los identificadores y enlaces son datos inventados por diseño. Los conteos no demuestran que P-17 realmente desempeñe el rol, cuántos particulares dependientes BFO existan, cuántos tipos gUFO, qué identidad ontológica persista, identidad/asignación de posiciones o autoridad. Tampoco se demuestra equivalencia DnS–Vieu, satisfacción de axiomas OWL, unicidad universal de la descripción definitoria ni conformidad de ninguna implementación. No hay razonador OWL/RDF, servicio, implementación PartyRole ni nueva decisión científica E-05. F-0001 y #3 permanecen abiertos.
