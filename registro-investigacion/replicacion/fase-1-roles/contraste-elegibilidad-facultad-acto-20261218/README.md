# Dos contrastes: elegibilidad, asignación, facultad y acto

[PR-10 / #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [rastro de lecturas #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7851391297). Fecha: 2026-12-18. Casos ficticios; no son una implementación de producto ni una prueba de conformidad.

## Hallazgo que se pone a prueba

- **Caso 1:** P-17 cumple la cualificación del mismo tipo de rol en C-A y C-B. Solo tiene una asignación documentada en C-A. Copiar el ID de esa asignación a C-B no acredita asignación allí. Tampoco pasa la consulta en el último día, porque el ejemplo fija un fin exclusivo.
- **Caso 2:** D-A y D-B tienen la misma etiqueta. Solo D-A tiene un instrumento que enlaza parte, contexto y acción y ambas vigencias deben coincidir. D-B incluso puede tener un acto registrado sin que la traza acredite vínculo con una facultad. Una selección de software, aunque cite asignación e instrumento, no se clasifica como acto, y un acto en un contexto ajeno conserva su registro pero no se enlaza a esa facultad. Un instrumento que sigue vigente no prolonga por sí solo la asignación.

```mermaid
flowchart LR
  Q["Cualificación"] -. "no implica" .-> A["Asignación por contexto y vigencia"]
  A --> F["Facultad respaldada, si hay instrumento consistente"]
  T["Traza de acto"] --> V["Acto enlazado a la facultad"]
  F --> V
  F -. "no acredita que hubo acto" .-> T
  S["Selección de software"] -. "no sustituye" .-> T
```

### Evidencia que motiva el contraste

| Distinción | Localizador | Límite |
|---|---|---|
| Portador y tipo | Guizzardi et al. (2004), DOI [10.1007/978-3-540-25975-6_10](https://doi.org/10.1007/978-3-540-25975-6_10), §3.4/tabla 1 y §4/figs. 5–6; cotejo en [#186](https://github.com/xiidigital/PartyRole-Spec/pull/186). | Restricciones conceptuales de tipo; no una asignación observada. |
| Elegibilidad, rol actual y contexto | Zhu, DOI [10.1002/9781119693123.ch4](https://doi.org/10.1002/9781119693123.ch4), §§4.2.1 y 4.3.2, defs. 4.30–4.38; copia de autor cotejada en [#200](https://github.com/xiidigital/PartyRole-Spec/pull/200). | Prueba la utilidad de separar los conceptos, no una cardinalidad universal ni un nombramiento. |
| Autorización y acción | Weigand et al., DOI [10.1007/978-3-031-77908-4_17](https://doi.org/10.1007/978-3-031-77908-4_17), §3.3/fig. 3, pp. 288–289; versión institucional cotejada en [#200](https://github.com/xiidigital/PartyRole-Spec/pull/200). | Modelo conceptual; ni la figura ni estos datos acreditan el ejercicio real. |
| Registro de interacción | Fukazawa et al., DOI [10.1007/11926078_58](https://doi.org/10.1007/11926078_58), §3.4/fig. 6/tabla 1; edición y copia cotejadas en [#186](https://github.com/xiidigital/PartyRole-Spec/pull/186). | La selección de un servicio no es prueba de que se ejecutó. |

[Preguntas oficiales RQ-03–RQ-06](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/00-proyecto/preguntas-investigacion.md): distinción (RQ-03), restricciones explícitas (RQ-04), límites de inferencia (RQ-05) y qué no se puede trasladar entre modelos (RQ-06). Las reglas de fechas, tipo de traza y coincidencia exacta son **decisiones del ejemplo**, no requisitos normativos extraídos de esos artículos.

## Datos, código y reproducción

- [casos.json](casos.json): entradas completas y 16 resultados esperados, agrupados en dos casos.
- [verificar.mjs](verificar.mjs): compara party, rol, contexto, fecha y vínculos de instrumento/traza. Las fechas son cadenas ISO de datos sintéticos; no valida calendarios arbitrarios ni autenticidad de registros.
- [corrida-1.json](corrida-1.json) y [corrida-2.json](corrida-2.json): salida observada de dos ejecuciones independientes de la misma función JavaScript en memoria, con 16/16 aciertos y bytes idénticos. El envoltorio Node se deja para replicar desde un clon; no se usó para generar esas dos trazas.

Desde esta carpeta, con Node y sin instalar dependencias:

```sh
node verificar.mjs | cmp - corrida-1.json
node verificar.mjs | cmp - corrida-2.json
```

**Alcance:** un falso significa que esa afirmación no se demuestra con estos campos, no que el acto no ocurrió o que la asignación no existe. El control no verifica autenticidad, firma, competencia, ni validez jurídica. No altera el protocolo, la selección bibliográfica, ni el estado de la fase.
