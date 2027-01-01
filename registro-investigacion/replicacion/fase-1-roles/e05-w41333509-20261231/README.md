# Propuesta E-05 de I parcial para W41333509

**Estado:** P en etapa 1; se propone I parcial en etapa 2. Sigue pendiente de revisión independiente exacta e integración legítima.

## Identidad y fuente

Johannes de Jong, *A Method for Enterprise Ontology based Design of Enterprise Information Systems*, tesis doctoral, Technische Universiteit Delft, 2013. DOI: <https://doi.org/10.4233/uuid:66c177e8-9da2-407a-83b4-fa80789a676e>. `SRC-0476` identifica solo el registro bibliográfico; la fila del piloto conserva `W41333509`. La cita `@phdthesis{SRC0476,...}` en `02-bibliografia/referencias.bib` usa estos metadatos y no implica permiso para redistribuir el original. El expediente no incorpora PDF.

La consulta analítica se registró el 2026-12-30. Fue una lectura dirigida de la portada, §4.5.1, tabla 4.1, pp. impresas 68–69, y §5, pp. impresas 79–80, reglas 6–9 y 14; no se afirma lectura integral. El texto separa diseño, asignación de sujetos o agentes a `actor roles`, cumplimiento, delegación y ejecución operacional. Parte de los fundamentos se atribuye a Dietz, ψ-theory y GSDP. No se reivindica originalidad de esas distinciones.

La propuesta compara parcialmente asignación, cumplimiento y responsabilidad en el modelo organizacional. No demuestra identidad persistente de una adscripción, continuidad temporal, autoridad jurídica, mandato ni un acto real ejecutado por una persona u organización. No se afirma permiso de redistribución.

## Reconciliación local y proyección

El snapshot histórico publicado de #476 usó como base `58914a5579c52c296058e235e3d99fda1e71f4d9`; sus cifras antiguas quedan preservadas en esa historia. La base exacta de esta reconciliación es el candidato local corregido de #475 `e640f8b5f8c1a5a237e4ebce176dc6dfae3b04c4`, árbol `479cd3f9277d8b96cd23ebd92aa46560a4749a5f`. El head publicado actual de #476 es `0d3fe3cb3bb52983eaaf3907f1366b9154f8542a`; conserva como ancestro su head original `d9d73f138557bda7a29be3746031cc8d5c20ec7c`. La nueva base local #475 todavía no era ancestro de ese head. El merge local `53d64fb44236132fedccb46ea64a5d0de5adb24d` (árbol `46b08d3606f9c688a45f6b838c08ca560903d5a9`) tiene como padres, en orden, el predecesor local #475 y el head publicado actual #476.

Contra la base local #475, el delta añade solo `W41333509` y `SRC-0476`, sin borrar ni cambiar filas previas. La proyección condicional acumulada sería 864/2.346 decisiones fijas y 1.482 pendientes (1.471 P + 11 A), 334 I globales, 948 filas de piloto y 454 fuentes. Las coberturas proyectadas serían 297/334 recibos entrantes y 298/334 listas salientes. Son cifras de candidato; el estado integrado no cambia aquí.

## Verificación reproducible

Desde la raíz del repositorio, con Python 3, el verificador coteja los blobs exactos del predecesor y del merge, el head publicado actual y el histórico, la lista de rutas, los conteos, los metadatos bibliográficos y cuatro mutaciones negativas:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-w41333509-20261231/verificar.py --pruebas
(cd registro-investigacion/replicacion/fase-1-roles/e05-w41333509-20261231 && sha256sum -c SHA256SUMS)
```
