# Consolidado de propuestas E-05, 907 identidades — avance 2026-12-22

Seguimiento de #131. Este paquete concilia los totales que se entregaron en diez cohortes y conserva 18 filas de propuestas I con identificador/DOI. Dieciséis incluyen un pasaje o localizador textual descrito; SRC-S-0624 y SRC-S-0704 siguen como propuestas con sustento textual pendiente. No convierte propuestas en altas formales ni cambia `piloto.csv`, E-05, E-06 o el protocolo.

## Recuento conciliado

| Universo | Identidades | Apariciones | E1 propuesta | E2 propuesta | I propuesta | P | D conservada |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cohortes de revisores 143–842 y bloque D | 765 | 772 | 209 | 8 | 19 | 492 | 37 |
| Cohortes 1–142 | 142 | 203 | 29 | 0 | 1 | 112 | 0 |
| **Total** | **907** | **975** | **238** | **8** | **20** | **604** | **37** |

E1 incluye dos propuestas de etapa 2 (cohorte 643–742). El bloque D incluye 19 propuestas E1, nueve P y 37 D retenidas. El estado D se preserva: no se deduce una exclusión definitiva por identidad de título o por ausencia de fuente.

## Identidad y evidencia de base

El paquete base de #245 en el `main` usado como base del PR es `e9c4c538c67379905de6a39568e5e1746ea3163f`; la matriz de identidad/DOI es `e05-segunda-lectura-adjudicada-20261222/cola-identidades-exactas.csv` (SHA-256 `97bfe03525a02d176d1c25fba0e57d3937bb58e4c2d5b43d7e188dfd3750b80f`). La evidencia fila por fila de esa base está en `evidencias-identidad-exacta.csv` (SHA-256 `0919cc60ffc2a9c09bb2bf33a53732571374a49b1672eed1eed61f666c762e82`). `i-propuestas-localizadas.csv` se une a esa base por `grupo` exacto y confirma DOI; no une por título.

El verificador reproduce los recuentos de cohortes y valida la coincidencia 1:1 de las 18 filas I con la matriz exacta de #245. No calcula huellas de fuentes externas ni afirma que una respuesta de Crossref/OpenAlex equivalga a texto editorial.

## Alcance y límites actuales

- De las 20 I propuestas, 18 tienen aquí fila de ID/DOI. Dieciséis incluyen pasaje/localizador textual descrito. Para SRC-S-0624 y SRC-S-0704, la tabla de cohorte afirma una propuesta basada en texto, pero el material conservado en este paquete no incluye el pasaje; #245 conserva P para ambos y el cruce exacto valida identidad, no sustento. Quedan señaladas como propuestas con sustento pendiente. Las otras dos I pertenecen al bloque 743–842; la entrega disponible aporta el saldo, pero no sus filas identificadoras. Se contabilizan y no se inventan.
- Los totales de las 907 identidades están conciliados, pero la proyección fila por fila de los dictámenes E1/E2/P/D de las cohortes recibidas aún no está copiada a un CSV de este paquete. La matriz #245 conserva identidad, fuentes y dictamen anterior; no sustituye los dictámenes nuevos de los revisores.
- Parte de la evidencia es resumen editorial, parte texto completo, parte metadato o falta de acceso. Las tablas originales dejan esos niveles por fila; las categorías aquí no suben el nivel de evidencia.
- Propuestas I especialmente técnicas: modelo multiparte de contratos, UFO/legal, participación hidrológica, participación de agente en tareas, membresía relacional, contrato What/When/Who, organización multiagente, reparación de alineación dinámica, roles organizacionales AOPOA y encuestas de paradigmas. Cada fila tiene un límite de transferencia y un estado de sustento en `i-propuestas-localizadas.csv`.
- Los PDF/HTML leídos por web no reciben hash de publicación si no se obtuvo el binario exacto; se conserva la limitación de versiones. No se infiere equivalencia por título ni se fusionan versiones editoriales sin cotejo.

Por estos límites, este PR es un avance trazable, no una selección final ni una solicitud de cierre de fase. Requiere revisión; no fusionar sin autorización específica posterior.

## Reproducción

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/verificar.py
```
