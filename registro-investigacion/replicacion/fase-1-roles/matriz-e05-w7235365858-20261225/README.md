# E-05 · lote de siete cotejos exactos y cruce de la cola MATRIZ

Revisión propuesta en [PR #323](https://github.com/xiidigital/PartyRole-Spec/pull/323); el head queda sujeto a revisión exacta.

Expediente preparado desde `main` `3bb9d68d783fef19d49efbafe37e6e4ae46a9d0f`. El lote contiene siete cotejos de texto completo ya existentes: cuatro propuestas I parciales, una E1 de etapa 2 y dos P que se conservan por incertidumbre de alcance. No incorpora búsquedas, descargas, citas entrantes ni cambios del protocolo. Los archivos de custodia privada permanecen fuera de Git.

## Dictámenes

| Identidad | Dictamen | Base textual | Alcance y límite |
|---|---|---|---|
| W7235365858 | I, etapa 2 | arXiv:2611.18952v1, §§3.1–3.3.1, pp. 6–10 | Mapeo de roles y participación en modelos DSL. No es una teoría general de identidad, autoridad o mandato. Segunda lectura concordante. PDF público CC BY 4.0 ya versionado. |
| W4400932824 | I, etapa 2 | CEUR 3882, PDF pp. 4 y 7–8, §3 y clase `Authority` | Distingue Legal Agent, roles, organizaciones, acciones y modalidades de autoridad. Comparador conceptual parcial; no se extrapolan datos ni procedimientos operativos. Segunda lectura concordante. PDF público CC BY 4.0 ya versionado. |
| SRC-097 / W3029173285 | I, etapa 2 | IJEECS 12(3), §§3–5, PDF pp. 4–6 / impresas 1397–1399, defs. 1–7 y Fig. 2 | RBAC distingue usuario, rol, permiso, asignación y activación. Comparador técnico acotado; no prueba identidad persistente ni autoridad jurídica. Segunda lectura independiente concordante. Texto privado; sin hash ni binario publicado. |
| SRC-S-0285 | I, etapa 2 | Anagramas 15(30), PDF pp. 13–14 / impresas 195–196 | Contraste teórico sobre hecho institucional, poder y reconocimiento colectivo. No formaliza asignación individual. La paginación editorial y las cabeceras del PDF difieren en una página; se preserva la discrepancia. Texto privado. |
| SRC-S-1022 / W4413477833 | E1, etapa 2 | PDF editorial pp. 1–3; apartado “Goffman’s Dramaturgy: Isolation as Role-Performance Failure”, p. 2 | El objeto es la interpretación literaria de *Of Mice and Men*; el rol funciona como lente para analizar personajes y no define ni compara un modelo general de partes/identidad/asignación. El nombre del PDF es Deeksha S Rao; la captura bibliográfica difiere en autoría. Título, DOI e identificador concuerdan. Texto privado. |
| SRC-S-0246 / W4406978847 | P | PDF pp. 5–7, 10, 12 y 15 | Presenta participación y una arquitectura relacional de investigación; la transferencia a roles/partes no queda resuelta. Se conserva P, sin E2 por ausencia de formalización: el texto sí contiene estructura conceptual. Texto privado. |
| SRC-S-0283 | P | PDF físico pp. 24–26 / impresas 56–58; PDF p. 114 / impresa 146 | El texto trata identidad, individuación, subjetivación y roles sociales. Por ello no se confirma la E1 anterior ni se sostiene E2; su transferencia a PartyRole no está resuelta. La D histórica era por insuficiencia y no identifica una obra duplicada. Texto privado. |

El piloto formal recibe cinco filas nuevas: cuatro I y una E1. Las dos P quedan en este expediente como dictámenes conservadores y no se suman a decisiones definitivas. Los cuatro I son comparadores parciales; no respaldan por sí mismos identidad persistente, asignación temporal, facultad jurídica o ejercicio real.

## Custodia y derechos

Los PDF de W4400932824 y W7235365858 son versiones públicas exactas con CC BY 4.0 y ya estaban en `ref/pub/pdf/`; el expediente verifica sus bytes y huellas públicas. Los textos de SRC-097, SRC-S-0246, SRC-S-0283, SRC-S-0285 y SRC-S-1022 se leyeron desde la custodia privada autorizada, fuera del repositorio. No se publican sus binarios, huellas privadas, identificadores de Library ni rutas internas. La presencia de una copia privada no implica permiso de redistribución.

## Cruce exacto de 826 P de MATRIZ

El verificador reconstruye el conjunto con ID exacto, sin unión por título: 831 identidades con `decision_semantica=P` en la campaña semántica que coinciden con categoría `MATRIZ` del saldo congelado; cinco ya tienen decisión formal en el piloto base, de modo que quedan 826 P (635 R6 y 191 del bloque #247). W7235365858 pertenece a esas 826; esta propuesta la resuelve como I y deja 825 en ese subconjunto.

El inventario por nombre de archivo en los árboles Git existentes encontró un único PDF primario exacto entre esas 826: W7235365858, incluido en este lote. Dos notas exactas adicionales no son copias primarias: W4309569911 conserva una paráfrasis/localizador, pero registra que el PDF no quedó en custodia y que la edición no se certificó; SRC-S-1066 registra una ficha con HTTP 403, sin texto. No se reabren esas rutas. No hubo coincidencias de DOI exacto entre las 826 pendientes y el catálogo de fuentes del `main` base. El resto permanece P; no se infiere exclusión por ausencia de archivo o resumen.

## Efecto proyectado

Desde el piloto base de 657 filas y el catálogo base de 247 fuentes, el candidato conserva ambos prefijos byte por byte y agrega cinco filas de piloto y cuatro fuentes (incluida SRC-0263/W723 del commit previo de esta rama): 662 filas y 251 fuentes. El piloto candidato contiene 158 I, 46 E1 de etapa 2, 14 E2, 3 D y 13 A; los saldos restantes de otras etapas se conservan.

Las cinco decisiones formales propuestas corresponden al universo de 2.346 identidades: 597 definitivas pasan a 602; 1.749 pendientes pasan a 1.744. Dentro de MATRIZ, el saldo vigente tras #321 es 876; W723 lo reduce a 875. W440 reduce ASIGNABLE_SIN_MATRIZ de 53 a 52; SRC-097, SRC-S-0285 y SRC-S-1022 reducen OTRAS de 168 a 165. Estas son proyecciones condicionadas a la integración. No se verificaron recibos propios nuevos: el último corte previo de 153/154 no debe presentarse como cobertura actualizada de estas cuatro I. No se declara saturación ni cierre de fase 1.

## Reproducción

Desde la raíz del repositorio:

```bash
python registro-investigacion/replicacion/fase-1-roles/matriz-e05-w7235365858-20261225/verificar.py --repo .
python registro-investigacion/replicacion/fase-1-roles/matriz-e05-w7235365858-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/matriz-e05-w7235365858-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

La prueba verifica prefijos, identidades/DOI, decisiones, cruce de los 826, huellas de los dos PDF públicos y ausencia de binarios privados. Los negativos cubren sustitución de ID/DOI, omisión, duplicación, cambio de categoría y alteración de un PDF público; las mutaciones de prueba se hacen en memoria y no alteran el piloto.
