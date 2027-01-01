# Control local corregido de enlaces dinámicos en OCEL

## Fuente y custodia

Gianola, Alessandro; Zeeshan Hameed; Marco Montali; Anjo Seidel; Mathias Weske; Sarah Winkler (2026), *Detecting Dynamic Relationships in Object-Centric Event Logs*, arXiv:2604.13053v1, DOI 10.48550/arXiv.2604.13053. La copia pública fijada está en `ref/pub/SRC-0451_gianola-et-al-arxiv-2604.13053v1.pdf`: 394.160 bytes, ocho páginas, SHA-256 `b008e4cb6f1ae6adf6cb4ec55a85cc6215bf45d0b7ae4e5540f39f4f0aa63ed3`. La ficha del arXiv fija la versión v1 del 17 de marzo de 2026. La página HTML oficial de esa misma versión indica CC BY 4.0; la atribución se conserva junto a la fuente en `ref/pub/SRC-0451_gianola-et-al-arxiv-2604.13053v1_ATTRIBUTION.txt`. El PDF aparece una sola vez en la estructura del repositorio.

La asignación local propuesta de SRC-0451 se verificó contra el catálogo de la base `58914a5579c52c296058e235e3d99fda1e71f4d9` y las rutas vigentes de PR #460–#464. El catálogo de esa base llega a SRC-0447; #463 reserva SRC-0448–SRC-0450. #460 reutiliza SRC-0437; #461, #462 y #464 no añaden IDs SRC. Por eso SRC-0451 es el siguiente identificador libre observado; queda local hasta reconciliarlo después de #463.

## Control y corrección

El expediente conserva el mismo fixture sintético de dos eventos y el mismo resultado del paquete corregido anterior. La corrección de cobertura añade una aserción explícita de que la rama snapshot/muchos-a-uno devuelve `conditional_projection`. El verificador también exige que la copia PDF canónica exista y conserve la huella indicada; si falta o difiere, termina con un mensaje en español y no consulta la red.

Con cardinalidad muchos-a-uno y semántica snapshot explícitas, el fixture proyecta el enlace final sensor-amber–profile-lab-2. La alternativa `cooccurrence_additive_diagnostic` acumula los dos enlaces y queda marcada `diagnostic_only`; no se atribuye a snapshot ni al método del artículo. Snapshot muchos-a-muchos sin reificación devuelve ND. Los otros cuatro casos ND son cardinalidad ausente, semántica de parámetros sin reglas transaccionales, más de un objeto de referencia y extremos del mismo tipo. El verificador no generaliza fuera del fixture.

Se ejecutó el verificador corregido dos veces offline. Las dos salidas fueron byte idénticas y cada una coincide con `result.json`; las huellas de ejecución constan en `executions.json`. El resultado no cambia respecto al paquete corregido anterior. `comparison.json` registra esa comparación y mantiene el PDF original intacto.

## Alcance

Es un control sintético de una proyección construida, no una implementación general de OCEL, un razonador ni una validación de sistemas federados. El log no demuestra que un acto real haya ocurrido. La ausencia del enlace previo en la proyección es condicional a los supuestos del caso; no prueba cese, autoridad, mandato, ejercicio del rol o continuidad. No se atribuye reificación a la rama diagnóstica. El trabajo es un complemento documental de F-0001/#3 y no ratifica F-0001, no suma una I, no aumenta el piloto y no altera E-05.

## Reproducción

Desde este directorio, en un checkout que contenga la copia fijada bajo `ref/pub/`:

```sh
python3 checker.py fixture.json > result.json
sha256sum -c SHA256SUMS
```

El programa usa solo la biblioteca estándar de Python y no accede a la red. `SHA256SUMS` también verifica la fuente pública por su ruta relativa al directorio del expediente.
