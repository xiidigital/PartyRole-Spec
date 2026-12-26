# Cruce de 173 citantes de las cinco páginas ya conservadas

Seguimiento #131. Base de la conciliación: `64395ffb7a1291e2acaed095b94ca2625d62e689` (#366), inventario fijo, piloto congelado y los cinco recibos ya integrados en #365. Se confirmó la concordancia exacta de los 181 pares con el CSV de #365. No se repitieron consultas ni se paginó W2108234081.

Se obtienen 181 aristas dirigidas distintas y 173 citantes W, con ocho repeticiones entre semillas. Cuatro capturas son terminales respecto de sus totales declarados, la quinta (W2108234081) conserva 100 de 1.361. El cotejo con los 634 pares dirigidos R1/R2 no encontró solapamiento de aristas; 40 W sí aparecían como citantes en esas rondas. Esto no permite afirmar novedad científica ni agotamiento.

## Cotejo de los estados

El inventario de 1.969 contiene cinco W con rótulo P de aquella capa. El cruce inicial solo recogía esos cinco y la correspondencia DOI→SRC-0003→I. Se corrigió antes de publicar al incorporar las coincidencias directas por W en el piloto congelado y actual, además de la ruta por DOI de catálogo. Las cuatro altas posteriores ya identificadas se excluyen del corte congelado de 568 claves, que unido al inventario forma las 2.346.

El resultado del cruce corregido es **17 claves en la cohorte fija: 10 I, 3 E1, 3 P y una A**. Los cinco P del inventario no son cinco P actuales: W7163068672 ya es E1 en el piloto y W7165746909 ya es I. Se mantienen como P los W2123694583, W7150830168 y W7170086280. W4417469616 es P/A, no una decisión definitiva. W3003391406 es I en el piloto actual, fuera de las 2.346; hay por tanto 15 citantes enlazados al piloto actual (11 I, tres E1 y una A) y 155 sin enlace exacto ni fijo ni al piloto de la base. Quedan 156 sin enlace fijo. No se infiere novedad o exclusión.

Tres W tienen enlace DOI exacto de catálogo. El estado D consignado en cribados previos para W3135634956 no reemplaza la I oficial. Las 142 filas de cribado anteriores para 59 W se separan de las decisiones actuales. Cuatro resúmenes de los cinco P del inventario se localizaron por puntero y huella, sin reproducir su texto; W2123694583 tiene ruta bloqueada anterior. Dos de estos cuatro ya tienen decisión como se describe. No se atribuye avance científico por la conciliación documental.

## Reproducción

Desde la raíz del checkout: `python3 registro-investigacion/replicacion/fase-1-roles/e05-entrantes-cruce173-20261226/verificar.py --base .`. Se usan el CSV de aristas de #365, inventario y piloto congelados, catálogo y piloto de la base. Si se ejecuta en un corte posterior, usar los dos CSV del commit base indicado para reconstruir los estados históricos de este expediente. Se recalculan todas las correspondencias directas W, DOI→inventario y DOI→catálogo→piloto, las aristas y estados. Los antecedentes y las cinco fichas de resumen incluyen localizadores para cotejo. Los controles de omisión, duplicidad y sustitución de estado se conservan en la prueba. Las capturas completas y el verificador ampliado de la extracción anterior se mantienen en custodia privada; no se publican afiliaciones ni contactos ni originales.

No se modifica el protocolo ni se declara saturación global.
