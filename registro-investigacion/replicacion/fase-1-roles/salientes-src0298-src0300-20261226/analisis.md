# Citas salientes de las dos ediciones ya versionadas

**Fuentes inspeccionadas:** SRC-0298, `Malfunctioning Artifacts: A Step Towards a Realizable-Centered Unifying Account`, DOI/registro catalogado como W7239690225, y SRC-0300, `Using LLMs to Develop Legal Rule Ontologies for Compliance Checking`, W7213994258. Los dos PDF se recuperaron solo desde sus blobs de `main` en `3216065e3304241f4d1c43ae3d82985fe0a4ccc7`. Sus huellas SHA-256 coinciden con las proporcionadas: 6bd8dadda297052dae70d84149a81578f4bfd87b6cef3142aef4aab9be358a03 y 3bc3124a5b39562038dccf0dd6aa5adc444366d8b9251897e41998884148a23a.

## Denominadores y resultado

- SRC-0298: 34 entradas numeradas, PDF pp. 13–14; todas identificables por cita bibliográfica (sin DOI impreso). Una cita proporciona URL de tesis en la referencia 7, no un DOI.
- SRC-0300: 34 entradas numeradas, PDF pp. 14–16; 30 con DOI impreso (incluidos DOI quebrados por salto de línea que se normalizan en `referencias-extraidas.csv`) y cuatro sin DOI. Cada una conserva título/autoría/venue o un URL bibliográfico; la referencia 21 tiene URL editorial/PII. La ref. 11 dice “forthcoming”: identidad del trabajo citada, edición/publicación no fijada.
- Total: **68 apariciones**, cada una es una arista bibliográfica directa desde el origen especificado hacia la obra de esa entrada. No se infiere mención en el cuerpo: este pase solo certifica la entrada y su ordinal/página.
- Hay un destino compartido inequívoco: SRC-0298 ref. 8 y SRC-0300 ref. 19 citan `UFO: Unified Foundational Ontology` (Guizzardi et al., 2022); la segunda entrada aporta DOI 10.3233/ao-210256. Se conservan las dos aristas y sus dos procedencias; son **67 obras destino provisionales y 68 pares dirigidos**.
- Cotejo de identificadores contra `02-bibliografia/fuentes.csv` y contra los 58 pares de `salientes-43-nuevas-20261222/pares-salientes-unicos.csv`: **0 coincidencias DOI exactas**. También comprobé que los dos W de origen (W7239690225 y W7213994258) no figuran como `origin_id` en esos 58 pares. Esto no es un cero global: solo describe esos dos artefactos fijados.

## Interpretación

Los 68 pares de origen → obra citada son evidencia textual nueva y exacta a nivel de bibliografía numerada, no coincidencias anteriores en el registro. La identidad destino es fuerte cuando la entrada trae DOI completo; es bibliográfica por título, autores, año y publicación cuando no trae DOI. Las refs sin DOI no se degradan automáticamente a ambigüedad. La referencia 11 de SRC-0298 (“forthcoming”) queda con **edición/estado editorial pendiente**, aunque el título/autoría son identificables. En SRC-0300, la ref. 2 y varios DOI que cruzan salto de renglón se conservan como cita bibliográfica completa; la extracción con layout y el raw citation quedan íntegros para verificar el join.

No se reasigna ningún W, no se cambia el catálogo ni el piloto, y no se declara elegibilidad de los destinos ni cobertura completa de fase 1.

## Reproducción

En la carpeta de este scratch:

```sh
python extract_refs.py
```

El script vuelve a extraer las 68 entradas con ordinal y página PDF desde los dos blobs fijados, guarda el texto bibliográfico completo en `referencias-extraidas.csv` y cruza DOI exacto normalizado contra `fuentes-main-3216065e.csv`. Para cotejo con los pares existentes se compara DOI normalizado y W de origen con `pares-salientes-main.csv`. CSV y script son derivados del material versionado, no reemplazan los PDF ni el registro de origen.
