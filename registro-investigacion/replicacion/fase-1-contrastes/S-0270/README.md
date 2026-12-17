# S-0270 · Concepción y ejercicio del rol en teoría internacional

[Issue #142](https://github.com/xiidigital/PartyRole-Spec/issues/142) · [Fuente SRC-0178](../../../../02-bibliografia/SRC-0178.md) · [Fase 1 / PR-12](../../fase-1-roles/README.md)

**Pregunta.** ¿Qué distingue la concepción del rol de su ejercicio en el análisis de Friedrichs y Sommer, y qué alcance tiene para PartyRole?

> **Estado E-08 propuesto:** SRC-0178 queda como registro histórico, excluido del corpus directo y de la síntesis activa. Los fixtures de #149/#150 siguen siendo sintéticos; las citas a la fuente preservan procedencia de diseño, no evidencia empírica.

## Resultado dirigido

La fuente primaria define los roles sociales en términos de posición/categoría reconocida y expectativas de ego/alter; separa esa noción de la concepción que el actor tiene de su posición y de las expectativas ajenas. Su codificación observa instrumentos, metas y otros significativos en documentos, y estudia cambios por rol y en la composición y jerarquía del conjunto de roles. La fuente no presenta un esquema de asignaciones Party–Role ni prueba que una concepción declarada corresponda al ejercicio efectivo.

El caso empírico es la UE ante el conflicto Rusia–Ucrania. El artículo informa 15 conclusiones del Consejo Europeo y 235 comunicados de la Comisión Europea entre 2015-02-15 y 2023-07-31 (resumen, p. 4; método, pp. 9–10). Clasifica algunos roles como ajustados, adaptados, innovados o abandonados (SRC-0178, pp. 8–18). Los autores dejan abierta la traducción de concepción a enactment y el análisis de contestación por miembros de la UE (p. 20).

**Interpretación para el proyecto.** El contraste apoya mantener separadas las descripciones de una expectativa/concepción y la evidencia de ejercicio, y recuerda que una entidad colectiva puede ser actor analítico. No permite inferir identidad, autorización, temporalidad, cardinalidad o autoridad de una relación Party–Role. Queda fuera de #29, que conserva su alcance; tampoco reinicia la búsqueda E-05.

## Cotejo de consistencia del resumen

El control reproducible compara categorías y cifras declaradas por el texto, sin inferir datos ni reconstruir el análisis de contenido:

| Afirmación registrada | Localizador primario | Cotejo |
|---|---|---|
| Definición social de rol y concepción | pp. 6–7 | Posición/categoría y expectativas; percepción del actor y expectativas ajenas |
| Variables de codificación | pp. 10–11 | Instrumentos/estrategias, metas y otros significativos |
| Corpus y periodo | p. 4; pp. 9–10 | 15 conclusiones; 235 comunicados; 2015-02-15–2023-07-31 |
| Resultados de cambio | pp. 11–18 | 3 ajustes; 4 adaptaciones; 2 innovaciones; mediador abandonado |
| Concepción no equivale a ejercicio observado | p. 20 | Los autores proponen estudiar esa traducción en investigación futura |
| Discrepancia terminológica | pp. 8, 17 | Tabla/resultados: adjustment; primera frase de conclusión: transformation |

El conteo 3/4/2 aquí resume las listas categóricas de los autores; no es una nueva codificación independiente. La etiqueta “innovaciones” cubre protector y proveedor de seguridad militar.

## Reproducción de procedencia

- Fuente/version: LSE Research Online, ítem 126597; VoR; CC BY 4.0, verificado en el registro institucional y portada del PDF.
- Descarga: `https://eprints.lse.ac.uk/126597/1/friedrichs-sommer-2024-ontological-security-crisis-and-role-conception-change-the-impact-of-the-russia-Grupos-5-y-6.pdf` (HTTP 200 tras redirección; PDF 1.5; 27 páginas; 294,522 bytes).
- El endpoint PDF de SAGE no fue accesible desde esta ejecución (anti-bot); no se usó como procedencia de la copia.
- SHA-256 del PDF archivado: `265d2b50da3675d6e30d43597f55db8effe6582f69a5837bbe8fe5bb34476994`.
- Acceso: 2026-12-16 03:10 CDMX. No se afirma que el almacenamiento local fuera de Git tenga persistencia.
- La copia depositada no fue alterada. Atribución: Friedrichs y Sommer (2025), DOI 10.1177/13540661241304533, CC BY 4.0.

```mermaid
flowchart LR
  C[Concepción y expectativas] -->|se distingue de| E[Ejercicio del rol]
  D[Documentos de la UE] -->|codificados en| C
  D -. no mide directamente .-> E
  S[PartyRole: instancia/relación] -. sin equivalencia demostrada .-> C
```

## Límites

Lectura dirigida, no réplica del análisis de 250 documentos. El apéndice digital no se reprodujo. La unidad y contexto son las concepciones de rol de la UE en el conflicto específico. Las categorías reportadas son evidencia de teoría y política internacional, no validación de un patrón de datos.
