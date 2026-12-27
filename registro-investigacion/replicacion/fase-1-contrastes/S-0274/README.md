# S-0274 · Trazabilidad de nombramiento, aceptación y actos en Sea Cliff

[#151](https://github.com/xiidigital/PartyRole-Spec/issues/151) permanece abierto. [#152](https://github.com/xiidigital/PartyRole-Spec/pull/152) se cerró sin fusionarse; la ficha analítica exacta se conservó mediante [#286](https://github.com/xiidigital/PartyRole-Spec/pull/286). Este puntero restablece la localización canónica, no copia la ficha ni sustituye las fuentes primarias.

- [Ficha histórica conservada](../../fase-1-roles/conservacion-11pr-61-20261224/objetos/exactos/364c22df800c724cbd7140b977962363a22af243.md) · [Mapa de procedencia](../../fase-1-roles/conservacion-11pr-61-20261224/mapa-rutas.json): blob `364c22df800c724cbd7140b977962363a22af243`, head de #152 `5eb86e9e1891e554491acef1c9e776455b4d3f95`.
- [Distinción de actos](https://github.com/xiidigital/PartyRole-Spec/issues/151#issuecomment-7859309629) · [Límite sobre el expediente](https://github.com/xiidigital/PartyRole-Spec/issues/151#issuecomment-7851752691) · [Estado de conservación](https://github.com/xiidigital/PartyRole-Spec/pull/152#issuecomment-8042681849).

## Matriz de evidencia acotada

Las siguientes proposiciones describen lo **registrado en el cotejo histórico**, no una nueva lectura de las actas. La [matriz](matriz.json) preserva los localizadores y separa observaciones de inferencias.

| Identidad | Acto/observación | Evidencia registrada y límite |
|---|---|---|
| A01/A02 | Nombramiento y aceptación/juramento del cargo de alcalde | Acta 28-nov-2016 p. 1; dos actos distinguibles, no prueba de ejercicio posterior. |
| A03 | Decisión de nombrar al Superintendent of Buildings | Acta 30-ene-2017 p. 1, efecto 01-feb; no acredita inicio efectivo, término preciso ni ejecución de encargo. |
| A04 | Designación colectiva de ocho robles patrimoniales | Resolución 32, acta 01-may-2017 pp. 1–2, contenido municipal indexado; decisión del Board, distinta de los dos cumplimientos. |
| I01 | Instrucción a Village Clerk para incorporarlos a la lista | Cumplimiento no acreditado. Falta entrada en lista fechada y atribuible enlazada a la resolución 32. |
| I02 | Instrucción al Superintendent para anotarlos en expediente | Cumplimiento no acreditado. Falta anotación fechada y atribuible enlazada a la resolución 32. |
| A05/A06 | Autoinforme de septiembre e identificación nombre/cargo en diciembre 2017 | Registro 471 p. 3 según nota histórica, y diciembre pp. 2 y 8. Son declaraciones publicadas; no demuestran la ejecución de I01/I02, continuidad jurídica ni identidad del ejecutor. |

La fecha 03-abr-2017 citada en el acta 17-oct-2016, resolución 48, p. 3, concierne al periodo de alcalde mencionado en la resolución; no fija la terminación del nombramiento de noviembre ni la del Superintendent. El 01-feb-2017 es la fecha de efecto prevista en el nombramiento de enero, no fecha probada de toma de posesión. Acreditar I01 no demostraría I02 (ni a la inversa). La falta de constancias no demuestra que los actos no ocurrieran; tampoco acredita vacancia, mandato vigente ni continuidad.

### Comparadores negativos ya registrados

Estos tres antecedentes proceden del cotejo histórico conservado y del [comentario de #151 sobre el expediente](https://github.com/xiidigital/PartyRole-Spec/issues/151#issuecomment-7851752691). No se reabrieron las rutas ni se obtuvieron originales nuevos:

| Antecedente | Localizador histórico | Límite del contraste |
|---|---|---|
| Aprobación de las minutas del 1 de mayo | Acta municipal del 9-may-2017, mencionada en la [ficha histórica](../../fase-1-roles/conservacion-11pr-61-20261224/objetos/exactos/364c22df800c724cbd7140b977962363a22af243.md), tabla de procedencia (fila resolución 32) y apartado «Localizadores de archivo y límite de conservación». | Confirma la aprobación de las minutas, no reproduce el contenido de la resolución 32 ni acredita la anotación en el expediente o la incorporación a la lista. La ficha no especifica página ni URL propia de esta acta. |
| Instrucción posterior análoga | [Acta del 7-ago-2017, resolución 42, p. 1](https://www.seacliff-ny.gov/sites/g/files/vyhlif3786/f/minutes/web08-07-17-board-meeting.pdf#page=1). | Instrucción semejante referida a otra propiedad; no vincula una ejecución al expediente de Clifton Park ni satisface I01 o I02. |
| Procedimiento general | [Formulario municipal de nominación de árboles patrimoniales, registro 371, p. 1](https://www.seacliff-ny.gov/DocumentCenter/View/371/Heritage-Tree-Nomination-Form#page=1). | Describe el procedimiento, no acredita su ejecución en el expediente ni identifica a una persona ejecutora. |

Los comparadores preservan la distinción entre aprobar una minuta, ordenar una acción y acreditar su cumplimiento. No constituyen evidencia nueva, no cambian la matriz ni acreditan aceptación del nombramiento de enero, vigencia jurídica, ejecución, ausencia de ejecución o custodia.

## Reproducción sin red del control de inferencias

Desde la raíz del repositorio, ejecutar:

```sh
python3 registro-investigacion/replicacion/fase-1-contrastes/S-0274/verificar.py
```

El verificador comprueba tamaño, SHA-256 y Git blob de la **nota** conservada; no comprueba originales municipales. Valida la matriz derivada, separa los dos cumplimientos y ejecuta controles contrafactuales explícitamente sintéticos: evidencia de uno no satisface al otro, la fecha del periodo de alcaldía no se aplica a otros nombramientos, una orden o autoinforme no se convierte en ejecución acreditada, la ausencia de evidencia no es evidencia negativa, y una nota no es un original preservado. Las pruebas no son una simulación de las actas ni acreditan que hechos hipotéticos hayan ocurrido. No se reproducen datos de terceros ni se consulta Internet.

## Pendientes y custodia

El P1 de conservación [4945571638](https://github.com/xiidigital/PartyRole-Spec/pull/152#discussion_r4945571638) sigue abierto: la ficha no contiene los seis originales. Se registraron retornos 404 en las rutas originales e intento de recuperación del registro 471 sin confirmar su marcador nominal; no se conservó el archivo ni se repiten las rutas. La retención permanente municipal no equivale a custodia local ni a autorización de redistribución. No se afecta el criterio de elegibilidad, los registros piloto, las búsquedas E-05, ni las decisiones de selección.

El P1 de seguimiento [4945571647](https://github.com/xiidigital/PartyRole-Spec/pull/152#discussion_r4945571647) fue atendido en la rama de #152, que no se fusionó. [#336](https://github.com/xiidigital/PartyRole-Spec/pull/336) integró los tres artefactos de S-0274; la reconciliación aditiva posterior ya propagó su seguimiento en [STATUS.md, S-0274](../../../../STATUS.md#s-0274), el [índice de incidencias](../../../../incidencias/indice.md#s-0274) y la [bitácora de sesiones](../../../bitacora-sesiones.md). Estos punteros se comprobaron en `main` `7a231e7376102ce7d3590fe59abadc6e8c884df7`. Este seguimiento documental está incorporado; **no satisface** el P1 de conservación ni los cumplimientos I01/I02 pendientes. No se declara cerrado #151.
