# Cotejo de doce textos priorizados E-05 · 24 diciembre 2026
Base main 06e4774aa4265ee359f1d99504d27e30d4b980a8; piloto b60a524e769f31431e9137a556f9959aae076aea. Propuestas locales, ninguna modificación de repositorio.

Saldo 12: cuatro I etapa 2 propuestas tras cotejo íntegro y revisión independiente (W4410404941, W2497874741, W1911903701, W201563358); ocho P conservadas por insuficiencia textual o custodia/edición. El caso W201563358 corresponde a fila física 620 del CSV exacto, no 618 anotada inicialmente. No nuevas filas para las ocho P. Se verificaron los 12 IDs, sus DOI cuando presentes, fila física, estado histórico P y SHA-256 de los resúmenes exactos del corpus archivado. No se afirma nueva recuperación de citas propias. Si se autoriza y se integra: 525 filas, 512 definitivas (415 E1/87 I/7 E2/3 D),13 A, 1834 pendientes del universo 2346. Se preserva todo el prefijo de 521 filas byte a byte; no se cambia E-05 ni se acredita saturación.

| Archivo | Finalidad |
|--|--|
| dictamenes-12.csv | doce resultados, localizadores de origen y motivos; cuatro I propuestas |
| adenda-piloto-propuesta.csv | cuatro filas separadas, P etapa 1 + I etapa 2 |
| adenda-fuentes-propuesta.csv | cuatro fichas propuestas dentro del catálogo |
| SRC-0192.md – SRC-0195.md | evidencia conceptual y límites |
| verificar.py | prueba reproducible offline del corpus y simulación en memoria |
| resultado-verificacion.json | comprobación local; no incluye bytes de PDF ni ruta privada |

IDs SRC reservados solo para propuesta: main catálogo 178 filas (blob Git 7b60e5c2d919af7d8cd5bd425001361a8051c6ce), ninguno 0191–0195. PR #200 usa SRC-0191 (head e62e187b0ee9f09b2861c3df70ce52cee1dc33bd), los otros diez PR abiertos 229/218/204/196/195/194/186/175/152/148 no cambian catálogo/fichas SRC. Los cuatro DOI/ID no coinciden con el catálogo ni con el piloto. Revalidar antes de publicar. Las filas de adenda y fichas no incluyen copias protegidas ni rutas reales; archivo PRIVADO de custodia separado, no versionar ni publicar, contiene identificadores lógicos y huellas para recuperación autorizada. El verificador público no prueba acceso legítimo o decisión semántica, solo integridad y trazabilidad de la adenda.

Dos corridas independientes sin red de la prueba de simulación y cuatro controles negativos (prefijo alterado, quinta fila, etapa 1 alterada, ausente adenda) reproducidos. Repetir desde esta carpeta:

```sh
python verificar.py --repo /ruta/repositorio-base --negativos
```

La ejecución solo lee el repositorio con el piloto base exacto, no escribe main. El paquete local completo conserva, además, el inventario de custodia privado y manifiesto de integridad; esos elementos privados no se publican. Al hacer PR, separar manifiestos público y privado y ajustar verificación al candidato, comparar prefijo y bytes de adenda exactos. Sin consulta externa ni cierre por esta preparación.
