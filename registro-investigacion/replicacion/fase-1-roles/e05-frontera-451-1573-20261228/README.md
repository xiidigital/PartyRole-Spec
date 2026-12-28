# E-05 · Frontera de #451: 1.573 contrapartes y dos inclusiones externas

Base integrada [#451](https://github.com/xiidigital/PartyRole-Spec/pull/451), `df77eba01871808b9c13bf47de0ac020d885a45e`. El lote parte únicamente de las contrapartes de las citas propias de W2799899844, no amplía las consultas temáticas ni la cohorte fija.

## Delimitación y cribado titular

- 1.632 contrapartes distintas. Frente a 24.219 pares/20.519 extremos documentados en el subconjunto histórico de #439/#441/#444/#446/#449, 59 ya constaban como extremos.
- Exclusión conservadora adicional de identificadores W que aparecen literalmente en doce insumos fijados por blob, incluidos cohortes/maestros, adjudicación semántica y seguimiento antiguos, las colas de #410/#411, las 105/12 identidades de #424 y las 1.190 de #442. Las 3.958 W de esos insumos no dejan otra coincidencia fuera del histórico. Esto excluye las colas previamente retenidas o bloqueadas; no se reintenta ni se reconstruye contenido de reservas.
- 1.573 semillas exactas restantes, todas externas a la cohorte fija por el cruce. Consulta dirigida mínima de metadatos a OpenAlex, 28-12-2026 UTC, 16 lotes de hasta 100 W, 1.572 devueltas, una no devuelta. Consumo de cuota gratuita 0,0016 USD; sin reintentos, abstracts, datos de autor, ni nuevas consultas temáticas.

La criba titular es **provisional, no E-05 ni juicio de acceso**:

| Resultado | Claves |
|---|---:|
| Directa titular explícita de identidad, acto institucional u organización formal | 4 |
| Posible titular, mecanismo incierto | 979 |
| Ajena provisional, sin señal suficiente en título | 406 |
| Reserva de alcance (no se abre) | 151 |
| Reserva de identidad/título | 32 |
| No devuelta | 1 |
| **Total** | **1.573** |

[semillas.txt](semillas.txt), [insumos-exclusion.json](insumos-exclusion.json), [criba-titular.csv](criba-titular.csv), [prioridades directas](prioridades-directas.csv) y [recibos mínimos](recibos-minimos.jsonl). Se conservan los W, clasificación y huella del título, y los títulos de las cuatro prioridades directas; no se replican masivamente títulos o campos de reserva. El ZIP de captura exacta y las proyecciones mínimas recibidas se conservan en custodia del investigador, con sus hashes y sin credenciales; se requiere esa captura privada para reconstruir íntegramente el clasificador. No se presenta esta criba como prueba de pertinencia sustantiva o ronda completa sin nuevas elegibles.

## Resultado de cuatro prioridades directas

### W4308856034 · I parcial externa, comparativa

Abdelghani Boudjidj y Mohammed El Habib Souidi (2022), *A Formal Composition of Multi-Agent Organization based on Category Theory*, CS & IT 12(19), pp.93–110. [PDF de editorial](https://csitcp.org/paper/12/1219csit09.pdf), HTTP200, 18 pp, 780.010 bytes SHA-256 `9b670a52d5345ee28e44fd371054f5f9d32b4b5c3fa22470d3744a7f02da55eb`, DOI 10.5121/csit.2022.121909 impreso. Copyright AIRCC, aviso CC BY sin versión explícita en el ejemplar; se preserva íntegro y no se redistribuye hasta delimitar la licencia exacta.

Dos lecturas concordantes de §§3.1.1–3.1.6, PDF pp.4–13, y §§4/4.1 pp.13–16: separa agente, grupo (AGR), rol, tarea y habilidad (YAMAM), y condiciona ocupación funcional a habilidades requeridas por las tareas. La composición categórica de los modelos no es por sí sola una regla de asignación. **I parcial externa** RQ-03/04/05: comparador formal, atribuir AGR/YAMAM a sus antecedentes, no afirmar invención autónoma de ambos, identidad persistente de adscripción, mandato o autoridad jurídica ni ejercicio real.

### W7221748380 · I parcial externa, comparativa

Ahammod Munim Ramil et al. (2026), *Who is the ‘I’ in AI? Establishing Decentralized Identity and Accountability for Autonomous Agents*. [arXiv 2610.17126v1](https://arxiv.org/abs/2610.17126v1), 12-10-2026, DOI DataCite 10.48550/arxiv.2610.17126. [PDF v1](https://arxiv.org/pdf/2610.17126v1), HTTP200, 17 pp, 2.114.827 B SHA-256 `fa6ccbec812392992a18df80298c4dcd1da7e0d81560373d53173d78fdc5883e`. La ficha enlaza licencia no exclusiva de distribución a arXiv, no autorización a terceros; se mantiene en custodia privada, no se publica el PDF.

Dos lecturas concordantes: defs.1–4, PDF pp.4–6, distingue dominios/entidades humanas y de IA, atributos y unicidad situada de identificador; def.14 p.9 representa propiedad/delegación con permisos e intervalos; def.17 p.11 condiciona autorización a vigencia y no revocación. **I parcial externa** RQ-03/04/05: formalización específica de identidad/delegación para agentes IA, no ontología general de partes/roles, persistencia de instancia, autoridad jurídica ni responsabilidad o ejercicio realmente acreditados. No se reproducen algoritmos ni procedimientos.

### Dos prioridades P conservadas

- W2114352548, DOI 10.1145/545056.545092, *An analysis of agent speech acts as institutional actions*. [Aisberg](https://aisberg.unibg.it/handle/10446/186149) identifica postprint pero acceso solo de gestores; [Polimi](https://re.public.polimi.it/handle/11311/255248) no tiene archivo asociado. No se descarga material restringido ni se afirma aporte formal a partir de ficha. **P** externa, sin nueva ruta disponible.
- W7117717912, DOI 10.1016/j.is.2025.102669, *Applying organizational mining to discover agent systems from event data*. [DiVA](https://www.diva-portal.org/smash/get/diva2%3A2033801/FULLTEXT01.pdf) ruta institucional nueva, único intento HTTP403, 0 B, no reintentar. Ficha/lectura indexada contextualiza minería organizativa, sin binario apropiado/huella. **P** externa, sin adjudicación.

## Efecto condicionado y reproducción

Dos I externas (SRC-0441/0442), no se incorporan al denominador fijo: **815/2.346 definitivas, 1.531 P/A** intactas. Si se integra: 313 I globales (283 fijas, 30 externas), 897 filas piloto, 425 fuentes, 294/313 recibos y 295/313 listas hasta capturas propias nuevas. No se modifica maestro de aristas, protocolo o criterios de cierre; Fase 1 abierta.

Verificación pública sin red (reconstruye semillas y exclusión, censo, recibos y las dos altas; no recupera títulos de reserva):

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-frontera-451-1573-20261228/verificar.py --repo . --candidate-dir .
```

Para el investigador con la captura íntegra conservada, añadir `--privado DIRECTORIO_CAPTURA` al mismo comando; verifica la huella de toda la proyección privada y reconstruye la criba en directorio temporal nuevo, comparando archivos exactos. `criba.py` exige salida nueva. `captura.py --verificar-plan` es reproducción sin red; no reutilizar para repetir el historial. No se certifica saturación, elegibilidad global ni disponibilidad universal.
