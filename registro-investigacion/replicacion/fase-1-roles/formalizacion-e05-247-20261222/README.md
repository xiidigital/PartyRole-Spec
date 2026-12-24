# Formalización histórica del lote adjudicado E-05 de #247

Fecha: 2026-12-22, reproducción histórica actualizada en #252. Rama original creada desde `main` en `bc05cc6923ed158e99926b29ee9fcccab87487d9`. Este paquete conserva y reproduce las 210 identidades adjudicadas en #247. Las otras 697 identidades del corte —656 P y 41 D— permanecen fuera de esta alta y siguen pendientes; no se convierten en exclusiones definitivas por falta de texto.

## Saldo y alcance

| Decisión formal de este lote | Filas | Etapa 1 | Etapa 2 |
|---|---:|---|---|
| E1 | 188 | E1 | — |
| E2 | 6 | P | E2 |
| I | 16 | P | I |
| Total | 210 | 188 E1 / 22 P | 6 E2 / 16 I |

Las 210 filas representan 221 apariciones en la matriz de identidad; las apariciones no son citas. La decisión formal de I no cuenta por sí sola mecanismos independientes ni recibos de cita/semilla. El CSV conserva por identidad el dictamen y regla de adjudicación, la fuente y su localizador, el nivel de evidencia, versiones y huellas distinguiendo `sha256_archivo` de `sha256_resumen_utf8`, y el estado de copia/derechos disponible. No se añade ni publica PDF protegido ni copia privada.

## Identidad y conservación

La validación usa grupo de identidad exacta del corte fuente y compara ID de proveedor, DOI (cuando existe), título, cohorte, apariciones, decisión, localizador y metadatos de evidencia con `consolidado-907-propuestas-20261222/adjudicacion-final.csv`. No une por título. Se encontraron cero colisiones exactas de ID o DOI con las 108 filas del piloto base y cero duplicados exactos dentro de las 210 nuevas. Los seis registros sin DOI se mantienen identificados por su ID exacto de proveedor.

La reproducción de #247 escribe su resultado en `piloto-propuesto-326.csv`, dentro de este paquete; nunca escribe ni trunca el instrumento compartido `registro-investigacion/piloto.csv`. El snapshot se deriva del blob fijado en `main` (`bc05cc6…`), preserva byte por byte el prefijo histórico de 108 filas y añade las 210 filas adjudicadas en #247 más el sufijo de ocho E1 de etapa 2 de #250. El total histórico propio es 326. El snapshot se compara byte por byte con la salida de #250 incluida como fuente; no contiene las 51 E1 posteriores de #252.

## Reproducción

Desde la raíz del repositorio, con Python 3 y sin llamadas de red:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/formalizacion-e05-247-20261222/formalizar.py
python3 registro-investigacion/replicacion/fase-1-roles/formalizacion-e05-247-20261222/verificar_formalizacion.py --controles-negativos
(cd registro-investigacion/replicacion/fase-1-roles/formalizacion-e05-247-20261222 && sha256sum -c SHA256SUMS)
```

El primer comando reconstruye las 210 filas formales y el snapshot histórico propio de 326, sin tocar el instrumento compartido. El verificador coteja fuente, identidad, conteos, etapas, evidencia, derechos, prefijo de 108, 210 filas formales, sufijo de ocho y el snapshot fuente de #250. Sus negativos rechazan cambio de categoría, ID, duplicación, omisión, DOI, apariciones, huella, pérdida/truncado/sustitución del sufijo y sufijo indebido. En #252, `construir.py` restaura/reproduce el piloto vigente de 377 filas desde el snapshot 326 más el conjunto exacto de 51 E1; `verificar.py` exige el prefijo y sufijo exactos, no solo el conteo.

El paquete #252 incluye `verificar-secuencia.py`, que ejecuta dos ciclos #247→#252 y dos ciclos en orden inverso, corriendo ambos verificadores después de cada paso y comparando bytes del `piloto.csv` al inicio y al final de cada operación. La prueba se documenta para una copia sparse limpia; los snapshots de #247 y #252 viven en sus paquetes y no se sustituyen entre sí. Así se conserva reproducible la salida histórica 326 mientras el instrumento vigente permanece 377/73 I.

La validación está acotada a la adjudicación ya versionada. No reabre búsquedas, no valida por título, no adjudica de nuevo P/D y no declara completa la selección, saturación ni el cierre de fase 1. El nuevo PR requiere revisión del head exacto. No autoriza fusión.
