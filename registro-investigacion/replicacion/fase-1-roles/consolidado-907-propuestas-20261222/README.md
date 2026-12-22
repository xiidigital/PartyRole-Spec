# Dictámenes E-05 por cohorte: 907 identidades — avance, 2026-12-22

Seguimiento de [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [PR #247](https://github.com/xiidigital/PartyRole-Spec/pull/247). Este paquete reúne las diez tablas de dictamen individuales entregadas para las cohortes P001–P842 y D065. Conserva 907 claves exactas y 975 apariciones; no convierte las propuestas en decisiones formales ni modifica `piloto.csv`, E-05, E-06 o el protocolo.

## Saldo por capa de revisión

| Cohorte | Capa | Identidades | Apariciones | E1 | E1 etapa 2 | E2 | I | P | D |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `P001-071.csv` | P | 71 | 132 | 13 | 0 | 0 | 58 | 0 |
| `P072-142.csv` | P | 71 | 71 | 16 | 0 | 1 | 54 | 0 |
| `P143-242.csv` | P | 100 | 100 | 8 | 0 | 0 | 92 | 0 |
| `P243-342.csv` | P | 100 | 100 | 26 | 1 | 5 | 68 | 0 |
| `P343-442.csv` | P | 100 | 100 | 27 | 6 | 2 | 65 | 0 |
| `P443-542.csv` | P | 100 | 100 | 30 | 0 | 2 | 68 | 0 |
| `P543-642.csv` | P | 100 | 100 | 33 | 0 | 4 | 63 | 0 |
| `P643-742.csv` | P | 100 | 100 | 39 | 0 | 4 | 57 | 0 |
| `P743-842.csv` | P | 100 | 100 | 27 | 1 | 2 | 70 | 0 |
| `D065.csv` | D | 65 | 72 | 19 | 0 | 0 | 9 | 37 |
| **Total** | **P/D** | **907** | **975** | **238** | **2** | **8** | **20** | **604** | **37** |

Las diez tablas están en [`dictamenes/`](dictamenes/): siete cohortes P de 100, dos cohortes iniciales P de 71 y la capa D de 65. Las proporciones son propuestas del corte. El lote de P suma 842 identidades y el lote D 65; las dos propuestas E1 de etapa 2 están en P643–742 (SRC-S-0922 y SRC-S-0987). `estado_base` conserva el estado de #245 y se coteja literalmente con `estado_cola`; `cohorte` indica la pertenencia al lote de revisión recibido. Por ello el estado base puede diferir del rótulo de capa; por ejemplo, SRC-S-0128 queda en la capa P con `estado_base=D_INSUFICIENCIA_PENDIENTE` y propuesta P. La diferencia se conserva.

## Identidad con #245 y validación

[`verificar.py`](verificar.py) lee las diez tablas y la cola exacta de #245 fijada por SHA-256 `97bfe03525a02d176d1c25fba0e57d3937bb58e4c2d5b43d7e188dfd3750b80f`. Exige las 907 claves exactas únicas y el digest congelado del conjunto; verifica pertenencia de cada clave a P/D en #245 y compara, por `grupo` exacto, `id_proveedor`, DOI, apariciones y estado base. No usa títulos como clave de unión. Comprueba conteos y apariciones por cohorte, capa P/D 842/65, saldos globales y el enlace 1:1 de las 20 propuestas I a sus filas completas.

El verificador también distingue huella de archivo y huella UTF-8 de resumen. Las filas recibidas consignan seis SHA de archivos (PDF de autor, editorial o prepublicación); no hay hash UTF-8 de resumen sustentado entre estas 20 filas. Para SRC-S-0704 se conserva el locator web y el GET binario 403; no se afirma una huella de archivo. `i-propuestas-localizadas.csv` se regenera directamente de las veinte filas fuente, incluye SRC-S-1017 y SRC-S-1119, y separa `sha256_archivo` de `sha256_resumen_utf8`. Las seis huellas de archivo citadas son valores consignados en las filas de fuente, no se vuelven a presentar como huellas calculadas durante esta consolidación.

`cohortes.csv` conserva saldo, apariciones y SHA-256 del CSV fuente por cohorte. `SHA256SUMS` cubre los artefactos de este paquete y las diez tablas entregadas. El hash del archivo fuente se distingue de cualquier huella de publicación citada dentro de una fila.

## Ejecución y controles negativos

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/verificar.py
python3 registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/verificar.py --controles-negativos
(cd registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222 && sha256sum -c SHA256SUMS)
```

Los controles negativos exigen rechazo de sustitución de ID, sustitución de DOI, duplicación, omisión, cambio de categoría y apariciones incorrectas. También se reproduce en dos copias limpias y se comparan byte a byte las salidas.

## Alcance

Este PR documenta propuestas y evidencia por fila. No adjudica automáticamente 20 I ni 238 E1/8 E2, no declara saturación o cierre de fase 1 y no se fusiona sin revisión del head y autorización específica posterior.
