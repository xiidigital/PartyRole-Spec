# Lote E-05: tres duplicados y una inclusión parcial

**Predecesor acumulado.** #468, commit `2a3a5b8c2e913d7647ddd4575d6a62590a7be15b`. Issue [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Este paquete propone cuatro disposiciones sobre identidades ya pertenecientes al universo fijo. No modifica los insumos históricos de saldo ni las adjudicaciones semánticas previas.

La reserva provisional de SRC-0454, el estado de los tres casos que permanecen P y el orden de conciliación están registrados en [#76, comentario 8207135368](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8207135368).

## Disposiciones propuestas

| Identidad | Propuesta | Destino o fuente | Evidencia y límite |
|---|---|---|---|
| W4307627311 | D de etapa 1 | W7239505276, SRC-0239 | OPENALEX-ID-09.json $.results[96] apunta a HAL hal-03830674v1, submittedVersion; OPENALEX-ID-14.json $.results[74] identifica el artículo CEUR como publishedVersion. Título, año y autores corresponden a la misma obra. Se preservan procedencias y manifestaciones; no se afirma equivalencia binaria ni se traslada licencia entre copias. |
| W2346845295 | D de etapa 1 | W7124211771, SRC-0431 | OPENALEX-ID-05.json $.results[89] registra Case/DeLoach (2014), título largo y URI KSU del resumen extendido; el cotejo de W712 y su copia de autor constan en #440/SRC-0431. No se transfiere DOI de índice. |
| W2401907043 | D de etapa 1 | W7124211771, SRC-0431 | OPENALEX-ID-05.json $.results[37] y OPENALEX-ID-12.json $.results[76] concuerdan con la obra retenida. No se transfiere DOI de índice. |
| W4281395301 | I parcial propuesta en etapa 2; etapa 1 P | SRC-0454 | Artículo de revista exacto, DOI 10.1016/j.eswa.2022.117599; copia de autora con maquetación editorial final, 15 páginas y CC BY 4.0 expresa en p. 1. SHA-256 6f34b11e0087c5b9185d2b22454443d5538cf5ae531b793d4339466961074c44. |

Los tres D enlazan directamente una identidad de registro con la fila retenida, sin alta de fuente ni inclusión nueva. En FORT, la variación de nombre Fatima/Fatme es una variante de metadatos; la edición enviada de HAL y la publicación CEUR se conservan como manifestaciones distintas. Para OBAA++, el DOI de índice no se imputa a la copia de autor.

## Alcance de la inclusión parcial de W4281395301

§2.2 p. 3 define actividad, recurso y rol, las asignaciones actividad–rol de elegibilidad, recurso–rol y rol–rol jerárquicas. §2.3 p. 4 distingue el modelo organizacional de los eventos que registran ejecuciones. §2.4 p. 5 y §3.3 p. 7 describen la asignación de recursos a actividades y su planificación. La salida recurso–actividad no es una membresía de rol; el rol aparece como condición de elegibilidad. Table 5 fija upperBound(350), pero Figure 4 reporta makespan 496; esta inconsistencia impide usar el ejemplo para una afirmación de reproducibilidad numérica.

La lectura no establece identidad persistente de la asignación, continuidad tras rectificación o reingreso, autoridad jurídica, mandato ni acto. La propuesta es comparativa y acotada al contenido de la fuente. El original íntegro se conserva sin modificar bajo CC BY 4.0 y con atribución en SRC-0454.md.

## Casos que siguen P

- W7170086280: permanece P. La solicitud a la ruta editorial exacta de SAGE devolvió 403; una ruta institucional anterior ya constaba como 403. No se reintentó.
- W2217881103: permanece P. La URL exacta del resumen AAMAS devolvió 503 en solicitudes únicas realizadas en paralelo; no se hizo una nueva solicitud después de conocer el fallo.
- W4391957742: permanece P. La URL exacta del PDF RICI devolvió 403. OpenAlex conserva un rótulo cc-by, que no sustituye la inspección del ejemplar; el PDF y la licencia literal no se verificaron en este entorno. El resumen y la propuesta anterior de E2 no se convierten en decisión sin el texto identificable.

## Estado y proyección

Nada de este paquete está integrado. El predecesor acumulado #468 proyecta 816 decisiones (284 I, 492 E1, 30 E2 y 10 D), 1.530 pendientes (1.519 P y 11 A), 315 I globales, 899 filas de piloto y 434 fuentes. Después de este delta #469, la proyección de la cadena es 820 decisiones (285 I, 492 E1, 30 E2 y 13 D), 1.526 pendientes (1.515 P y 11 A), 316 I globales, 903 filas de piloto y 435 fuentes. Son proyecciones, no integración; el verificador ancla al predecesor exacto y valida solo las cuatro filas y una fuente nuevas.

## Reproducción

Desde la raíz del repositorio en la base indicada, con el original CC BY 4.0 de este paquete:

~~~sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-lote-dictamenes-20261230/verificar.py --repo . --pruebas
~~~

El verificador usa solo biblioteca estándar, archivos locales y objetos Git de la base indicada. Comprueba append-only del piloto, catálogo, bibliografía, seguimiento e índice; preservación exacta de saldo/semántica/raw; destinos D; identidad y huella del PDF; y cinco negativos. No consulta la red.

La salida conservada en `verificacion.json` corresponde a dos ejecuciones consecutivas byte a byte idénticas; su SHA-256 se registra en `manifest.json` y en la salida exacta de `verificacion.json`. Ambas registran 903 filas de piloto, 435 fuentes y los cinco negativos rechazados.

## Artefactos

- adenda-piloto.csv: cuatro filas propuestas.
- adenda-fuentes.csv: una ficha nueva, SRC-0454.
- resultado.json: resultado previsto sin atribuir integración.
- manifest.json: base, rutas, fuentes, blobs y SHA de insumos.
- verificacion.json: salida exacta del verificador.
- verificar.py: verificación y controles negativos.
- SHA256SUMS: huellas de los archivos del expediente y del original redistribuible.
