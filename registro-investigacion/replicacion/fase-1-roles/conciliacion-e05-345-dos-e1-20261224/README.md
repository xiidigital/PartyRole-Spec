# Conciliación archivada E-05: 345 identidades, dos E1

Corte 24 diciembre 2026. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [reclamo #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8046952801) y [avance #131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8046955079).

Tras #272 integrado en `ab3714c879910771be4d94ebf095bf575b6555ca`, se concilian dos bloques disjuntos de 218 y 127 P históricos con resúmenes archivados asignables. Revisión conservadora E-05: dos E1 de objeto delimitado, W2997863742 (prototipo GUI de síntesis/evaluación de decisiones de software) y W4288716088 (investigación conceptual/metodológica del desarrollo cognitivo y paradigmas de aprendizaje). 343 registros permanecen P sin nuevas filas; no se confunde duda con exclusión. Candidato de dos E1 etapa1: 557 filas (109 I, 421 E1, 11 E2, 3 D, 13 A), 544 decisiones definitivas de 2.346 identidades y 1.802 pendientes. Preserva las 555 filas anteriores byte por byte y fuentes existentes, incluidas las cuatro E1 y 247 P de #272. Cotejo archivado de 345 resúmenes con identidad, localizadores y SHA exactos; tres variantes de título ancladas en P, sin inferir identidad por título. No se añaden fuentes, citas, PDF ni nuevas consultas; no se excluye por dominio, ausencia de vocabulario o acceso fallido, ni se declara cierre de fase 1. Revisión exacta e integración serial pendientes.

Bloque 218: 1 E1/217 P, bloque 127: 1 E1/126 P. W7128395248, W7148801524, W7239508244 y W3184636072 permanecen P tras nueva revisión, además de las cuatro discrepancias independientes previas de 127. Las E1 de #272 se verifican contra la lista de cuatro IDs confirmada y las seis revocadas se conservan P/ausentes. Base piloto `23f7a1925b04e30df543c8b7bd8cabab28bc4769`, candidato `93e768816e1ce9537588b252c8760bf9b291aaaa`; fuentes intactas `a7d437fb6eea61fd208430f379870b5f0ee1aa1e`.

## Registro y reproducción

- [Adenda 218](adenda-218.csv), [dictamen 218](dictamen-revision-218.md); matrices 218 1–6 (40+40+40+40+40+18).
- [Adenda 127](adenda-127.csv), [dictamen 127](dictamen-revision-127.md); matrices 127 1–4 (32+32+32+31).
- [Lista previa](lista-previa-251-ratificada.txt), [verificador](verificar.py), [resultado](resultado-verificacion.json), [negativos](pruebas-negativas.json), [manifiesto](manifiesto.json).

Extraer piloto base exacto (no el candidato) de main confirmado. En esta carpeta, ejecutar el verificador de sólo lectura:

```bash
python verificar.py --base piloto-base.csv --expected-base-blob 23f7a1925b04e30df543c8b7bd8cabab28bc4769 --matrix218 matriz-218-1.csv matriz-218-2.csv matriz-218-3.csv matriz-218-4.csv matriz-218-5.csv matriz-218-6.csv --matrix127 matriz-127-1.csv matriz-127-2.csv matriz-127-3.csv matriz-127-4.csv --prior120 ../conciliacion-e05-251-diez-e1-20261224/matriz-120-1.csv ../conciliacion-e05-251-diez-e1-20261224/matriz-120-2.csv --prior131 ../conciliacion-e05-251-diez-e1-20261224/matriz-131-1.csv ../conciliacion-e05-251-diez-e1-20261224/matriz-131-2.csv ../conciliacion-e05-251-diez-e1-20261224/matriz-131-3.csv --prior-ratified-ids lista-previa-251-ratificada.txt --expected-prior-ratified-sha256 bc0375d529cc9496ac7813d68fdc6a5e093fc28cf9e7d612e012a92e36560cee --adenda adenda-218.csv --adenda127 adenda-127.csv --campaign ../campana-metadata-e05-pd-1969-local-20261223
```

Dos corridas concordantes de diez segmentos de matrices y dos cómputos concordantes del candidato en memoria de la base real. Trece negativos rechazados. No confundir evidencia de resumen con cuerpo completo.
