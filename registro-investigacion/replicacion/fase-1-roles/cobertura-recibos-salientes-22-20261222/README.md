# Cotejo local de 22 inclusiones frente a recibos y trazas

Expediente derivado de las fuentes ya versionadas, con base en el head de #248 `3eadbb7225b0825cee9a43dbd916c45a14be4518`. No modifica piloto ni adjudicaciones y no contiene búsquedas nuevas.

## Qué se cotejó

El conjunto objetivo es de 22 obras distintas: las seis inclusiones adjudicadas en #246 y las 16 de #248. La lista de #248 se deriva de `formalizacion-e05-247-20261222/adjudicacion-formal-210.csv`; las cinco obras OpenAlex de #246 se derivan de `evaluacion-disposiciones-r4-d-20261222.csv`, y W2740307432 del registro de piloto. Las identidades se cotejan por ID OpenAlex y DOI exactos cuando están disponibles. El DOI de W2740307432 sigue vacío en piloto y no se completa aquí.

Para recibos entrantes se buscaron solo ID/DOI en las aristas ya archivadas de R1–R5. Se separa el recibo propio (consulta `cites:<ID de la obra>`) de que la obra aparezca incidentalmente como citante de otra semilla. Una aparición incidental no da un recibo de las referencias de esa obra. Se conserva localizador archivo/línea en ambas clases. Los recibos R5 para cinco obras se validan con las capturas de páginas, estado HTTP, total declarado, filas devueltas y señal de agotamiento. Las otras 17 identidades no son semillas propias de R1–R5; esto significa «sin recibo dirigido en los paquetes existentes», no «cero citas».

Las tres tablas salientes examinadas son `salientes-30i-20261221/referencias-dirigidas.csv`, `salientes-inventario-20261221.csv` y `salientes-cuatro-comparadores-20261221.csv`. No se halló una arista con ninguna de las 22 como origen. `cohorte-30i.csv` es un índice de evaluación y no se cuenta como arista: sí consigna evaluación explícita de falta de traza local para cinco obras de #246 (W4387492937, W4400020954, W4385073874, W4311858218 y W4405376743). Las otras 17 no aparecen como origen evaluado en ese índice. Una URL, DOI o enlace de destino no se considera una cita.

## Resultado del corte

| Medida | Resultado |
|---|---:|
| Obras I cotejadas | 22 |
| Recibo propio completo versionado | 5 |
| Sin recibo propio en R1–R5 | 17 |
| Recibos parciales/no validados entre estas 22 | 0 |
| Obras con aparición incidental en recibos ajenos | 6 |
| Apariciones incidentales | 9 |
| Aristas salientes propias localizadas | 0 |

Los cinco recibos propios completos son W4400020954 (R5, dos páginas), W4385073874 (R5, una página), W4387492937 (R5, una página), W4405376743 (R5, una página) y W4311858218 (R5, una página). Aparecen incidentalmente W2740307432 (dos veces), W4400020954 (dos), W4385073874 (dos), y W4387492937, W4405376743, W4311858218 (una cada una). No se encontró coincidencia incidental exacta para las otras 16 obras.

El denominador relevante para cobertura de recibos propios es **5/22 (22,7%)** con consulta dirigida ya archivada y **17/22 (77,3%)** sin ella en estos paquetes. Para que las 22 tengan recibo propio, el siguiente cierre requeriría recibos dirigidos para las 17 restantes, con su manifest, páginas completas y corte declarado. No se ejecutó esa consulta. Para el análisis saliente, las capturas actuales permiten reciclar la evaluación negativa de las cinco obras indicadas y las nueve apariciones incidentales; no permiten inferir exhaustividad bibliográfica de ninguna de las 22.

## Reproducción

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles/cobertura-recibos-salientes-22-20261222
python3 -B "$p/auditar.py"
python3 -B "$p/verificar.py"
(cd "$p" && sha256sum -c SHA256SUMS)
```

El programa usa únicamente archivos del checkout. No toca remotos, no accede a proveedores y regenera el CSV y el JSON de resumen determinísticamente.
