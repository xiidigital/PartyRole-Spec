# E-05 · Cotejo de 45 textos dirigidos: diez I propuestas

[Issue #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8046403381) · [Reclamo científico](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8046406584).

Base exacta `670c6c3f428e27931715f3eae49b8afd7f4bc66c` después de #270. El corte autorizado consta de cuatro olas (12+12+12+9), 45 identidades P disjuntas de la selección previa. Once documentos se custodiaron y verificaron de forma privada (diez candidatos I, un P conservado); las otras 34 P no se promueven por razones individualizadas de acceso, procedencia, edición, permiso o evidencia conceptual. La matriz conserva los 45 localizadores históricos de registro lógico y línea física; no se modifica la etapa 1 ni se repiten accesos fallidos. No se propone ninguna E2 de este corte. El caso W2891869745 se mantiene P pese al PDF verificado: propiedades de pertenencia/función citadas y retos identificados no acreditan aportación propia suficiente.

El criterio vigente de elegibilidad admite trabajos que definan, formalicen, comparen o implementen conceptos de actor/agente/parte, identidad, rol, relación o participación. MOS-2 (SRC-0208) se incluye solo como clasificación comparativa propia (ejes de perspectiva y conciencia organizativa); no se atribuyen las formalizaciones de AGR, MACODO o MOISE a sus autores. Los contrastes funcionales parciales no se transforman en ontologías de identidad, mandato jurídico o modelos universalmente validados.

| Identidad | Ficha | Localizador |
|---|---|---|
| W2963529363 | [SRC-0208](../../../../02-bibliografia/SRC-0208.md) | §4 pp5–6 Figs3–4; §5 p7; §7 p13. |
| W7167210501 | [SRC-0209](../../../../02-bibliografia/SRC-0209.md) | §3.1 pp8–9; §3.2 p9; §4.4. |
| W7225258514 | [SRC-0210](../../../../02-bibliografia/SRC-0210.md) | §2 pp2–3; §3.1 p3; resultados p6 (contraste conceptual). |
| W2073578776 | [SRC-0211](../../../../02-bibliografia/SRC-0211.md) | §3.1.2 pp8–9; §3.2.1 pp14–15; §3.2.2. |
| W2080338380 | [SRC-0212](../../../../02-bibliografia/SRC-0212.md) | §2.1 pp20–21 Def1–3; §2.2 pp21–23; §3 pp25–28. |
| W2727498108 | [SRC-0213](../../../../02-bibliografia/SRC-0213.md) | §A Contract-Based System Framework, Tabla1; §§Establishment, Maintenance, Fulfilment, Termination; §Administrative Roles. |
| W7225778180 | [SRC-0214](../../../../02-bibliografia/SRC-0214.md) | p1941 resumen; p1949. |
| W7251523862 | [SRC-0215](../../../../02-bibliografia/SRC-0215.md) | §2.4 pp9–10, Tabla2 p10. |
| W7220930677 | [SRC-0216](../../../../02-bibliografia/SRC-0216.md) | §3 pp2–3; Tabla1 p3. |
| W4404863412 | [SRC-0217](../../../../02-bibliografia/SRC-0217.md) | §2 p742; §3 p743 Fig1; §12 p752. |

## Copias públicas y límites de acceso

Solo se incorporan dos versiones exactas con licencia CC BY 4.0 inequívoca en el binario, identidad/DOI/autores, créditos y metadatos cotejados, sin indicaciones particulares de exclusión de material de terceros, marcas de descarga personal, adjuntos o formularios rellenados. Se conservan inalteradas, con atribución y licencia:

- [SRC-0216](../../../../ref/pub/SRC-0216_asaria-gandhi-salomone-2026-society-researchers.pdf): Ali Asaria, Deep Gandhi y Tony Salomone, A Society of Researchers, arXiv:2610.10468v1, 7 oct 2026, DOI 10.48550/arXiv.2610.10468. Copia íntegra exacta, sin modificaciones. [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SHA-256 `1e236c0667689f4fa158364d68a2d897f2460ab85edcfd0f27a336c15bc871fc`, 378068 bytes, 6 páginas.
- [SRC-0217](../../../../ref/pub/SRC-0217_linington-et-al-2025-dsls.pdf): © The Author(s) 2024; Peter Linington, Zoran Milosevic, Akira Tanaka e Igor Dejanović; Software and Systems Modeling 24:741–754, 2025, DOI 10.1007/s10270-024-01243-4. Copia editorial exacta sin modificaciones. [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SHA-256 `80f89735ab433820c5959fa9445d2b8753ec316751845f0a7733e7044d90305a`, 1966381 bytes, 14 páginas.

Las otras ocho inclusiones tienen custodia privada con límites explícitos (licencias arXiv de distribución no exclusiva, permiso personal/estudio privado, o falta de acreditación de redistribución íntegra en el binario). SRC-0214: la ficha editorial declara CC BY4, pero la extracción del propio PDF no contiene una declaración inequívoca y hay discrepancia entre la metadata interna de autor y la portada/editorial; no se publica. El onceavo PDF corresponde a una P y permanece privado. No se publica inventario, huellas PDF privadas, rutas privadas ni documentos restringidos. La verificación pública comprueba la matriz y las huellas de los dos PDF públicos, no reproduce la comprobación de archivos privados. No se ejecutaron consultas externas nuevas ni se confunden estos cotejos con aristas/recibos propios de bibliografías completas.

## Saldo y reproducción

Propuesta: 551 filas únicas, 109 I, 415 E1, 11 E2, 3 D, 13 A; 538 decisiones definitivas de 2.346 identidades trazadas y 1.808 pendientes. Se preservan byte a byte las 541 filas anteriores y las fuentes previas. No se declara saturación ni cierre o porcentaje de fase 1.

Desde raíz del repositorio, sobre este corte:
```sh
python registro-investigacion/replicacion/fase-1-roles/cotejo-45-diez-i-20261224/verificar.py --self-test
```
Verificador de solo lectura: prefijos, apéndices, matriz, DOI/ID, localizadores, 45 huellas de resumen, 11 JSON brutos/índices, SRC únicos, y dos PDF públicos exactos. Dos ejecuciones públicas idénticas y diez negativos rechazados; el cotejo privado de los once PDF ya se verificó por separado. La fusión queda condicionada a revisión exacta limpia.
