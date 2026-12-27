# #119 · Función evidencial de los 60 artefactos primarios
Corte integrado #419, ab1cab4c319399e546dabf5b7e5d8e89a6699bb2. Adenda documental del cuarto entregable (separación de texto normativo, esquemas, contratos, implementación y conformidad). Utiliza exclusivamente los manifiestos y 60 originales ya preservados por #400 (13) y #405 (47), no añade originales, no repite una evaluación de capacidades ni ejecuta implementaciones. Cada fila registra ruta, origen, versión, commit, Git blob, SHA-256, tamaño, licencia, función principal, ancla de líneas y huella del fragmento UTF-8 sin reproducirlo. La clase es función documental predominante, no determina normatividad de cada frase; en particular un estándar API textual sigue separado de contrato protobuf. Una guía de proveedor no se convierte en norma, un manifiesto de dependencias no constituye una implementación ejecutada y una licencia no acredita capacidad.

| Clase documental | Número | Límite |
|---|---:|---|
| Texto de especificación | 8 | CloudEvents, OpenFeature, SPIFFE; normatividad/estabilidad por cláusula y edición |
| Esquema/modelo de mensajes | 2 | FGA protobuf, estructura |
| Contrato de servicio | 1 | API FGA, no comportamiento verificado |
| Descriptor de dependencia/build | 2 | FGA go.mod y Keycloak POM, declaraciones no compilación |
| Documentación/índice/README | 38 | Contexto, declaraciones del proyecto, no ejecución |
| Licencia/aviso | 9 | Derechos documentales, no conformidad |
| Total | 60 | 8 SRC; 6 familias comparadoras |

Los estados OpenFeature stable/hardening/experimental son distintos incluso dentro del mismo commit. SPIFFE standards declaran stable en un commit fijado, no release SPIRE. Las relaciones de versión se delimitan en vinculos.csv: FGA server declara una dependencia hacia la API fijada, no conformidad; SPIRE README tiene referencias dinámicas, no prueba correspondencia con revisión spec archivada; Keycloak documentación y POM comparten commit, sin artefacto ejecutado; OPA conserva solo README/LICENSE, cinco docs de licencia reservada excluidos según #405. No se abre ninguna ruta de software o bibliografía externa, no se infieren interoperabilidad, acto, mandato, facultad o comportamiento.

El verificador reconstruye el ledger desde dos manifiestos exactos, dos matrices y README #405, coteja las 60 huellas/manifiestos Git de la base, las 60 anclas y cuatro vínculos. Reproduce también las matrices sin reclasificar: #400 9C/7ND/2NA, #405 8C/10ND. Las 36 valoraciones H11 siguen ND, así como conformidad; ningún escenario nuevo. La puerta 1 continúa abierta mientras no haya composiciones/escenarios trazables y cobertura suficiente de los ámbitos pendientes; las puertas 2–3 son condicionales. No inferir necesidad de especificación, elegibilidad CNCF ni recomendación de candidatura. No modificar #29, #151, E-05, piloto, catálogo, ni marcar entregables cerrados.

Ejecutar offline: python verificar.py --base CHECKOUT_419_EXACTO (o materialización de los 65 archivos de entrada exactos: 60 fuentes + 5 documentos de control). El paquete contiene solo metadatos derivados, anclas, límites, código y hashes. No ejecutar sistemas estudiados. --generate reconstruye localmente las tablas de este expediente; no altera checkout. La tipología no reemplaza una prueba de conformidad ni acredita un juicio jurídico.
