# Roles · Entrega de cobertura parcial v2

**27-12-2026 CDMX · Fase 1 abierta.** Actualización aditiva de [corte parcial v1 (#430)](../corte-parcial-v1/README.md), de `26c237c859e02495e216b753a4dec8844c2ca6f5` a [#456](https://github.com/xiidigital/PartyRole-Spec/pull/456), `cd822b3df84ea0a890a525050a697540af843b9e`. No se amplía el corte bibliográfico 12-12-2026 ni se cambia el protocolo. Se cotejan exclusivamente insumos integrados sin nuevas búsquedas ni decisiones.

## Qué cambió

| Unidad | Corte v1 #430 | Corte v2 #456 | Delta |
|---|---:|---:|---:|
| Cohorte fija | 2.346 | 2.346 | 0 |
| Definitivas fijas | 797 (33,97 %) | 815 (34,74 %) | +18 |
| I fijas | 267 | 283 | +16 |
| E1 fijas | 490 | 492 | +2 |
| E2 / D fijas | 30 / 10 | 30 / 10 | 0 |
| P/A fijas | 1.549 | 1.531 | −18 |
| Inclusiones globales | 292 | 314 | +22 |
| I externas | 25 | 31 | +6 |
| Piloto filas | 875 | 898 | +23 |
| Catálogo fuentes | 402 | 428 | +26 |
| Recibos entrantes terminales | 275/292 | 297/314 | +22 |
| Listas salientes propias | 276/292 | 298/314 | +22 |

[Delta de 24 decisiones](delta-24.csv) incluye 22 I (16 fijas y seis externas) y dos E1 fijas. Una I es transición de una fila P existente, las otras 23 decisiones son altas de piloto. El catálogo añade esas 24 fichas más dos fuentes normativas complementarias, SRC-0444/0445, fuera de E-05. No se cuentan por duplicado las versiones ni las referencias impresas. **34,74 % se refiere a la cohorte fija, no al porcentaje de toda la fase.**

La [razón registrada del saldo](razones.csv) reconcilia las mismas 1.549 claves de v1 menos las 18 definitivas con la proyección #447 menos tres I fijas posteriores. Quedan 1.520 P y 11 A. Los cierres de rutas históricas no son dictámenes científicos ni aseguran que el informe no esté disponible por otra vía. Faltan evidencia textual o trazabilidad de manifestación según el caso; no reabrir gestiones terminales ni reservas. Los 22/22 conjuntos de recuperación operativa permanecen documentados; no equivalen a saturación global.

## Citas propias por capa

[Cobertura](cobertura.csv) y [22 recibos/listas añadidos](citas-delta-22.csv). Todas las 22 I nuevas tienen sus dos campos propios acreditados. Quedan 17 I sin recibo entrante terminal y 16 sin lista, reservas históricas sin reintentar. Los ceros de campo son falta de evidencia, no cero citas. En la cohorte fija 270/283 recibos y 271/283 listas; en las I externas 27/31 cada una. La captura de nuevos conjuntos depende de plausibilidad y alcance, no se extrapola ausencia universal.

## Síntesis delta RQ-03/04/05/06/08

La [matriz de mecanismos de 22 I](sintesis-delta-22.csv) parafrasea únicamente los pasajes localizados registrados en el piloto y fuentes integrados; no es una nueva lectura del texto de origen. No toda inclusión es una contribución teórica independiente.

- Enactuación, roles y relaciones de equipo pueden representarse explícitamente por mecanismos distintos (asignación a tarea, pertenencia, rol de interacción, objeto de autoridad); no se confunden funciones, tipo de rol, ocupante e instancia de adscripción.
- W2908020756 distingue tipo/instancia con identificador y estado. W2282664606 distingue agente de nodo de rol. W4407248674 aplica ODP-EL; no se atribuyen al autor los conceptos del estándar. W3013986085 y SRC-0422 son comparadores relacionados, no se duplican sus aportes.
- La norma primaria [X.911](../replicacion/fase-1-roles/contraste-normativo-itu-x911-20261228/README.md) distingue rol concreto, tipo y ocupante variable; [X.906](../replicacion/fase-1-roles/contraste-normativo-itu-x906-20261228/README.md) muestra mediante UML un ejemplo informativo de transacción, delegación, entrega y confirmación. Son complementarias fuera de la selección, no criterios de identidad persistente de adscripción ni evidencia de ejecución/conformidad.
- Por ello, F-0001 sigue provisional al distinguir rol concreto de identidad del episodio tras rectificación/reingreso; H-11 sigue indeterminado, no se anticipa necesidad de otra especificación, eficacia jurídica, mandato o ejercicio real.

[Etiquetas RQ del delta](rq-delta.csv): 22 RQ-03, 22 RQ-04, 14 RQ-05, una RQ-06 y una RQ-08. El recuento no atribuye independencia, una ausencia de etiqueta no implica falta de relevancia. Las normas no se incluyen en dichas frecuencias. No se realiza una conclusión general a partir de estas 22 fuentes.

## Reproducción

```sh
python3 -B registro-investigacion/corte-parcial-v2/reproducir.py --repo .
```

Ancla por blob los insumos de ambos cortes, los saldos y los recibos de siete adendas más #439. Verifica cambios de estados por clave, capas fijas y externas, razones del saldo, RQ y recibos por identidad. En modo insumos local, los cuatro ensayos negativos rechazan alteración del piloto, dos saldos y recibos. La síntesis es una lectura comparativa sobre registros existentes y no se deriva automáticamente de los recuentos. Fase 1 abierta: no demuestra una ronda completa sin nuevas elegibles.
