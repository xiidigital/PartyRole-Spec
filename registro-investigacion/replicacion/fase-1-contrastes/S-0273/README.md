# S-0273 · «Roles sociales» en diseño y género

[Issue #147](https://github.com/xiidigital/PartyRole-Spec/issues/147) · [Coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [S-0268](https://github.com/xiidigital/PartyRole-Spec/issues/131) · fase 1

## Identificación y versión

Chimenz, Luisa; Iebole, Sara. (2024). *Breaking Boundaries: How Design Transforms Social Roles and Gender Stereotypes*. KAMC2024, pp. 213–221. DOI [10.22492/issn.2436-0503.2024.21](https://doi.org/10.22492/issn.2436-0503.2024.21). Es el candidato S-0268/W4405824083; el DOI y título exactos no aparecieron en S-0269 ni en los cotejos previos consultados.

Crossref devolvió HTTP 200 el 2026-12-16 10:28 CDMX: 1,772 bytes; SHA-256 `1564e6be875806a7d896eee480bfdb69ed04b496b77dfc40e782831a6952778c`. Registra artículo de actas, páginas 213–221 y fecha 2024-12-11. La [ficha del archivo editorial IAFOR](https://papers.iafor.org/submission83796/) lo identifica como parte de KAMC2024 / *Official Conference Proceedings*, fecha de publicación 2024-12-27, cita las mismas páginas y enlaza el texto íntegro de nueve páginas. Se conservan por separado las dos fechas que declaran las fuentes.

El [visor del archivo IAFOR](https://papers.iafor.org/wp-content/uploads/papers/kamc2024/KAMC2024_83796.pdf) presentó nueve páginas con título, autores y encabezado *Official Conference Proceedings*. La versión se identifica como el texto publicado por el archivo editorial; no se descargó ni se guardó copia local.

## Licencia observada

La [política de publicaciones y licencia IAFOR](https://papers.iafor.org/iafor-publications-and-license-agreement/) permite acceder, descargar, copiar y redistribuir artículos cubiertos por la licencia de usuario para fines no comerciales, si se cita la versión publicada con DOI y enlace, se mantiene íntegro el artículo y sus avisos de copyright y se enlazan las condiciones; el reutilizador debe verificar además los componentes de terceros. La página general no equivale a una autorización comercial ni elimina derechos de terceros. No localicé en la portada un aviso individual que amplíe esos términos.

## Pertinencia y decisión

Leí el texto publicado en el visor web del editor. El trabajo discute cómo el diseño influye en normas, identidades y estereotipos de género; usa «roles sociales» como categorías o expectativas socioculturales. No formula una relación de asignación entre una parte y un tipo de rol, ni una identidad, autoridad, vigencia o cardinalidad de esa relación. La similitud léxica no satisface el criterio de Party–Role.

**Decisión de cribado: excluir como fuente para modelar la relación formal Party–Role; conservar solo como resultado negativo de búsqueda contextual.** No se reserva ni asigna un `SRC-*`. La política IAFOR indica permiso general para redistribución no comercial con condiciones. La decisión de no publicar PDF no constituye excepción al requisito de resguardo de AGENTS.md: no hay copia local acreditada y el hallazgo P1 de conservación permanece abierto. No se publica PDF.

## Reproducción y límites

Desde la raíz del repositorio, con Python 3 y acceso a Internet:

```sh
python3 registro-investigacion/replicacion/fase-1-contrastes/S-0273/verificar_fuente.py
```

El script consulta Crossref y las dos páginas oficiales de IAFOR, comprueba DOI, título, páginas y términos de licencia, e imprime estados HTTP, tamaños y huellas de la respuesta obtenida. No descarga el PDF: reproduce el cotejo de metadatos y de las páginas editoriales, no la lectura ni el juicio de pertinencia. La [ficha oficial del archivo editorial](https://papers.iafor.org/submission83796/) permite localizar hoy la versión publicada (pp. 213–221), pero no identifica una versión binaria inmutable. No hay copia local ni huella del PDF, por lo que el resguardo reproducible sigue pendiente.

Los datos de traza y la decisión están en [cotejo.json](cotejo.json). La búsqueda fue dirigida y no exhaustiva; este cotejo no modifica la etiqueta o decisión histórica de S-0268 ni reanuda E-05/Scopus.

## Conciliación de seguimiento · 2026-12-24

La [bitácora de main, corte #245](https://github.com/xiidigital/PartyRole-Spec/blob/bc110b94f379942b9a60f1ddb66327565cb7af46/registro-investigacion/bitacora-sesiones.md#L796) reutiliza esta evidencia textual registrada para una E1 aditiva de W4405824083. Es una lectura histórica en visor, no una copia reproducible del original. No se deduce otra alta en el piloto ni se modifica E-05/S-0268. La verificación de este corte consiste en contrastar el registro JSON y sus huellas de respuestas históricas declaradas; no se volvió a ejecutar el verificador que consulta páginas en Internet.
