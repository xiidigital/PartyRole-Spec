# E-05 · ocho decisiones con texto completo y custodia local

Este expediente parte de `main` `2589e10ac378928a3b7af46f0e400f1067624518`, posterior a #334, #335 y #336. Revisa ocho claves históricas P de etapa 1 con las ediciones exactas que ya se encontraban en custodia privada; no ejecuta búsquedas, solicitudes a proveedores ni consultas de citas. Todas conservan P en etapa 1. El cambio propuesto formaliza seis I parciales y dos E2 de etapa 2, con límites propios por fuente.

## Decisiones

| Identidad histórica | Resultado | Alcance del cotejo |
|---|---|---|
| W1120277747 | I parcial | Agente, equipo y plaza contextual en un testbed social; no identidad jurídica, mandato ni acto. |
| SRC-S-0262 / W1615678625 | I parcial | Derecho relacional como asignación de expectativas de conducta entre actores; no acredita autoridad ni mandato particular. |
| SRC-S-0107 / W1780129034 | E2 | El modelo empírico de retención, satisfacción y cambio organizacional no inspecciona una estructura conceptual de parte/rol. |
| SRC-S-0234 | E2 | Distingue participación política, electoral y asociativa, pero no formaliza identidad, rol o asignación contextual de una parte. |
| SRC-059 / W1972567977 | I parcial | Modelo de asociación público-privada con asignación contextual de roles y responsabilidades; no es un criterio universal de identidad o autoridad. |
| W3111298435 | I parcial | El holón permite contrastar autonomía y composición parte–todo; no se extiende a mandato o roles jurídicos. |
| SRC-S-0198 | I parcial | Relator y relación material se distinguen y anclan en participantes; la versión es un manuscrito de autor, no la versión editorial. |
| SRC-S-0881 / W1996579183 | I parcial | Identificadores, pertenencia a clases y relaciones de alias/sameAs/diffFrom en un almacén de creencias de agentes; no se generaliza a partes organizativas. |

Los pasajes, versiones, localizadores, citas y límites están en [`decisiones.csv`](decisiones.csv). No se añade una decisión D: SRC-S-0198, SRC-S-0881 y las demás claves no sustituyen ni colapsan una fila existente.

## Preflight de identidad y custodia

[`preflight-candidatos.csv`](preflight-candidatos.csv) registra la comparación por clave literal, alias W y DOI contra el piloto y el catálogo de la base exacta. W3111298435 y SRC-S-0198 no tienen fila ni DOI coincidente en la base; cada uno se añade una sola vez bajo su identidad histórica. El manuscrito de SRC-S-0198 se mantiene separado de la edición editorial vinculada por DOI. Para los otros cinco candidatos (W2040003745, SRC-S-0196, SRC-S-0246, SRC-S-0879 y SRC-S-0799) no se propone alta: la falta de copia exacta materializada, el impedimento de versión o la ausencia de una identidad cruzada verificable conserva P. La búsqueda de custodia para W2040003745 no encontró una copia exacta. W4381888725 es un control aparte: ya existe como P/A en el piloto y no se duplica; una futura ratificación requiere transición sobre esa fila y prueba de custodia.

## Custodia y derechos

Los ocho originales se conservaron fuera de Git en custodia privada; el manifiesto y las huellas de custodia también permanecen privados. Este paquete público contiene referencias, decisiones y localizadores, pero no PDFs, ZIPs, hashes privados, rutas locales ni identificadores de Library. En W1120277747 la portada del AAM mantiene el copyright de Springer; para SRC-S-0198 y SRC-S-0881 no se acreditó permiso de redistribución; para SRC-S-0107 no se verificó una licencia histórica. Los textos CC BY-NC / CC BY-NC-ND se conservan sin modificación y sujetos a sus condiciones; este expediente no los redistribuye ni relicencia. La consulta y custodia privada no equivalen a permiso público.

## Reproducción

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-custodia-textos-20261225/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-custodia-textos-20261225/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-custodia-textos-20261225/SHA256SUMS
git diff --check
```

El constructor agrega únicamente el delta explícito a `piloto.csv`, `fuentes.csv` y `referencias.bib`. Acepta que esos maestros estén exactamente en la base fijada o en el candidato ya construido; ante cualquier otro contenido se detiene sin sobrescribir. La verificación compara identidades, alias, DOI, fuentes, decisiones, localizadores, límites, orden y bytes del prefijo histórico, conteos, manifiesto y huellas. Incluye controles negativos de omisión, duplicación, sustitución, promoción indebida, localizador, derechos, pérdida del prefijo y truncado del sufijo. Comprueba además que el diff público no contiene archivos binarios.

## Conteos condicionados

La base integrada de #336 conserva 701 filas de piloto, 266 fuentes y 172 I; dentro de la cohorte histórica fija hay 648 decisiones definitivas de 2.346 y 1.698 pendientes. Si se integra este delta, el piloto queda en 709 filas y 274 fuentes, con 178 I y 17 E2. La cohorte histórica quedaría en 656/2.346 decisiones definitivas y 1.690 pendientes. El estado es propuesta hasta revisión exacta e integración. [PR #337](https://github.com/xiidigital/PartyRole-Spec/pull/337) está abierto, a la espera de revisión exacta. No modifica el denominador, no cuenta copias como decisiones y no declara terminada la fase 1.
