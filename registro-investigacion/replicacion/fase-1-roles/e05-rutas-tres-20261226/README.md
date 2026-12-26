# Tres gestiones dirigidas de ruta primaria y sus límites

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Corte de los objetos versionados: `1bc0efa80c7d75725ad5e12da762ad0cfe541acf`. El ledger de metadatos archivado registra HTTP 200 de OpenAlex en cada caso; no es un acceso al texto. Se realizó una sola apertura ulterior de cada ruta primaria identificada el 26 de diciembre de 2026. No se repitieron, descargaron ni conservaron binarios. El resultado explícito de una ruta no se generaliza a indisponibilidad universal de una obra.

| Identidad | Referencia | Resultado de gestión y límite |
|---|---|---|
| SRC-007 / W1997077913 | Mark A. Seabright y Lance B. Kurke (1997), *Organizational Ontology and The Moral Status of the Corporation*, Business Ethics Quarterly 7(4), 91–108. [DOI de la página primaria](https://doi.org/10.2307/3857210). | Página de Cambridge cotejada: coinciden autoría, edición y paginación; acceso al resumen, texto íntegro restringido. El resumen trata la identidad de organizaciones y el vínculo con sus miembros, con una tesis de agencia moral colectiva. No acredita modelo formal de asignación ni ejercicio. DOI archivado en OpenAlex 10.5840/10.2307/3857210 difiere del DOI primario. No fusionar claves ni reescribir el histórico. |
| W1579334756 | Monireh Abdoos, Nasser Mozayani y Ana L. C. Bazzan (2015), *Towards reinforcement learning for holonic multi-agent systems*. [DOI](https://doi.org/10.3233/IDA-150714). | La apertura única no dejó respuesta auditable; no se presume código HTTP ni fallo del editor. El resumen archivado sugiere organización holónica, pero no permite verificar asignaciones ni relaciones de pertenencia. |
| SRC-S-0685 / W1964501100 | Nicholas P. White (1986), *Identity, Modal Individuation, and Matter in Aristotle*. [DOI](https://doi.org/10.1111/j.1475-4975.1986.tb00510.x). | La apertura única no dejó respuesta auditable; no se presume código HTTP ni fallo del editor. El registro previo carece de resumen asignable; pertinencia formal sin acreditar. |

Las tres gestiones se cierran por la evidencia disponible del intento concreto y las identidades conservan P. No se les asigna decisión de etapa 2 ni se afirma saturación. El [puente de metadatos de #361](../e05-ajeno-840-20261226/puentes-tuple-exacta.csv) registra la discrepancia DOI de SRC-007 (fila 4). Los localizadores del [registro de adjudicación](../campana-metadata-e05-pd-1969-local-20261223/adjudicacion-lotes-L01-L05-detallada.csv) y del [ledger](../campana-metadata-e05-pd-1969-local-20261223/response-ledger.csv) son las filas 470, 378 y 134. No se reabre ninguna ruta; la reproducción se limita al cotejo local de metadatos, identificadores y estados.

## Reproducción local

El manifiesto de anclas fija los cuatro blobs y sus huellas. En una copia del corte versionado, ejecutar:

    python verificar.py --snapshot-dir RUTA_SNAPSHOT
    sha256sum -c SHA256SUMS

El verificador comprueba coincidencias exactas, discrepancia de DOI, P y resultado del ledger de metadatos. No intenta repetir ni comprobar por red las tres aperturas.
