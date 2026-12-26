# Adenda: respuestas de resumen exactas para 14 P

Esta adenda corrige la interpretación previa de los flags de resumen en el inventario. El inventario histórico marca `evidencia_resumen=no` para 12 identidades, pero respuestas posteriores archivadas muestran una respuesta exacta con abstract asignable a edición. No falta abstract para esos 12; el flag del inventario refleja un corte previo. Las dos restantes, W1498444112 y W2108234081, también tienen abstracts exactos en materiales archivados. Total comprobado en esta pasada: 14/14.

## Evidencia exacta conservada

`p23-local-abstract-audit.csv` contiene una fila por W, título, DOI cuando existe, fecha, autores, venue/repositorio, archivo JSON, puntero al campo `abstract_inverted_index`, huellas del JSON y del abstract, una frase breve literal y una evaluación limitada al abstract.

- W1498444112: `formalizacion-r6-51-e1-etapa1-20261223/consultas-dirigidas-openalex-13-20261223/W1498444112.json`. El record exacto tiene título, autores y fecha 2010-05-10; DOI no consta. El abstract describe una taxonomía de roles y asignación de agentes según desempeño observado, y explícitamente los trata como expectativas descriptivas, no facetas normativas.
- W2108234081: `consultas-modelado-conceptual-20261218/openalex_role_conceptual_modelling_page1.json`, además de la fila de `resumenes-json-exactos-e05-20261222/resumenes-json-exactos.csv`. Tesis de Giancarlo Guizzardi, 2005, University of Twente, DOI ausente en la respuesta. El abstract enumera objetos, relaciones, partes, roles y tipos en la ontología fundacional. No se verificó texto completo o páginas en este bloque.
- W2083177526, W7124158316 y seis de los demás IDs usan los JSON exactos listados en `adjudicacion-semantica-1708.csv`, campo `archivo_json`; W4213418540 y W4234309508 proceden de `DOI-LIST-01.json` y `DOI-LIST-02.json`. La matriz conserva el índice de resultado JSON y hashes, no solo el localizador wildcard de la adjudicación.

## Relevancia y orden para segundo cotejo

Los seis priorizados inicialmente son los candidatos más directos en los abstracts: W1498444112 (taxonomía/asignación de roles), W2108234081 (roles/tipos en modelado estructural), W2083177526 (entidades organizacionales de orden superior) y W7124158316 (compromisos/protocolos de agentes); W4213418540 y W4234309508 aportan contexto de agencia grupal, autoridad, asignación de función y reglas constitutivas. Los otros ocho quedan ordenados por valor potencial: W1491753525 (metamodelo organizacional), W118380698 (jerarquías organizacionales dinámicas), W4392988614 (identidad/individuación de procesos), W4213097648 (práctica de modelado fundacional), W2116046643 (método de ingeniería MAS), W1758946657 y W2799899844 (revisiones de MAS), W4292963424 (ontologías y Web semántica sin mecanismo parties/roles explícito en el resumen).

Esta priorización no es una inclusión ni exclusión. Para los 14, la evidencia disponible aquí es un abstract de metadatos, no texto completo, páginas o secciones. En particular, modelos de agentes de software no prueban por sí mismos una party humana/jurídica, autoridad legal, nombramiento o ejercicio real. W1498444112 es un mecanismo descriptivo y basado en desempeño; W7124158316 modela compromisos sociales de agentes; W2108234081 es el más cercano a un fundamento formal de roles y tipos, pero sus definiciones deben leerse en el texto.

El inventario de custodia consultado por ID y título no localizó los originales; el índice privado de 20 originales consultado tampoco enumera estos seis. W2108234081 tenía URL institucional guardada en los metadatos; en este corte no se abrió ni se recuperaron bytes; W1498444112 conserva una URL de PDF en su respuesta metadata, tampoco abierta; W7124158316 registra un 503 previo, no se reintentó. Los otros abstracts no acreditan disponibilidad de original. Se conservan todas las P.

## Reproducir

```sh
python3 p23_local_abstract_audit.py --snapshot-dir /ruta/al/snapshot
python3 verify_p23_local_abstract_audit.py --snapshot-dir /ruta/al/snapshot
```

El extractor exige 14 IDs exactos, encuentra cada record en el JSON archivado, comprueba el abstract, el puntero y una frase literal breve. El verificador vuelve a generar en un área temporal y compara bytes; incluye negativos de identidad omitida/duplicada y frase/campo modificado. Solo se usan archivos ya presentes en el snapshot; no hay llamadas, descargas, consultas ni cambios al repositorio.

## Seguimiento posterior al corte

En una lectura dirigida posterior del 26-12-2026 se confirmó el texto de la tesis W2108234081/SRC-029 en el PDF institucional de Twente, sin guardar copia por reserva de derechos; el cotejo científico de esa manifestación se documenta por separado. W1498444112 tuvo impedimento previo HTTP 503 y no se reabrió. W2799899844 (HTTP 202 sin texto) y W4292963424 (HTTP 403) conservan P, sin repetir ruta. No se reescriben los estados de este corte de referencias indexadas ni se infiere una selección por la mención. Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).
