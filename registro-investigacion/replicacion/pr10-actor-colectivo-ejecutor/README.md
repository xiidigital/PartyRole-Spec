# Party colectiva asignada e integrante ejecutor

PR-10 / [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · reclamo [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7861644682) y [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29#issuecomment-7861643872). Base fijada: main 525fe2c770ea42ffb46386883edc3d9c81fa900b. Todos los datos de casos.json son sintéticos.

## Pregunta y contraste con lo ya cubierto

El control separa tres inferencias que no deben confundirse:

1. Una asignación cuyo destinatario es una organización no identifica por sí sola cuál de sus miembros ejecutó un acto.
2. La pertenencia a una organización no acredita facultad para actuar en su nombre.
3. Si el registro del acto identifica explícitamente a una persona ejecutora y enlaza ese acto con la asignación, el contexto y el tiempo, el fixture puede identificar a esa persona como ejecutora de ese evento. Esa identificación no prueba mandato jurídico.

La brecha no está cubierta exactamente por los paquetes comparados. #156 separa tipo, portador y asignación en una proyección sintética; #160 sigue pérdidas de campos al traducir; #166 recupera procedencia de filas fuente. #169 documenta una persona nominada y un voto, pero no una asignación a una organización con un integrante ejecutor. #173 trata la distinción entre asignación, autoridad y acto en datos sintéticos; #201 trata cualificación/asignación/facultad/acto con una parte individual; #209 trata pendiente, fin y revocación. Los borradores #216 y #218 se usan solo como motivación conceptual, no como evidencia integrada:
- #216, head 8e27b3e66c3b2365509aa384faefd8a78515f516: Grote, DOI 10.17619/UNIPB/1-2520, §4.2.2, pp. impresas 92–94, representa un actor que puede ser individuo o grupo, y distingue repertorio de roles y modelo organizacional. El pasaje no acredita una asignación observada ni quién ejecutó un acto. La figura y la prosa presentan una discrepancia de cardinalidad, que se mantiene como límite.
- #218, head b1f15353b4b7244f946053e5315e99e327803d38: Caetano–Tribolet, DOI 10.1007/978-3-642-27260-8_13, §§3–3.1/fig. 2, distingue tipos de rol y actividad en diseño de procesos. No identifica al integrante que ejecutó una acción observada.

La evidencia de #216 y #218 permanece en PRs abiertos y en revisión; no se declara integrada. Los tres controles aquí son un ejemplo reproducible de inferencias sobre campos explícitos, no un resultado empírico, una regla universal, conformidad con una ontología/estándar ni evaluación jurídica.

## Datos y regla del fixture

- casos.json declara una asignación a ORG-DELTA en PROJECT-ALPHA, una relación de membresía, un evento sin ejecutor enlazado, un evento con vínculo explícito y un evento de control en otro contexto.
- verificar.py solo enlaza un evento a una asignación si coinciden assignment_ref, contexto y tiempo dentro del intervalo semiabierto. El ejecutor proviene únicamente del campo executed_by del evento; no se obtiene recorriendo membresías.
- El fixture no contiene instrumento de autoridad. Por eso la salida solo puede ser «no inferido / no acreditado en estos datos» y nunca «carece de autoridad en la realidad» o «tiene mandato».
- El control negativo mantiene persona ejecutora y referencia a asignación, pero altera el contexto. El verificador debe rechazar el vínculo con esa asignación.

## Flujo conceptual

```mermaid
flowchart LR
  O["Asignación: ORG-DELTA"] -. "no identifica" .-> P["Miembro: PERSON-ANA"]
  P -. "pertenencia no acredita" .-> F["Facultad/mandato: no inferido"]
  E["Evento: executed_by + assignment_ref + contexto + fecha"] --> I["Ejecutor identificable dentro del fixture"]
  I -. "no prueba" .-> F
  X["Evento con contexto distinto"] -. "vínculo rechazado" .-> A["Asignación del grupo"]
```

## Reproducción

Desde esta carpeta, con Python estándar y sin dependencias:

```sh
python3 verificar.py casos.json
```

El verificador contiene aserciones positivas y negativas. En esta entrega no se ejecutó Python: la sesión previa reportó ENOSPC y no repetí terminal. Por tanto, no hay trazas de ejecución ni archivos de salida observada. Las aserciones y los resultados esperados se distinguen del resultado ejecutado; el siguiente paso de revisión es correr el comando en un entorno habilitado y confirmar que la mutación negativa de contexto falla como se espera.

## Límite de lectura

Un resultado positivo significa únicamente que los campos sintéticos declarados enlazan el evento y al ejecutor con la asignación según la regla explícita del fixture. No demuestra que la fuente sea auténtica, que la persona esté autorizada, que actúe jurídicamente en nombre de la organización, ni que ese evento haya ocurrido. La falta de instrumento en el fixture no prueba que no exista fuera de él.
