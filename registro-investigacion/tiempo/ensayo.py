"""Ensayo sintético PR-10. Ejecutar con Python 3, pyshacl 0.40.2 y rdflib 7.6.0."""
from datetime import datetime
from rdflib import Graph, Namespace, RDF, Literal, XSD, BNode, SH, OWL
from pyshacl import validate

T = Namespace("http://www.w3.org/2006/time#")
E = Namespace("urn:ensayo:")
casos = ("separados", "contiguos", "doble", "sin_fin")


def datos(caso):
    g = Graph()
    for episodio in (E.a, E.b):
        g.add((episodio, RDF.type, T.ProperInterval))
        for propiedad, valor in [(E.persona, E.P), (E.organizacion, E.O), (E.rol, E.R)]:
            g.add((episodio, propiedad, valor))

    def extremo(episodio, propiedad, fecha):
        instante = E[fecha]
        g.add((episodio, propiedad, instante))
        g.add((instante, RDF.type, T.Instant))
        g.add((instante, T.inXSDDateTimeStamp,
               Literal(fecha + "T00:00:00Z", datatype=XSD.dateTimeStamp)))

    extremo(E.a, T.hasBeginning, "2026-01-01")
    if caso != "sin_fin":
        extremo(E.a, T.hasEnd, "2026-03-01" if caso == "contiguos" else "2026-02-01")
    extremo(E.b, T.hasBeginning, "2026-03-01")
    extremo(E.b, T.hasEnd, "2026-04-01")
    if caso == "doble":
        extremo(E.b, T.hasBeginning, "2026-03-02")
        g.add((E["2026-03-01"], OWL.differentFrom, E["2026-03-02"]))
    return g


def forma(exigir_fin):
    s = Graph()
    s.add((E.forma, RDF.type, SH.NodeShape))
    s.add((E.forma, SH.targetClass, T.ProperInterval))
    for ruta in (T.hasBeginning, T.hasEnd):
        p = BNode()
        s.add((E.forma, SH.property, p))
        s.add((p, SH.path, ruta))
        s.add((p, SH.maxCount, Literal(1)))
        if exigir_fin or ruta == T.hasBeginning:
            s.add((p, SH.minCount, Literal(1)))
    return s


def comparar(g):
    def fechas(nodo, ruta):
        return [datetime.fromisoformat(str(g.value(i, T.inXSDDateTimeStamp)).replace("Z", "+00:00"))
                for i in g.objects(nodo, ruta)]
    fin, inicio = fechas(E.a, T.hasEnd), fechas(E.b, T.hasBeginning)
    if len(fin) != 1 or len(inicio) != 1:
        return "indeterminado"
    if fin[0] == inicio[0]:
        return "intervalMeets"
    return "intervalBefore" if fin[0] < inicio[0] else "otro"


for caso, esperado in zip(casos, ("intervalBefore", "intervalMeets", "indeterminado", "indeterminado")):
    g = datos(caso)
    assert comparar(g) == esperado
    for exigir in (True, False):
        conforme, informe, _ = validate(g, shacl_graph=forma(exigir), inference="none", meta_shacl=True)
        resultados = [(informe.value(r, SH.focusNode), informe.value(r, SH.resultPath),
                       informe.value(r, SH.sourceConstraintComponent))
                      for r in informe.subjects(RDF.type, SH.ValidationResult)]
        previstos = []
        if caso == "doble":
            previstos = [(E.b, T.hasBeginning, SH.MaxCountConstraintComponent)]
        elif caso == "sin_fin" and exigir:
            previstos = [(E.a, T.hasEnd, SH.MinCountConstraintComponent)]
        assert resultados == previstos and conforme == (not previstos), resultados
        print(caso, esperado, "fin obligatorio" if exigir else "fin opcional",
              "conforme" if conforme else str(resultados[0][2]).split("#")[-1])
