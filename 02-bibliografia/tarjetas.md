# Tarjetas de grupo y reingreso

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#dos-episodios) · [Fuentes](fuentes.csv) · [S-0222–0224](../registro-investigacion/bitacora-busquedas.csv)

## Alcance de la declaración

- **SRC-0043.** La [nota del grupo de interés W3C del 22 de mayo de 2014](https://www.w3.org/TR/2014/NOTE-vcard-rdf-20140522/), apartados de propiedades hasMember y rev y tabla de correspondencias, da a hasMember dominio Group y rango Kind. El triple enlaza directamente grupo y miembro. No ofrece en esa arista un identificador de episodio ni extremos temporales. role describe una función y rev la revisión de la tarjeta. Reificar el vínculo y añadir fechas con otro vocabulario sería una convención externa.
- **SRC-0130.** [RFC 6350 §6.6.5](https://www.rfc-editor.org/rfc/rfc6350.html#section-6.6.5), vCard 4.0. MEMBER es repetible, exige KIND de grupo y contiene una URI por aparición. Puede apuntar incluso a un destino distinto de una tarjeta. UID permite reconocer la entidad representada y PID distinguir apariciones de propiedades para sincronización ([§5.5](https://www.rfc-editor.org/rfc/rfc6350.html#section-5.5), §§6.7.6 y 7.1). Dos PID no definen dos periodos. ROLE y ORG (§§6.6.2 y 6.6.4) describen función y afiliación. [REV](https://www.rfc-editor.org/rfc/rfc6350.html#section-6.7.4) fecha la revisión de la información. No se atribuye semántica temporal a parámetros de extensión.
- **SRC-0131.** [RFC 9553 §2.1.6](https://www.rfc-editor.org/rfc/rfc9553.html#section-2.1.6). En JSContact, members exige kind de grupo cuando se incluye. Es un conjunto indexado por uid de tarjeta miembro con valor verdadero. La propiedad es opcional. La omisión deja abierta la composición del grupo. uid identifica el mismo objeto entre vistas, created fecha la creación de la tarjeta y updated la última modificación de sus datos (§§2.1.9, 2.1.3 y 2.1.10).
- **Rol con organización.** En [RFC 9553 §2.2.5](https://www.rfc-editor.org/rfc/rfc9553.html#section-2.2.5), titles contiene objetos Title. Con kind igual a role y organizationId igual a o, la función se vincula a la entrada o de [organizations](https://www.rfc-editor.org/rfc/rfc9553.html#section-2.2.3) de esa misma tarjeta. La clave local del título distingue entradas. No fecha su ejercicio ni vincula automáticamente la función a una aparición en members.

## Un contacto y dos historias

P figura en marzo en el grupo G y su tarjeta describe coordinación en la organización Taller. Se compara la participación continua de enero a marzo de 2025 con salida al terminar enero y reingreso en marzo. Ambas historias conservan los mismos identificadores. La tarjeta de G no establece por sí sola que G sea Taller.

| Control local | Resultado observado | Qué permite concluir |
| --- | --- | --- |
| Insertar la relación una vez por periodo | Un solo objeto RDF en cada grafo y mapas JSContact iguales. | Se pierde la diferencia entre historias al proyectarlas sobre esos campos. |
| Emitir una línea MEMBER por periodo | Dos líneas en el caso interrumpido, una URI distinta en total. | Se puede contar texto repetido. Faltan las fechas y una regla que asigne cada línea a una ocupación. |
| Consultar febrero en los datos de partida | Verdadero en la historia continua y falso en la interrumpida. | Ni siquiera una revisión de ambas tarjetas en marzo decide la respuesta. |
| Resolver organizationId y sustituirlo por una clave ausente | La primera búsqueda encuentra la organización y la segunda falla. | Resolver el enlace comprueba una referencia local. No prueba vigencia, pertenencia efectiva ni facultades. |

**Límite.** Una vista de directorio puede omitir datos. La ausencia de una entrada visible no acredita salida, y su presencia no concede permiso de lectura ni autorización para actuar. Para distinguir episodios se necesitaría evidencia adicional vinculada a cada intervalo.

## Reproducción local

Python 3 con RDFLib 7.6.0. Los intervalos inclusivos por mes pertenecen solo al control. Se prueban semántica de conjunto RDF, construcción de un mapa, recuento de líneas y resolución de claves. Son fragmentos sintéticos. No se validan tarjetas completas, sincronización, historial ni políticas de acceso.

```python
from rdflib import Graph, Namespace, URIRef, RDF
v = Namespace('http://www.w3.org/2006/vcard/ns#')
g, p = map(URIRef, ['https://example.org/g', 'https://example.org/p'])
historias = [[(1, 3)], [(1, 1), (3, 3)]]  # meses incluidos de 2025
def proyeccion(historia):
    rdf = Graph()
    rdf.add((g, RDF.type, v.Group))
    miembros, lineas = {}, []
    for intervalo in historia:
        rdf.add((g, v.hasMember, p))
        miembros[str(p)] = True
        lineas.append('MEMBER:' + str(p))
    return len(list(rdf.objects(g, v.hasMember))), miembros, lineas

a, b = map(proyeccion, historias)
print(a[0], b[0], a[1] == b[1], len(b[2]), len(set(b[2])))
print([any(i <= 2 <= j for i,j in h) for h in historias])
persona = dict(uid=str(p), organizations={'o': {'name':'Taller'}},
               titles={'r':dict(kind='role', name='Coordinación', organizationId='o')})
rol = persona['titles']['r']
for clave in [rol['organizationId'], 'ausente']:
    print(clave in persona['organizations'])
```
