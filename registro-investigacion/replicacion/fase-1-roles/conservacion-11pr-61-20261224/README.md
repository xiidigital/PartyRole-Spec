# Conservación histórica parcial · once PR · 24-XII-2026

[Seguimiento #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [conciliación de las once ramas](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8051776537). Base de auditoría `f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b`; **rebase pendiente** a main efectivo posterior al rescate #283 y recibos propios de R7. Este expediente no modifica los seis maestros ni registros científicos, no fusiona las ramas originales y no acredita custodia integral.

## Inventario, objetos y referencias

`inventario-origen.tsv` conserva la instantánea de **61 rutas distintas, 57 blobs históricos, 11 heads**. `mapa-clasificacion-origen.tsv` fija las categorías de la clasificación preliminar. `mapa-rutas.json` enlaza cada ruta de origen a su tratamiento y `objetos.json` agrupa las 57 claves originales; no se reconstruyen objetos ausentes ni se confundirá una nota derivada con el original.

- 40 rutas conservan bytes exactos, correspondientes a 37 objetos únicos: tres parejas de salidas históricas repetidas comparten blob y se almacenan una sola vez, con ambas procedencias.
- Diez rutas tienen notas o proyecciones redactadas independientes, con hashes propios.
- Tres verificadores históricos se referencian, no se ejecutan sobre sustitutos; cuatro rutas de material reservado/sensible quedan como referencia (tres con nota sin identificadores). Los cuatro objetos de dos rescates permanecen fuera del paquete, referenciados al PR #283 para comprobar en rebase; no se copian ni se atribuye equivalencia al PDF original.
- Total de 50 objetos de conservación locales: 37 exactos, diez derivados, tres notas de referencia; 53 rutas con objeto o nota, ocho sin archivo nuevo. El cuarto blob repetido corresponde a resultado/repetición de #175; sus dos notas de referencia difieren y no duplican copia ni evidencia del objeto original. Los controles auxiliares no son nuevas rutas originales ni evidencia primaria.

`union-identidades-origen.tsv` y `union-identidades.json` preservan el corte de 290 W (27 decisiones definitivas preexistentes, tres A preexistentes y 260 sin fila del piloto en el corte). No se suman al corpus congelado ni se reduce el saldo histórico. #175 y #152 son expedientes documentales sin W. `comunes.json` conserva anclas del corte y deja sin candidato los seis maestros: ningún cambio de esos archivos está dentro del paquete.

## Marco y microanexo

El marco de preflight está en `marco-preflight/` como recibo histórico, con referencias de tres TSV idénticos ya existentes en raíz, sin copiar esos tres bytes dos veces. Se verificó en su disposición original, no se aplica a las notas nuevas. **El mapa maestro sustituye solo la clasificación provisional de conservación, no los registros científicos.**

El [microanexo R2-11](anexos/R2-11/microanexo-R2-11-README.md) permanece como subexpediente de cinco artefactos exactos más manifiesto de enlace: once registros del rastreo R2 pertenecientes a la unión histórica, seis singleton HTTP 200 (dos índices y cuatro nulos) y cinco juicios históricos E1 revisados sin ratificar. Once P sin adjudicar, no cambia las etiquetas de origen, no son once nuevas obras. Sus fuentes de procedencia son cinco CSV versionados y sus anclas a 45848885 son un corte histórico fijado; no se sustituyen por main móvil.

Los recibos en `recibos-subgrupos/` documentan preflights de los tres bloques de trabajo; algunos verificadores requieren la disposición original de sus subpaquetes. No ejecutar estos scripts en el almacén de objetos ni interpretar sus resultados como fuente reproducida.

## Verificación offline y limitaciones

Desde el directorio de conservación:
```sh
python3 verificar.py --paquete . --self-test
```

El control maestro local comprueba las 61 rutas y 57 blobs originales, 11 heads, integridad del objeto y las notas, las categorías 40/10/3/4/4, el mapa fijado de 290 W, los seis maestros intactos, las referencias separadas a rescates y el microanexo. Comprueba también las huellas de los archivos incluidos; no abre internet ni Git y rechaza nuevos dictámenes, cierres P1 falsos o copias de fuentes no permitidas.

**P1 permanecen abiertos los once.** Procedencia y estructura documental no demuestran disponibilidad de fuente original, licencia de republicación, equivalencia de versiones, inclusión científica ni cierre de fase. Conservar límites y versiones, evitar reintentos denegados, no recuperar material protegido o custodias privadas.
