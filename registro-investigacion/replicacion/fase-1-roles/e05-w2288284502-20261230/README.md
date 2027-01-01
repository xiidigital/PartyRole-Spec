# E-05 · W2288284502: I parcial de etapa 2

## Identidad y manifestación cotejada

El corte fijo identifica W2288284502 como Mattijs Ghijsen, *Methods and models for the design and study of dynamic agent organizations* (tesis doctoral, Universiteit van Amsterdam, 2014; ISBN 9789462591240 según el registro de identidad). La manifestación leída es el extracto institucional del capítulo 2, recuperado de [UvA](https://pure.uva.nl/ws/files/2046965/137847_06.pdf). La cubierta coincide en título, autor y año. El archivo tiene ocho páginas físicas: cubierta y páginas impresas 9–15. La ISBN proviene del registro de identidad y no aparece en esta copia parcial.

El extracto se mantuvo en custodia local privada, con 279.070 bytes y SHA-256 `a29fc02a55bd00353bc08976f424346832d6e3bae8e1ccae6b09a07b7715025b`. La copia no se incorpora al repositorio ni se redistribuye; no se acreditó licencia abierta y se respetó la limitación de uso personal comunicada para UvA. Este expediente contiene referencias y metadatos de verificación, no el PDF.

## Evidencia localizada y disposición

En §2.2, p. 10 impresa (p. 3 física), el texto distingue estructura organizacional y comportamiento, presenta agente y tarea como elementos del modelo y relaciona ambos mediante `assigned-to`; permite más de una tarea por agente. Describe la estructura social mediante roles organizacionales de agentes y relaciones entre roles, y menciona relaciones de autoridad y de trabajo. Distingue esa estructura de interacción/comunicación y separa tareas operacionales de tareas de gestión que actúan sobre la organización.

La primera lectura y una segunda lectura independiente concordaron en que el pasaje aporta evidencia textual pertinente para una inclusión parcial de etapa 2 bajo RQ-03, RQ-04 y RQ-05. El alcance se limita a esa representación organizacional explícita. El pasaje no determina por sí solo una entidad de rol independiente del agente ni una identidad persistente o temporal de la adscripción. No acredita continuidad tras retiro/reingreso, autoridad jurídica, mandato ni acto. No se leyó la tesis completa ni se infiere un comportamiento de sistema a partir del modelo conceptual.

Se conserva `etapa1 = P`: el resumen exacto asignable a la identidad no permitía delimitar este mecanismo. Se propone `etapa2 = I` parcial por el pasaje localizado. No se altera ninguna cita, recibo o lista saliente.

## Efecto condicionado y orden

La proyección histórica de esta propuesta, aislada sobre el predecesor `de60b868f36ff7e8200086750a7cf5f58850c714`, cambia la cohorte fija de 815 a 816 decisiones de 2.346 (34,78 %) y el saldo de 1.531 a 1.530 P/A (1.519 P y 11 A). En ese corte, el piloto pasa de 898 a 899 filas, las I globales de 314 a 315 y el catálogo de 433 a 434 fuentes. El head acumulado actual de #469 (`7152420e084f5ea14d26a54a6d46ed209963b53c`) también contiene las cuatro adendas de #469: allí hay 903 filas de piloto y 435 fuentes. El verificador coteja ambas capas y no atribuye el total acumulado a W228. Son proyecciones no integradas; fase 1 continúa abierta y no se declara saturación.

La comprobación histórica aislada conserva como base `de60b868f36ff7e8200086750a7cf5f58850c714`; esa proyección no es el predecesor acumulado real. El predecesor real de #469 es el head exacto de #468, `82c6a0c22e264666cad20f511d30f6d5692ff4aa` (árbol `3616be505236a9796f51368c4f3b596fa18d045a`), que es padre del head publicado de #469 `7152420e084f5ea14d26a54a6d46ed209963b53c`. Sobre #468, #469 conserva intactas las 899 filas y 434 fuentes y añade exactamente cuatro identidades de piloto y SRC-0454. W228/SRC-0453 ya pertenecen al snapshot histórico de #468.

El verificador contrasta los objetos exactos de la base histórica, #468 y #469, además del contenido de `--candidate-dir`; no exige que el `HEAD` del checkout del revisor sea ancestro de ellos. La identidad se asegura con los SHA de blobs y las listas de altas exactas, por lo que un checkout sintético no reduce la integridad de la prueba. La reserva provisional SRC-0453 y el orden propuesto después de #460–#467 constan en [#76, comentario 8205862125](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8205862125). Este expediente no modifica las ramas de esos PR ni la cobertura integrada.

## Reproducción

Desde cualquier checkout de revisor con los objetos Git exactos de `de60b868`, `82c6a0c2` y `7152420e` disponibles, y con el candidato en `--candidate-dir`, ejecutar:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-w2288284502-20261230/verificar.py --repo . --candidate-dir . --pruebas
```

Para reproducir el snapshot histórico de #468 desde un descendiente sin expandir el repositorio, se puede leer directamente la base acumulada fijada:

```sh
git show 82c6a0c22e264666cad20f511d30f6d5692ff4aa:registro-investigacion/piloto.csv
git show 82c6a0c22e264666cad20f511d30f6d5692ff4aa:02-bibliografia/fuentes.csv
```

La prueba confirma que ese objeto produce el árbol `3616be505236a9796f51368c4f3b596fa18d045a`, conserva el prefijo exacto y precede al head publicado #469; después verifica las cuatro altas de piloto, SRC-0454, sus estados e identidad/DOI/licencia. El `HEAD` local del revisor no se usa como prueba de ascendencia.

La verificación no necesita el PDF privado ni conexión de red. Si se tiene autorización personal para verificar el ejemplar en el entorno privado donde se conserva, se puede añadir `--pdf <ruta-privada>`; el programa comprueba sus bytes y SHA-256, sin copiar el archivo. Cinco controles negativos rechazan el cambio de P en etapa 1, la duplicación de identidad, la desvinculación entre fuente e identidad y la mutación de P en los insumos de saldo y adjudicación semántica.
