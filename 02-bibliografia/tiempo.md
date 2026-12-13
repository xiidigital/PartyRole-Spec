# Intervalos y validación de dos episodios

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Consultas S-0094–S-0096](../registro-investigacion/bitacora-busquedas.csv)

## Evidencia normativa y alcance

- [SRC-0060 · Time Ontology in OWL](https://www.w3.org/TR/2017/REC-owl-time-20171019/), Recomendación W3C del 19 de octubre de 2017, §§4.1.11, 4.2.7, 4.2.11 y 4.2.39. Se usan intervalos propios, extremos como instantes y su posición en fecha y hora con zona. Según §§4.2.22 y 4.2.30, intervalBefore sitúa el fin del primero antes del inicio del segundo e intervalMeets hace coincidir esos extremos.
- [SRC-0061 · Shapes Constraint Language (SHACL)](https://www.w3.org/TR/2017/REC-shacl-20170720/), Recomendación W3C del 20 de julio de 2017, §§4.2.1–4.2.2 y 3.6. El mínimo y máximo se aplican a los nodos valor de la ruta para cada foco. El informe registra conformidad y resultados. El proyecto elige los límites de este ensayo.
- [SRC-0062 · OWL 2 Primer](https://www.w3.org/TR/2012/REC-owl2-primer-20121211/), segunda edición, §2, apoyo explicativo sobre mundo abierto. Que el grafo no declare un fin deja su existencia sin resolver. SHACL puede detectar la falta de ese dato en la entrada sin resolver qué ocurrió fuera de ella.

## Ensayo ejecutado

[Datos, formas y comprobaciones reproducibles](../registro-investigacion/tiempo/ensayo.py). Se mantienen P, O y R del [caso de enero y marzo](episodios.md#caso-y-criterio) en dos nodos A y B. Los vínculos con los actores son etiquetas sintéticas. Se usan límites UTC a medianoche y la convención local de inicio incluido y fin excluido. A comienza el 1 de enero de 2026 y B termina el 1 de abril. Cada variante se genera de nuevo.

Las formas seleccionan time:ProperInterval. Ambas requieren un solo inicio y admiten hasta un fin. La forma A exige fin y la B permite omitirlo. Se valida cada grafo sin inferencia ni datos externos. Por separado, el ensayo compara las fechas del fin del primer episodio y el inicio del segundo solo cuando cada ruta da un instante. Es una comparación local inspirada en las definiciones, sin razonador OWL ni cálculo de relaciones por SHACL.

| Variante | Fin del primero e inicio del segundo | Comparación | Forma A | Forma B |
|---|---|---|---|---|
| Separados | 1 febrero y 1 marzo | intervalBefore | Conforme | Conforme |
| Contiguos | 1 marzo en ambos | intervalMeets | Conforme | Conforme |
| Doble inicio | 1 febrero y dos inicios, 1 y 2 marzo | Indeterminada por la regla local | maxCount en B.hasBeginning | maxCount en B.hasBeginning |
| Fin omitido | Sin fin declarado y 1 marzo | Indeterminada | minCount en A.hasEnd | Conforme |

**Resultado del 2026-12-13.** Las ocho validaciones coincidieron con lo previsto, cinco conformes y tres con una violación cada una. El ensayo verifica también el nodo, la ruta y el componente de cada resultado. Las formas cuentan instantes distintos. Repetir un triple idéntico no añade otro nodo valor. En la tercera variante se afirmó además owl:differentFrom entre los dos inicios. La violación SHACL no demuestra inconsistencia OWL. Una restricción lógica adicional que impusiera como máximo un inicio sí entraría en conflicto con ambos valores explícitamente distintos.

**Interpretación.** El hueco de febrero afecta a los dos intervalos descritos. Descartar otra asignación durante ese mes exige evidencia de cobertura completa. Compartir un límite no prueba continuidad contractual ni identidad de episodios. El fin omitido tampoco acredita vigencia indefinida. Las formas no comprueban orden interno, solapamientos, contenido de los instantes ni unicidad histórica.

## Reproducción

Desde la raíz, en un entorno aislado con Python 3.12.14, ejecutar sin desactivar las aserciones:

```sh
python -m pip install pyshacl==0.40.2 rdflib==7.6.0
python registro-investigacion/tiempo/ensayo.py
```

La instalación requiere disponer de las dependencias. La prueba genera los grafos en memoria y no consulta servicios. Imprime ocho líneas y se detiene ante una diferencia. Los criterios son experimentales y no prescriben requisitos de producto.

[Matriz PR-10 · continuidad y episodios](matriz-contrastes.md#dos-episodios).
