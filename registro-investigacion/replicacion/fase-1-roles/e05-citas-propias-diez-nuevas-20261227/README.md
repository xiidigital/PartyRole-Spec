# E-05 · Citas propias de las diez I integradas después de #434

Captura dirigida del 27-12-2026 UTC, basada en [main #438](https://github.com/xiidigital/PartyRole-Spec/commit/826783a76a406978c77278b7c9c72c1c0920b987). Las diez semillas de #435 y #436 ya tenían dictamen I parcial de etapa 2; no constituyen nuevas decisiones científicas. Se preservan como claves históricas SRC-007 y SRC-S-1071 y como identificadores del índice sus W correspondientes. El DOI recuperado por el índice no autentica la manifestación de autor ni se asigna retroactivamente al ejemplar consultado; en particular W2793890341 conserva la reserva de la versión preprint.

## Resultado comprobado

| Medida | Resultado |
|---|---:|
| Semillas distintas | 10 |
| Listas salientes propias | 10 (una explícitamente vacía) |
| Referencias salientes indexadas | 554 |
| Recibos entrantes terminales | 10 |
| Páginas entrantes | 17 |
| Citantes únicos por semilla, sumados | 863 |
| Pares dirigidos distintos de este lote | 1.417 |
| Coincidentes con el subconjunto histórico cotejado | 13 (9 salientes, 4 entrantes) |
| No encontrados en ese subconjunto | 1.404 |

La [cobertura individual](cobertura.csv) y los [pares](pares.csv) conservan sentido, página y ordinal de la consulta, no ordinal impresa. `W4213418540` tiene una lista **indexada** vacía y 704 citantes en ocho páginas; esto no afirma que la obra carezca de referencias bibliográficas (la adenda #438 registra 115 entradas impresas). En el conjunto de capturas no se repite un par al sumar ambas direcciones. No se altera la selección fija de 2.346 ni se incorpora al denominador ninguna contraparte.

Se contrastan 14 blobs Git fijados a #438 ([insumos y huellas Git](insumos-historicos.json)), con 22.365 pares históricos distintos en ese conjunto. Las [13 coincidencias exactas](coincidencias-previas.csv) llevan localizadores; no se recuentan como nuevas aristas. Las otras 1.404 no se localizaron en los 14 insumos, no se declaran nuevas globalmente, no constituyen elegibilidad automática y no demuestran saturación. Las 903 entradas impresas de #438 son una medida separada. No se modifica un maestro de aristas con este cambio.

La base histórica de #421 acreditaba 275 recibos entrantes y 276 listas salientes de 292 I. #435 y #436 agregaron diez I sin añadir citas propias; como las diez capturas nuevas son distintas de ese corte, este bloque acredita **diez recibos y diez listas adicionales**, por lo que el corte referido a las 302 I de #438 es 285/302 entradas y 286/302 listas. Una I posterior, si se integra, no se cuenta aquí sin recibo propio. No se proyecta un cero para las demás identidades ni se declara una ronda completa sin nuevas elegibles. Fase 1 abierta.

## Método y conservación

API oficial de OpenAlex ([autenticación y cuota](https://help.openalex.org/api/authentication/), [referencia](https://help.openalex.org/api/)). Se comprobó cuota diaria gratuita suficiente antes de ejecutar, 28 solicitudes incluida la comprobación de cuota, coste de cuota gratuita 0,0017 USD; no se hizo cargo adicional ni reintento. Captura saliente por W exacto con campos ID, DOI, título, año y `referenced_works`; captura entrante `cites:W,to_publication_date:2026-12-12` con cursor, cien registros por página y campos ID, DOI y año. Se exigió identidad exacta, ausencia de duplicados, total terminal y cursor final nulo. El campo de respuesta que corresponde al resultado se conserva en [capturas.jsonl](capturas.jsonl), y sus huellas verificables y filtros sin credencial en [recibos.jsonl](recibos.jsonl); la huella del cuerpo HTTP original es una constancia histórica. Se excluyen la respuesta de cuota, cabeceras de cuenta, credenciales y URL de transporte autenticado. Los datos seleccionados de OpenAlex son CC0. Los originales textuales de las obras no forman parte del expediente.

## Reproducción sin red

En un repositorio que contiene los blobs Git anclados:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-citas-propias-diez-nuevas-20261227/verificar.py --repo . --pruebas
```

El verificador coteja las 27 capturas con sus huellas, confirma las diez claves, cardinalidades, cursor y total por página, reconstruye los pares, verifica el subconjunto histórico desde los blobs fijados y compara los tres CSV. Incluye controles negativos de duplicación, falsa terminalidad y alteración del cuerpo. También acepta una carpeta de los 14 blobs por número (0.blob a 13.blob) vía `--historicos`. `capturar.py` conserva el procedimiento que ejecutó la consulta, **no ejecutarlo en el repositorio ni repetir esta captura**: si se necesita reproducir en otra fecha, copiarlo a un directorio privado y vacío; solicita la clave sin mostrarla, comprueba límite gratuito y no reintenta. Los nuevos resultados de otro día no sustituyen la captura histórica.
