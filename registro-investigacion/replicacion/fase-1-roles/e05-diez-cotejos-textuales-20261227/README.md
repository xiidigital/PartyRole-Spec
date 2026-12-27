# Diez cotejos textuales de E-05

**Base exacta:** #435, commit 49813c779a87869b146a6439b17ee56db4311681. Seguimiento en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Este paquete propone diez decisiones de segunda etapa, todas con P en etapa 1: nueve I parciales y una E1. Seabright–Kurke tiene tres lecturas independientes concordantes; las otras nueve identidades, dos cada una.

## Alcance

Las diez identidades ya pertenecían a la cohorte fija de 2.346 y tenían P al corte de #435. El cotejo de la fila histórica confirma que Seabright–Kurke pertenece a SRC-007, vinculada a W1997077913; se distingue de SRC-0007. Para Tuomela se conserva SRC-S-1071 como identidad fija, vinculada a W4213418540 como identificador de índice. Los otros ocho registros se identifican por su W de cohorte. No se añade obra al denominador.

La propuesta eleva las decisiones definitivas de 798 a 808 y reduce P/A de 1.548 a 1.538. El piloto aumenta de 875 a 885 filas, con 302 I y 47 E1 en etapa 2; el catálogo pasa de 403 a 413 fuentes. Las nueve I nuevas elevan el total global de I en nueve; la E1 no se cuenta como I.

## Evidencia y límites

La tabla [decisiones.csv](decisiones.csv) registra para cada identidad la manifestación cotejada, los localizadores, una paráfrasis breve y los límites. La inclusión parcial se aplica a mecanismos conceptuales inspeccionables y delimitados. No se equiparan agentes de software, personas, membresía física, clasificación temporal o rol organizacional con una parte jurídica. Tampoco se infieren continuidad de identidad, autoridad, mandato ni ejercicio real cuando el texto no los establece.

La revisión de Russo y Mecella se atribuye a los modelos que reseña. La copia de Baldoni y coautores de 2018 se identifica como preprint; no se asigna a esa manifestación el DOI de la publicación relacionada. Bistarelli y Santini reciben E1 en etapa 2 porque el texto define formalmente coaliciones de argumentos, no actores, partes o roles; no es E2 porque sí tiene estructura formal inspeccionable. El ejemplo de Bi se limita a una distinción de clasificación y situación; no se reproduce procedimiento alguno.

No se añaden PDF ni abstracts reconstruidos. Los fingerprints individuales de PDF sirven para distinguir las manifestaciones cotejadas. Los originales no se incorporan al repositorio.

## Registro de Dranseika

SRC-S-0707 conserva P/P sin nueva adjudicación. El registro de esta sesión se limita a su fingerprint de PDF, junto con las dos lecturas previas y el HTML ya documentado. No se añade una fila para esa identidad al piloto ni al catálogo.

## Citas y alcance metodológico

El último corte conocido de recibos en #421 era 275/292 entradas y 276/292 listas. #435 y este paquete no agregan archivos de citas. Ese corte previo no se proyecta como cobertura vigente de las 302 I, y no se infiere un cero para una identidad sin un recibo nuevo. No se declara una ronda completa ni saturación.

La propuesta no altera E-06/E-08, el calendario ni los criterios. La Fase 1 continúa abierta. No se inicia Fase 2.

## Reproducción

El verificador compara árboles Git y lee solo blobs versionados mediante git ls-tree y git cat-file. Por construcción deja fuera .git, los archivos ignorados y los no versionados; no usa git archive, no ejecuta el filtro smudge de LFS ni descarga objetos. Valida hashes de insumos fijados en #435, la identidad de los registros históricos, las diez altas exactas, los conteos y controles negativos de alias, duplicación, edición, binarios, privacidad y citas.

La cohorte congelada y los datos históricos de citas permanecen intactos. El cambio está sujeto a revisión exacta y no se cuenta como integrado antes de esa revisión.

[Manifiesto](manifest.json) · [Controles](controles.csv) · [checksums](SHA256SUMS.txt).
