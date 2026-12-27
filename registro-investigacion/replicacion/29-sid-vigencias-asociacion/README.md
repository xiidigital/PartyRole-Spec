# PR-10 · Vigencia del rol frente a vigencia de la asociación entre roles

**Seguimiento:** [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · Base consultada `f8fe5edabc2987787e81c74a843a035237c96cc7`. Bloque documental y control sintético independiente. No modifica registros maestros, no solicita fuentes nuevas y no ejecuta aplicaciones. No acredita persistencia C1/C2 ni modifica E-05.

## 1. Distinción de las unidades

El [cotejo previo de SID](../../../02-bibliografia/sid.md) y la [conciliación por solicitud #115](../29-versiones-110-117/README.md#resultado-por-solicitud) fijaron GB922-72 MODA UML 2.5.1/XMI 2.5.1, v26.0.0, estado de clase y multiplicidades de Party–PartyRole. Aquí se utiliza la **representación HTML de esa entrega**, conservada en el repositorio, para una pregunta distinta: ¿el intervalo de un recurso que representa un rol contextual identifica también la duración de la relación entre dos recursos de rol?

| Unidad | Localizador exacto de la entrega v26.0 | Lectura delimitada |
|---|---|---|
| PartyRole | EA6648.htm, L93–95 y L153–201 | Papel de una party en un contexto; atributos `status` y `validFor` del rol. |
| PartyRoleAssociation | EA6649.htm, L93–95, L153–230, L267–310 | Entidad de asociación con `associationType`, `validFor` y `status` propios; referencias de extremos nominales `_partyRole` y `_partyRole2` a PartyRole. |
| PartyRoleSpecification | EA6652.htm, L93–95 y L269–281 | Definición del rol que una parte puede desempeñar y relación nominal con PartyRole. No equivale a una asignación individual ni acredita que se satisfagan requisitos de elegibilidad. |

La clase de asociación tiene representación temporal y estado independientes de los atributos homónimos de la clase de rol. Esto **no** afirma que el modelo autorice toda combinación de fechas/estados ni que excluya alguna por una restricción no leída. Tampoco atribuye una clave primaria, dirección física, cardinalidad, identificador de episodio o transición de ciclo de vida a PartyRoleAssociation. Ver [evidencia.json](evidencia.json) para paths, blobs Git y comprobaciones de anclas. No se republica en este paquete el HTML ni el XMI de terceros.

## 2. Contraste con referentes ya documentados

- **Oracle Fusion Cloud Customer Experience F77850-20.** La lectura archivada de [HZ_RELATIONSHIPS, SRC-0020, SRC-0134](../../../02-bibliografia/fusion.md#edición-y-restricciones) preserva por separado relación, fila, extremos, tipo y fechas. No se deduce una equivalencia con PartyRoleAssociation ni una asignación PartyRole independiente por extremo. No se repiten los cinco controles de claves ni se traslada TCA 12.1 a Fusion.
- **Apache OFBiz 24.09.09** (commit `71067f24d15fb567b00af4dedba5b6a626d2051b`). [E10.1–3](../../../02-bibliografia/SRC-0010.md#evidencia-declarativa) y [XML fijado](../../../ref/pub/SRC-0010_party-entitymodel.xml#L2301-L2344) distinguen PartyRole (par parte/tipo, sin fechas declaradas) y PartyRelationship (extremos de rol e intervalo). No se transfieren las reglas de su clave a SID ni se afirma que todo tipo de vínculo reciba una fila específica en un despliegue.

Las tres lecturas son heterogéneas: HTML del modelo SID, lectura documental archivada de Oracle y XML declarativo de OFBiz. No se propone una correspondencia 1:1, SKOS exactMatch, validación de esquema, ni migración de datos.

## 3. Control lógico, no ensayo de producto

[casos.json](casos.json) fija una misma proyección de dos roles ficticios para cuatro historias de asociación. La fecha de contraste es 15-02-2026; la convención local es intervalo semicerrado [inicio, fin). Es **convención del control**, no interpretación atribuida a una norma o proveedor. Estados y alias son símbolos locales. La ausencia de constancia se representa como `null` (desconocido), no como conjunto vacío ni no existencia de la asociación.

| Caso | Roles con cobertura temporal | Asociaciones observadas con cobertura temporal | Estado local de las asociaciones cubiertas |
|---|---:|---:|---|
| A_CONTINUA | 2 | 1 | activo |
| B_SEPARADA | 2 | 0 | — |
| C_ESTADO_DIFERENTE | 2 | 1 | inactivo |
| D_SIN_CONSTANCIA | 2 | desconocido | desconocido |

`A` y `B` conservan los mismos roles; la proyección solo de roles no distingue interrupción de una asociación. `A` y `C` conservan también su cobertura temporal, pero cambian el estado local de la asociación: cobertura de un intervalo no es semánticamente igual a estado. `D` evita inferir que no exista un vínculo solo porque no se recibió su constancia. El control **no valida** estos datos contra MODA, TMF669, Oracle ni OFBiz: muestra la pérdida de información de una proyección que omite un componente.

## 4. Reproducción y custodia

Python 3, biblioteca estándar, desde esta carpeta:

```sh
python verificar.py > /tmp/resultado-sid-asociacion.json
cmp resultado.json /tmp/resultado-sid-asociacion.json
```

Las cuatro expectativas y las invariancias de la proyección se evaluaron sin red. Dos corridas produjeron los mismos bytes. Las fuentes se localizaron por GitHub de solo lectura en el commit declarado y se cotejaron los blobs reportados y las anclas. El resultado sintético sin entradas locales indica `NO_REEJECUTADO_SIN_CHECKOUT`. Adicionalmente se materializaron solo los seis blobs exactos del commit autorizado en una carpeta local (no se incorporan copias al paquete), se comprobó SHA Git y todas las anclas y se repitió la ejecución dos veces con salida idéntica: [resultado-fuentes.json](resultado-fuentes.json). Desde un checkout autorizado exacto, el mismo programa reproduce el control de bytes y anclas:

```sh
python verificar.py --repo-root /ruta/al/checkout-exacto
```

No descarga entradas, no necesita ejecutar aplicaciones, y falla si el archivo o las anclas no coinciden con el blob declarado. No sustituye la comprobación histórica de los bytes LFS de XMI registrada en #115. No se declara que una copia HTML cualquiera sea el XMI, ni que el acceso a la entrega conceda por sí mismo redistribución.

## 5. Resultado para PR-10

Se añade una **distinción documental** entre portador, especificación de rol, rol contextual y vínculo entre roles, con vigencias que no deben aplanarse. La continuidad de una asignación no es prueba de continuidad de su asociación; una asociación en un estado o intervalo no prueba mandato, autorización ni ejercicio efectivo.

Estas observaciones no cierran #29. Quedan sin acreditar las operaciones, respuesta y lecturas anterior/posterior en los productos; el preflight de OFBiz [#377](https://github.com/xiidigital/PartyRole-Spec/pull/377) se detuvo antes de ejecutar C1/C2. IBM y SAP aún requieren fuentes primarias con edición y alcance coherentes; el faltante de episodios observados atribuibles es independiente. No se modifica la medición previa de 6/6 cobertura descriptiva y 0/6 persistencia o escritura C1/C2.
