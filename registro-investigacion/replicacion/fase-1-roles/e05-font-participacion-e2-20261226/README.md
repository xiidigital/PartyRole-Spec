# E-05 · cotejo de participación política y electoral

Este bloque local parte del `main` integrado `29803970b222455414fd8f361e0ce8c2a58eac4d` tras #344. Evalúa SRC-S-0234 con el PDF digital editorial exacto ya disponible: 17 páginas físicas, artículo de *Papers* 34 (1990), DOI 10.5565/rev/papers/v34n0.1560, ficha editorial [Papers UAB](https://papers.uab.cat/article/view/v34-font-fontcuberta). El PDF está sin modificar; la ficha declara CC BY-NC 4.0. La copia se incluye en `ref/pub` con atribución y licencia separada, sin conceder uso comercial.

La portada de la copia indica páginas 45–62, mientras la ficha digital registra 45–61; el artículo termina en la página impresa 61 y el archivo contiene 17 páginas físicas. El expediente conserva ambas indicaciones como discrepancia de paginación, no inventa contenido para una p. 62 ni atribuye una página digital faltante.

## Propuesta

| Identidad histórica | Fuente | Etapa 1 | Etapa 2 | Evidencia y límite |
| --- | --- | --- | --- | --- |
| SRC-S-0234 | SRC-0285 · Joan Font Fàbregas y Paloma Fontcuberta Rueda, “Participación política versus participación electoral”, *Papers* 34 (1990), DOI 10.5565/rev/papers/v34n0.1560; OpenAlex W1881873629 | P | E2 | El texto completo compara participación política, electoral y asociativa mediante análisis empírico de encuesta, escalas y tablas. No propone una estructura conceptual inspeccionable de identidad de parte, tipo u ocupación de rol, asignación contextual, mandato o autoridad. E2 se funda en el objeto y método del texto completo, no en el título ni en palabras ausentes. |

La fase 1 sigue abierta. Esta es una propuesta local, todavía no publicada ni integrada. El bloque no cambia E-05, no realiza consultas nuevas y no modifica el denominador de 2.346.

## Reproducción

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-font-participacion-e2-20261226/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-font-participacion-e2-20261226/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-font-participacion-e2-20261226/SHA256SUMS
git diff --check
```

El constructor conserva byte por byte el prefijo de piloto, catálogo y bibliografía desde la base indicada. El verificador coteja identidad histórica, alias W, DOI, raw de metadata ya archivado, estado P del saldo, límites de lectura, licencia y bytes del PDF. Incluye diez controles negativos de omisión, sustitución, promoción, duplicación, prefijo, DOI, bibliografía y alteración del archivo.

| Métrica | Base del candidato #344 | Propuesta local |
| --- | ---: | ---: |
| `piloto.csv` | 727 filas | 728 filas |
| `fuentes.csv` | 295 filas | 296 filas |
| Inclusiones etapa 2 (`I`) | 197 | 197 |
| Exclusiones etapa 2 (`E2`) | 17 | 18 |
| Cohorte histórica definitiva | 675 / 2.346 | 676 / 2.346 |
| Pendientes históricos | 1.671 | 1.670 |

SRC-S-0234 se conserva P en etapa 1; no se identifica como una exclusión de primera etapa. La copia se publica únicamente bajo los términos CC BY-NC 4.0 de la ficha editorial; no se concede permiso comercial.
