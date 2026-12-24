# Cotejo de procedencia R2, ordinales 31–150

Seguimiento: #131. [Reclamo en #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7866382619). El cotejo es aditivo; no cambia #184 ni la selección. Compara los extractos y registros de #194–#197 directamente con los lotes canónicos 02–04 de #184, no solo con manifiestos que dicen usar esos lotes.

| PR | Ordinales | Qué archivo se cotejó |
| --- | --- | --- |
| #194 | 31–60 | Registros |
| #195 | 61–90 | Registros y extracto |
| #196 | 91–120 | Registros y extracto |
| #197 | 121–150 | Registros y extracto |

**Resultado:** las 120 filas coinciden en ordinal, ID OpenAlex, DOI, SRC e ID de semilla, página, posición y pares de procedencia. Son 1,680 comparaciones en siete archivos; no son 210 obras nuevas. El tramo 121–150 no comparte ID ni DOI con las 150 claves previas: 30 de B1 y ordinales 1–30 del CSV canónico, más 31–120 cotejados aquí. La mutación de un ID y DOI produjo una coincidencia por clave, y el cambio de posición de origen se detectó sin editar la fuente.

```mermaid
flowchart LR
  C["CSV canónicos #184"] --> X["Cotejo de ocho campos"]
  P["Registros y extractos #194–#197"] --> X
  X --> R["120 ordinales concordantes"]
  R --> Y["Cruce: 150 claves previas vs. 30 de #197"]
  Y --> Z["0 IDs / 0 DOI compartidos"]
```

## Reproducción

El script solo usa Python 3 y Git locales. Requiere los cinco commits públicos fijados al inicio del código. Si no están en el clon, traerlos por SHA desde el remoto del repositorio (sin ejecutar ninguna consulta bibliográfica). Desde la raíz:

```sh
p=registro-investigacion/replicacion/fase-1-roles/procedencia-r2-031-150-20261219
python3 "$p/verificar.py" > /tmp/procedencia-r2-031-150-a.json
python3 "$p/verificar.py" > /tmp/procedencia-r2-031-150-b.json
cmp /tmp/procedencia-r2-031-150-a.json /tmp/procedencia-r2-031-150-b.json
cmp /tmp/procedencia-r2-031-150-a.json "$p/traza-observada.json"
```

Ejecuté dos veces en Python 3.12.16 con Git real; la [traza observada](traza-observada.json) tiene SHA-256 `84beaa8052a3ac1d07abec72ae817ce3e01b2ee7c03e1808220ddcefce97c3b9`.

Aparte, ejecuté dos veces los lanzadores versionados de #195 (`a8465f7`) y #196 (`bdec452`) en checkouts parciales limpios de esos commits. Sus dos salidas coincidieron con las respectivas trazas versionadas: #195 `1b4569e5cf6f3f9878c45a5b0b4531d3f6c925eb19ba21781a2edac542d59d27`, ocho huellas de paquete correctas; #196 `05603cedf16b70e91a5a1b7ec796f11e950eb97c4e67a7c2188de470c5016d10`, siete huellas correctas. No repetí los lanzadores internos de #194 y #197.

**Límite:** este control acredita el enlace entre las filas y la exportación, no el contenido de los textos, derechos de conservación, una inclusión formal ni saturación. No resuelve los hilos de conservación o seguimiento.
