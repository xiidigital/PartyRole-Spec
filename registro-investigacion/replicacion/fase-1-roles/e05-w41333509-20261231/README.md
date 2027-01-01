# Propuesta E-05 de I parcial para W41333509

**Estado:** P en etapa 1; se propone I parcial en etapa 2. La propuesta aún requiere revisión independiente exacta e integración legítima.

## Identidad

Johannes de Jong, *A Method for Enterprise Ontology based Design of Enterprise Information Systems*, tesis doctoral, Technische Universiteit Delft, 2013. DOI público: <https://doi.org/10.4233/uuid:66c177e8-9da2-407a-83b4-fa80789a676e>. Se identifica una tesis; no se la presenta como artículo editorial.

La fila del piloto conserva la clave fija `W41333509`; `SRC-0476` identifica únicamente el registro bibliográfico de la fuente.

## Alcance del dictamen

La lectura dirigida de §4.5.1 y tabla 4.1, pp. impresas 68–69, separa responsabilidades de diseño de modelos, asignación de sujetos o agentes a `actor roles` y ejecución operacional. En §5, pp. impresas 79–80, reglas 6–9 y 14, el texto distingue cumplimiento concurrente o colectivo, delegación con responsabilidad retenida, automatización y trazabilidad de un hecho dentro del modelo organizacional. Parte de los fundamentos se atribuye a Dietz, ψ-theory y GSDP; no se reivindica originalidad de esas distinciones.

La propuesta es un comparador conceptual parcial de asignación, cumplimiento y responsabilidad. No demuestra identidad persistente de una adscripción, continuidad temporal, autoridad jurídica, mandato ni un acto real ejecutado por una persona u organización. No se afirma lectura integral.

## Derechos y consulta analítica

Fecha UTC de consulta analítica del ejemplar: **2026-12-30**. El nivel fue una lectura dirigida de la portada, §4.5.1, tabla 4.1 y §5; no se afirma lectura integral. La obra tiene derechos reservados y no se afirma permiso de redistribución. `SRC-0476` se reserva provisionalmente para la fuente bibliográfica; no se añade a `main` hasta la integración.

## Proyección condicionada

La base histórica `58914a5579c52c296058e235e3d99fda1e71f4d9` permanece documentada para la proyección. El predecesor local real es el candidato #475 `c9e48e16f514a21c4a347c3d2f603fe35dd01620`, tree `9561ef57c2054136834fdaa3922506f5f927a9e6`; el merge #476 `99c64495bdabfcb349055dd127e7e2bab0290398`, tree `b968f87798ce7412928aaea7ebac594c53c262d0`, tiene ese commit como primer padre y el head publicado #476 como segundo. Contra ese predecesor real, el delta añade solo W41333509 y SRC-0476. El head publicado #476 se conserva como segundo padre y sus dos filas nuevas se cotejan exactamente; su snapshot remoto no contiene por sí solo todas las filas acumuladas de #469–#475, que se preservan desde el primer padre local. Si la propuesta se integrara: 816/2.346 decisiones fijas y 1.530 pendientes (1.519 P + 11 A); 315 I globales; 899 filas de piloto y 431 fuentes. Sin capturas nuevas, la cobertura proyectada sería 297/315 recibos entrantes y 298/315 listas salientes. Estas cifras son solo proyección de la propuesta; el estado integrado permanece 815/2.346, 1.531 P/A, 314 I, 898 filas y 430 fuentes, con coberturas actuales de 297/314 y 298/314.

Seguimiento científico: [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Reserva provisional: [#76, comentario 8239844753](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8239844753).

## Verificación local

Desde la raíz del repositorio, con Python 3; `--pruebas` comprueba ancestry, árbol, padres, lista exacta de rutas, delta real, identidad/licencia y tres mutaciones negativas:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-w41333509-20261231/verificar.py --pruebas
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-w41333509-20261231/SHA256SUMS
```
