# Cotejo textual de JaCaMo+ · AAMAS 2015

**Base:** `main` #434, commit `274842c07f7c04e6f1862b9830baabdc11da4745`.

## Identidad y custodia

El ejemplar aportado por el usuario corresponde a *Programming with Commitments and Goals in JaCaMo+ (Extended Abstract)*, Matteo Baldoni, Cristina Baroglio, Federico Capuzzimati y Roberto Micalizio, actas AAMAS 2015, pp. impresas 1705–1706, handle institucional `2318/1551728`. Tiene tres páginas PDF: portada y dos páginas del artículo. El PDF no presenta DOI. La cubierta indica copyright ©2015 IFAAMAS y no acredita una licencia de redistribución. El original queda en custodia privada; el binario no está en este cambio.

El PDF fuente aportado por el usuario tiene **577.404 bytes** y SHA-256 `7b096a3a77e1c5bfdc3187f97551a69d88493b37d64a0236f5a87214da17f6a5`. Una segunda lectura independiente confirmó la identidad de esos bytes y revisó los localizadores indicados. La licencia de redistribución no está acreditada; el binario permanece fuera del repositorio.

## Dictamen limitado

Se actualiza W2268617385 a **I parcial en etapa 2** y se conserva **P en etapa 1**. La relación entre rol protocolario, agente que lo ejecuta y poder social del artefacto es un mecanismo técnico-conceptual pertinente a RQ-03/RQ-04/RQ-05. El texto además individualiza deudor y acreedor y distingue antecedentes, consecuentes y estado de compromisos. No fundamenta una asignación persistente entre parte y rol con clave de identidad, regla de continuidad bajo titular/contexto/tipo/intervalo, rectificación, salida y reingreso. El poder descrito es interno a un modelo de agentes de software; no acredita autoridad o mandato jurídicos ni ejercicio humano real.

### Pasajes localizados

| Localizador | Paráfrasis acotada | Uso y límite |
|---|---|---|
| PDF p. 2, impresa 1705, §2 | Un protocolo de compromiso usa roles; la ejecución de un rol por un agente le asigna poderes sociales dentro del artefacto. | Distingue rol del agente ejecutor; no representa una adscripción jurídica. |
| PDF p. 3, impresa 1706, §2 | Se explicitan deudor, acreedor, antecedente, consecuente y estado de compromisos; las operaciones cambian el estado social del artefacto. | Mecanismo relacional y de estado; no equivale a identidad de Party–Role ni a continuidad de una asignación. |

La lectura del texto completo también confirma que el objeto es un resumen extendido de dos páginas, no una especificación general de roles. La evidencia se limita a los localizadores anteriores.

## Identidad de obra y no traslado

- **W2250713304** mantiene **D** como duplicado bibliográfico de W2268617385 según el cotejo previo; no se crea otra fila.
- **W7124158316** permanece **P**. Su DOI `10.65109/pjpt6607` y su resumen no se trasladan a W2268617385 ni fundamentan aquí identidad de manifestación o decisión.

## Efecto de la actualización

| Medida | Base #434 | Este cambio |
|---|---:|---:|
| Piloto, filas | 875 | 875 |
| I globales de etapa 2 | 292 | 293 |
| Cohorte fija definitiva | 797 / 2.346 | 798 / 2.346 |
| P/A de la cohorte fija | 1.549 | 1.548 |
| Fuentes del catálogo | 402 | 403 |

La cohorte no amplía su denominador. La actualización no agrega aristas de citas, no altera E-06/E-08, no inicia Fase 2 y no declara saturación ni cierre de Fase 1.

## Alcance del cambio

El PR actualiza únicamente la fila de W2268617385 en `piloto.csv`, agrega SRC-0420 a `fuentes.csv`, y registra este expediente en `STATUS.md` y la bitácora. No incluye PDF, abstract reconstruido ni original de custodia.

[Manifiesto y huellas](manifest.json) · [Controles negativos](controles.csv) · [Verificador offline](verificar.py).

## Reproducción local

Ejecuta el verificador desde un checkout Git que contenga el commit congelado #434 y el commit candidato:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-jacamo-plus-texto-20261227/verificar.py --repo . --tree .
```

La comparación usa `git ls-tree` para obtener rutas versionadas y `git cat-file blob` para leer su contenido. `.git/`, archivos ignorados y archivos sin seguimiento quedan fuera porque no pertenecen a esos árboles. El verificador no usa `git archive`, no aplica el filtro smudge de Git LFS y no necesita descargar objetos LFS ni acceder a la red.
