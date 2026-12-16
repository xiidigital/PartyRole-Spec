# Fase 0: verificación del piloto y criterios de salida

[Hoja de ruta](../ROADMAP.md) · [Protocolo](../01-protocolo-investigacion/protocolo-investigacion.md) · [E-05 y E-06](../01-protocolo-investigacion/enmiendas.md) · [#2: método](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [#3: fuentes](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [#8: ontologías](https://github.com/xiidigital/PartyRole-Spec/issues/8) · [#29: modelos y estándares](https://github.com/xiidigital/PartyRole-Spec/issues/29)

Corte: 15 de diciembre de 2026, Ciudad de México. Se comprueba si el instrumento está preparado para el estado del arte. Eso no equivale a terminar el mapa de literatura, afirmar saturación del rastreo ni modificar el protocolo. El resultado distingue controles reproducidos en este corte, lecturas documentadas anteriormente y trabajo pendiente.

## Piloto: décimo registro nuevo

Se usaron las dos exportaciones ya archivadas, sin repetir la consulta. Hay 100 filas de OpenAlex y 100 de Crossref, con procedencias independientes. En las posiciones 1–10 de OpenAlex se conservan las decisiones históricas: un duplicado de SRC-0002 (W7250647378), nueve registros nuevos, una exclusión E1 y ocho pases de primera etapa. El requisito operativo de #2 dice diez **registros distintos después del cruce con las semillas**; no diez títulos incluidos en síntesis.

Para completar la prueba se tomó, sin salto de orden, **la posición 11**: W3012288473, Charlotte Witt, 2020, *What Explains Social Role Normativity?*, [DOI 10.4324/9780429435393-7](https://doi.org/10.4324/9780429435393-7). Es un capítulo diferente de *Social Goodness* (2023), W4381888725, DOI 10.1093/oso/9780197574799.001.0001. No coincide con ninguno de los títulos de las tres semillas. Primera etapa **P** por pertinencia potencial a normatividad de roles, sustentada en el título y la ficha archivada; **sin decisión de inclusión en segunda etapa**. No se leyó el capítulo completo ni se usa la lectura del libro de 2023 como sustituto. No se altera el CSV histórico.

| Corte | Entradas | Duplicados respecto de semillas | Nuevas | Exclusión E1 | Pase P |
|---|---:|---:|---:|---:|---:|
| Original, rango 1–10 | 10 | 1 | 9 | 1 | 8 |
| Complemento, rango 11 | 1 | 0 | 1 | 0 | 1 |
| Control combinado | 11 | 1 | 10 | 1 | 9 |

**Segunda etapa, criterio separado.** El corte histórico publicado tenía cuatro inclusiones y cuatro pases pendientes. El [cotejo documental](https://github.com/xiidigital/PartyRole-Spec/blob/02efe454575a944da793ef509e51448bcb264a2e/02-bibliografia/cotejo-documental-77-83.md) y el [dictamen de #2](https://github.com/xiidigital/PartyRole-Spec/issues/2#issuecomment-7716744869) respaldan seis inclusiones dirigidas (las cuatro anteriores, Trubina y el libro de Witt), más dos casos fuera de la lectura por falta de acceso (Fales y Natanson): eso no es exclusión por falta de pertinencia. Se conserva esta conciliación como propuesta de segunda etapa, no como modificación retroactiva de los registros. Si se añade el capítulo de 2020 al conjunto de pases, permanece uno sin veredicto. [Petersen et al. 2015 fue cotejado](https://github.com/xiidigital/PartyRole-Spec/issues/77#issuecomment-7716470370) y el [balance](balance-piloto.md#cotejo-de-guías-src-0004-y-src-0005-2026-12-12) ya documenta el antecedente de 2008. Esto no ratifica E-06.

### Cómo comprobar el recuento

Desde la raíz, con Python 3 estándar. La decisión de la posición 11 procede del criterio explicitado arriba; el programa verifica identidades, orden y aritmética, no decide pertinencia ni consulta la red.

```python
import csv
from collections import Counter
from pathlib import Path

base = Path("registro-investigacion")
exports = base / "exportaciones"

def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

openalex = read(exports / "2026-12-12-openalex-social-roles-ontology-pagina-1.csv")
crossref = read(exports / "2026-12-12-crossref-social-roles-ontology-pagina-1.csv")
assert (len(openalex), len(crossref)) == (100, 100)
assert [int(item["orden"]) for item in openalex[:11]] == list(range(1, 12))
pilot = {row["id"]: row for row in read(base / "piloto.csv")}
assert len(pilot) == 13
subset = openalex[:11]
assert len({row["id_openalex"] for row in subset}) == len(subset)
dois = [row["doi"].lower() for row in subset if row["doi"]]
assert len(dois) == len(set(dois)) == 9
counts = Counter(pilot[row["id_openalex"]]["etapa1"] for row in subset[:10])
assert counts == {"D": 1, "E1": 1, "P": 8}
assert pilot["W7250647378"]["duplicado_de"] == "SRC-0002"
extra = subset[10]
assert extra["id_openalex"] == "W3012288473"
assert extra["doi"] == "10.4324/9780429435393-7"
assert extra["id_openalex"] not in pilot
counts["P"] += 1
assert len(subset) - counts["D"] == 10
print(dict(sorted(counts.items())))
```

Salida esperada: `{'D': 1, 'E1': 1, 'P': 9}`. En este corte se verificó el mismo recuento sobre las dos exportaciones con un lector de CSV en memoria; el fragmento permite repetirlo con los archivos versionados.

## Open-edi frente a cuatro casos ya documentados

Lectura comparada de casos existentes, no nuevas corridas de validadores. Se formula la misma pregunta en cada caso: **qué evidencia distingue la parte que actúa, la función que desempeña y la facultad que tiene para actuar por otra parte**. La separación entre agente y tercero independiente procede del [cotejo de 15944-4:2015 §5.7, regla 11](https://github.com/xiidigital/PartyRole-Spec/issues/110#issuecomment-7760127341); la Parte 1 §6.2.5 explicita las condiciones de delegación.

| Caso | Evidencia explícita | Aproximación útil | Contraejemplo y límite |
|---|---|---|---|
| [BPMN: dos compras y un reenvío](../02-bibliografia/procesos.md#prueba-reproducible) | Referencias separadas de entidad y función; correlación con una instancia del proceso. | Conservar la entidad, el papel y el episodio al comparar el remitente con el agente de Open-edi. | Enviar dos mensajes no acredita dos compras ni representación; la facultad solo procede de la constancia supuesta. |
| [PROV-O: dos actividades por cuenta de otra parte](../02-bibliografia/delegacion.md#control-de-contexto) | La delegación cualificada identifica a la parte representada y puede situar la actuación por actividad. | Comparar actividad observada y ámbito de mandato sin tratarlos como un solo dato. | Dos nodos de delegación pueden corresponder a un solo instrumento; excluir una actividad del ámbito no cambia el grafo observado. |
| [EPCIS: funciones en extremos de transferencia](../02-bibliografia/epcis.md#contraste-sintético) | Los extremos asocian identificadores y tipos de parte o ubicación a eventos. | Comparar funciones contextuales, conservando evento, extremo y tipo. | Omitir el propietario de destino no demuestra que no haya propietario, que coincida con el anterior ni quién tenía mandato. |
| [UBL 2.1: proveedor y beneficiario](replicacion/29-ubl/UBL21-XSD/README.md#lectura-conceptual-para-parties-y-roles) | El documento distingue funciones contables o de pago; validez XSD solo controla estructura. | Mantener separados la parte, la función documental y la operación referenciada. | Declarar un beneficiario distinto no prueba propiedad de cuenta, cesión ni mandato de cobro. |

**Resultado del contraste:** no hay equivalencia automática entre participación técnica, función documental, delegación de procedencia y facultad de representar. Los cuatro casos apoyan mantener evidencia de actuación y evidencia del mandato por separado. No prueban que todos los modelos necesiten la misma implementación ni que falte necesariamente un estándar.

<a id="dictamen-de-salida"></a>

## Dictamen de salida del corte previo a integrar

| Condición | Resultado a este corte | Pendiente verificable |
|---|---|---|
| Alcance, preguntas, fuentes, criterios y síntesis documentados | El protocolo y la hoja de ruta existen; las revisiones permanecen trazables. | Mantener E-05 vigente y E-06 como propuesta mientras no haya decisión registrada. No confundir cierre de piloto con cierre del mapeo. |
| Piloto de recuperación y selección (#2) | Dos procedencias separadas, diez registros nuevos y cotejo de las dos guías. Se registran los pases sin acceso sin recodificarlos como irrelevantes. | Conciliar formalmente las decisiones de segunda etapa sin alterar el CSV histórico; capítulo de rango 11 sin lectura a texto completo. |
| Fuentes y hallazgo provisional (#3, #8) | Tres semillas leídas, y Turner y Mizoguchi cotejados ([#82](https://github.com/xiidigital/PartyRole-Spec/issues/82#issuecomment-7716477249), [#83](https://github.com/xiidigital/PartyRole-Spec/issues/83#issuecomment-7716475942)). El [control de #8](https://github.com/xiidigital/PartyRole-Spec/issues/8#issuecomment-7710090037) limita la lectura al artefacto estático. | Conciliar la ficha F-0001: no presentar ambos textos como aún ausentes ni atribuir a DnS una vacancia demostrada; falta una prueba de vacancia distinta de ausencia de titular declarado. No se acredita saturación del rastreo. |
| Estándares y modelos (#29) | #110 cerrado, cuatro contrastes anteriores aplicados, evidencia y límites diferenciados. | Revisar e integrar los registros de Open-edi de #128 y sus correcciones. Las entradas puntuales de la Parte 7 no equivalen a evidencia verificada. No se modifica el alcance del #29. |
| Cierre de fase | **No declarado en este corte.** | Verificar los cambios integrados y los estados de las líneas antes de marcar la salida. PR-11 / #119 es una evaluación complementaria, no una candidatura ni un criterio nuevo de salida. |

```mermaid
flowchart LR
  P["Piloto: 10 registros nuevos"] --> C["Verificar decisiones y registros"]
  F["Fuentes y límites de F-0001"] --> C
  E["Contrastes y revisiones de #29"] --> C
  C --> S{"¿Criterios conciliados en main?"}
  S -- "No" --> A["Trabajo de fase 0"]
  S -- "Sí" --> T["Registrar salida y pasar al estado del arte"]
```

## Verificación final y relevo a fase 1

**Decisión del 16 de diciembre de 2026 (CDMX): fase 0 metodológica completada.** La [hoja de ruta](../ROADMAP.md) separa consolidación y protocolo de la ejecución del estado del arte. Se verificó el árbol integrado en [`7337de2`](https://github.com/xiidigital/PartyRole-Spec/tree/7337de2269f321d55eead01347c550fe2263bb00), después de [#125](https://github.com/xiidigital/PartyRole-Spec/pull/125), [#127](https://github.com/xiidigital/PartyRole-Spec/pull/127), [#128](https://github.com/xiidigital/PartyRole-Spec/pull/128) y [#129](https://github.com/xiidigital/PartyRole-Spec/pull/129). La resolución de solapamientos conserva la nomenclatura, los alcances de evidencia, los historiales y las dos entradas de bitácora. El dictamen anterior se mantiene como corte histórico.

- **Antecedentes y preguntas:** [PR-01 · #4](https://github.com/xiidigital/PartyRole-Spec/issues/4) completado como consolidación documental. Se conservan los límites de atribución retrospectiva y las [preguntas vigentes](../00-proyecto/preguntas-investigacion.md).
- **Búsqueda y selección:** se ejecutó el programa de esta página desde una copia de los archivos integrados. Resultado: 100 filas por índice; en OpenAlex, 11 entradas de control, 1 duplicada y 10 nuevas, de las cuales 1 E1 y 9 P. El [registro conciliado](piloto-cierre-fase-0.csv) preserva las decisiones históricas y muestra por separado la lectura posterior. La segunda comprobación del décimo registro distinto confirmó que el título y su DOI corresponden a un capítulo de 2020, distinto del libro de 2023; mantiene P y A, no inclusión a texto completo. Se preservaron las exportaciones y el instrumento histórico.
- **Extracción y síntesis:** hay [pasajes de las semillas](../02-bibliografia/semillas.md), [registro de hallazgos](../08-vacios-investigacion/registro-hallazgos.md) y controles de [comparación por caso](#open-edi-frente-a-cuatro-casos-ya-documentados). Se verificaron 159 IDs bibliográficos únicos, las 13 claves de Open-edi, las ocho huellas del paquete derivado de EPCIS y la coincidencia de sus dos trazas conservadas. Esto no constituye una ejecución nueva del validador.
- **Límites trasladados:** de los nueve pases, seis están incluidos **en el piloto dirigido**, dos no pudieron leerse (Fales y Natanson, no excluidos por contenido) y uno permanece A por falta de lectura completa (Witt 2020). No se declara un corpus final, saturación del rastreo, acuerdo entre revisores ni conformidad normativa. E-05 queda operativa para fase 1; E-06 sigue propuesta.

**Trabajo de fase 1:** ampliar la recuperación reproducible bajo E-05 y justificar los niveles de evidencia en la síntesis primaria. [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [#8](https://github.com/xiidigital/PartyRole-Spec/issues/8) conservan la investigación de fuentes y ontologías; [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) conserva el contraste sustantivo bajo su alcance vigente, incluidas las entradas de Parte 7 no cotejadas. [#119](https://github.com/xiidigital/PartyRole-Spec/issues/119) permanece complementario. No se inicia implementación ni se reabre Scopus.
