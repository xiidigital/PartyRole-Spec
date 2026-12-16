# S-0268 · Cruce por DOI de dudosos OpenAlex p. 1

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #138](https://github.com/xiidigital/PartyRole-Spec/pull/138) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · rama de avance apilada tras PR-14/#137.

## Alcance y regla

Se tomaron las 33 filas que el corte original de [E-05](../fase-1-roles/README.md) marcó **dudosas** en OpenAlex, asociadas por `openalex_id` estable. Se consultó Crossref por cada DOI exacto (`/works/{doi}`); esto no repite la búsqueda bibliográfica por cadena, no descarga la página siguiente ni altera los 22/100 pertinentes de la página 1. Para los cuatro HTTP 404 de Crossref se consultó DataCite; además, para el DOI `10.24655/0000005267` se consultó la negociación de contenido de DOI.org, que redirigió a Japan Link Center. Una respuesta Crossref 404 no se interpretó como DOI inválido.

Las trazas guardan URL sin credenciales, HTTP, hora CDMX, bytes y huella SHA-256 de cada respuesta, junto con metadatos bibliográficos seleccionados. No conservan abstracts de Crossref. DataCite sí devolvió descripciones para dos registros de Zenodo; sus contenidos se usan solo para priorizar una lectura, no como lectura primaria ni como inclusión.

Los registros no reemplazan el resultado E-05 original. La fila mantiene su decisión histórica `dudoso`; la disposición S-0268 agrega cuatro resultados de seguimiento:

| Resultado S-0268 | Filas | Tratamiento |
|---|---:|---|
| Priorizar lectura dirigida | 7 | Metadatos apuntan explícitamente a roles, una ontología de roles sociales, concepciones de rol o contextos de agentes. No se asigna SRC ni se declara inclusión. |
| Fuera del alcance directo | 6 | Metadatos desambiguan homónimos (roles temáticos), el papel de un sistema de clasificación o textos centrados en ontología de normas sociales. No es una exclusión global del corpus. |
| Dudoso conservado | 18 | DOI y título se cotejan, pero la ficha no permite decidir si la obra conceptualiza una unidad de rol pertinente. |
| Dudoso sin DOI | 2 | No hay identificador DOI en la exportación archivada; se conservan sin inferir obra por posición o título. |

La prioridad más alta corresponde a `10.5281/zenodo.21353521`, cuyo registro DataCite describe una ontología fundacional de sociología con un dominio de roles sociales, licencia CC BY 4.0 y un archivo OWL; y `10.5281/zenodo.21926791`, cuyo resumen registra un marco de ontología social que trata roles, instituciones y categorías. Son candidatos para un bloque de lectura separado, no evidencia extraída de los archivos completos. El artículo sobre roles de itinerancia se mantiene como contraste contextual; no como modelo formal de PartyRole.

Las dos discrepancias bibliográficas que conviene conservar: el registro Crossref del DOI `10.1093/oso/9780197574799.001.0001` abrevia el título del libro a *Social Goodness*; y para el artículo de roles temáticos en eventos históricos el registro Crossref indica 2018 mientras OpenAlex muestra 2017. Ambas quedan ligadas al DOI y al ID OpenAlex, sin modificar el corte.

```mermaid
flowchart LR
  A[33 dudosos; IDs OpenAlex estables] --> B[31 DOI únicos; consulta Crossref exacta]
  B -->|27 HTTP 200| C[Cotejar título y tipo]
  B -->|4 HTTP 404| D[DataCite: 3; DOI.org: 1]
  A -->|2 sin DOI| E[Mantener sin cruce]
  C --> F[7 priorizar; 6 fuera de alcance directo; 18 siguen dudosos]
  D --> F
  E --> F
  F --> G[E-05 original permanece intacto]
```

## Reproducción

Desde la raíz del repositorio. La obtención de red queda reproducida por las trazas archivadas, pero los índices pueden cambiar con el tiempo; la verificación local no vuelve a consultar la red:

```sh
p=registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1
python3 "$p/construir_decisiones.py"
python3 "$p/verificar_cruce.py"
sha256sum -c "$p/SHA256SUMS"
```

`cruzar_doi_crossref.py` y `completar_doi_sin_crossref.py` documentan cómo recuperar las respuestas desde los registros por DOI exacto. Ejecutarlos de nuevo produciría trazas nuevas; no se deben usar para reanudar la paginación E-05. Los datos fuente de página 1 están en `registro-investigacion/replicacion/fase-1-roles/` y quedan verificados por su manifiesto SHA-256.

La decisión por fila está en [`decisiones-S-0268.json`](decisiones-S-0268.json), el resultado agregado en [`resultado.json`](resultado.json), y las respuestas están en [`crossref-dois-pagina-1.json`](crossref-dois-pagina-1.json) y [`otros-registros-doi-pagina-1.json`](otros-registros-doi-pagina-1.json). No se consultó Scopus, no se relanzó la cadena Crossref, no se cambió E-05 y no se modificaron #3, #8 o #29.

## Estado de ramas al abrir PR #138

En la inspección de las dependencias, GitHub mostraba #134 con base `pr-12-recuperacion-roles` (`f6603e0d`) y cabeza `pr-13-lecturas-roles-contexto` (`7e021bc3`). PR #136 tenía como base **otra rama**, `pr-13-lecturas-roles`, también en `7e021bc3`, y cabeza `pr-12-openalex-p2` (`36869e9d`). La igualdad de SHA no hacía iguales las referencias: un avance posterior en una de esas ramas no avanzaba automáticamente la otra.

GitHub reportó luego #132, #134, #136 y #137 como cerrados/mezclados en sus ramas destino respectivas. Al intentar actualizar la base de #136 a la cabeza nominal de #134, la API devolvió HTTP 422 porque #136 ya estaba cerrado y mezclado; no hubo segundo intento ni reescritura. #137 había tenido base `pr-12-openalex-p2` (`36869e9d`) y fue mezclado allí; la referencia quedó en `4a9c3dea`. PR #138 se abrió sobre esa referencia actual. Estas son relaciones de rama observadas en GitHub, no una afirmación de que todos los cambios estén ya en `main`.
