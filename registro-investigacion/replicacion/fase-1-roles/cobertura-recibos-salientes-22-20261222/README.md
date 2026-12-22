# Cotejo local de 22 inclusiones frente a recibos y trazas

Expediente derivado exclusivamente de fuentes ya versionadas; base de #248 `3eadbb7225b0825cee9a43dbd916c45a14be4518`. No modifica piloto ni adjudicaciones, y no contiene búsquedas nuevas.

## Conjunto e identidad

Se cotejaron 22 obras distintas: seis inclusiones adjudicadas en #246 y 16 de #248. La lista de #248 procede de `formalizacion-e05-247-20261222/adjudicacion-formal-210.csv`; cinco obras OpenAlex de #246 proceden de `evaluacion-disposiciones-r4-d-20261222.csv`, y W2740307432 del piloto. La identidad se compara por ID OpenAlex y DOI exacto cuando existe. El DOI de W2740307432 sigue vacío en el piloto.

El corte histórico de 30 contiene exactamente cinco obras que reaparecen entre las 22: W4311858218, W4385073874, W4387492937, W4400020954 y W4405376743. Por tanto, `30 ∪ 22 = 47` identidades únicas y el conjunto de 22 agrega 17, no 22, al histórico. Los cinco recibos propios R5 ya forman parte de las 30 obras con recepción documentada; el numerador histórico 30 no aumenta. El denominador 73 de la cobertura anterior tampoco cambia por este cruce, de modo que el dato previo 30/73 se conserva en ese corte; esta auditoría no añade recibos ni recalcula el universo de entradas.

## Recibos entrantes y apariciones

Se compararon solo ID/DOI con las aristas R1–R5 ya archivadas. Se distingue el recibo propio (consulta `cites:<ID de la obra>`) de una aparición incidental como citante de otra semilla. Una aparición incidental no equivale a recibir las referencias de esa obra. Los cinco recibos R5 se verifican contra las capturas de páginas, estados HTTP, total declarado, filas devueltas y señal de agotamiento. Las otras 17 identidades no son semillas propias en R1–R5; esto significa «sin recibo dirigido en los paquetes existentes», no «cero citas».

Resultado: 5/22 recibos propios completos y 17/22 sin recibo propio en R1–R5. Hay 9 apariciones incidentales repartidas entre seis obras. El siguiente cierre de recibos propios requeriría 17 recepciones dirigidas y sus manifests/capturas; no se ejecutó.

## Aristas salientes y conciliación con #241

La lectura inicial que informó cero aristas salientes omitió las adendas Markdown posteriores de #241. El verificador ahora las lee junto con los tres CSV salientes. Las adendas documentan cinco aristas dirigidas desde las cinco identidades compartidas:

| Origen | Destino | Localizador versionado |
| --- | --- | --- |
| W4400020954 | W3199651620 | `salientes-30i-20261221/adenda-12-pares-documentales.md:L9` |
| W4385073874 | W3161906559 | `salientes-30i-20261221/adenda-12-pares-documentales.md:L10` |
| W4405376743 | W3161906559 | `salientes-30i-20261221/adenda-12-pares-documentales.md:L11` |
| W4311858218 | W3161906559 | `salientes-30i-20261221/adenda-12-pares-documentales.md:L12` |
| W4387492937 | W3161906559 | `salientes-30i-20261221/adenda-dos-origenes-finales.md:L12` |

Así se corrige la aparente discrepancia con #241: el CSV de cohorte registraba inicialmente cinco «sin traza» en aquel corte, pero las adendas posteriores resolvieron estas relaciones. El comentario de #131 `7925730496` respalda las primeras cuatro; para W4311858218 especifica una referencia de sección/nota 3. La adenda final documenta la sexta entrada bibliográfica visible de Derave para W4387492937; el editor anuncia 70 referencias, pero solo parte de la lista está visible. Estas son relaciones bibliográficas localizadas, no una afirmación de bibliografía exhaustiva ni de lectura de todas las referencias.

## Saldo y límites

| Medida | Resultado |
| --- | ---: |
| Obras de #246/#248 | 22 |
| Solapamiento exacto con las 30 históricas | 5 |
| Unión exacta | 47 |
| Identidades nuevas respecto de las 30 | 17 |
| Recibos propios completos de las 22 | 5 |
| Sin recibo propio en R1–R5 | 17 |
| Apariciones incidentales | 9 en seis obras |
| Obras con arista saliente localizada | 5 |

El alcance se limita a recibos R1–R5 y aristas salientes locales disponibles al corte. La ausencia de recibo o arista en estos archivos no prueba ausencia bibliográfica global. No se hicieron consultas nuevas. No se declara saturación ni cierre de E-05.

## Reproducción

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles/cobertura-recibos-salientes-22-20261222
python3 -B "$p/auditar.py"
python3 -B "$p/verificar.py"
(cd "$p" && sha256sum -c SHA256SUMS)
```

El programa solo lee archivos del checkout, regenera el CSV y el JSON determinísticamente y no accede a proveedores.
