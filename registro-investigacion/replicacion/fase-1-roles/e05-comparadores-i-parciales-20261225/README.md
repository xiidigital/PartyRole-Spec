# E-05 · comparadores contextuales y participación

Este expediente corresponde al PR [#334](https://github.com/xiidigital/PartyRole-Spec/pull/334), sobre la base integrada de #333, `522bd9ef8f81c14e90af7e68a568ff76642e3ab2`. Revisa ocho identidades históricas que no tenían una fila definitiva exacta en el piloto. Tras el hallazgo de revisión sobre preservación, este candidato formaliza una I parcial de etapa 2 y mantiene las otras seis claves en P por preservación pendiente; SRC-S-0881 queda P/A por versión no confirmada. Las ocho conservan P en etapa 1.

| Identidad | Evidencia y localizador registrados | Estado en este candidato |
|---|---|---|
| W2035527853 · DOI 10.1016/j.cmpb.2013.04.003 | Edición editorial identificada por DOI impreso; §§3.1 y 4; [cotejo en #131/8077996224](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077996224). | I parcial: el texto distingue competencia, elegibilidad, ocupación y aceptación contextual. No se infiere mandato ni autoridad general. La copia está en custodia privada; el PDF y su huella privada no se publican. |
| W1120277747 · DOI 10.1007/978-3-319-21365-1_11 | AAM institucional UPV reportado; §§2.1–2.2 y §4.5, def. 6; PDF pp. 3 y 10–11; [cotejo en #131/8077999678](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077999678). | P por preservación pendiente. El cotejo previo describe agente, plaza/slot y equipo, con reasignación contextual. La copia exacta no está presente en el repositorio ni en la custodia local disponible; el copyright Springer no acredita redistribución. No se formaliza I. |
| SRC-S-0262/W1615678625 · DOI 10.54886/scire.v18i1.3943 | §4, pp. 22–23, fig. 6 y §4.2, según [#131/8077742601](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077742601). | P por preservación pendiente. La licencia CC BY-NC-ND 4.0 se reportó, pero la copia editorial exacta no está presente en el repositorio ni en la custodia local disponible. No se formaliza I ni se declara el texto ajeno al alcance. |
| SRC-S-0107/W1780129034 · DOI 10.20867/thm.16.1.1 | La lectura previa reporta tabla 1 y modelo estructural, PDF pp. 5–8; [#131/8077999678](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077999678). | P por preservación pendiente. El resultado previo apuntaría a E2: variables de retención/satisfacción y modelo estadístico sin estructura conceptual de parte/rol. La copia exacta no está presente y la licencia histórica del artículo de 2010 no está acreditada. No se formaliza E2 ni se declara exclusión científica. |
| SRC-S-0234 · DOI 10.5565/rev/papers/v34n0.1560 | La ficha declara CC BY-NC 4.0; pp. impresas 45–58; [#131/8077823471](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077823471). | P por preservación pendiente. La lectura previa distingue modalidades de participación política/electoral y asociacionismo. La licencia declarada no acredita por sí sola que la copia exacta esté conservada bajo las condiciones aplicables. No se formaliza I. |
| SRC-059/W1972567977 · DOI 10.1590/s1679-39512010000400003 | “Partnerships in tourism”, tabla 1 y “Conceptual model proposal”; licencia CC BY-NC 4.0 reportada; [#131/8077823471](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077823471). | P por preservación pendiente. La copia editorial exacta no está presente en el repositorio ni en custodia local. No se formaliza I. |
| SRC-035/W2998579681 · DOI 10.3390/su12010438 | §§5–6, figs. 1–2 y tabla 6; licencia CC BY 4.0 reportada; [#131/8077999678](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077999678). | P por preservación pendiente. El texto exacto no está presente en el repositorio ni en custodia local. No se formaliza E2 antes de conservarlo. |
| SRC-S-0881/W1996579183 · DOI 10.1016/j.ijhcs.2007.03.004 | Manuscrito autoral reportado; §3 p. 9, §4.1 pp. 16–17 y §5.1 p. 22; [#131/8077890182](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077890182). | P/A: falta verificar versión, correspondencia con DOI/edición y custodia en este entorno. No se agrega al piloto. |

Los identificadores históricos se conservan literalmente: la fuente SRC-0281 corresponde a W2035527853. El W se usa como identificador documental y no reemplaza la identidad histórica. No se agregan fichas bibliográficas para las seis claves que quedan P. No se incorpora material privado al repositorio.

## Reproducción

Desde la raíz del repositorio, con Python 3:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-comparadores-i-parciales-20261225/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-comparadores-i-parciales-20261225/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-comparadores-i-parciales-20261225/SHA256SUMS
git diff --check
```

El constructor usa la base fija de #333, preserva los prefijos de `piloto.csv` y `fuentes.csv` por bytes y solo acepta la base, el candidato actual o el candidato inmediatamente anterior de este PR. Es idempotente. El lector CSV rechaza celdas sobrantes o faltantes. El verificador compara el conjunto exacto de ocho identidades, categorías, DOI, localizadores, límites, prefijos, saldo histórico, manifiesto y hashes. Incluye catorce controles negativos: omisión, duplicación, sustitución SRC/W, DOI sustituido, promoción indebida de P, categoría, localizador, P/A, prefijo alterado y ancho CSV inválido. Los archivos originales no se redistribuyen.

## Conteo condicionado

La base integrada conserva 700 filas de piloto, 265 fuentes, 171 I, 647 decisiones definitivas de 2.346 y 1.699 pendientes. El único alta propuesta es W2035527853: el candidato queda en 701 filas, 266 fuentes y 172 I; mantiene 15 E2 y proyecta 648/2.346 decisiones definitivas y 1.698 pendientes. Las seis claves con preservación pendiente y SRC-S-0881 P/A no se cuentan como decisiones. Estas cifras siguen siendo propuestas hasta la revisión exacta e integración. Fase 1 permanece abierta; no se declara saturación.
