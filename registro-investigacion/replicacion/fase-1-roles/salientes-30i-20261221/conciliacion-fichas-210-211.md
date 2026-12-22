# Conciliación de referencias de #210 y #211

**Corte:** 21-12-2026, Ciudad de México. **Base comparada:** `a7fdf6257aa3410bf8c3217aab93740993736a50`. **Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241).

Hulstijn (W7138911676) y Weigand et al. (W4404868183) ya están incluidos en el corte. Reutilicé las fichas de [#210 · §8.6](https://github.com/xiidigital/PartyRole-Spec/pull/210/files) y [#211 · §3.3, refs. 16 y 17](https://github.com/xiidigital/PartyRole-Spec/pull/211/files) para conciliar las referencias adicionales. No volví a leer las dos obras ni consulté proveedores o textos nuevos.

| Resultado del cruce | Referencias | Tratamiento |
| --- | ---: | --- |
| Obra ya recuperada | 1 | La referencia 17 de Weigand, Poletaeva et al. (2017), coincide por DOI con la fila 38 de Crossref-07. Conservo su clasificación histórica `AJENO_TITULO`; la cita no es una inclusión. |
| Mención en bibliografía anidada | 3 | Allen y Bresciani coinciden por DOI; Austin solo por título. En el archivo del proveedor aparecen como referencias de otros registros, no como tres obras recuperadas; la mención de Austin no confirma edición. |
| Sin coincidencia literal en los archivos cotejados | 8 | Conservo la referencia y su procedencia en las fichas. Un resultado negativo para esa cadena no prueba inexistencia, irrelevancia ni ausencia bajo otras grafías. |

No cuento de nuevo Steimann 2000 ni el control de identidad de Boella et al. IAT 2006, ya documentados para Hulstijn. Conservo las referencias 16 y 17 de Weigand separadas de las 15 y 21 que ya constan en la matriz, pues corresponden a pasajes distintos. No alteré los 13 pares fijados, el registro de selección ni E-05. Este cotejo de pasajes no completa las bibliografías de las dos obras ni demuestra parada de citas.

## Reproducción

El [verificador](conciliar-fichas-210-211.py) usa solo Python estándar y una copia local del repositorio en el commit indicado. Compara DOI en el inventario E-05 de 22 combinaciones y texto literal sin distinguir mayúsculas en los archivos textuales de bibliografía e investigación. Separa los DOI de las filas recuperadas de los que solo aparecen en `reference` dentro de una respuesta de Crossref. El [resultado máquina](conciliacion-fichas-210-211.json) conserva fuente, clave y localizador por referencia.

```sh
python3 conciliar-fichas-210-211.py --root /ruta/a/copia-fijada > resultado.json
cmp resultado.json conciliacion-fichas-210-211.json
```

Verifiqué dos ejecuciones idénticas. El programa exige el commit fijado y comprueba que el conjunto tenga 12 claves dirigidas distintas y el balance 1/3/8. No modifica archivos de la copia comparada ni ejecuta consultas.
