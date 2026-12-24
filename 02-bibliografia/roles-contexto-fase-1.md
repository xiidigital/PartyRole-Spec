# Roles de organización, tipos conceptuales y posiciones de relación

[PR-13 · #133](https://github.com/xiidigital/PartyRole-Spec/issues/133) · [Lote PR-12 · #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Datos iniciales](../registro-investigacion/replicacion/fase-1-roles/README.md) · [Registro de fuentes](fuentes.csv) · [Bibliografía](referencias.bib) · [Tesauro de trabajo](perfiles.md) · [Índice](../incidencias/indice.md#pr-13)

## Selección y nivel de evidencia

Corte: 16 de diciembre de 2026, hora de Ciudad de México. Las posiciones 40, 42 y 45 de Crossref son candidatos que pasaron por título en PR-12. Se inspeccionan como contraste dirigido de RQ-03–RQ-06, no como incorporación definitiva del corpus ni ampliación del protocolo. Las páginas físicas se cuentan desde la primera hoja del PDF consultado y no son la paginación de actas.

| Fuente y versión | Pasajes cotejados | Unidad que aporta | Límite |
|---|---|---|---|
| **SRC-0172**, Guido Boella y Leendert van der Torre (2006), [*A Foundational Ontology of Organizations and Roles*](https://doi.org/10.1007/11961536_6). Identidad editorial corroborada en el [repositorio institucional](https://orbilu.uni.lu/handle/10993/25311); [copia del taller alojada por UvA](https://staff.fnwi.uva.nl/u.endriss/DALT-2006/papers/boella.pdf), 16 páginas. | §§4.2–4.4, páginas PDF 9–13; definición 2 y ejemplo 1, pp. 11–12; definición 3 y su aclaración de alcance, p. 13. | Un rol institucional se define en la descripción de la organización; puede distinguirse la estructura organizativa y el alcance de comportamientos capaces de afectar un estado de la institución. En el ejemplo 1 la descripción del rol forma parte de la descripción de la organización. | Ese acceso modelado no asegura ejecución, ni prueba un permiso de software o un mandato jurídico. No se atribuyen a este texto fechas de asignación que no se cotejaron. |
| **SRC-0173**, Jakob Henriksson, Michael Pradel, Steffen Zschaler y Jeff Z. Pan (2008), [*Ontology Design and Reuse with Conceptual Roles*](https://doi.org/10.1007/978-3-540-88737-9_9); [copia de autor](https://steffen-zschaler.de/assets/pdf/roles_in_ontologies_2008.pdf), 15 páginas. | §2.1, páginas PDF 3–4; §3.1, pp. 6–7; §§4.1–4.3, pp. 8–12; ejemplo de dos tipos disjuntos que pueden desempeñar el mismo rol, p. 11. | Tipo base, modelo contextual de roles y axiomas puente no son lo mismo. Un puente de terminología no es la aserción de que un individuo desempeña el rol. En la semántica conjuntiva, ligar el rol a dos tipos disjuntos puede hacerlo insatisfacible; la disyuntiva permite alternativas. | Clase insatisfacible por axiomas no equivale a un puesto actualmente vacante. Permitir cualquier tipo elegible tampoco acredita que una persona concreta fue designada. El artículo trata un modelo estático. |
| **SRC-0174**, Jan Plate (2026), [*Towards an Ontology of Roles and States*](https://link.springer.com/article/10.1007/s10670-025-01036-1); DOI 10.1007/s10670-025-01036-1. | Resumen y notas públicas de la edición editorial, especialmente notas 35 y 38. [Prepublicación identificada](https://philpapers.org/rec/PLATAO-12), sin texto completo legible en esta ruta del cotejo. | Usa una noción posicional en relaciones. La nota 38 distingue ocupar una posición en un estado de la idea de que asignaciones completas distintas puedan dar el mismo estado bajo simetría. | Se conserva como contraste semántico, no como evidencia de roles laborales, autoridad, delegación o ejercicio. No se da por cotejado el artículo completo ni se compara ese texto con la versión de autor. |

Las huellas de las dos copias realmente leídas quedaron registradas en [la traza](../registro-investigacion/replicacion/fase-1-roles-contexto/lecturas.json); los PDF **no** se publican. El alcance editorial de Plate queda registrado por separado, sin huella de un PDF que no se obtuvo.

## Regla de comparación para el tesauro

| Si la fuente dice… | Registrar como… | No reemplazar por… |
|---|---|---|
| El concepto se define dentro de una organización y su descripción acota posibles poderes. | **Tipo de rol institucional** con contexto, más una facultad separada si está definida. | Acto realizado, permiso técnico o instrumento de representación. |
| Una categoría base se conecta con un tipo de rol mediante un axioma puente. | **Compatibilidad o restricción de tipo**, conservando la semántica conjuntiva o disyuntiva de la fuente. | Asignación individual, fecha o vacancia. |
| Un elemento llena una posición de una relación. | **Posición relacional** y la relación que la define. | Nombramiento organizativo o evidencia de quién podía comprometer a la contraparte. |

La correspondencia es contextual, no `exactMatch`. Por ejemplo, «presidir» como tipo reutilizable en un modelo, «presidencia» definida por el reglamento de un órgano y «A actuó como representante en la sesión B» son afirmaciones distintas. Modificar el modelo de tipos puede cambiar quién es elegible sin cambiar quién fue nombrado, y un registro de asistencia puede quedar igual aunque el mandato haya cambiado.

```mermaid
flowchart LR
  T["Tipo de rol"] --> C["Contexto constitutivo"]
  P["Tipo de parte compatible"] -. "no demuestra" .-> A["Asignación concreta"]
  A -. "no demuestra" .-> E["Ejercicio registrado"]
  M["Facultad definida o mandato"] -. "no demuestra" .-> E
  R["Posición en una relación"] -. "no equivale a" .-> A
```

## Control sintético reproducible

El [paquete de control](../registro-investigacion/replicacion/fase-1-roles-contexto/) contiene el programa y dos salidas JSON idénticas. Son ocho filas construidas para comparar supuestos, no datos empíricos ni una ejecución de los razonadores de los artículos. Dos clases disjuntas no satisfacen la conjunción y sí admiten el criterio disyuntivo; un registro de acto y la facultad supuesta son variables independientes; una proyección simétrica puede ocultar qué argumento fue registrado en cada posición sin convertirlas en puestos institucionales. Se verificaron cinco aserciones. El ejemplo simétrico de dos argumentos es una simplificación del proyecto, no el ejemplo cíclico de cuatro de la nota 38.

Desde la raíz del repositorio:

```sh
p=registro-investigacion/replicacion/fase-1-roles-contexto
python3 "$p/contrastar.py" | cmp - "$p/resultado-1.json"
cmp "$p/resultado-1.json" "$p/resultado-2.json"
sha256sum -c "$p/SHA256SUMS"
```

PR-12 conserva las decisiones por título y el denominador original del lote. Esta lectura permite proponer otro control de selección: una afirmación sobre posiciones relacionales aporta un límite para el tesauro, pero no se cuenta como evidencia positiva de un mandato ni como un rol de negocio verificado.
## Verificación reproducible de las copias consultadas

Los identificadores, URL, tamaño y SHA-256 canónicos de SRC-0172 y SRC-0173 se conservan en [lecturas.json](../registro-investigacion/replicacion/fase-1-roles-contexto/lecturas.json). El procedimiento de recuperación y cotejo HTTP/bytes/hash está en [README y script](../registro-investigacion/replicacion/fase-1-roles-contexto/README.md). No se añade el PDF al repositorio: no se verificó licencia de redistribución. El cotejo original no acreditaba retención durable. El 24 de diciembre de 2026 las dos copias académicas exactas se recuperaron con autorización del titular para investigación privada: HTTP 200 y hashes idénticos a lecturas.json; custodia privada durable verificada, nombres lógicos SRC-0172.pdf y SRC-0173.pdf. [Registro de custodia](../registro-investigacion/replicacion/fase-1-roles-contexto/custodia-privada-2026-12-24.json). No se publican ni se acredita redistribución. SRC-0174 sigue en resumen/notas, sin reintento del 403.
