# Cotejo sintético: W3C ORG Role y TMF669 PartyRole

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [PR #158](https://github.com/xiidigital/PartyRole-Spec/pull/158)

## Fuentes y versiones cotejadas

- W3C, *Organization Ontology* (ORG), Recommendation 2014-01-16, §§2.2, 5.3.4–5.3.5: [versión oficial](https://www.w3.org/TR/2014/REC-vocab-org-20140116/). El texto distingue la clase `org:Role` del recurso relacional `org:Membership`, mediante cuyo `org:role` se expresa un rol dentro de una membresía.
- TM Forum, TMF669 *Party Role Management* v5.0.0: [YAML fijado al commit `c55514aa2c28b5f63e328395b747457148800f99`](https://github.com/tmforum-apis/TMF669_PartyRole/blob/c55514aa2c28b5f63e328395b747457148800f99/TMF669-Party_Role_Management-v5.0.0.oas.yaml#L4737-L4805). Esquema `#/components/schemas/PartyRole`; descripción `#/components/schemas/PartyRole/allOf/1/description`; propiedades `.../properties/role` y `.../properties/engagedParty` (además de `partyRoleSpecification`, `validFor` y `status`). La definición lo presenta como el papel que una parte desempeña en un contexto.

## Reproducción

Requiere Python 3.8 o posterior; el script usa solo la biblioteca estándar. Se ejecutó con Python 3.12.14. Desde este directorio:

```sh
tmpdir=$(mktemp -d)
python3 verificar.py entrada.json > "$tmpdir/run-1.json"
python3 verificar.py entrada.json > "$tmpdir/run-2.json"
cmp "$tmpdir/run-1.json" "$tmpdir/run-2.json"
cmp "$tmpdir/run-1.json" resultado.json
cmp "$tmpdir/run-2.json" repeticion.json
sha256sum -c SHA256SUMS
rm -r "$tmpdir"
```

`entrada.json` fija el fixture 1.0.0 y las versiones de fuente; `verificar.py` fija el procedimiento 1.0.0; `resultado.json` y `repeticion.json` son las salidas de referencia obtenidas en dos corridas byte a byte iguales. `SHA256SUMS` fija las huellas de los cuatro archivos. Las salidas deben ser estables; el script no registra hora ni otros datos variables.

## Qué mide

El verificador comprueba los datos explícitos del fixture: un registro de clase/etiqueta `org:Role`, dos `org:Membership` que la refieren, y dos proyecciones sintéticas TMF `PartyRole` con la misma etiqueta textual de rol y participantes distintos. Espera los conteos 1, 2 y 2, respectivamente, y que la relación SKOS no esté afirmada. Los identificadores y la etiqueta son locales y sintéticos.

Este es un control de conteo/estructura de una entrada JSON propia. No analiza RDF/Turtle, no ejecuta razonador OWL, no valida el YAML o una instancia contra TMF669, no declara conformidad, y no prueba que `org:Membership` y TMF `PartyRole` sean equivalentes. Tampoco demuestra una asignación real ni ejercicio observado. La decisión editorial es no afirmar `skos:exactMatch` ni otra relación SKOS entre `org:Role` y el esquema/recurso contextual TMF `PartyRole` mientras sus unidades no estén equiparadas.
