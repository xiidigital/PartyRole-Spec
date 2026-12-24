# Segunda lectura focalizada E-05 · 24 de diciembre de 2026

[#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8043462777). Base exacta: `cb759df86ea12f172f0e5a98a613a3cdf401182c`, árbol `7a294d4fcd0f62fab929f80b03b3ddef1421fe7a`; piloto `3a7ad77ecd838da95968882bbf6f720ede76823f`.

## Corte y resultado

La campaña archivada de 1.708 identidades contiene cribado semántico previo, no se repite. De 1.050 P con resumen exacto asignable y sin decisión definitiva, 691 coincidieron con cortes dedicados previos por claves exactas. Se conservaron 183 de las otras 359 P por mecanismo plausible y se realizó una segunda lectura focalizada de las restantes 176. El [método de conciliación](metodo-corte.md) distingue el alcance, solapes, los 183 no reabiertos y los diez JSON originales.

| Cohorte | Identidades | E1 propuestas | P conservadas |
|---|---:|---:|---:|
| Aplicaciones con roles | 72 | 0 | 72 |
| Objeto identificado/duda | 52 | 1 | 51 |
| Objeto/mecanismo no resuelto | 52 | 3 | 49 |
| Total | 176 | 4 | 172 |

Los [dictámenes](dictamenes-176.csv) identifican objeto y razón individual, ID, DOI, lote, fila física del CSV, índice/ordinal del JSON y huellas. La E1 se propone exclusivamente por objeto y contribución explícitos, no por falta de acceso, título, palabra o disciplina. Ninguna P se convierte en E2 o I por el resumen. Las actas o compilaciones no se excluyen automáticamente. Los 183 mecanismos plausibles no se reevalúan en este pase.

```mermaid
flowchart LR
  A["1050 P con resumen exacto"] --> B["691 en cortes previos"]
  A --> C["359 fuera de cortes dedicados"]
  C --> D["183 mecanismos plausibles: conservar P"]
  C --> E["176: segunda lectura focalizada"]
  E --> F["4 propuestas E1"]
  E --> G["172 P conservadas"]
```

## Reproducción sin red

Desde la carpeta del paquete, con la ruta a un checkout de la rama candidata (piloto con adenda y blobs de evidencia base exactos):

```sh
sha256sum -c SHA256SUMS
python verificar.py --repo /ruta/al/repositorio --negativos
python verificar_adenda.py /ruta/al/repositorio/registro-investigacion/piloto.csv --negativos
```

Dos corridas idénticas validaron los SHA-256 de los diez JSON completos y reconstruyeron 176/176 resúmenes. Los cinco controles negativos rechazaron duplicado, huella errónea, ID incorrecto, ordinal incorrecto e intercambio E1/P manteniendo el conteo. El verificador asegura pertenencia de cada fila al corpus archivado, estado histórico P, identidad/DOI/localizador/huella y ausencia de identidad/DOI reintroducida del piloto; no reproduce la valoración semántica humana ni demuestra por sí solo la parada.

[Resultado](resultado-verificacion.json) · [Adenda propuesta de cuatro filas](adenda-piloto-propuesta.csv) · [Comprobación histórica de impacto](resultado-adenda-propuesta.json) · [Verificación de la rama candidata](resultado-adenda-verificacion.json).

El titular autorizó explícitamente el 24 de diciembre de 2026 publicar e integrar si pasa revisión (coordinación [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8043742014)). Esta rama incorpora exclusivamente las cuatro E1 de la adenda, preservando byte por byte el prefijo completo de 517 filas. El piloto candidato contiene 521 filas: 83 I, 415 E1, 7 E2, 3 D, 13 A; 508 decisiones definitivas / 2.346 identidades trazadas y 1.838 sin dictamen definitivo. La base main fijada contiene 504 definitivas; la integración sigue condicionada a revisión. Las 172 P de este corte no añaden filas al piloto. El verificador separa el prefijo histórico fijado por blob de los cuatro registros aditivos exactos y rechaza la alteración del prefijo, una E1 alterada, una quinta fila y ausencia de adenda. No cambia E-05 ni acredita fase 1 cerrada.

No se realizaron nuevas consultas, adquisición de textos ni Scopus. No incorpora PDF ni reproduce el resumen fuente en la matriz.
