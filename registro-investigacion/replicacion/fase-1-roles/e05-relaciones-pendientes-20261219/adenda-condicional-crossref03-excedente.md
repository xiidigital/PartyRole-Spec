# Adenda · reconstrucción condicional de la parada Crossref-03

## Condición y alcance

Esta revisión reconstruye **solo como escenario** qué secuencia E-05 resultaría si se adoptara el dictamen titular homogéneo p2 de **11/100 P**. No cambia la parada histórica p2 (**7/100 P**), no la ratifica ni reabre la consulta. Tampoco incorpora las páginas excedentes al conjunto válido de **2.241 filas**.

Se aplica la rúbrica titular de la adenda p2, sin resúmenes ni texto completo, a las 100 filas de p3. Como su numerador supera el umbral de parada (<10 %), se revisa p4; como p4 también supera el umbral, se revisa p5. P5 alcanza el límite de cobertura E-05 de 500 filas. No hay entre p3–p5 una página bajo 10 %.

| Página | Localizadores | Relectura titular P/D/A | Consecuencia condicional |
|---:|---|---:|---|
| 3 | 201–300 | 26/13/61 | 26/100 P; continuar |
| 4 | 301–400 | 22/8/70 | 22/100 P; continuar |
| 5 | 401–500 | 31/9/60 | 31/100 P; alcanzar tope 500 |

Estas cifras corresponden a **apariciones por ordinal de la sobrelectura**, no a obras únicas ni a inclusiones. Se conservan junto a sus etiquetas históricas, que en el recibo mostraban 0 P y 92/8, 87/13 y 95/5 D/A. El dictamen nuevo es una columna separada en `dictamen-condicional-crossref03-excedente.csv`.

```mermaid
flowchart LR
  P2[Si se adopta p2: 11/100 P] --> P3[p3: 26/100 P]
  P3 --> P4[p4: 22/100 P]
  P4 --> P5[p5: 31/100 P]
  P5 --> LIM[Tope E-05: 500 filas]
  LIM -. no se deduce p6 .-> PEND[No hay p6 ni cursor/hora original conservados]
```

## Trazabilidad y límite

`datos/crossref-03-excedente.csv` y su recibo permanecen byte por byte como los insumos históricos fijados por huella. Registran HTTP 200 y 100 filas en cada p3–p5; el recibo preserva el total declarado 483.019. No se conservaron la hora exacta por página ni los cursores originales. No se reconstruyen ni se usan para inferir qué filas habría devuelto una consulta posterior.

La inferencia condicional llega al máximo de 500 filas, no a agotamiento real del resultado declarado. El paquete no contiene una p6. Por ello no estima su numerador ni extrapola la tendencia de p3–p5. Tampoco reordena los excedentes por DOI ni los suma a la matriz de 22 celdas. El criterio E-05 no cambia: el escenario queda como análisis de sensibilidad no adjudicado.

## Reproducción offline

Desde esta carpeta:

```sh
python3 -B regenerar_condicional_crossref03_excedente.py
python3 -B verificar_condicional_crossref03.py
python3 -B probar_condicional_crossref03.py
```

El generador fija las huellas del CSV y recibo, comprueba 300 filas y ordinales 201–500, y no escribe en los datos de entrada ni en los CSV E-05 operativos. El verificador es de solo lectura. La prueba regenera dos copias byte por byte y prueba controles negativos de omisión, duplicidad y etiqueta alterada; cada ejecución fallida debe detectar la discrepancia sin mutar archivos. `conditional-test-report.json` guarda hashes y resultados.
