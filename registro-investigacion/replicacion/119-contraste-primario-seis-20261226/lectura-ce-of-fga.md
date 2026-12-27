# Lectura documental corregida: CloudEvents, OpenFeature y OpenFGA

Corte de consulta original 26 diciembre 2026 CDMX; revisión P1 de procedencia. Véase el [README de conjunto](README.md), [fuentes con copias](fuentes-primarias.csv), [manifiesto](manifest-copias-aptas.csv) y [matriz](matriz-documental.csv). No se atribuye actualidad de la designación latest a partir de páginas de releases no archivadas.

## SRC-0393
CloudEvents v1.0.2: las secciones y localizadores de cloudevents/spec.md se cotejan en la copia exacta fijada por commit. Evento y contexto, source/id, subject, tiempo opcional y extensiones expresan información de la ocurrencia, no necesariamente identidad persistente ni ejercicio de una asignación. Permiso de acceso, autoridad y responsabilidad no se infieren del formato. La licencia Apache-2.0 se conserva junto al original.

## SRC-0394
OpenFeature v0.9.0: tres secciones exactas. Targeting key opcional y contexto tipado permiten evaluación; la regla de combinación especifica precedencias, no prueba preservación de atributos previos o vigencia de asignación. La evaluación de bandera es distinta de un motor de acceso. Tracking está en nivel experimental y la copia especifica el caso sin soporte de proveedor; no acredita uso efectivo o ejecución de acto. La licencia Apache-2.0 corresponde a la edición consultada.

## SRC-0395 y SRC-0396
El go.mod de OpenFGA v1.23.1 fija la dependencia API/proto a f153694bfc20 en L33. Las tres definiciones proto custodiadas son el contrato examinado: objeto/usuario con tipo e ID, relación/tupla, condición y contexto, resultado allowed en Check, cambios documentales. No se atribuye runtime ni semántica de rol institucional, mandato o ejercicio. OpenFGA server y API tienen cada uno su LICENSE exacto; el API mantiene además NOTICE.txt original, Copyright 2022 Okta, Inc.

Las cuatro guías FGA vivas que se consultaron históricamente y los tres registros web de release/índice sin captura original se conservan como [observaciones no copiadas](observaciones-ce-of-fga-no-copiadas.csv); no se volvieron a consultar ni se reconstruyeron. Se retiró su uso como sustento reproducible. En particular, no se atribuye efimeridad, precedencia, rol directo/permiso derivado o fuente de verdad de esas guías al contrato fijado. Asignación/rol FGA queda ND. El complemento OPA/SPIRE/Keycloak está en [su matriz revisada ND](matriz-opa-spiffe-keycloak.md); no se transfieren capacidades desde guías no custodiadas.

**9 C documentales acotados, 7 ND, 2 NA, 0 L; H-11 ND todas las filas. Cero escenarios, ejecuciones, implementación o candidatura.**
