# Adjudicación E-05 por cohorte: 907 identidades

Seguimiento de [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [PR #247](https://github.com/xiidigital/PartyRole-Spec/pull/247). Las diez tablas de dictámenes originales siguen preservadas como capa propuesta. La nueva adjudicación está en `adjudicacion-final.csv`; no modifica `piloto.csv` ni las tablas fuente.

## Capa propuesta recibida

Corte original: 907 claves únicas y 975 apariciones; 238 E1, 8 E2, 20 I, 604 P y 37 D. La tabla tiene exactamente diez columnas y cada fila concilia con `cohortes.csv`.

| Cohorte | Capa | Identidades | Apariciones | E1 | E1 etapa 2 | E2 | I | P | D |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `P001-071.csv` | P | 71 | 132 | 13 | 0 | 0 | 0 | 58 | 0 |
| `P072-142.csv` | P | 71 | 71 | 16 | 0 | 0 | 1 | 54 | 0 |
| `P143-242.csv` | P | 100 | 100 | 8 | 0 | 0 | 0 | 92 | 0 |
| `P243-342.csv` | P | 100 | 100 | 26 | 0 | 1 | 5 | 68 | 0 |
| `P343-442.csv` | P | 100 | 100 | 27 | 0 | 6 | 2 | 65 | 0 |
| `P443-542.csv` | P | 100 | 100 | 30 | 0 | 0 | 2 | 68 | 0 |
| `P543-642.csv` | P | 100 | 100 | 33 | 0 | 0 | 4 | 63 | 0 |
| `P643-742.csv` | P | 100 | 100 | 39 | 2 | 0 | 4 | 57 | 0 |
| `P743-842.csv` | P | 100 | 100 | 27 | 0 | 1 | 2 | 70 | 0 |
| `D065.csv` | D | 65 | 72 | 19 | 0 | 0 | 0 | 9 | 37 |
| **Total** | **P/D** | **907** | **975** | **238** | **2** | **8** | **20** | **604** | **37** |

Las dos E1 de etapa 2 son SRC-S-0922 y SRC-S-0987 en P643–742. `estado_base` conserva el estado de #245; la capa P/D indica la cohorte de revisión.

## Adjudicación por identidad

La segunda lectura ofrece 194 confirmaciones de exclusión: 188 E1 y 6 E2. Se aceptan solo cuando la fila exacta aporta motivo y localizador que acreditan objeto/tipo ajeno o falta de estructura inspeccionable. Las otras 52 se retienen: vuelven a P según su estado base en 48 casos y a D en 4. No se cambia la categoría por falta de acceso.

De las 20 propuestas I, seis se confirman con las huellas y pasajes ya cotejados (SRC-S-0624, 0901, 0931, 0990, 0995 y 0996). Las diez clasificadas como elegibles por texto también pasan a I: SRC-S-0217, 0023, 0200, 0219, 0223, 0305, 0887, 0909, 1017 y 1119. Para las nueve que no estaban confirmadas, `verificaciones-fuentes.csv` registra URL exacta, edición/fecha, bytes, SHA-256 y pasaje. Sus mecanismos son inspeccionables y están dentro de los criterios de elegibilidad. Las cuatro filas `P_RECTIFICAR_EVIDENCIA` (SRC-S-0704, 0774, 0779 y 0894) permanecen P por impedimentos de evidencia o fecha/localizador.

El protocolo, §§ “Criterios de elegibilidad” y “Selección y calidad”, incluye trabajos con estructuras conceptuales inspeccionables y evalúa por separado procedencia, evidencia, versión y limitaciones de acceso; no exige una licencia de redistribución para considerar un trabajo científicamente elegible. `AGENTS.md` §5 regula dónde conservar copias públicas o restringidas y no añade un criterio temático. Por eso `copia_publicada` y `limite_derechos` son campos independientes de la decisión científica. SRC-S-0217 se publica bajo CC BY con atribución. Las copias privadas de SRC-S-0305 y SRC-S-0909 se mantienen en este checkout local bajo `ref/priv/`, ignorada por Git: el PDF de autor de 0305 permite uso no comercial para investigación/educación y el de 0909 permite uso personal, a la vez que prohíbe redistribuirlo. Esos dos archivos no se incluyen en clones ni en el manifiesto del PR. Las otras copias no se incorporan; se conservan únicamente referencia, hash y evidencia de pasaje. La tabla de derechos y sus explicaciones están en español.

El saldo adjudicado es 188 E1, 6 E2, 16 I, 656 P y 41 D (907 en total). I significa que la identidad/versión y la estructura conceptual cumplen los criterios de cribado. No convierte automáticamente las obras en altas formales en `piloto.csv` ni declara selección definitiva o saturación.

## Fuentes exactas y duplicados

`verificaciones-fuentes.csv` documenta diez cotejos desde URLs exactas ya registradas, con MIME, tamaño, SHA-256, identidad, DOI o cotejo sustituto, edición/fecha, fecha de cotejo y pasaje. Distingue copia publicada, copia privada conservada y límite de derechos. `i-propuestas-localizadas.csv` conserva los hashes de archivo consultado/preservado y mantiene vacío `sha256_resumen_utf8`: ningún resumen fue tratado como huella de PDF. El verificador exige que los diez cotejos coincidan con las filas I y que los derechos no rebajen su elegibilidad científica.

Se compararon IDs y cadenas DOI de las 907 identidades con IDs y campos de `piloto.csv`; las 16 I finales no tienen coincidencias exactas. El verificador recalcula y exige cero duplicados exactos.
## Reproducción

Desde la raíz:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/adjudicar.py
python3 registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/verificar.py --controles-negativos
(cd registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222 && sha256sum -c SHA256SUMS)
```

El verificador compara las 907 claves con #245 por grupo exacto, ID, DOI, apariciones y estado base; valida saldos por cohorte, revisiones y la adjudicación final. Rechaza sustitución de ID/DOI, duplicación, omisión, cambio de categoría y apariciones incorrectas tanto en la capa propuesta como en la adjudicada. Las revisiones y archivos quedan fijados en `SHA256SUMS`. Dos snapshots limpios del commit de revisión reprodujeron byte por byte `adjudicacion-final.csv` (SHA-256 `1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70`) y pasaron los diez controles negativos.

No hubo nuevas búsquedas temáticas, citas ni consultas Scopus. #247 queda abierto a revisión del head actualizado; no se fusiona sin autorización específica posterior.

### Integración documental posterior

Al sincronizar #247 con la selección R4-D de #246 se conservaron los aportes de ambos PR en `STATUS.md` y `registro-investigacion/bitacora-sesiones.md`. `SHA256SUMS` registra los bytes resultantes de esos documentos junto con los archivos del paquete. La renovación del manifiesto no altera las filas, decisiones ni evidencia de adjudicación; permite repetir el verificador después de esa integración.
