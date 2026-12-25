# Resolución bibliográfica dirigida de diez referencias salientes

Base exacta: `70e2433fe151035ccb880a4fec028c3eb882cd8d` (#290 integrado).
La ronda de diez GET sólo cumple gestión bibliográfica de referencias impresas previamente registradas. No abre textos, no sigue citas de las nuevas referencias ni cambia corpus, universo, piloto o fuentes maestras. Una gestión editorial dirigida posterior se registra por separado.

- 10 GET únicos a Crossref por DOI, sin clave ni consulta temática; nueve HTTP 200 con DOI e identidad bibliográfica congruentes, un HTTP 429 sin contenido (Calhau et al.). No se reintenta ni alterna proveedor para ese 429.
- Los diez registros permanecen sin adjudicar. P describe una referencia reservada por insuficiencia de evidencia textual, no diez altas en el piloto. Delta de corpus/universo, decisiones I/E, W, SRC y semillas: cero.
- Ferber/Gutknecht: Crossref no declara fecha publicada ni emitida; 1998 procede de la cita y del DOI/catálogo, no constituye una fecha confirmada por Crossref. Chopra/Singh: forma corta de título sin subtítulo, coincidencia por DOI, autoría, año, congreso y páginas. Hübner y Esteva: volumen LNCS no declarado por Crossref. Las fechas dentro de un DOI no se equiparan a publicación.
- Indicios de posible acceso legítimo posterior: Shoham/Tennenholtz, declaración VOR CC BY-NC-ND 4.0; Grosz/Kraus, licencia de usuario Elsevier VOR. Ninguna declaración confirma disponibilidad efectiva ni verificación de la manifestación/licencia; las demás no acreditan acceso abierto. La ronda Crossref no abre ningún editor o PDF ni se resuelve por proveedor alternativo. Posteriormente se hizo una sola apertura editorial exacta de rank 10, descrita abajo.
- Las huellas verificadas y el antecedente exacto se registran en el libro de evidencia. El cuerpo original, encabezados y datos no necesarios permanecen en custodia privada, fuera de este paquete. No se publican abstracts íntegros.
- Se cotejaron los blobs de los inventarios presentes en el commit de base y se recalcularon los SHA-256 y longitud de los diez recibos privados. El verificador distribuido valida el contrato del derivado sin consultar red ni necesitar los recibos privados.

Archivos:

- `resolucion-10doi.json`: una fila por DOI/ranking; cita impresa, pregunta conceptual, resolución y límites.
- `libro-evidencia.json`: recibos factuales y anclas del inventario #290.
- `verificar.py`: comprobación reproducible sin dependencias externas, incluye diez mutaciones negativas.
- `resultado-verificacion.json`: resultado de ejecutar `python verificar.py` desde esta carpeta.

No es evidencia conceptual de inclusión/exclusión ni de texto íntegro; tampoco prueba saturación.

## Gestión editorial posterior independiente

La declaración VOR de rank 10 motivó una primera apertura de la ruta primaria exacta registrada por Crossref. HTTP 403, HTML de 195 bytes; no se obtuvo PDF ni texto íntegro, ni comprobó licencia en la manifestación. Cierre administrativo de esa ruta exacta, no exclusión científica; no reintentar ni usar alternativas. Rank 8 quedó diferida sin apertura por el 403 de otra obra del mismo proveedor: no se observó denegación propia ni se debe contabilizar otra consulta.

Esta gestión suma una sola petición editorial, separada de las diez peticiones de metadatos (9 HTTP 200, 1 HTTP 429 intactos). No cambia ninguna P, fuente o universo. No se publican el cuerpo HTML ni encabezados originales; se conserva únicamente huella, ruta, estado, tamaño y tipo.

- `gestion-editorial-rank10.json`: registro factual saneado y diferimiento de rank 8.
- `verificar-gestion-editorial.py`: comprobación local separada, valida el contrato de metadatos además del anexo.
- `resultado-verificacion-editorial.json`: resultado de ejecutar `python verificar-gestion-editorial.py` (ocho mutaciones rechazadas).
