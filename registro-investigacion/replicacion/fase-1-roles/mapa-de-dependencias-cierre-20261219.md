# Dependencias verificables para la salida de fase 1

**Corte de repositorio:** `main` `525fe2c770ea42ffb46386883edc3d9c81fa900b`. **Protocolo vigente:** E-05; [protocolo fijado](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/01-protocolo-investigacion/protocolo-investigacion.md#L71-L126), blob `152454ac78484f237d5093e6f7428b61649fdbc6`. **Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Este mapa ordena trabajo ya registrado; no ejecuta consultas, decide inclusión formal, ratifica enmiendas ni cierra fase.

## 1. Recuperación E-05: integrado frente a no verificable

El protocolo vigente tiene **11 cadenas literales**, cada una por separado en OpenAlex y Crossref: 22 combinaciones planeadas. Para OpenAlex prescribe título/resumen, corte 2026-12-12, páginas de 100 y cursor; para Crossref, título, mismo corte y 100 filas. La parada ocurre al bajar de 10 % pertinente en una página completa o alcanzar 500 registros por combinación. Se registra la página y su precisión; el total declarado no equivale a agotamiento. Se conservan parámetros, hora CDMX, filas y procedencia. Se deduplica por DOI normalizado y, si falta, por título/autor inicial/año. Ante duda, se pasa a texto completo; A (acceso pendiente) y L (traducción pendiente) permanecen abiertos. Estos son requisitos del protocolo, no resultados de búsqueda.

En los artefactos integrados se puede respaldar **3/11 cadenas y 6/22 combinaciones**: la cadena inicial de roles (#180) y las dos variantes de modelado conceptual de #183, cada una en ambos proveedores. [#131, balance](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7850886285) registra el cotejo de esas 6 combinaciones y 900 **filas de proveedor** (300 de #180 y 600 de #183); no son 900 obras ni decisiones de inclusión. #183 terminó integrado en el main fijado e informa 37 apariciones pertinentes por título, no un número de obras únicas verificado. 

La [matriz que hoy está en main](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/registro-investigacion/replicacion/fase-1-roles/cobertura-plan-20261218.md), procedente de #180, aún conserva el corte antiguo 1/11 y 2/22. El [PR #182](https://github.com/xiidigital/PartyRole-Spec/pull/182), head `ec3fa19b2319b03e8eefdda56442f7b10cc95871`, agrega la primera tanda entrante de #181 pero también mantiene esas cifras antiguas. Su base es `12155fd4f7fa385188fa05d01e09eb8a8ab04c5c`; contra el main actual está 2 commits adelante y 1 atrás y modifica esa misma matriz. Antes de integrarlo hay que reconciliarlo con #183 y con el estado entrante real. 

Las otras **16 combinaciones** carecen de artefactos reproducibles en main según la revisión documentada en #131. «Sin evidencia reproducible en main» no significa «nunca ejecutadas» ni autoriza a inferir su parada. El primer paso es comprobar si los manifiestos, exportaciones y trazas de esas ejecuciones se pueden recuperar legítimamente de registros existentes; si no, cumplir E-05 requerirá producir evidencia por combinación, aplicando sus parámetros y parada vigentes. No se deben repetir lotes a partir de un total declarado ni contar reportes históricos como una corrida reproducible.

## 2. Selección, calidad y textos: PRs pendientes no son corpus aprobado

El protocolo separa recuperación, cribado, revisión de texto y decisión. P no es inclusión; E1 requiere motivo; E2 exige revisar si falta estructura conceptual inspeccionable; ante duda se pasa a texto; A/L quedan abiertos hasta resolver el impedimento. La segunda etapa registra motivo, pasaje, versión y pendiente por obra. La selección debe quedar conciliada con duplicados, registros únicos, excluidos, pendientes e incluidos.

- **R1 de citas entrantes:** [#181](https://github.com/xiidigital/PartyRole-Spec/pull/181) está integrado: 167 pares dirigidos/163 obras; D=4, E1=12, P=147. Es una primera tanda por semillas; no contiene decisiones de texto para las 147 P ni prueba una ronda completa.
- **R2 por semillas:** [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184), head `465404299015010c2c24b6c63ab327fb311614a5`, sigue abierto en borrador. Registra 467 pares/467 IDs de obra en la segunda tanda, 43 obras cruzadas con R1, más las prioridades B1 y el cribado B2–B8. Los estados P/A/E1/D y las lecturas anotadas siguen siendo los estados del paquete; no son selección consolidada.
- **Conciliación R1/R2:** [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215), head `00c0c82c09b50bec0771e7820d97bdc9dd256ca1`, está en borrador y calcula el agregado 634 pares/587 obras para las fuentes fijadas. Depende del paquete R2 de #184: el orden verificable es revisar/integrar #184 antes de usar el agregado de #215 como base integrada. La conciliación de denominadores no sustituye selección ni nuevas rondas de citas.
- **Calidad y elegibilidad:** [#217](https://github.com/xiidigital/PartyRole-Spec/pull/217), head `9a8c43f1d5f763a219c01b8f9e38ab73f83d58f9`, evalúa calidad/elegibilidad textual de cinco fichas en un documento nuevo y sigue en borrador. [#218](https://github.com/xiidigital/PartyRole-Spec/pull/218), head `b1f15353b4b7244f946053e5315e99e327803d38`, propone decisiones de etapa 2 para ordinales 269, 324 y 394 y también sigue en borrador. Ninguno cambia por sí solo la selección formal.
- **Acceso de texto:** siguen abiertos [#214](https://github.com/xiidigital/PartyRole-Spec/issues/214) (Grote et al., ordinal 211), [#219](https://github.com/xiidigital/PartyRole-Spec/issues/219) (Wood, 269) y [#220](https://github.com/xiidigital/PartyRole-Spec/issues/220) (Weigand et al., 394). Sus resúmenes o metadatos no reemplazan los pasajes. Si el acceso no se resuelve, se conserva A con el faltante concreto; no se convierte en E1.

Parte de las evaluaciones de texto ya puede avanzar con pasajes y versiones existentes, una vez revisados sus PR; eso no requiere más literatura. Las obras aún ambiguas o con texto inaccesible requieren lectura primaria legítima o una decisión explícita de mantenerlas pendientes, nunca una inferencia de exclusión.

## 3. Citas entrantes y referencias salientes son carriles distintos

El mismo apartado de cierre del protocolo manda revisar citas entrantes mediante OpenAlex `cites`, registrar pares dirigidos y repetir sobre incorporaciones hasta **una ronda completa sin nuevas obras elegibles**. #181 acredita solo una primera tanda de citas por semillas; #184 es otra tanda por semillas y está sin integrar. #215 solo concilia sus denominadores. Antes de declarar saturación hay que resolver elegibilidad de texto, ejecutar citas para las obras elegibles, conservar dirección y procedencia y repetir rondas sobre las incorporaciones. Esas consultas posteriores aportan evidencia nueva; no se pueden cerrar con el conteo 634/587 ni con aprobar PR de selección.

El inventario saliente de [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) tiene otro denominador: **15 menciones / 14 obras** desde las semillas. El [PR #207](https://github.com/xiidigital/PartyRole-Spec/pull/207), abierto y no integrado en el corte, concilia 8 cotejos directos y 6 obras sin cotejo directo; Toyoshima sigue siendo una obra con dos llamadas, con localizadores finos pendientes. Esto no equivale a una ejecución `cites`, a cobertura de las 11 cadenas ni a selección formal. #3/F-0001 permanece abierto y provisional.

## 4. PR-10 / #29 es análisis comparativo paralelo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) conserva la evaluación de referentes y límites de inferencia para estándares/modelos empresariales. Sus fuentes y casos pueden sustentar el componente de análisis de fuentes de la fase 1, pero su estado no sustituye recuperar cada cadena E-05, formalizar selección ni documentar la ronda entrante. El [#221](https://github.com/xiidigital/PartyRole-Spec/pull/221) es un control sintético y no agrega evidencia empírica ni cierra esos requisitos. Las decisiones de #29 deben seguir su criterio propio; no se usan para rellenar registros de búsqueda o la tabla saliente de #3.

## 5. Orden de trabajo que sigue del protocolo

1. Reconciliar #182 contra main/#183 y corregir la matriz existente desde los artefactos integrados de #180, #183 y #181; no repetir una consulta para “arreglar” una cifra.
2. Revisar #184 como fuente de la tanda R2; después integrar o corregir #215 para que el cruce R1/R2 refiera al mismo paquete aceptado y no se describa como corpus.
3. Revisar propuestas #217/#218 y tomar por obra decisiones documentadas con evidencia disponible. Mantener pendientes #214/#219/#220 mientras falte el texto exacto; no cambiar estados históricos ni imponer inclusión.
4. Desde la lista de textos elegibles, ejecutar y registrar las citas entrantes requeridas por el protocolo y continuar las rondas hasta una ronda completa sin nuevas obras elegibles. Esta es la evidencia nueva más clara que no aporta un recuento acumulado de pares.
5. Cerrar por separado la conciliación saliente de #3: conservar 15/14, los 8 cotejos y 6 pendientes, resolver los localizadores no finos de las dos llamadas repetidas cuando el texto citante lo permita y mantener F-0001 provisional mientras corresponda.
6. Conciliar las 11 líneas y sus 22 combinaciones, motivos de parada y deduplicación. Para las 16 sin evidencia reproducible en main, primero recuperar trazas existentes; si no existen, una ejecución E-05 individual es necesaria antes de afirmar cobertura. Cerrar el mapa solo cuando cada línea, su cribado, selección, extracción y rastreo de citas tengan estado y denominador explícitos.

```mermaid
flowchart TD
  E["E-05: 11 cadenas × 2 índices"] --> R["Registros por página, parada y procedencia"]
  R --> D["Deduplicación y cribado por etapa"]
  D --> T["Texto, calidad y decisión por obra"]
  T --> C["Lista de obras elegibles"]
  C --> I["Citas entrantes OpenAlex cites"]
  I --> S["Rondas hasta una completa sin nuevas elegibles"]
  R --> G["Cobertura integrada: 6/22; 16 sin evidencia reproducible en main"]
  G --> H["Reconciliar #182 con #183"]
  D --> J["R1 #181 integrado; R2 #184 borrador"]
  J --> K["#215 depende de #184 para el agregado R1/R2"]
  T --> L["#217/#218 borradores; #214/#219/#220 acceso/texto"]
  O["Referencias salientes de #3: 15 menciones / 14 obras"] -. "carril distinto" .-> C
  X["Análisis de estándares #29"] -. "no sustituye E-05 ni cites" .-> C
```

## Límites del mapa

Este documento no afirma agotamiento, saturación, corpus final ni selección ratificada. Los conteos citados mantienen sus unidades originales. Un PR abierto o una observación en comentarios cuenta como borrador o evidencia reportada, no como integración a main. No se reabren búsquedas, no se cambian E-05/E-06/E-08 y no se infiere que las combinaciones sin registro nunca se ejecutaron.
