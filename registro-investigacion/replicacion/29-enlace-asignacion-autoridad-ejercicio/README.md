# Enlace entre asignación, autoridad y ejercicio

**PR-10 · [issue #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · coordinación [#76, reclamo de este bloque](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7823191660).**

## Pregunta acotada

¿Qué afirmación sobrevive cuando se traducen, entre registros, una designación, una función que un documento atribuye a una parte y un acto de esa misma parte? El hueco no es volver a medir la pérdida de campos de [#160](https://github.com/xiidigital/PartyRole-Spec/pull/160) o [#166](https://github.com/xiidigital/PartyRole-Spec/pull/166): es comprobar que identidad coincidente, función documental y acto observado no se conviertan por una unión implícita en mandato ni en ejercicio «por virtud del cargo».

## Evidencia y nivel

| Evidencia ya registrada | Edición/localizador y alcance comprobado | Lo que no prueba |
|---|---|---|
| [H. Res. 15](https://www.govinfo.gov/content/pkg/BILLS-118hres15eh/html/BILLS-118hres15eh.htm), comunicada como elección de Raskin al comité; comunicado de su oficina sobre *Ranking Member*; transcripción visual reportada para roster y Vote 001 | La resolución adoptada el 10-ene-2023 elige a Raskin al Committee on Oversight and Accountability, no al cargo *Ranking Member* ([#169, ficha](https://github.com/xiidigital/PartyRole-Spec/blob/184bea100dfc41d479845b7598de8b100076313f/registro-investigacion/replicacion/29-comite-nominal-raskin/README.md)). El comunicado del 22-dic-2022 reporta la selección como *Ranking Member*. El [cotejo visual registrado en #29](https://github.com/xiidigital/PartyRole-Spec/issues/29#issuecomment-7821663387) informa que roster y Vote 001 muestran a Raskin, con rótulo *Ranking Member*, y marca Aye para la enmienda n.º 1, rechazada 19–23. | La observación visual es evidencia reportada para esa consulta: no se archivaron los PDF, no se fijó su huella y no es reproducible offline. La coincidencia de persona, comité, rótulo y evento no identifica una asignación compartida entre documentos ni prueba que el voto se emitiera en virtud del cargo, una facultad o un mandato. GPO es una corroboración distinta. |
| Open-edi, serie ISO/IEC 15944, fichas de fuente existentes | [SRC-0040, 15944-4:2015, ed. 2](../../../02-bibliografia/open-edi.md#evidencia-por-parte): §§3.1, 3.3, 3.65; §5.1 figs. 5–6; §5.7 fig. 18/regla 11; §§6.1–6.2 y 7.1–7.2. [SRC-0160, 15944-1:2025, ed. 3](../../../02-bibliografia/open-edi.md#evidencia-por-parte): §§6.2.2–6.2.5, reglas 29–32. [SRC-0168, 15944-9:2023, ed. 2](../../../02-bibliografia/open-edi.md#evidencia-por-parte): §§5.3, 6.3.3–6.3.5 y 7.3. El registro ya distingue agente/tercero, delegación y restricciones, contexto de colaboración, reglas de transacción, eventos y trazabilidad de persona. | Estas síntesis de pasajes no convierten una etiqueta de agente en prueba de una delegación concreta ni hacen de un evento un mandato o una asignación vigente. No se afirma lectura adicional ni conformidad de un intercambio. |
| UBL 2.1 e instancias validadas previamente | [UBL 2.1, OASIS Standard, 04-nov-2013](../../../02-bibliografia/instancias.md#validación-xsd-ubl-21-2026-12-14): `InvoiceType` contiene `cac:AccountingSupplierParty` 1..1; la inspección de instancias y XSD se limita a los artefactos allí enumerados. En [#160](../29-partyrole-traduccion-direccional/README.md#matriz-de-traducción), `AccountingSupplierParty` se trata como función contable declarada en ese Invoice. | El rol de proveedor contable en el documento no proporciona ID de asignación, intervalo laboral, mandato ni prueba de que la entrega se ejecutó. El presente paquete no vuelve a validar XSD/EN 16931 ni reproduce esos documentos. |

Los enlaces a las fichas son la procedencia versionada del contraste. Los valores del fixture son datos sintéticos o transcripciones mínimas ya asentadas; el verificador prueba únicamente reglas explícitas de inferencia. No descarga, archiva ni extrae fuentes.

## Regla de lectura del ensayo

Se mantienen separadas cinco salidas: selección/designación documentada; función o estado mostrado por una fuente; función declarada dentro de un documento; participación en un evento; y autoridad/mandato para una acción. “No acreditado” significa que este conjunto de evidencia no lo establece, no que el hecho sea falso. “Ejercicio del rol” exige, para este fixture, una asignación identificada y vigente, y un evento de la misma parte, contexto e intervalo que referencie esa asignación de forma explícita. Es una condición de análisis local, no una regla universal atribuida a Open-edi o UBL.

El control contrasta cuatro situaciones:

1. **Raskin:** una resolución selecciona al miembro para el comité; un comunicado informa la selección como *Ranking Member*; el roster y el voto se observaron visualmente en una consulta previa; el voto prueba participación reportada, pero no está enlazado a un ID de asignación o mandato.
2. **UBL:** una factura sintética declara P como proveedor contable; no se añade un registro de asignación ni de mandato. La salida conserva solo la función declarada en ese documento.
3. **Mandato y acto sin asignación enlazada:** un instrumento sintético explícito delimita a quién, para qué acción, contexto e intervalo faculta; el acto coincide con ese alcance, pero no referencia una asignación. La autoridad queda respaldada dentro del alcance sintético y no hay ejercicio de rol establecido. Un control adicional conserva el instrumento sin evento.
4. **Acto enlazado:** un registro sintético identifica asignación, parte, contexto e intervalo, y el evento la referencia. Esto habilita únicamente la conclusión sintética de ejercicio; no crea por sí mismo un mandato legal.

Las mutaciones quitan el enlace al ID de asignación, desajustan contexto/fecha o eliminan el mandato. Deben cambiar solo la inferencia dependiente de esa evidencia; el acto o la asignación restante no desaparecen.

```mermaid
flowchart LR
  H[H. Res. 15<br/>selección al comité] --> S[Selección documentada]
  C[Comunicado<br/>reporta Ranking Member] --> R[Estado/rol reportado]
  V[Vote 001<br/>participación visual reportada] --> E[Acto en contexto]
  R -. sin ID común o enlace explícito .-> E
  U[UBL Invoice<br/>AccountingSupplierParty] --> F[Función declarada en documento]
  F -. no implica .-> M[Mandato / facultad]
  A[Asignación identificada y vigente] --> X{¿Evento la referencia<br/>en contexto e intervalo?}
  E --> X
  X -->|sí, en el fixture| EX[Ejercicio del rol documentado]
  X -->|no / evidencia insuficiente| ND[Ejercicio no establecido]
  M -. independiente de .-> EX
```

## Reproducción

Requiere Python 3, sin dependencias. En esta carpeta:

```sh
python3 verificar.py --check-references > /tmp/enlace-fresh-1.json
python3 verificar.py --check-references > /tmp/enlace-fresh-2.json
cmp /tmp/enlace-fresh-1.json run-1.json
cmp /tmp/enlace-fresh-2.json run-2.json
cmp run-1.json run-2.json
sha256sum -c SHA256SUMS
```

`--check-references` serializa la salida como UTF-8, la compara como bytes con `read_bytes()` contra ambos JSON versionados y falla si difiere. También escribe el resultado por `sys.stdout.buffer`; la redirección a `/tmp` permite comparar el flujo de salida sin normalización de saltos de línea y no sobrescribe los controles. Cada ejecución verifica mutaciones internas: retirar un instrumento del caso con acto conserva la participación reportada pero cambia autoridad de respaldada a no establecida; cambiar contexto, acción, sujeto o vencimiento del mandato revoca ese respaldo en el fixture. Para ejercicio, quitar enlace, capacidad, contexto o vigencia impide la conclusión. Si ambos valores de capacidad son nulos, tampoco hay ejercicio: el verificador exige valores presentes antes de comparar, y no permite que `None == None` funcione como enlace.

### Control negativo del registro de referencia

Esta comprobación cambia solo una nota en una copia temporal y recalcula su manifiesto. La integridad local queda coherente, pero la salida calculada difiere de `run-1.json`/`run-2.json` y `--check-references` debe fallar. No altera los controles versionados:

```sh
tmp=$(mktemp -d)
cp README.md cases.json verificar.py run-1.json run-2.json SHA256SUMS "$tmp"/
python3 - "$tmp/cases.json" <<'PY'
import json, pathlib, sys
p = pathlib.Path(sys.argv[1])
d = json.loads(p.read_text(encoding="utf-8"))
d["provenance_note"] += " Mutación negativa de integridad."
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
PY
cd "$tmp"
sha256sum README.md cases.json verificar.py run-1.json run-2.json > SHA256SUMS
sha256sum -c SHA256SUMS
if python3 verificar.py --check-references > /tmp/enlace-mutado.json; then
  echo "ERROR: la mutación pasó la comparación de referencia"; exit 1
else
  echo "PASS: la mutación se detectó aunque SHA256SUMS sea coherente"
fi
```

### Control negativo CRLF

Este control convierte solo `run-1.json` a CRLF en una copia temporal y recalcula allí el manifiesto. Así, la huella queda coherente con la copia mutada, pero la comparación binaria de la salida fresca debe detectar la diferencia de bytes. Los archivos de referencia versionados permanecen intactos:

```sh
tmp=$(mktemp -d)
cp README.md cases.json verificar.py run-1.json run-2.json SHA256SUMS "$tmp"/
python3 - "$tmp/run-1.json" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
data = p.read_bytes()
assert b"\n" in data and b"\r\n" not in data
g = data.replace(b"\n", b"\r\n")
assert g != data
p.write_bytes(g)
PY
cd "$tmp"
sha256sum README.md cases.json verificar.py run-1.json run-2.json > SHA256SUMS
sha256sum -c SHA256SUMS
if python3 verificar.py --check-references > /tmp/enlace-crlf.json 2>/tmp/enlace-crlf.err; then
  echo "ERROR: CRLF pasó la comparación binaria"; exit 1
else
  grep -F "difiere byte a byte de run-1.json" /tmp/enlace-crlf.err
  echo "PASS: CRLF detectado aunque SHA256SUMS sea coherente"
fi
```

## Resultado y límites

El resultado distingue: selección al comité y reporte del estado *Ranking Member*; participación Aye reportada visualmente; función contable declarada en el Invoice; mandato sintético con acto coincidente pero sin asignación enlazada; y ejercicio sintético con asignación explícita pero sin mandato. El nombre común no sustituye a un identificador de asignación ni a la evidencia de alcance. La prueba no certifica ninguna norma, no valida instancias UBL, no convierte las transcripciones de #169 en datos archivados, no verifica legalidad de un mandato y no establece autoridad o ejercicio en el caso Raskin. #169 conserva su P1 de conservación/cotejo reproducible pendiente; #29 sigue abierto.
