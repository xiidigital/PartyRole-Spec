# E-05 · Adenda R7/R8 de dos I parciales comparativas

Base exacta posterior a #284: `21436fa3d0fd04476c355462960cebe47a78a111`. Dos propuestas de I parciales después de revisión independiente y preflight documental. Ambas se sitúan fuera del universo histórico de 2346 sin coincidencia W/DOI/título en inventario, piloto y fuentes; identificadores incompletos limitan toda afirmación de novedad absoluta. No se reescriben las 40 P históricas de #281 ni las 22 P provisionales del recibo #284. El [cotejo histórico R8 de tres obras](matriz-R8-tres.json) conserva sus P provisionales de origen; sólo W7225742120 se propone para I por texto, las dos restantes P (HTTP 403 de ficha, no intento ni cierre de texto). No se infiere exclusión por acceso o resumen.

- **W7152552949/SRC-0229:** [ficha](../../../../02-bibliografia/SRC-0229.md), [edición textual §2.5 pp. 11–12](../../../../ref/pub/SRC-0229_cranefield-oren-2026-edicion-textual-seccion-2-5.html). La licencia CC BY 4.0 se reacreditó por ficha oficial arXiv de la única v1, no se declara impresa en PDF. Dos anclas verificables; se limita el contraste a la prosa propia que extiende la capacidad de respuesta a contextos de agentes y vincula responsabilidad prospectiva con obligación de cumplir tarea delegada. Relaciones/multiplicidades se describen como síntesis de literatura, no novedad. Figura/leyenda omitidas, sin reconstrucción ni uso como fundamento; erratas no corregidas ni extrapoladas. RQ04/06, no identidad, autoridad, mandato, asignación o ejercicio real.
- **W7225742120/SRC-0230:** [ficha](../../../../02-bibliografia/SRC-0230.md), [edición académica §§2–3](../../../../ref/pub/SRC-0230_eitan-bukchin-peles-2026-edicion-academica-secciones-2-3.html). CC BY 4.0 en ficha editorial y copia impresa; cinco anclas, Tabla 1 propia conservada en disposición textual exacta con crédito, no reconstrucción. Prueba conceptual ex ante de compatibilidad de papeles simultáneos, contextual a tarea/destinatario/decisión; condiciones no compensatorias, sin puntuación automática ni validación empírica. Perspective, sin datos empíricos nuevos ni afirmación de arbitraje; el ejemplo hipotético no se toma como actuación. RQ03/04/06, no mandato, identidad persistente, potestad jurídica ni vigencia.

[Adenda](adenda.json) preserva prefijos completos y añade dos filas al piloto y dos fuentes; 572 filas/217 fuentes, 559 definitivas y 122 I proyectadas si se integra. Histórico 2346/555/118/1791 intacto; cuatro I acumuladas fuera del universo. Recibos #284 congelados 119/120 W y 118/120 edición; tras ambas nuevas I, 119/122 y 118/122 sin nuevas consultas. Siguen ECGI sin serie propia exacta y W2056265290 con edición/DOI discordante. No nuevos cierres administrativos, ni nuevas citas.

## Verificación offline

Desde el checkout candidato con la base exacta disponible localmente:

```sh
E=registro-investigacion/replicacion/fase-1-roles/adenda-R7-R8-dos-I-20261224
python3 "$E/verificar.py" --repo . --expediente "$E" --self-test > /tmp/partyrole-r8-2i-1.json
python3 "$E/verificar.py" --repo . --expediente "$E" --self-test > /tmp/partyrole-r8-2i-2.json
cmp /tmp/partyrole-r8-2i-1.json /tmp/partyrole-r8-2i-2.json
cmp /tmp/partyrole-r8-2i-1.json "$E/resultado-verificacion.json"
```

Verifica siete anclas históricas, tres aristas R8, P documental previa #281, dos prefijos y filas/IDs exactos, siete pasajes en los derivados, Tabla 1 textual, licencia/atribución/privacidad y doce negativos. Dos ejecuciones reales del núcleo Python en memoria sobre réplicas exactas de los archivos públicos base y los candidatos dieron salida idéntica (exit 0), no se afirma ejecución literal del checkout final por entorno de sólo lectura. No se reproduce la consulta de licencia ni los recibos singleton; la condición documental proviene de las capturas oficiales e independientes ya registradas. No se publica original privado, datos de contacto, elementos gráficos ajenos, huellas privadas o índices de resumen. Revisión exacta antes de integración.
