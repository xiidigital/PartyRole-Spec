# E-05 · lote MATRIZ de 16 decisiones con lectura independiente

Este lote parte del `main` integrado `c50e5d4ef3aafe07570e967e844a1cc33e988a97` (#337). No ejecuta búsquedas nuevas, consultas de citas ni descargas. Usa originales ya preservados y segundas lecturas documentadas en #131. Las 16 propuestas mantienen P en etapa 1; en etapa 2 se proponen 15 I parciales y una E2. W4381888725 es una transición sobre su fila P/A existente, no un registro duplicado. Las otras 15 identidades se agregan una sola vez.

## Alcance de las decisiones

| Identidad | Resultado propuesto | Alcance y límite |
|---|---:|---|
| W4381888725 | I | Witt distingue posición social y ocupante y vincula la ocupación con normas y evaluación del rol; comparador parcial, sin identidad persistente, mandato ni autoridad jurídica. |
| SRC-S-0196 | I | El AAM de Khan–Keet compara mapeo, equivalencia y subsunción entre ontologías; no se equipara al VOR ligado por DOI. |
| SRC-S-0246 / W4406978847 | E2 | El texto completo modela gestión y evaluación institucional con niveles, instancias y participación, pero no una estructura inspeccionable de identidad, rol o asignación entre partes. |
| SRC-S-0282 | I | La reimpresión distingue expectativas del rol y tareas desempeñadas o percibidas; no se colapsa con W101632592. |
| SRC-S-0314 | I | Contrasta identidad colectiva, autoadscripción, reconocimiento y participación; no establece capacidad jurídica universal. |
| SRC-S-0136 / W7215567094 | I | El mediador es un tercero contextual, diferenciado de las partes; no prueba mandato o ejercicio en un caso. |
| SRC-S-1028 / W2766479452 | I | RoleInTime relaciona agente, tipo de rol, tiempo y contexto; es aplicación de un patrón reutilizado, no una regla de continuidad universal. |
| W7239690225 | I | Distingue rol externamente fundado, disposición y realización; no determina identidad de asignación ni mandato. |
| W7161129002 | I | Contrasta agencia operativa bajo fines/restricciones externos con autodeterminación; no acredita personería ni autoridad jurídica. |
| W7213994258 | I | Contrasta sujeto, acción, condiciones y modalidad normativa frente a evaluación de cumplimiento; no identifica asignación o mandato. |
| W127870036 | I | La relación de primera clase contiene participantes con papeles nombrados/tipados y multiplicidad; no acredita autoridad ni identidad jurídica. |
| W2106046707 | I | Las funciones de participante dependen de relaciones y del contexto de red; no demuestra persistencia jurídica o mandato. |
| W4235234849 | I | Distingue ejecutor potencial de actualización efectiva y recoge expectativas de participantes; no acredita atribución institucional. |
| W4283727054 | I | Separa entidad, evento, participación y situación temporal; no afirma rol organizativo ni causalidad universal. |
| W4399357471 | I | Contrasta parte–todo temporal, papel contingente e identidad/procedencia; no universaliza la mereología ni infiere autoridad. |
| W4391660785 | I | Distingue personas, etapas/funciones, membresía y actividad prescrita/documentada; el DOI de capítulo no sustituye la identidad del volumen. |

Los detalles de versión, localizador, razón y límite por identidad están en [`decisiones.csv`](decisiones.csv), con los metadatos en [`fuentes_delta.csv`](fuentes_delta.csv). Las 16 conservan P en etapa 1. La única E2 resulta de lectura completa; las otras decisiones de etapa 2 son comparadores parciales. No se declara que las comparaciones parciales sean una teoría general de PartyRole.

## Identidad, versiones y reserva

[`preflight.csv`](preflight.csv) cruza las 15 altas contra el saldo histórico fijado, el piloto y el catálogo en la base exacta. No hay clave de piloto ni DOI exacto duplicado. SRC-S-0282 declara ser reimpresión de una obra anterior asociada a W101632592; ese W se registra como relación bibliográfica, no como alias de identidad ni motivo para colapsar filas. SRC-S-0314 tiene DOI asociado por ficha editorial y no impreso; SRC-S-0136 tiene un W relacionado explícito. SRC-S-0196 es un AAM y el DOI identifica la edición editorial vinculada, no equivalencia binaria; SRC-S-1028 y W4391660785 conservan, respectivamente, DOI de tesis y DOI de volumen, no se sustituyen por identificadores de capítulo.

SRC-S-0234 permanece P y fuera del delta. La ficha editorial y el índice fijan pp. 45–61; la copia existente tiene 17 páginas y termina en p. 61, aunque la portada imprime 45–62. La concordancia con la edición digital no prueba contenido de una página impresa 62 ni identidad binaria; véase [`reservas.csv`](reservas.csv) y #131/8083668959. Se requiere verificar la correspondencia de la copia ya existente, sin descargarla de nuevo.

## Custodia y licencias

Los originales de investigación quedan en custodia privada. No se publican copias de derechos reservados, licencias NC/ND, licencias no acreditadas o metadatos privados de custodia. Solo se incorporan, sin modificar, dos PDFs con autorización CC BY 4.0 impresa en cada documento: W7239690225 (CEUR) y W7213994258 (CEUR). Ambos archivos incluyen la atribución de autores en su primera página. El constructor fija las SHA-256 ya cotejadas de esas dos copias y se detiene ante bytes distintos antes de escribir maestros o regenerar manifiestos; el verificador usa las mismas huellas fijas. W4283727054 indica CC BY sin versión; W4399357471 tiene la licencia solo en metadatos archivados; el volumen W4391660785 excluye figuras. Esas tres copias permanecen privadas.

La ficha pública de custodia y límites está en [`custodia-local.md`](custodia-local.md). No incluye hashes, Library IDs ni rutas privadas. El [`manifest.json`](manifest.json) y [`SHA256SUMS`](SHA256SUMS) incluyen solo artefactos públicos y maestros del repositorio.

## Reproducción

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-matriz-16-decisiones-20261225/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-matriz-16-decisiones-20261225/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-matriz-16-decisiones-20261225/SHA256SUMS
```

El constructor acepta los bytes exactos de la base, del snapshot anterior de tres referencias SRC-0291–SRC-0293 o del candidato reproducido; detiene la operación ante cualquier otra divergencia. Conserva el contenido íntegro de las 708 filas históricas del piloto excepto la transición declarada P/A→P/I de W4381888725, añade 15 filas y agrega 16 fuentes y 16 referencias. El verificador exige correspondencia uno a uno entre las 16 claves BibTeX y los 16 IDs SRC. Para el piloto, catálogo y bibliografía, compara los bytes maestros contra el candidato generado. Incluye negativos de omisión/duplicación bibliográfica, sustitución de SRC por W, alias de reimpresión, DOI discrepante, promoción indebida de etapa 1, localizador ausente, truncado y alteración histórica. Un negativo copia los dos PDFs públicos a una carpeta temporal, altera una copia desechable y pasa ese árbol por la comprobación real de huella fija del constructor y del verificador; los originales conservados no se modifican.

## Conteos condicionados

Main de #337: 708 filas de piloto, 273 fuentes, 178 I y 16 E2; cohorte histórica fija: 655/2.346 decisiones definitivas y 1.691 pendientes. Si pasan revisión e integración las 16 decisiones, el candidato tendrá 723 filas, 289 fuentes, 193 I y 17 E2; la cohorte histórica quedará en 671/2.346 definitivas y 1.675 pendientes. La fila de Witt cambia de A a I y se conserva en su posición. No se añaden recibos de citas ni se interpreta una ausencia como cero. Este lote no demuestra saturación ni cierre de fase.
