# E-05 · segunda lectura de dos identidades OTRAS · 25-12-2026

El expediente parte del main `fa3af6b6784b4400e88f478ec1bcb4588be0ccc1`. Las dos identidades figuraban como `OTRAS / SIN_FILA_DEFINITIVA / P` en el saldo histórico. Se cotejaron los textos completos exactos ya conservados en custodia privada; no hubo búsqueda, consulta de proveedor ni descarga nueva. Los PDF no se incorporan a Git. Es una relectura focalizada del mismo responsable; no se presenta como acuerdo entre revisores independientes. El cambio se publica para revisión exacta en [PR #328](https://github.com/xiidigital/PartyRole-Spec/pull/328).

## Dictámenes candidatos

| Identidad histórica | Dictamen propuesto | Lectura y alcance | Límite |
| --- | --- | --- | --- |
| SRC-S-0193 · DOI `10.11591/telkomnika.v12i4.4887` | I parcial, etapa 2 | El modelo define tres entidades de decisión —servidor master, servidor slave y cliente—, estados de comunicación entre ellas y reglas de intercambio y conmutación del servicio. Es un comparador técnico de participantes, posiciones de servicio y ejercicio condicionado. | El objeto es la disponibilidad de un sistema hot-standby; no propone una ontología general de parties, identidad persistente, mandato o autoridad jurídica. Copyright reservado; no se redistribuye. |
| SRC-S-0963 · DOI `10.3156/jsoft.16.160` | I parcial, etapa 2 | El sistema modela agentes autónomos, entradas humanas intencionales y no intencionales, ontologías artificiales para comandos y acciones, y su intercambio entre agentes. La experimentación relaciona conducta con situación y posición relativa. Es un comparador técnico de agente, participación y contexto. | No define Party/PartyRole ni una relación general de asignación de roles; la posición de los robots en el experimento no constituye una regla genérica de asignación. Texto japonés con resumen inglés. Copyright de la sociedad; no consta licencia de redistribución. |

En ambos casos se conserva `P` de etapa 1. La lectura completa respalda una inclusión parcial de etapa 2 bajo el criterio E-05, que incluye modelos de agentes, participación y relaciones; no se infiere una contribución a identidad persistente o autoridad. Son dictámenes propuestos, pendientes de revisión e integración.

## Identidad, versión y localizadores

- **SRC-S-0193 / SRC-0271.** Congdong Lv, Wei Ma y Xiaoyong Li, “A Multi-party Decision Hot-standby Model”, *TELKOMNIKA Indonesian Journal of Electrical Engineering*, 12(4), abril de 2014, pp. 3247–3252, DOI `10.11591/telkomnika.v12i4.4887`. PDF editorial exacto de seis páginas. §2 y figura 1 (PDF p. 2; impresa 3248), tabla 1 (PDF p. 3; impresa 3249), tablas 2–3 y definiciones 1–2 (PDF pp. 3–4; impresas 3249–3250), reglas de conmutación y §4 (PDF p. 5; impresa 3251). La figura y las tablas distinguen master, slave y client; las definiciones describen estado compartido y el traspaso del servicio de slave a master según el estado observado.
- **SRC-S-0963 / SRC-0272.** Toru Yamaguchi, Shunsuke Masuda y Hiroki Murakami, “Human Centered Autonomous Agent System by Using Artificial Ontology” (título inglés del resumen; original japonés), *Journal of Japan Society for Fuzzy Theory and Intelligent Informatics*, 16(2), 2004, pp. 50–60, DOI `10.3156/jsoft.16.160`. PDF editorial exacto de once páginas. §2 (PDF p. 2; impresa 51), §§3.1–3.2.3 (PDF pp. 3–5; impresas 52–54), §§3.4.2–3.4.3 (PDF p. 6; impresa 55), §4 y el experimento de ROB1/ROB2 (PDF pp. 7–9; impresas 56–58); resumen inglés (PDF p. 11; impresa 60). El texto diferencia entradas humanas y acciones de agentes, construye ontologías de ambos tipos y describe intercambio/ajuste contextual; no define una asignación abstracta de rol.

Las copias se verificaron localmente contra el manifiesto privado recibido. El paquete público conserva identidad, versión, URL y localizadores, pero omite huellas y rutas de custodia privada. El repositorio no afirma permiso de redistribución ni publica los originales.

## Conciliación candidata

El piloto preserva el prefijo de 666 filas y añade dos filas; el catálogo preserva 255 fuentes y añade dos. El candidato tiene 668 filas, 257 fuentes y 164 I. Sobre el saldo histórico, ambas identidades pasan de P a decisión definitiva: 615/2346 definitivas y 1731 pendientes; OTRAS queda en 159 pendientes. La cobertura de recibos se reporta aparte: 157/164 en proyección, siete pendientes; para estas dos identidades no hay un W exacto en las capturas locales y no se hizo consulta. La falta de W no se registra como respuesta cero.

## Verificación

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-otras-0193-0963-20261225/verificar.py --repo .
python3 registro-investigacion/replicacion/fase-1-roles/e05-otras-0193-0963-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/e05-otras-0193-0963-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

El verificador coteja la identidad histórica, DOIs, estados, conteos y prefijos binarios de `piloto.csv` y `fuentes.csv`; también comprueba que no se agreguen PDF ni identificadores de custodia privada. Los controles negativos rechazan omisión o duplicación, sustitución de DOI o identidad, y cambios de categoría.

No se declara saturación ni cierre de fase 1.

## Actualización aditiva de recibos

El conteo `157/164` del manifiesto de este expediente corresponde al corte fijado al preparar las dos decisiones. Después se hizo una única consulta exacta para la I ya integrada W2903799494/SRC-S-0095, con resultado terminal de una obra citante. El corte de recibos es ahora `158/164`, seis pendientes; el recibo está separado en [su paquete reproducible](../recibo-w2903799494-20261225/README.md). Esta actualización no modifica el dictamen ni la selección. No se consultaron SRC-S-0193 o SRC-S-0963 porque sus capturas no incluyen W exacto; tampoco se atribuye resultado cero a otras P sin W.
