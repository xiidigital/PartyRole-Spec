# Segunda lectura de OTRAS — 26-12-2026

Publicado para revisión en [PR #325](https://github.com/xiidigital/PartyRole-Spec/pull/325), sobre main `0ef76c5233a7e7d3b3fe6632fb0e36ac4e111744`; el head inicial de revisión es `3520e1ff563ea506ac8133642ecfa86d9f324e0d`.

## Alcance

Este expediente parte de main 0ef76c5233a7e7d3b3fe6632fb0e36ac4e111744. Se revisaron cuatro copias exactas ya materializadas por la vía autorizada de Library. No se hizo ninguna consulta o descarga nueva. Las copias, sus identificadores privados, rutas locales y huellas binarias no se incorporan a Git.

Tres identidades reciben una propuesta de inclusión parcial tras texto completo y segunda lectura independiente:

- W137437123, Udupi y Singh (2006): agente, organización, contrato y compromiso, con delegación de compromisos.
- SRC-S-0316, Díaz Legaspe (2009): criterios de identidad, persistencia, discriminación y reidentificación.
- SRC-S-0332, Galguera Rosales y Hickman Rodríguez (2026): identidad social individual/colectiva, continuidad, relaciones, contexto y reconocimiento.

En W137437123 el artículo ocupa las páginas impresas 721–726; sus localizadores decisivos están en las páginas impresas 722–724 (PDF físico 2–4). Esto corrige el rango 722–727 anotado en el comentario previo de #131/8067279117; no se amplía el alcance de la lectura.

SRC-S-0196 queda P: el manuscrito local contiene un contraste potencialmente útil sobre equivalencia/subsunción de conceptos de rol entre ontologías, pero la copia no acredita que sea la versión editorial vinculada al DOI. No se transfieren sus afirmaciones a esa edición.

Las nueve identidades del corte OTRAS de #131/8069083242 y #8069094660 se mantienen sin cambio: ocho P por los impedimentos documentados y W2615603399 también P porque solo hay una paráfrasis del texto indexado y la copia exacta no está disponible para segunda lectura. No se repite su HTTP 403 ni se busca una ruta alternativa. Véase otras-nueve.csv. Otras seis propuestas de lecturas previas —W1498444112, W1711794216, SRC-S-0920, SRC-S-0638, SRC-S-0921 y SRC-S-0657— tampoco cambian; permanecen P por los límites de texto, edición o acceso ya registrados en pendientes-previas.csv.

## Dictámenes y límites

decisiones.csv conserva identidad, versión, localizadores, razón y límites por cada uno de los cuatro textos. Las tres propuestas I son comparadores parciales: no establecen una ontología universal de parte, un mecanismo general de asignación de rol o una regla de autoridad jurídica. Su clasificación como I no transforma las limitaciones de procedencia/licencia en problemas científicos. En fuentes.csv se registran las versiones y el estado de acceso; no se publican originales, huellas privadas ni rutas privadas.

## Proyección del candidato

Se anexan tres filas de piloto y tres fuentes al prefijo de main:

- piloto.csv: 662 → 665 filas; 158 → 161 propuestas I.
- fuentes.csv: 251 → 254 filas.
- Decisiones definitivas históricas proyectadas: 609 → 612 de 2.346; pendientes: 1.737 → 1.734.
- OTRAS pendientes: 165 → 162.

La proyección solo se vuelve estado integrado después de revisión e integración. No se agregan recibos ni aristas. No se declara saturación ni cierre de fase 1.

## Verificación reproducible

Desde la raíz del repositorio, con el commit base disponible:

    python3 registro-investigacion/replicacion/fase-1-roles/segunda-lectura-otras-20261226/verificar.py
    python3 registro-investigacion/replicacion/fase-1-roles/segunda-lectura-otras-20261226/pruebas.py
    sha256sum -c registro-investigacion/replicacion/fase-1-roles/segunda-lectura-otras-20261226/SHA256SUMS
    git diff --check

El verificador comprueba el prefijo binario exacto del piloto y del registro de fuentes, la identidad de las tres altas, sus categorías, DOI y registros bibliográficos, y que las nueve decisiones OTRAS no se cambien. Los controles negativos rechazan omisión, sustitución de identidad/fuente, cambio de categoría, alteración del prefijo, promoción de las nueve identidades OTRAS y una referencia bibliográfica ausente. El archivo pendientes-previas.csv conserva seis propuestas históricas sin cambio.
