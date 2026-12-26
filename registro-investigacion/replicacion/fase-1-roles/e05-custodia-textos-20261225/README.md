# E-05 · siete decisiones con texto completo y custodia local

Este expediente parte de `main` `2589e10ac378928a3b7af46f0e400f1067624518`, posterior a #334, #335 y #336. Revisa siete claves históricas P de etapa 1 con ediciones exactas ya cotejadas; no ejecuta búsquedas, solicitudes a proveedores ni consultas de citas. Todas conservan P en etapa 1. El cambio propuesto formaliza seis I parciales y una E2 de etapa 2, con límites propios por fuente. SRC-S-0234 queda separado como P hasta conciliar la paginación de su copia.

## Decisiones

| Identidad histórica | Resultado | Alcance del cotejo |
|---|---|---|
| W1120277747 | I parcial | Agente, equipo y plaza contextual en un testbed social; no identidad jurídica, mandato ni acto. |
| SRC-S-0262 / W1615678625 | I parcial | Derecho relacional como asignación de expectativas de conducta entre actores; no acredita autoridad ni mandato particular. |
| SRC-S-0107 / W1780129034 | E2 | El modelo empírico de retención, satisfacción y cambio organizacional no inspecciona una estructura conceptual de parte/rol. |
| SRC-059 / W1972567977 | I parcial | Modelo de asociación público-privada con asignación contextual de roles y responsabilidades; no es un criterio universal de identidad o autoridad. |
| W3111298435 | I parcial | El holón permite contrastar autonomía y composición parte–todo; no se extiende a mandato o roles jurídicos. |
| SRC-S-0198 | I parcial | Relator y relación material se distinguen y anclan en participantes; la versión es un manuscrito de autor, no la versión editorial. |
| SRC-S-0881 / W1996579183 | I parcial | Identificadores, pertenencia a clases y relaciones de alias/sameAs/diffFrom en un almacén de creencias de agentes; no se generaliza a partes organizativas. |

Los pasajes, versiones, localizadores, citas y límites están en [`decisiones.csv`](decisiones.csv). No se añade una decisión D: SRC-S-0198, SRC-S-0881 y las demás claves no sustituyen ni colapsan una fila existente.

## Reserva P por integridad de versión

La lectura disponible de SRC-S-0234 observa participación política, electoral y asociativa como objeto empírico, sin el mecanismo técnico de identidad/rol que motivó su propuesta I previa. Sin embargo, el PDF tiene 17 páginas físicas: su encabezado bibliográfico indica el rango 45–62 y la última página visible termina en la página impresa 61. Como no se ha conciliado esa diferencia, no se formaliza ni I ni E2 y no se añade una fila nueva al piloto. El detalle verificable está en [`reservas.csv`](reservas.csv).

## Preflight de identidad y custodia

[`preflight-candidatos.csv`](preflight-candidatos.csv) registra la comparación por clave literal, alias W y DOI contra el piloto y el catálogo de la base exacta. W3111298435 y SRC-S-0198 no tienen fila ni DOI coincidente en la base; cada uno se añade una sola vez bajo su identidad histórica. El manuscrito de SRC-S-0198 se mantiene separado de la edición editorial vinculada por DOI. Para los otros cinco candidatos (W2040003745, SRC-S-0196, SRC-S-0246, SRC-S-0879 y SRC-S-0799) no se propone alta: la falta de copia exacta materializada, el impedimento de versión o la ausencia de una identidad cruzada verificable conserva P. La búsqueda de custodia para W2040003745 no encontró una copia exacta. W4381888725 es un control aparte: ya existe como P/A en el piloto y no se duplica; una futura ratificación requiere transición sobre esa fila y prueba de custodia.

## Custodia y derechos

Los ocho originales cotejados permanecen en custodia privada; sus manifiestos privados no se publican. Tres copias editoriales exactas también están materializadas localmente en [`ref/pub/`](../../../../ref/pub/): SRC-0283, SRC-0285 y SRC-0286. Se mantienen sin modificaciones, sin rastrear en Git y sin redistribuir. La regla local de AGENTS.md queda satisfecha por la copia del espacio de trabajo; la licencia no se interpreta como autorización para subir los binarios al repositorio. `verificar_custodia_local.py` comprueba que los tres archivos existen, que cada uno coincide con la entrada de su manifiesto privado de custodia y que ninguno está rastreado por Git; solo imprime el resultado, no hashes ni ubicaciones privadas. Esta parte se ejecuta únicamente en el entorno que contiene la custodia privada. Las otras cinco copias siguen fuera de Git: en W1120277747 la portada del AAM mantiene el copyright de Springer; para W3111298435, SRC-S-0198 y SRC-S-0881 no se acreditó permiso de redistribución; y para SRC-S-0107 no se verificó una licencia histórica. La consulta privada no se trata por sí sola como permiso público.

## Reproducción

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-custodia-textos-20261225/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-custodia-textos-20261225/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-custodia-textos-20261225/SHA256SUMS
git diff --check
```

En el espacio de trabajo con la custodia privada materializada, ejecutar además:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-custodia-textos-20261225/verificar_custodia_local.py
```

Ese control local requiere los tres PDF de `ref/pub/` y el manifiesto privado bajo `ref/priv/`; no es parte de la prueba de una copia pública limpia.

El constructor agrega únicamente el delta explícito a `piloto.csv`, `fuentes.csv` y `referencias.bib`. Acepta que esos maestros estén exactamente en la base fijada o en el candidato ya construido; ante cualquier otro contenido se detiene sin sobrescribir. La verificación compara identidades, alias, DOI, fuentes, decisiones, localizadores, límites, orden y bytes del prefijo histórico, conteos, manifiesto y huellas. Incluye controles negativos de omisión, duplicación, sustitución, promoción indebida, localizador, derechos, pérdida del prefijo y truncado del sufijo. Comprueba que el diff no contiene PDF/ZIP ni rutas privadas. La verificación local independiente coteja los tres archivos en `ref/pub/` con la custodia privada y comprueba que permanecen fuera de Git.

## Conteos condicionados

La base integrada de #336 conserva 701 filas de piloto, 266 fuentes y 172 I; dentro de la cohorte histórica fija hay 648 decisiones definitivas de 2.346 y 1.698 pendientes. Si se integra este delta, el piloto queda en 708 filas y 273 fuentes, con 178 I y 16 E2. La cohorte histórica quedaría en 655/2.346 decisiones definitivas y 1.691 pendientes. SRC-S-0234 sigue P y no forma parte de esas cifras. El estado es propuesta hasta revisión exacta e integración. [PR #337](https://github.com/xiidigital/PartyRole-Spec/pull/337) está abierto, a la espera de revisión exacta. No modifica el denominador, no cuenta copias como decisiones y no declara terminada la fase 1.
