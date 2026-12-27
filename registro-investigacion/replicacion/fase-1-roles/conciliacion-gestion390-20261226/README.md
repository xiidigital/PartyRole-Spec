# Conciliación de gestión E-05 al corte #390

Corte main integrado: `a25d4662f2557e30737ea38486c13603811206bb`. Piloto de 827 filas, blob Git `29df812b69b05b1f80196e9964e41612167345aa`, verificado contra la copia de integración local. Se fijan SHA-256 y, en el resumen, blobs Git de los siete insumos. Sin nuevas consultas, sin publicación de originales.

## Resultado por identidad literal

El saldo #378 de 1.653 claves, conciliado contra el piloto #390, tiene 66 nuevas definitivas respecto a ese corte (51 I, 6 D, 6 E2, 3 E1); ninguna duplicación de claves. Restan **1.587** (1.576 P y 11 A). Del universo fijo de 2.346 son **759 definitivas (32,35%)**; este porcentaje no equivale a finalización de fase.

| Ledger | Identidades | Pendientes al #390 | Definitivas al #390 |
|---|---:|---:|---:|
| #385 | 89 | 74 | 15 |
| #387 | 36 | 31 | 5 |
| #388 | 97 | 80 | 17 |
| #389 | 56 | 45 | 11 |
| #390 | 65 | 55 | 10 |
| Total | 343 | 285 | 58 |

Los cinco ledgers no intersectan entre sí ni con las 385 claves de cierre documental histórico. Las 385 históricas permanecen pendientes; **670 pendientes** figuran en estos conjuntos (385+285) y **917** no figuran en ellos. La segunda cifra no afirma que no tengan investigación, resumen, inventario ni otra trazabilidad. Otras ocho definitivas del delta de 66 no figuran en los cinco ledgers. Liang, del frente S, ya estaban gestionados en #389: una de las 11 nuevas definitivas desde #389 corresponde allí, no se suma como nueva gestión.

El ledger65 consolidó 50 observaciones U/V/W en 49 claves por repetición de W2799899844, más 16 de X. Se contabiliza únicamente el ledger de 65, no las observaciones previas. Las 55 claves pendientes de este ledger incluyen 53 P conservadas y dos D históricas no formalizadas (SRC-S-0335, SRC-S-0342), que siguen P por faltar decisión definitiva en el piloto. La D nueva del ledger sí consta como definitiva.

## Señales documentales y límites

El CSV registra ordinales, claves y estados documentales sin rutas privadas, archivos originales o identificadores Library. Los indicadores se derivan sólo de señales textuales explícitas del estado/motivo de los ledgers. Entre las 285 P de los cinco registros nuevos: 43 señales de antecedente no repetido, 75 de barrera en alguna ruta, 8 de recuperación declarada (3 con SHA declarado) y 27 de reserva de alcance. Son indicadores independientes, no categorías sumables ni censo exhaustivo de acceso. Ningún resultado HTTP convierte un P en E1/E2; ninguna recuperación declarada prueba equivalencia editorial o custodia rematerializada. Los 385 límites históricos se conservan literalmente. La etiqueta científica se decide exclusivamente por piloto; ausencia de fila definitiva se mantiene P.

## Reproducción

Desde un checkout que contiene el commit fijo, ejecutar `python3 reproducir.py --output <directorio>`; se leen archivos por `git show a25d4662f2557e30737ea38486c13603811206bb:<ruta>` sin red. O indicar `--base <checkout-o-materialización>` con las rutas de repositorio exactas indicadas en `resumen.json`. Se rechaza cualquier SHA diferente. `--verify` compara los bytes de ambos resultados ya existentes; sin esa opción, no se sobrescribe. La reproducción y verificación fueron ejecutadas con una materialización local exacta de los siete insumos. No se necesita ni se solicita acceso a originales.
