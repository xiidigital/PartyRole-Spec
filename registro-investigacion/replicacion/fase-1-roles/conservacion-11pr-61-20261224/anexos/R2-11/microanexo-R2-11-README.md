# Microanexo R2 · once registros históricos · 24 de diciembre de 2026

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76) y antecedentes [#194](https://github.com/xiidigital/PartyRole-Spec/pull/194), [#196](https://github.com/xiidigital/PartyRole-Spec/pull/196), [#200](https://github.com/xiidigital/PartyRole-Spec/pull/200). Responsable: César Benjamín. Base de cruce: main `45848885118c9fdc60ef25aca403d022a635e02e`.

[Microanexo de procedencia y revisión](microanexo-R2-11-20261224.json). Once identidades ya registradas en R2, ancladas a la semilla SRC-0001/W2038429440 y sus respectivos ordinales/página/posición, cinco CSV canónicos en #184 y las anotaciones de las tres ramas históricas con commit, archivo y blob Git fijado. No reescribe los CSV históricos ni agrega dictámenes al piloto.

## Resultado de revisión

- Seis singleton públicos exactos por W, sin clave: HTTP 200, coincidencia de identidad W/DOI/título/año, dos índices de resumen presentes y cuatro nulos. Los índices ausentes no refutan el resumen editorial histórico. Dos fichas primarias (236 y 284) ya contrastadas en la ronda exacta dieron HTTP 200; no acreditan licencia de texto completo ni se descargó el cuerpo. No se reabrieron las cuatro fichas Springer ya consultadas. El índice de 92 informa un depósito green no seguido; no se infiere permiso, equivalencia de edición ni texto verificado.
- Cinco juicios E1 históricos se examinaron exclusivamente mediante anotaciones previamente archivadas: dos propuestas de revisión (50 y 58, P de etapa 1) y tres estados fuente de etapa 1 (93, 256 y 369). No se ratifica E1 sin evidencia positiva suficiente para descartar una contribución de rol, identidad, actor o vínculo. Se preservan intactas las cinco anotaciones históricas y los estados de origen. La recomendación actual **P no adjudicada** no constituye nuevo dictamen formal ni una corrección retroactiva.
- Once P no adjudicadas recomendadas; cero nuevas I/E1, cero descargas o intentos de texto completo y cero nuevos cierres administrativos. Tres DOI ausentes en las fuentes históricas permanecen ausentes. No se buscó una nueva W ni otra manifestación, no se hizo consulta de citas ni temática.

## Identidades, alcance del universo y prueba

Las once identidades no coinciden en el inventario histórico de 1969, el prefijo histórico de 377, el piloto (570 filas en el corte) ni las fuentes (215 filas en el corte), por normalización de W/DOI y título exacto como control de coincidencia, sin declarar inexistencia de alias ni equivalencia por título. Forman parte del rastreo histórico R2, no del universo congelado 2.346 según las claves comprobadas; no se restan de las 1.791 pendientes ni se amplían automáticamente los denominadores.

En una copia exacta del corte fijado, con Python 3 y sin red:

```sh
python3 verificar_microanexo_R2_11.py --raiz /ruta/al/checkout-exacto-4584888 --matriz microanexo-R2-11-20261224.json
```

La comprobación coteja los cinco blobs CSV fuente, los 11 ordinales, W/DOI/título/año, semilla, página/posición, etapa de origen, estados de revisión, recuentos y las cuatro anclas del universo y piloto. Dos ejecuciones literales produjeron una [salida idéntica](resultado-microanexo-R2-11.json). Cinco [controles negativos](controles-negativos-microanexo-R2-11.json) comprobaron rechazo de W mutada, DOI inventado, E1 histórica sobrescrita, P convertida en decisión y cierre sin texto. El verificador no recupera publicaciones ni valida el contenido primario de un texto no obtenido; usa sólo el registro conservado. La matriz contiene paráfrasis y localizadores, no copias de publicaciones ni resúmenes textuales.

## Pendientes

Microanexo de conciliación documental parcial, no instrumento de adjudicación. Los P1 de conservación de #194/#196/#200, los demás ordinales y el saldo general permanecen pendientes; no permite cerrar esos PR ni sustituye sus paquetes de anotaciones, copias o verificadores. No se reintentan rutas fallidas ni fuentes sin permiso acreditado. No se modifica piloto.csv, fuentes.csv ni la clasificación histórica de R2. No se acredita saturación ni una ronda sin nuevas elegibles.
