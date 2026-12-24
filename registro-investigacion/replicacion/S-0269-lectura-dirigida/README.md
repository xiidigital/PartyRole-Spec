# S-0269 · Lectura dirigida de dos contrastes sobre roles sociales

S-0269 se registró inicialmente en [#140](https://github.com/xiidigital/PartyRole-Spec/pull/140) y se coordina en [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). El reemplazo limpio [#155](https://github.com/xiidigital/PartyRole-Spec/pull/155) reconcilia el aporte distinto sobre `main` `972e4dc55ff833672e90890c32ce9b83bddc5788`; conserva fichas, comparación, tres artefactos y reproducción, sin trasladar la cadena antigua ni reemplazar registros actuales de `main`.

## Procedencia y verificación

El 2026-12-16 se consultaron DataCite y la API oficial de Zenodo por DOI. Los registros de descubrimiento y de versión devolvieron HTTP 200. `fuentes.json` guarda títulos, autores, fecha, tipo, versión declarada, licencia, relaciones, nombres y tamaños de archivo y URL sin credenciales. Los binarios públicos se descargaron de Zenodo, se verificaron contra el MD5 declarado por Zenodo y se calcularon tamaños y SHA-256 locales.

| SRC | Registro/versiones consultados | Artefacto y control |
|---|---|---|
| SRC-0176 | Descubrimiento 10.5281/zenodo.21353521 (v1-002); versión 10.5281/zenodo.21353522; descripción 10.5281/zenodo.21351407 (v1-001). CC BY 4.0 en DataCite y Zenodo. | OWL: 2,696,928 bytes; MD5 `8286f1168b3760a929baa778b36ffa62`; SHA-256 `9a648bdcfea281349b3d0dcd75920ecac25f88c356e6afbb016b2ab93f056f4c`. PDF descriptivo: 5,850,386 bytes; MD5 `efae97c085d7a97a42081b59d940a4b3`; SHA-256 `4d1042b97c381ac7711bc0fb39279dc1993f7294425594576b2d3086d6dff2ff`. |
| SRC-0177 | Descubrimiento 10.5281/zenodo.21926791; versión 10.5281/zenodo.21926792, tipo preprint; no se declara etiqueta de versión. CC BY 4.0 en DataCite y Zenodo. | PDF: 54,341 bytes; MD5 `80ac8c93490b02b4cd733fc9fbc25038`; SHA-256 `231a81dae5751aed7f908a2e1e4e3a48174b7db517d491d378e5b94143ec9153`. |

`fuentes.json` registra el acceso a cada endpoint y los datos completos de los registros consultados. `SHA256SUMS` verifica los archivos incorporados. La verificación reproducible local puede ejecutarse desde la raíz del repositorio con `sha256sum -c registro-investigacion/replicacion/S-0269-lectura-dirigida/SHA256SUMS`.

## Recuento directo del OWL

El script `contar_clases_owl.py` analiza el RDF/XML de OCS v1-002 sin seguir importaciones. Resultado: 665 elementos `owl:Class`, 665 IRI locales únicos, cero elementos `owl:Class` anónimos y cero declaraciones alternativas `rdf:Description` tipadas como clase. El encabezado importa BFO desde `http://purl.obolibrary.org/obo/bfo/2020/bfo.owl`; el conteo no descarga ni suma clases de esa dependencia. Para reproducir desde la raíz: `python3 registro-investigacion/replicacion/S-0269-lectura-dirigida/contar_clases_owl.py` y comparar con `conteo-owl.json`. El script y resultado también están en `SHA256SUMS`.

El PDF descriptivo relacionado es v1-001, no el mismo artefacto/versionado que el OWL v1-002. Su resumen no tiene recuento de clases. La declaración “700+ classes” aparece en §1.1, p. 1; “674 classes” en §4.4, p. 3; y p. 8 afirma 654 clases OCS más 36 BFO, seguido de un total de 701. La suma de los dos sumandos impresos es 690. La lectura visual de pp. 1, 3 y 8 confirma esas ubicaciones. No corregimos ni resolvemos las discrepancias con la cuenta del OWL de otra versión.

## Lectura y decisión

La lectura del OWL de OCS confirma la presencia de `Social_Role` y categorías de estatus alcanzado/adscrito. El PDF descriptivo v1-001 y el OWL v1-002 se reportan con sus propios localizadores, versiones y recuentos; las diferencias no se armonizan. El preprint de Miyata discute coordinación, fijación y reorganización de roles, además de posiciones vacantes o disputadas y un ejemplo de oficinista. Las fichas [SRC-0176](../../../02-bibliografia/SRC-0176.md) y [SRC-0177](../../../02-bibliografia/SRC-0177.md) conservan nivel de lectura y límites.

Se reservan SRC-0176 y SRC-0177 como contrastes dirigidos. La licencia declarada permite atribución y redistribución CC BY 4.0. Su incorporación no amplía recuentos del cribado ni demuestra asignación Party–Role, vigencia, autoridad o validación empírica. No se repitió OpenAlex, Crossref, Scopus ni la consulta detenida por E-05.
