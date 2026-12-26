# E-05 · siete decisiones de texto completo y una reserva de versión

Este paquete parte del `main` integrado de #333, `522bd9ef8f81c14e90af7e68a568ff76642e3ab2`, y está abierto para revisión en [PR #334](https://github.com/xiidigital/PartyRole-Spec/pull/334). Contrasta ocho claves históricas que no tenían fila formal exacta en el piloto: cinco reciben `I` parcial, dos reciben `E2` después de lectura completa y una permanece `P/A`. Las siete decisiones mantienen `P` en etapa 1. Las dos E2 se basan en el contenido inspeccionado, no en título o falta de acceso.

| Identidad histórica | Evidencia y localizador | Decisión y límite |
|---|---|---|
| W2035527853 · DOI 10.1016/j.cmpb.2013.04.003 | Edición editorial identificada por DOI impreso; §§3.1 y 4. Cotejo de identidad y pasajes en [#131/8077996224](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077996224). | I parcial: competencia, elegibilidad, ocupación y aceptación contextual. No generaliza mandato ni autoridad. Copia privada; no se publica. |
| W1120277747 · DOI 10.1007/978-3-319-21365-1_11 | AAM UPV; §§2.1–2.2 y §4.5, def. 6; PDF pp. 3 y 10–11. [Cotejo en #131/8077999678](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077999678). | I parcial: agente, plaza/slot, equipo y reasignación contextual. No acredita mandato jurídico. |
| SRC-S-0262/W1615678625 · DOI 10.54886/scire.v18i1.3943 | [Ficha editorial](https://ojs.ibersid.eu/index.php/scire/article/view/3943); §4, pp. 22–23, fig. 6 y §4.2, según [#131/8077742601](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077742601). | I parcial: contexto de actuación y protocolos que ordenan expectativas, derechos y obligaciones. No prueba facultad legal. CC BY-NC-ND 4.0; no se copia ni adapta el binario. |
| SRC-S-0107/W1780129034 · DOI 10.20867/thm.16.1.1 | [PDF editorial](https://hrcak.srce.hr/file/96826); tabla 1 y modelo estructural, PDF pp. 5–8; lectura completa documentada en [#131/8077999678](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077999678). | E2: variables de retención, satisfacción, compras y cambio organizativo en un modelo estadístico, sin estructura conceptual de parte/rol ni mecanismo de asignación. La relación empresa-cliente es contexto empírico. No se acredita redistribución. |
| SRC-S-0234 · DOI 10.5565/rev/papers/v34n0.1560 | [Texto editorial](https://papers.uab.cat/article/download/v34-font-fontcuberta/pdf-es/5502); pp. impresas 45–58; ficha de propuesta en [#131/8077823471](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077823471). | I parcial: distingue participación política y electoral y registra asociacionismo. No formaliza identidad de parte, ocupación de rol ni autoridad. Redistribución no acreditada. |
| SRC-059/W1972567977 · DOI 10.1590/s1679-39512010000400003 | [Texto SciELO](https://www.scielo.br/j/cebape/a/XsWcDmmJz7RpZyFdg7wjhPR/?lang=en); “Partnerships in tourism”, tabla 1 y “Conceptual model proposal”; [#131/8077823471](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077823471). | I parcial: participantes, relaciones, reglas y responsabilidades en una asociación público-privada. Solo se atribuyen a los autores sus propias propuestas. CC BY-NC 4.0; no se incorpora binario. |
| SRC-035/W2998579681 · DOI 10.3390/su12010438 | [Texto MDPI](https://www.mdpi.com/2071-1050/12/1/438); §§5–6, figs. 1–2 y tabla 6; lectura completa documentada en [#131/8077999678](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077999678). | E2: el modelo inspeccionado mide desarrollo regional y apoyo local, sin desarrollar identidad de parte, relaciones o asignación contextual de rol. CC BY 4.0; no se incorpora PDF. |
| SRC-S-0881/W1996579183 · DOI 10.1016/j.ijhcs.2007.03.004 | El comentario [#131/8077890182](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077890182) remite a un manuscrito autoral y localiza §3 p. 9, §4.1 pp. 16–17 y §5.1 p. 22; [#131/8077996224](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077996224) advierte que la versión editorial no está presupuesta. | Se conserva P/A. La versión y su correspondencia con DOI/edición no están verificadas en este entorno; no se formaliza inclusión ni se agrega fila al piloto. |

Los identificadores históricos `SRC-035`, `SRC-S-*` se conservan en `piloto.csv`; los W se usan solo como correspondencia documental. No se sustituyen claves históricas por sus W. Las nuevas fichas bibliográficas `SRC-0281`–`SRC-0287` se enlazan desde sus notas a la identidad del piloto. No se incorpora binario ni huella privada. Las páginas, versiones, licencias y límites se separan por obra; la propuesta no acredita autoridad real, ejercicio, asignación universal ni identidad persistente.

## Reproducción

Desde la raíz del repositorio, con Python 3:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-comparadores-i-parciales-20261225/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-comparadores-i-parciales-20261225/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-comparadores-i-parciales-20261225/SHA256SUMS
git diff --check
```

El constructor usa el `main` fijado, solo escribe `piloto.csv` y `fuentes.csv` si cada archivo es exactamente el prefijo base o el candidato reproducido, y es idempotente. El verificador compara bytes del prefijo, el conjunto exacto de identidades/DOI, el saldo histórico versionado, los localizadores, las versiones y los límites de derechos; incluye controles negativos de omisión, duplicación, sustitución SRC→W, DOI, categoría, localizador, promoción de P/A y prefijo alterado. El manifiesto contiene hashes públicos de datos y documentos; no registra rutas, hashes ni copias privadas.

## Conteo condicionado

`main` integrado tras #333 conserva 700 filas de piloto, 265 fuentes y 171 I; el saldo global vigente es 647/2.346 decisiones definitivas y 1.699 pendientes. El candidato añade siete decisiones (cinco I y dos E2) y siete fichas fuente: 707 filas de piloto, 272 fuentes, 176 I, 17 E2 y 654/2.346 decisiones definitivas, con 1.692 pendientes. SRC-S-0881 permanece P/A y no se suma a la propuesta ni al numerador. Estas cifras son propuestas hasta la revisión exacta y la integración. Fase 1 sigue abierta; no se declara saturación.
