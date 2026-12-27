# E-05 · Asignación, alcance funcional y relación reificada

[Cohorte R6 · #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Sobre el saldo histórico de #404 y el catálogo ampliado en [#405](https://github.com/xiidigital/PartyRole-Spec/pull/405), tres claves P pasan a I parcial de etapa 2. Los dos lectores coincidieron en los límites siguientes tras examinar las mismas ediciones. Las páginas son posiciones del PDF.

## Evidencia e interpretación

- **SRC-0402 · Catarci y cols.** El §2 (pp. 4–5) sitúa el caso. Al final del §3 (p. 9), TESTMED asigna actividades a médicos o personal disponible y sigue el estado del recorrido. El §4 presenta la arquitectura (fig. 7, p. 9) y el registro de eventos del caso (p. 10). Para RQ-03, RQ-04 y RQ-06 cabe distinguir una asignación situada de la evidencia de ejecución. La asignación por sí sola no acredita ejercicio ni facultad. No se evalúa la indicación clínica.
- **SRC-0403 · Chen y cols.** SwarmL distingue el nodo de la subred funcional (defs. 1 y 2, p. 8). Los roles delimitan conjuntos de nodos según el contexto (pp. 9 y 11). La def. 5 (p. 12) sitúa la variable respecto del conjunto y la def. 6 y fig. 8 (pp. 13–14) precisan el alcance. Para RQ-03 y RQ-04 se compara la pertenencia funcional sin atribuir identidad jurídica, facultad ni acto.
- **SRC-0404 · Svátek, Haniková y Zamazal.** En el §4 (p. 5), el campo temporal *from* de *Ownership info* expresa parte de una relación reificada entre agente y vehículo con periodo y matrícula (Part+). Chain+ interpone un objeto anónimo. Su aportación es la clasificación de propiedades de datos OWL. Para RQ-03 y RQ-04 permite distinguir componente y cadena sin deducir mandato ni vigencia institucional. La p. 1 identifica EKAW 2024 y los derechos de ese año. El índice fecha el registro el 24 de mayo de 2025.

Los autores conservan los derechos de las tres ediciones. Se preservan íntegras con [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) impresa en las páginas 24, 1 y 1, respectivamente. [Atribución, títulos, enlaces originales, fecha y huellas](evidencias.json). Acceso el 26 de diciembre de 2026 en México, 27 en UTC.

**W3155661433 sigue P.** La discrepancia de alcance requiere revisión. El original permanece en custodia privada, sin alta ni exclusión.

## Balance y trazabilidad

El [piloto](../../piloto.csv) pasa de 859 a 862 filas y de 279 a 282 I. De las 1.653 claves del saldo fijo, 98 tenían decisión definitiva y ahora la tienen 101. Resultan 794/2.346 frente a 791 y quedan 1.552 frente a 1.555. El [catálogo](../../../02-bibliografia/fuentes.csv) pasa de 384 a 387. SRC-0398–0401 quedan fuera del balance E-05.

[Seis gestiones de acceso](gestiones-ruta.csv) documentan cuatro HTTP 403 y dos HTTP 418. W3195626893 es un antecedente sin reintento. Las siete claves siguen P. Los datos de gestión se conservan según los registros recibidos, sin reproducir cuerpos de error. Los dos 403 prioritarios solo tienen huella de recibo.

Las [tres W](recibos-pendientes.csv) carecen de recibos propios nuevos. Los objetos archivados no incluyen el campo de referencias. No se infieren listas vacías ni se transfieren citas. Con los numeradores de [#404](../fase-1-roles/e05-salientes-231w-20261227/README.md) quedan 262/282 recibos entrantes y 263/282 listas salientes. El censo histórico 178/198 permanece intacto. Fase 1 abierta, sin saturación demostrada.

## Comprobación sin red

Desde la raíz, con Python 3.9 o posterior y pdftotext de Poppler, ejecutar `python3 registro-investigacion/replicacion/e05-tres-i-ccby-20261227/verificar.py`. Se cotejan los prefijos y las adendas exactas de este corte, los diez insumos históricos, las páginas, las licencias y las anclas textuales. La comprobación documental no sustituye la interpretación de los pasajes.
