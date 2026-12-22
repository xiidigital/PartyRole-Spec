# Adenda de citas salientes: tres cotejos documentales

**Corte base:** [`247f11f`](https://github.com/xiidigital/PartyRole-Spec/pull/241/commits/247f11fbaacdb09950bdfe06b819a937c39c4417) · **Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · **Fecha:** 21 de diciembre de 2026 (Ciudad de México).

Esta adenda conserva la capa de evidencia publicada en tres comentarios de #131. No altera las etiquetas históricas en [cohorte-30i.csv](cohorte-30i.csv), sus huellas, la selección formal ni E-05. Los orígenes y destinos se leen en dirección citante → citado.

| Origen | Destino | Procedencia con localizadores y comprobaciones |
| --- | --- | --- |
| `W4400020954` | `W3199651620` | [Lote 1](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7925730496) |
| `W4385073874` | `W3161906559` | [Lote 1](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7925730496) |
| `W4405376743` | `W3161906559` | [Lote 1](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7925730496) |
| `W4311858218` | `W3161906559` | [Lote 1](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7925730496) |
| `W2133727307` | `SRC-0001` | [Lote 1](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7925730496) |
| `W2133727307` | `SRC-0002` | [Lote 1](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7925730496) |
| `W3204449497` | `SRC-0001` | [Lote 2](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7936816122) |
| `W3204449497` | `SRC-0002` | [Lote 2](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7936816122) |
| `W3204449497` | `W2121939662` | [Lote 2](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7936816122) |
| `W3204449497` | `W1577370705` | [Lote 2](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7936816122) |
| `W7138911676` | `SRC-0001` | [Lote 3](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7937147401) |
| `W7241990778` | `SRC-0001` | [Lote 3](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7937147401) |

Los tres lotes aportan 6, 4 y 2 relaciones distintas respecto de los [13 pares congelados](referencias-dirigidas.csv). Las dos del lote 3 ya constaban en la adjudicación de `main`: su presencia aquí es conciliación, no un hallazgo nuevo. El lote 1 recuperó seis trazas de cinco bibliografías y deja W4387492937 sin conteo. El lote 2 examinó 53 entradas numeradas de ICBO 2019. El lote 3 distingue las 33 referencias de Hulstijn de las 35 del HTML editorial actual de SocialRbSC; no reconstruye la captura histórica.

**Resultado de comparación:** 25 pares distintos en estas dos capas, sobre ocho orígenes adicionales respecto a los 16 marcados sin traza en el corte. De esos 16, estos ocho no obtienen una relación en el cruce de los tres lotes: `W4206325157`, `W3161906559`, `W1577370705`, `W2213201536`, `W2019546779`, `W2130485792`, `W2171475148`, `W4387492937`. No es un inventario de referencias completas, ni un cero para esos orígenes, ni una afirmación de que todo lo que queda sean ocho lecturas.

## Reproducción del cruce

1. Tomar las dos primeras columnas de [referencias-dirigidas.csv](referencias-dirigidas.csv) y las dos primeras de la tabla anterior. Conservar el orden origen, destino; no deduplicar por obra citada sola.
2. Normalizar en ambos lados solo estos tres alias: `W2038429440 → SRC-0001`, `W7250647378 → SRC-0002`, `W3135634956 → SRC-0003`.
3. Contar claves ordenadas: 13 en CSV, 12 en tabla, intersección 0 y unión 25. Intersectar los orígenes de la tabla con las 16 filas `sin_traza_saliente_local_en_el_corte`: 8 coincidencias. Repetir una fila de la tabla no debe aumentar la unión.
