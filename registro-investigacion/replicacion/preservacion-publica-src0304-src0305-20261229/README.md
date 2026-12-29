# Custodia CC BY 4.0 de SRC-0304 y SRC-0305

## Alcance

Borrador separado de #465 para preservar dos manifestaciones arXiv v1 que ya constan en el catálogo. No incorpora cambios a maestros o catálogo, no crea una nueva I y no altera E-05 ni sus conteos. La custodia no equivale a una versión editorial.

## Verificación

Se recuperaron copias ya existentes en custodia privada, sin reconsultar ni descargar desde arXiv. Sus SHA-256 coinciden con los manifiestos de custodia previamente preservados; las portadas identifican el `v1`, autores y fechas y `pdfinfo` confirma 4 y 20 páginas. Los bytes de cada PDF se conservan sin cambios y aparecen una sola vez en `ref/pub/`.

Las licencias CC BY 4.0 de las fichas oficiales exactas arXiv v1 se corroboraron en [#131, comentario 8197003917](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8197003917), con antecedente en [#131, comentario 8084726235](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8084726235). Los avisos de licencia y notas de atribución por fuente constan en los archivos `*_ATTRIBUTION.txt` y en `manifest.json`.

Para SRC-0305, la figura 1 cita como base a Guizzardi et al. (2022) y Fonseca et al. (2022), sin una indicación expresa de exclusión. Se conserva solo integrada en el PDF completo; no se extrae ni se reivindican derechos sobre las fuentes subyacentes.

## Estado de integración

Este PR es un borrador de custodia. No se solicita revisión final ni ejecución de CI en esta etapa. No integrar hasta conciliar catálogo, `STATUS.md`, índice y bitácora con los cambios vigentes de #460–#465 y revisar el conjunto completo. El parche de maestros permanece separado y no está incluido.
