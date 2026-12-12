# Balance del piloto del 2026-12-12

[PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Protocolo](../01-protocolo-investigacion/protocolo-investigacion.md) · [Consultas](bitacora-busquedas.csv) · [Fuentes](../02-bibliografia/fuentes.csv)

| Procedencia | Unidades registradas | Decisión | Alcance |
|---|---:|---|---|
| S-0001 a S-0003 | 3 obras semilla | 3 pasan por título, 0 excluidas, 3 esperan texto | [Piloto](piloto.csv), SRC-0001 a SRC-0003 |
| S-0004 | 2 guías | Lectura completa pendiente | SRC-0004 y SRC-0005, apoyo metodológico |
| S-0007 a S-0011 | 6 documentos principales de 5 fuentes | 5 lecturas focalizadas | SRC-0006 a SRC-0010, selección dirigida |
| S-0005, S-0006 y S-0012 a S-0015 | Cantidad desconocida | Sin respuesta de los índices | Los reintentos no añaden registros |

Las diez fuentes catalogadas tienen identificadores distintos. Los dos documentos de Popolo describen una misma edición. Las licencias y los avisos legales se excluyen del recuento documental. La búsqueda exploratoria inicial carece de exportaciones completas. Por ello no se puede calcular su tasa de exclusión ni estimar la prevalencia de las características observadas.

<a id="seguimiento-pr-02"></a>

## Reanudación

[Incidencia PR-02 · #2](https://github.com/xiidigital/PartyRole-Spec/issues/2) · [Fila del índice](../incidencias/indice.md#pr-02) · [Estado](../STATUS.md#pr-02)

El proxy rechazó la conexión a ambos índices antes de recibir resultados. Tras habilitar los dominios, repetir las consultas de [OpenAlex](https://api.openalex.org/works?search=%22social%20roles%22%20ontology&filter=to_publication_date:2026-12-12&per_page=100&cursor=*) y [Crossref](https://api.crossref.org/works?query.bibliographic=%22social%20roles%22%20ontology&filter=until-pub-date:2026-12-12&rows=100&cursor=*). Conservar el orden, la fecha UTC, el total declarado y los identificadores de la primera página. Eliminar duplicados según el protocolo y revisar los diez primeros registros distintos de OpenAlex antes de ampliar el cribado. Mantener la muestra de Crossref separada para el contraste.

El [ensayo sintético de selección](ensayo-sintetico/README.md#resultados-esperados-y-observados) contrasta las reglas con entradas ficticias contabilizadas por separado.
