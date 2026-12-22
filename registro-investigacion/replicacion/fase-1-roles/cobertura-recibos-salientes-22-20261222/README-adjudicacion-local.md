# Adjudicación local complementaria de propuestas

Este suplemento usa únicamente dictámenes y localizadores ya versionados en `consolidado-907-propuestas-20261222/dictamenes/`. Es un análisis aislado y no cambia #248, `piloto.csv`, ni decisiones formales. La salida CSV mantiene por fila la propuesta original, el DOI/ID, la referencia exacta al archivo de dictamen y el resultado local propuesto.

## Quince propuestas P/D

Cinco posibles I se cotejaron contra el mecanismo descrito en el localizador exacto:

- **SRC-S-0672** (Locke, §§1–3, pp.237–243): sortal e identificación no aportan mecanismo de parte/rol. P contextual.
- **SRC-S-0687** (§§4–5, pp.176–179): identidad transmundana e identificación epistémica; sin asignación institucional. P contextual.
- **SRC-S-0707** (§§1.1, 4, 5): pluralismo sortal y conteo práctico; sin modelo de identidad jurídica o de roles. P contextual.
- **SRC-S-0987** (DOI 10.5220/0001913301010106): §3.2 p.103 limita modularmente información; §3.3 p.104 elige replicar la base de conocimiento completa; §§4.3–4.8 pp.105–106 tratan DDS publish/subscribe. El archivo editorial identificado tiene 6 páginas, 1,429,974 bytes y SHA256 `8a0ba386367bff406f4352e6833d71543e3704b7064f150c7aadd47eadf1b7b5`. No hay asignación, facultad ni ejercicio de parte: E1 propuesto, no I.
- **SRC-S-1019** (DOI 10.15407/pp2025.04.063): tablas 4–5 pp.68–70 guardan `SocialRole`/`caregivingRole` como atributos de perfil para personalización. Sin asignación de una parte a un rol contextual o autoridad: E1 propuesto, no I.

De las dos lecturas adicionales, **SRC-S-0370** §4 p.10 y **SRC-S-1040** §1 y pp.641–642 describen, respectivamente, un tutor BDI que aconseja mientras el conductor ejecuta, y el “rol” de un argumento como dato en un grafo de conocimiento de salud. Ninguno formaliza identidad/participación de parte ni asignación contextual: E1 propuesto en ambos casos.

De las ocho restantes, **SRC-S-0772, SRC-S-0783, SRC-S-0787 y SRC-S-0799** permanecen P contextual: hay texto exacto ya cotejado, pero los temas son individuación filosófica o identidad representacional y no aportan el mecanismo de parties/roles requerido. **SRC-S-0088, SRC-S-0199, SRC-S-1058 y SRC-S-1059** pasan localmente a E1 propuesto porque sus textos exactos describen, respectivamente, dinámica de redes de amistad/cooperación, taxonomía de incidentes deepfake, un simulador que usa roles preexistentes y jerarquías históricas de derechos/deberes; ninguno modela asignación contextual, mandato o autoridad transferible.

El resultado de estas 15 propuestas es **8 E1 propuestas y 7 P conservadas**; no se propone ninguna I. Son dictámenes locales de trabajo, no adjudicaciones formales.

## Cuatro I propuestas retenidas

- **SRC-S-0704** conserva `I_PROPUESTA_CON_HUELLA_PENDIENTE`. El pasaje de §3 pp.287–288 está consignado en la fila fuente; esa fila registra una respuesta binaria 403 y hash pendiente. No se reintentó ni se inventó hash.
- **SRC-S-0774** conserva I como propuesta. La ficha editorial aportada registra 2026-08-28; el PDF editorial pp.312–331 indica CC BY-NC 4.0 y p.317 (hoja 6) desarrolla el criterio de misma región para individuar eventos. Es evidencia de identidad de evento, no de identidad de acto jurídico o de asignación/autoridad. La copia no tiene hash binario registrado ni se declara lectura completa.
- **SRC-S-0779** conserva I como propuesta. Los pasajes editoriales aportados son p.43 (separabilidad), p.45 (calentamiento/rotación simultáneos con efectos causales distintos pese a colocalización) y p.49 (predicciones causales distintas). Sirven para contraste de identidad de eventos; no fijan un criterio universal de acto jurídico ni modelan asignación/autoridad. No hay hash binario ni licencia de redistribución acreditados y no se declara lectura completa.
- **SRC-S-0894** conserva I como propuesta. La fila ubica §1.5.2–1.5.7 y §2 con tablas; DOI y año 2026 constan, pero no hay fecha exacta de publicación en el registro. No se infiere día.

Las cuatro se preservan sin formalizar ni promover por conteo.

## Otras correcciones y límites

- **SRC-029 / W2108234081**, “Ontological foundations for structural conceptual models”: se corrige la nota previa de acceso. El abstract exacto de 2,215 caracteres está reportado en la evidencia de #245, pero el texto sigue pendiente. P se conserva; el abstract no se convierte en texto completo ni en adjudicación.
- **W4405285128 (Trubina)** y **W4381888725 (Witt)** tienen accesos históricos y lecturas dirigidas de fase 0 en registros existentes. Esas lecturas no constituyen una adjudicación técnica actual E-05/E-08. Se mantienen fuera de las 19 filas de este cotejo: no se inventa I ni se repite adquisición.
- No se publicó ni se incorporó ningún PDF protegido. La cobertura bibliográfica sigue limitada a los expedientes ya disponibles; no implica saturación ni cierre de fase.

## Reproducción y control

El CSV se deriva de los dictámenes individuales versionados. Las pruebas del expediente principal verifican 22 identidades exactas, la unión histórica 47/17 nuevas, cinco recibos completos, nueve apariciones incidentales y las cinco aristas de las adendas de #241. El manifiesto SHA-256 cubre el código, CSV y este suplemento.
