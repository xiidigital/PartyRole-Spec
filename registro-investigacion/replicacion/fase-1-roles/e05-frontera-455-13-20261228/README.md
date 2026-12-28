# E-05 · Frontera de 13 contrapartes de #455 y cuatro gestiones

Base [#455](https://github.com/xiidigital/PartyRole-Spec/pull/455) integrada en `784ec6bf23e2941f84567767accf0e4176d10bb3`. De las 21 contrapartes de W4407248674, ocho eran extremos del subconjunto histórico de 25.887 pares; ninguna coincidencia adicional con las listas de exclusiones explícitas y 1.573 semillas de #452 fuera de esos extremos. Restan exactamente 13 inéditas **respecto de este subconjunto**. Se consultaron sus metadatos mínimos en OpenAlex una sola vez, consulta con cuota gratuita (0,0001 USD), HTTP 200 terminal 13/13; sin abstracts ni nueva búsqueda temática.

La [criba](criba-13.csv) retiene tres reservas de alcance sin títulos ni DOI publicados, dos referencias normativas a RFC (no I académica por título), dos prioridades y seis sin prioridad directa. Se conserva el título únicamente de las dos prioridades y los dos RFC. Ni la ausencia de una señal por título ni una reserva es motivo de exclusión definitiva.

Las dos prioridades se cotejaron y conservan P: W7127054417, continuación potencial del modelo de accountability de W440 pero sin texto exacto accesible; W2153426584, copia de autor de EDOC 2003 recuperada y leída, mecanismo de conversación entre partes y posiciones de interacción sin una regla general de adscripción, identidad de parte o autoridad. Se conserva en privado la manifestación autoral (sin equivalencia de VOR ni licencia de redistribución acreditadas). Se añaden dos gestiones pendientes de #454 (W7161736011 y W7164866138), ambas P. [Registro de las cuatro gestiones](resultados-4.csv). No reintentar bloqueos. De las 27 señales titulares secundarias de #454 restan ocho sin gestión formal; no son exclusiones ni pendientes adicionales de la cohorte fija.

No cambio en piloto, catálogo, aristas, decisiones fijas (815/2.346, 1.531 P/A), I globales (314), ni recibos/listas (297/314 y 298/314). No se acredita saturación ni cobertura exhaustiva.

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-frontera-455-13-20261228/verificar.py --repo .
```

Comprueba los blobs del histórico, semillas exactas, clasificación, reserva y recibo mínimo. La reproducción ampliada del título y hash de la proyección requiere la captura privada conservada, opción `--privado`; no se publican los títulos de reserva. `captura.py --verificar-plan` no consulta red. No repetir este lote.
