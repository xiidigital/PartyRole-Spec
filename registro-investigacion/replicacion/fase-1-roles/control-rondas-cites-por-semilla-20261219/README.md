# Control de rondas de citas por semilla bajo E-05

**Estado:** análisis aditivo de blobs existentes; no cierra el rastreo, no cambia decisiones ni modifica E-05. Fecha: 2026-12-19. Coordinación: [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7863333020); registro en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). PR: [PR #232](https://github.com/xiidigital/PartyRole-Spec/pull/232).

## Criterio operativo

El protocolo en main, [elegibilidad/selección, líneas 31–44](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/01-protocolo-investigacion/protocolo-investigacion.md#L31-L44), separa el cribado de título/resumen/metadatos de la decisión de texto completo, registra razones y evalúa calidad/procedencia aparte. En [“Cierre y comparación”, línea 106](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/01-protocolo-investigacion/protocolo-investigacion.md#L106), E-05 requiere revisar referencias y citas entrantes para cada texto elegible, registrar pares y dirección, repetir sobre incorporaciones hasta una ronda completa sin nuevas obras elegibles e informar cobertura parcial si faltan índices o textos.

Aquí “cita entrante” es una obra que cita a la semilla. Los archivos ordenan la relación como semilla→citante para recorrerla; la dirección bibliográfica es citante→semilla. R1/R2 no contienen listas de referencias salientes de las obras candidatas.

## ¿R1 y R2 son rondas sucesivas?

**No está demostrado que sean rondas sucesivas completas.** R1 (#181) es la primera página para cuatro semillas P/I del piloto. R2 (#184) consulta citas entrantes de tres semillas originales de #3. El manifiesto R2 confirma resultados hasta el total declarado, pero no documenta que R2 repitiera el rastreo sobre obras elegibles de R1. Ambos capturan la misma dirección y corte (2026-12-12); la repetición de IDs de obras no demuestra iteración entre semillas.

| Captura / semilla | ID | Citas entrantes | Páginas / estado |
| --- | --- | ---: | --- |
| R1 · Loebe | W2121939662 | 87 | 1; primera página |
| R1 · Boella | W2099405401 | 68 | 1; primera página |
| R1 · Calafiore | W2760571717 | 11 | 1; primera página |
| R1 · Asuquo | W2804814898 | **1** | 1; primera página |
| R2 · SRC-0001 · Steimann | W2038429440 | 459 | 5; completo según manifiesto |
| R2 · SRC-0002 · Masolo | W7250647378 | **0** | 1; vacío según manifiesto |
| R2 · SRC-0003 · Toyoshima | W3135634956 | 8 | 1; completo según manifiesto |

R1 suma 167 pares/163 IDs de citante; R2, 467 pares/467 IDs. El cruce contiene 43 IDs comunes: 28 con DOI normalizado igual y 15 con el mismo ID y DOI ausente en ambos. Por semilla R2: SRC-0001 tiene 40 comunes (27 DOI iguales + 13 sin DOI), SRC-0002 tiene 0 y SRC-0003 tiene 3 (1 DOI igual + 2 sin DOI). R2 añade 419 IDs de SRC-0001, 0 de SRC-0002 y 5 de SRC-0003: 424 IDs no presentes en R1. Son obras detectadas en estas capturas, **no** elegibles por texto.

La intersección de pares dirigidos es cero: las cuatro semillas R1 y las tres R2 son disjuntas. La conciliación agregada ya existe en [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215): 634 pares, 587 IDs y 425 DOI describen recuperación/deduplicación, no selección. El inventario da 120 IDs solo en R1 y 424 solo en R2; de los DOI, 28 son comunes y la unión es 425.

No hay transición 0→1 demostrable para la misma semilla entre R1 y R2 porque sus cohortes no se solapan. La salida unitaria de R1 es Asuquo (W2804814898→W4323058304); la semilla R2 con cero salidas es Masolo, W7250647378. No representan cambio temporal. Ejemplo de obra conocida con arista nueva: Toyoshima W3135634956 aparece en R1 como citante de Loebe (W2121939662) y en R2 como citante de Steimann (W2038429440); un ID de obra, dos relaciones dirigidas. También es semilla SRC-0003 en R2 y su consulta produce ocho citas entrantes. La repetición no crea una obra nueva ni transfiere una decisión de selección.

| Unidad | R1 | R2 | Diferencia verificada |
| --- | ---: | ---: | --- |
| Pares semilla→citante | 167 | 467 | 0 pares idénticos |
| IDs de citantes | 163 | 467 | 43 comunes; 424 nuevos en R2; 120 de R1 no reaparecen |
| DOI no vacíos distintos | 115 | 338 | 28 comunes; unión de 425 (#215) |
| Inclusiones formales en filas nuevas R2 | — | 0 de 424 | B1=30; ordinales 1–394=394; estado no decidido |

R1 registra D=4, E1=12 y P=147; las 147 P siguen pendientes de texto en el paquete integrado. El verificador de #215 confirma 424 filas R2 sin inclusión formal. Las propuestas de texto no son decisiones integradas.

## Elegibilidad y test de cierre

E-05 permite incluir trabajos que definan, formalicen, comparen o implementen conceptos de actor/agente/parte, identidad, rol, relación o participación; propuestas fundacionales, modelos empresariales, ontologías, estándares y casos con estructura conceptual inspeccionable; y fuentes históricas necesarias. La decisión requiere texto completo, razón y localizador, con procedencia/versión, propósito, transparencia conceptual, formalización/evidencia, adecuación y acceso evaluados por separado. P, A, título/DOI/ID, cruce de identidad o propuesta en PR abierto no equivalen a elegibilidad formal ni a inclusión consolidada.

[#217](https://github.com/xiidigital/PartyRole-Spec/pull/217), [#229](https://github.com/xiidigital/PartyRole-Spec/pull/229), [#230](https://github.com/xiidigital/PartyRole-Spec/pull/230) y el crosswalk de metadatos [#231](https://github.com/xiidigital/PartyRole-Spec/pull/231) siguen abiertos como borradores. Orientan la revisión, pero no constituyen decisiones finales ni convierten obras en semillas de la siguiente ronda.

Para afirmar “ronda completa sin nuevas obras elegibles” se requiere:
1. Fijar las semillas mediante decisiones de texto completo registradas por obra/edición, ID/DOI, pasaje, motivo y procedencia.
2. Para cada texto elegible, registrar por separado (a) referencias salientes del texto y (b) citas entrantes OpenAlex por ID y el mismo corte; guardar dirección, pares y terminación verificable.
3. Deduplicar por ID/DOI sin colapsar relaciones dirigidas ni transferir decisiones entre versiones.
4. Resolver por texto cada nuevo candidato conforme a E-05; mantener pendiente si falta evidencia. Añadir a la siguiente ronda solo nuevas obras con elegibilidad sustentada.
5. Repetir ambos sentidos. Cerrar solo cuando ambos recorridos estén completos para todas las semillas de la ronda y la revisión textual produzca cero nuevas obras elegibles. Una consulta, texto o decisión pendiente implica cobertura parcial.

**Faltantes mínimos:** (i) segunda etapa para las 147 P de R1 y 424 filas nuevas B1+B2–B8 de R2; (ii) integrar/revisar propuestas #217/#229/#230; #231 es solo metadatos; (iii) registrar referencias salientes para cada obra que resulte elegible; (iv) obtener citas entrantes desde las obras elegibles/incorporaciones, no solo las semillas iniciales; (v) completar una iteración posterior con resultados y decisiones por semilla/dirección. Resolver los 43 IDs repetidos no basta.

## Fuentes fijadas y reproducción

- Protocolo/E-05: main 525fe2c770ea42ffb46386883edc3d9c81fa900b, archivo protocolo, blob 152454ac78484f237d5093e6f7428b61649fdbc6.
- R1 integrado: [#181](https://github.com/xiidigital/PartyRole-Spec/pull/181), merge 12155fd4f7fa385188fa05d01e09eb8a8ab04c5c; [README fijado](https://github.com/xiidigital/PartyRole-Spec/blob/12155fd4f7fa385188fa05d01e09eb8a8ab04c5c/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/README.md). Blobs: pares 56891540a6363417d72965901e9e8146c31ee3ca; únicas bd9857fd3bd5982139e0fce1cce32973b531ee01; cribado 24dcbaa73dcc914e91d74dde736f712424c98393; resumen a8d4226bf60755a7bad1744e00e3db97c4cd108e.
- R2 borrador: [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184), head 465404299015010c2c24b6c63ab327fb311614a5; pares 79875855b25c73aecfe463475dea9e38cecc441e; crosswalk 57aa38bc42354ffa011df8b70361ffb7bfe75396; manifiesto f493dcbf3acab964097aa2d16c6150d5a24c4ef6; screening batches 01–08 fijados por el script.
- Conciliación agregada: [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215), head 00c0c82c09b50bec0771e7820d97bdc9dd256ca1. Este control añade distribución por semilla/dirección y criterio de ronda, no reemplaza los denominadores ni el mapa general de [#222](https://github.com/xiidigital/PartyRole-Spec/pull/222).

Desde un clon con refs disponibles:
    git fetch origin 12155fd4f7fa385188fa05d01e09eb8a8ab04c5c
    git fetch origin refs/pull/184/head:refs/remotes/origin/pr-184
    node registro-investigacion/replicacion/fase-1-roles/control-rondas-cites-por-semilla-20261219/verificar_rondas.js

El script usa Node estándar y git show de refs fijados; no consulta proveedores ni escribe archivos. En esta tarea se ejecutó dos veces el código exacto del verificador en V8, abastecido con los contenidos y SHA de blobs devueltos por GitHub mediante un lector Git simulado; ambas salidas tuvieron 1.329 caracteres idénticos. Se rechazaron dos negativos: ID ajeno al universo de ambos inventarios y seed ID permutado respecto al manifiesto R2. Esto comprueba la lógica con los blobs fijados, no el comando git real ni Node en un checkout.

**Reproducción posterior en copia limpia (19 de diciembre de 2026).** En `ad62b3a` el comando falló antes de analizar los datos: la referencia R1 no existía en Git. Con la referencia corregida al merge real de #181, se ejecutó dos veces en Git y Node v24.24.0. Las salidas coincidieron byte a byte, incluidos los dos controles negativos; SHA-256 `d8020d676ddacf7b4292340b3811a1df7c5a9a0832d073a52672e735ff5cdc71`. No se cambiaron los blobs fuente ni los criterios, ni se acredita una ronda completa.

```mermaid
flowchart LR
  R1["R1 · cuatro semillas piloto<br/>citas entrantes · primera página"] --> S["cribado y decisión textual"]
  R2["R2 · tres semillas #3<br/>citas entrantes · 459 + 0 + 8"] --> S
  S -->|elegibilidad sustentada| N["nuevas semillas"]
  N --> B["referencias salientes"]
  N --> C["citas entrantes"]
  B --> S
  C --> S
  S -->|ronda completa; cero nuevas elegibles| Z["cierre verificable"]
  S -->|texto, consulta o decisión pendiente| P["cobertura parcial"]
```