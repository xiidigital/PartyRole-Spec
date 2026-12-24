# R2 · B2 · ordinales 31–60

**Alcance.** Este paquete registra una revisión acotada de resúmenes o pasajes públicos para los ordinales canónicos 31–60 de `screening-batch-02.csv`, en #184, head `465404299015010c2c24b6c63ab327fb311614a5`. La fuente es el blob Git `b5f34d77cda6bc168dfb9415ef74b47d7548929c`. El tramo no se superpone con B1 ni con #193 (ordinales 1–30). No modifica la exportación fuente ni E-05.

## Resultado del cotejo

- 30 registros consecutivos, con ID OpenAlex único en el tramo; 30 tenían P en la clasificación de etapa 1 del head fuente.
- Se cotejaron resúmenes o pasajes públicos en 17 registros. En 12 no se verificó contenido primario durante este bloque; esto significa pendiente de cotejo, no acceso denegado ni exclusión.
- El ordinal 60 no se releyó: se conserva la corrección previa de #184, comentario [7841803195](https://github.com/xiidigital/PartyRole-Spec/pull/184#issuecomment-7841803195), que mantiene P por incertidumbre.
- Dos resúmenes sustentan E1 para el alcance de parties y roles: ordinal 50 (modelado de artefactos de sistemas de aprendizaje automático) y ordinal 58 (jerarquías de costos de ciclo de vida). Son propuestas de cribado sustentadas en el resumen, no decisiones de inclusión formal. El resto de lo revisado permanece P o requiere lectura completa para decidir.
- `formal_inclusion` permanece `not_decided` en las 30 filas. Un resumen, una lectura parcial o una analogía de ingeniería de software no constituyen inclusión final ni evidencia organizacional observada.

`records.jsonl` retiene los campos de procedencia del CSV del head fuente y añade el nivel de lectura, la URL pública consultada, el límite y la disposición de esta revisión. Las síntesis son paráfrasis breves. No se incluyeron PDF, texto de artículos, credenciales, cursores ni respuestas crudas. La copia de DNB del ordinal 55 se usó solo para lectura; el propio depósito restringe redistribución y no se incorpora al repositorio.

## Lecturas con aporte verificable

| Ordinal | Fuente y nivel | Aporte que el resumen/pasaje sí respalda | Límite |
|---:|---|---|---|
| 32 | Resumen editorial de RM-ODP | Concepto de comunidad y relaciones necesarias para caracterizarla en lenguaje empresarial. | No identifica asignaciones individuales, intervalos ni actos. |
| 37 | Resumen e introducción SciTePress | Distingue objetos portadores, tipos de rol y colaboración/contexto en software. | No equivale a rol organizacional ni acredita autoridad. |
| 40 | Resumen de la versión del autor | Discute clasificación ontológica multinivel y relaciones `instance-of`. | No es un modelo de asignación de party-role. |
| 45 | Resumen y sección “The institutional ontology” del manuscrito institucional | Separa reglas institucionales, hechos/funciones asignadas y acciones físicas; el caso describe cómo procesos institucionales crean/asignan hechos y se realizan mediante acciones. | Es evidencia conceptual de un modelo, no un registro de acto real ni una regla universal de parties y roles. |
| 46 | Resumen de repositorio de autor | Asocia un rol con el objeto que lo juega y con una institución que representa contexto. | El repositorio indica que no ofrece texto completo; el ámbito es programación OO. |
| 54 | Resumen de repositorio institucional | Modela actividades como eventos, con contexto espacio-temporal y patrón de participación; menciona roles sociales en trayectorias. | El resumen no demuestra autoridad ni ejecución organizacional. |
| 55 | Pasaje del manuscrito de autor en DNB | La adaptación contextual identifica roles (R1/R2) dentro del modelo de software. | Lectura selectiva, no equivalencia con roles de parties; no redistribuir la copia. |
| 56 | Resumen institucional | Ontología de gobernanza para ecosistemas energéticos y un caso P2P. | No decide asignación concreta, vigencia o ejercicio. |
| 57 | Texto público de JOT | Interfaz como tipo y patrones de programación basados en interfaces. | La página y la copia consultada discrepan en la cita del año; no se trata como prueba directa de PartyRole. |

Las demás lecturas están registradas fila por fila, incluidas las que apoyan mantener P. El paquete evita tratar la palabra “social” como criterio de exclusión.

## Reproducción

Desde un clon del repositorio, al situarse en esta carpeta:

```sh
sha256sum -c SHA256SUMS
python3 verify_package.py
```

El verificador no consulta internet. Comprueba los hashes, el rango 31–60, la identidad y procedencia preservadas, la distinción entre contenido cotejado, pendiente y decisión heredada, los dos E1 de revisión, y que no haya inclusión formal. Dos corridas limpias deben producir bytes idénticos en `run-1.json` y `run-2.json`.

## Flujo y límite de decisión

```mermaid
flowchart LR
  A["CSV de #184 · head y blob fijados"] --> B["30 ordinales · 31–60"]
  B --> C["17 resúmenes/pasajes cotejados"]
  B --> D["12 sin contenido primario verificado"]
  B --> E["1 juicio P anterior, sin releer"]
  C --> F["2 E1 sustentados para el alcance"]
  C --> G["P / lectura textual pendiente"]
  D --> G
  E --> G
  F --> H["Inclusión formal: no decidida"]
  G --> H
```

La tanda no completa R2, no ratifica E-08 y no demuestra saturación. Su siguiente paso es leer los textos completos legítimos de las P priorizadas, empezando por las que aportan explícitamente contexto, asignación o participación, y resolver los registros sin resumen primario antes de cualquier decisión final.

### Validación de procedencia del lote original

Desde la carpeta del paquete, `python3 verificar_procedencia.py` coteja el blob Git del CSV fuente y 9 campos de 30 filas (270 comparaciones), rechaza una identidad alterada en memoria y no consulta proveedores. El resultado se conserva en `procedencia-verificada.json`. Esta prueba verifica los registros de procedencia, no el contenido de las fuentes consultadas ni su licencia de conservación.


### Recuperación de copias y recibos · 24 de diciembre de 2026

El [registro de custodia](custodia-20261224.json) documenta 17 referencias ya cotejadas y 2 copias privadas conservadas de forma duradera, con identidad y huellas de copia. No se redistribuyen los archivos. Una respuesta HTTP 200 no equivale a copia conservada ni a permiso de publicación; un bloqueo HTTP no se reintentó. Para los PDF consultados solamente en nivel de resumen, no se descargó el texto íntegro. El P1 de conservación sigue abierto: no todas las manifestaciones exactas se pudieron recuperar con derechos comprobables. Los estados científicos y las decisiones de selección originales no cambian.
