# Custodia y titularidad en eventos GS1 EPCIS

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#documento-y-relación) · [Fuentes](fuentes.csv) · [S-0206–0213](../registro-investigacion/bitacora-busquedas.csv)

## Pasajes y alcance

El [catálogo de artefactos normativos](https://ref.gs1.org/standards/epcis/2.0.1/artefacts/) empareja EPCIS 2.0.1 y CBV 2.0.0. Las portadas de ambos PDF consultados indican Release 2.0, junio de 2022. Se fijan las rutas oficiales y los pasajes leídos sin atribuir diferencias a una revisión puntual.

- [SRC-0121 · EPCIS, §7.3.6.4, pp. 64–65](https://ref.gs1.org/standards/epcis/2.0.1/#page=64) y [ObjectEvent, p. 81](https://ref.gs1.org/standards/epcis/2.0.1/#page=81). sourceList y destinationList son listas opcionales sin orden significativo. Cada extremo aporta un tipo y un identificador. Una transferencia puede comprender varios eventos que repiten los mismos extremos previstos. readPoint y bizLocation describen el contexto espacial del paso observado. El destino previsto puede diferir del punto de lectura.
- [SRC-0122 · CBV, §7.4.3, p. 54](https://ref.gs1.org/standards/cbv/2.0.0/#page=54). owning_party identifica a la parte propietaria y possessing_party a quien tiene la posesión física, incluida la prevista en el extremo correspondiente. Aquí «custodia» significa solo posesión física. location designa un lugar físico. CBV recomienda coherencia con el punto de lectura en el extremo pertinente. Un lugar no identifica por sí mismo a ninguna de las dos partes.
- [SRC-0121 · §7.4.1, pp. 74–75](https://ref.gs1.org/standards/epcis/2.0.1/#page=74). eventTime sitúa el hecho y eventTimeZoneOffset expresa el desfase local. recordTime registra la incorporación al repositorio, se ignora en captura y se incluye en consulta. Restar ambas marcas no mide la duración de la titularidad.
- [SRC-0123 · guía, pp. 47–48, tablas 5-5 y 5-6](https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/#page=47). El ejemplo de envío directo distingue intermediario comercial y receptor físico. La guía ilustra la separación. Las definiciones y el alcance de los extremos previstos proceden de los estándares anteriores.

## Contraste sintético

Un objeto ficticio X y dos transferencias distintas. Se fija una observación por transferencia en 2025, con desfase +00:00. Las horas de registro son supuestos de una consulta ficticia. La permanencia entre observaciones forma parte del escenario y requeriría evidencia independiente.

| Hecho y registro | owning_party | possessing_party | location | Interpretación del caso |
| --- | --- | --- | --- | --- |
| 3 de marzo, 10:00 y 10:08 | A → A | A → B | Norte → Sur | B recibe X para almacenarlo. A conserva la titularidad. |
| 7 de marzo, 12:00 y 12:03 | A → C | B → B | Sur → Sur | C adquiere X mientras B lo conserva en el mismo almacén. |

**Control local ejecutado.** Se proyecta un único valor por tipo y extremo para este caso, sin imponer esa cardinalidad al estándar. Las letras son alias, no identificadores para transmisión. Se compara por tipo, nunca por posición en la lista original.

```python
# Extremos por transferencia del mismo objeto ficticio X.
tipos = ('owning_party', 'possessing_party', 'location')
def cambios(origen, destino):
    return ['?' if None in (a,b) else a != b for a,b in zip(origen,destino)]
primero = ('A','A','N')
intermedio = ('A','B','S')
ultimo = ('C','B','S')
print(cambios(primero,intermedio))
print(cambios(intermedio,ultimo))
print(cambios(primero,(None,'B','S')))
otro = ('A','D','S')
print(cambios(otro,ultimo), intermedio == otro)
```

Se obtuvieron cambios (no, sí, sí) y (sí, no, no). Al quitar el propietario de destino del primer paso se obtuvo (?, sí, sí). Su ausencia deja abierta la cuestión. Sustituir B por D al inicio del segundo paso produjo (sí, sí, no) y falló la igualdad con el extremo anterior. Solo contradice la hipótesis local de continuidad sin pasos intermedios. Podría faltar un evento o diferir un destino previsto del efectivo.

**Límite de validación.** Los enlaces de [JSON Schema](https://ref.gs1.org/standards/epcis/2.0.1/artefacts/epcis-json-schema.json), [XSD](https://ref.gs1.org/standards/epcis/2.0.1/artefacts/epcglobal-epcis-2_0.xsd) y [SHACL](https://ref.gs1.org/standards/epcis/2.0.1/artefacts/epcis-shacl.ttl) devolvieron el índice HTML al visor. La descarga directa de los dos primeros recibió 403. Se descartó el [repositorio de borradores](https://github.com/gs1/EPCIS). Queda pendiente validar instancias con los archivos normativos de esa edición. El control compara valores, sin comprobar serialización, titularidad jurídica, continuidad efectiva ni comportamiento de un servicio.

**Contraste.** El [tipo de GLN](identificacion.md#evidencia-por-nivel) delimita qué identifica una clave. El [destino de una partida OCDS](proveedor.md#seis-controles) tampoco acredita quién recibió el objeto. En EPCIS la distinción adicional es qué parte ocupa cada función en cada extremo de la transferencia.
