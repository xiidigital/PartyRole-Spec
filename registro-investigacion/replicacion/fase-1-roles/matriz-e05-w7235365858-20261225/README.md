# E-05 · Comparador técnico de roles en modelos de dominio

Expediente local preparado sobre el head de #321 `fb16db69211b4084e88e3da9174fa879105a050a`, que a su vez parte de `main` `34d274100923a55c950d495798acbdd084a29103`. No modifica #321. La fuente W7235365858 permanece P en `main`; este expediente propone I de etapa 2 después de lectura completa y segunda lectura independiente.

## Identidad y versión

Meriem Ben Chaaben, Théo Giraudet, Benoît Combemale y Houari Sahraoui (2026), “From Language-Specific to Cross-DSL: Semantic-Role-Guided Model Completion with LLMs”, arXiv:2611.18952v1, fechado 13-XI-2026, 26 páginas. Identidad OpenAlex W7235365858; DOI de registro `10.48550/arxiv.2611.18952`, conciliado con el registro exacto de R6 y el identificador de versión impreso en la primera página. El folio ACM del PDF deja el campo DOI vacío: no se le atribuye a esta copia un DOI editorial distinto.

El PDF exacto ya está versionado en `ref/pub/pdf/W7235365858_ben-chaaben-et-al-2026_arxiv2611.18952v1.pdf`. El manifiesto de custodia previo registra 1.343.689 bytes y SHA-256 `01898a5718a1ffbbce678945ee6072b52db113af26a230ba6c8790d1b1c02d09`; no se añade ni altera el binario. La licencia CC BY 4.0 y su evidencia constan en `custodia-w4400932824-w7235365858-20261225/manifiesto.json`.

## Fundamento del dictamen

La lectura de §§3.1–3.3.1 (pp. físicas 6–10) identifica una estructura conceptual inspeccionable, no una coincidencia léxica. En §3.2 y Fig. 2 (p. 7), el metamodelo de ejemplo incluye la clase `Role`, una relación `Ticket assignedTo Role` y `Role performs Step`; la instancia nombra “Support Agent” e “Engineer”. En §3.2.2 (p. 8), los autores definen categorías reutilizables `Process`, `Thing`, `Role` y `Goal`, pero delimitan el esquema como pista semántica ligera y dicen que no pretende una semántica formal universal. En §3.2.3 y Fig. 3 (p. 9), una función `M` mapea símbolos del metamodelo a categorías y relaciones; el ejemplo contiene `Role → Role` y `performs → participation`. §3.3.1 (p. 10) usa ese mapeo junto con el metamodelo y el estado cambiante del modelo para puntuar sugerencias.

La propuesta I es acotada: el trabajo sirve como comparador técnico para distinguir clase de rol, relaciones de participación y anotaciones semánticas reutilizables en modelos de dominio. El esquema de anotación describe la función de constructos de un DSL; no equivale por sí mismo a que una parte ocupe un rol. El ejemplo tampoco define una teoría de identidad o continuidad del participante, vigencia temporal/contextual de la ocupación, autoridad, delegación o ejercicio jurídico. Los atributos `id` y `name` son propiedades del ejemplo y no una teoría de identidad. No se extiende el resultado a esas afirmaciones.

La segunda lectura independiente coincide en la estructura de roles y participación y en estos límites. No se ha consultado ni descargado una fuente nueva.

## Efecto proyectado

El cambio local añade una fila I (SRC-0263) al prefijo de trabajo de #321, sin tocar sus dos propuestas ni las 655 filas que ya estaban integradas en #320. Si #321 y este delta se integraran en secuencia, el piloto tendría 658 filas y 155 I; el registro histórico pasaría de 602 a 605 decisiones definitivas de 2.346 y de 1.744 a 1.741 pendientes. MATRIZ pasaría de 878 tras #320 a 875 pendientes después de ambos lotes. Estos valores son proyección: #321 sigue en revisión y `main` no cambia por este expediente local.

El recibo propio entrante de W7235365858 no se consulta aquí. Con la integración de esta I, el corte proyectado de recibos tendría 151 de 155 confirmados y cuatro pendientes: ECGI, W111219300, W1594773397 y W7235365858. Este conteo no es evidencia de saturación.

## Reproducción

Desde la raíz del repositorio:

```bash
python registro-investigacion/replicacion/fase-1-roles/matriz-e05-w7235365858-20261225/verificar.py --repo .
python registro-investigacion/replicacion/fase-1-roles/matriz-e05-w7235365858-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/matriz-e05-w7235365858-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

El verificador exige igualdad de los prefijos congelados, una sola alta de fuente y una sola fila de piloto con identidad/DOI/etapa exactos, y la huella del PDF que ya existe en el repositorio. Los controles negativos mutan el ID, DOI, categoría, omisión, duplicación y bytes del archivo.
