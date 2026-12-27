"""Verifica el alcance documental de la adenda con datos versionados, sin red."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

EXPEDIENTE = Path(__file__).resolve().parent
BASE = EXPEDIENTE.parent
R6 = BASE / "salientes-43-nuevas-20261222"
G3 = BASE / "ronda-entrantes-dirigida-40W-20261224" / "tablas"
CONTEOS = {
    "W2268617385": 10, "W1997077913": 84, "W3138187926": 42,
    "W2912402120": 51, "W2793890341": 70, "W2572491855": 30,
    "W2048180810": 95, "W2696953578": 240, "W2303689427": 166,
    "W4213418540": 115,
}
PARES = {
    ("W2572491855", "12"): ("W2039048406", "R6", 271, 3, 18),
    ("W3138187926", "14"): ("W2039048406", "R6", 334, 3, 81),
    ("W2048180810", "43"): ("W2092140509", "R6", 1044, 1, 12),
    ("W2912402120", "45"): ("W2760186826", "R6", 1107, 1, 8),
    ("W2793890341", "5"): ("W33605851", "R6", 1148, 1, 2),
    ("W2268617385", "1"): ("W33605851", "R6", 1166, 1, 20),
    ("W2048180810", "47"): ("W1529883528", "G3", 1024, 1, 8),
}
CANDIDATOS = {
    ("W2912402120", "26"): ("W2792053886", "10.1080/13658816.2018.1443751", 647),
    ("W2793890341", "4"): ("W2076749338", "10.1145/2677206", 264),
    ("W2793890341", "6"): ("W2257098721", "10.1007/978-3-319-24309-2_7", 398),
    ("W2048180810", "25"): ("W2152587002", "10.1136/amiajnl-2010-000033", 328),
}
ARCHIVOS = {
    R6 / "pares-entrantes-43.csv": "c72611ea2698326f789df7689e924d5bf1eda999",
    R6 / "cruce-identidades-entrantes.csv": "a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc",
    G3 / "pares-parte4.json": "77a41699dcea69d57d3885b349a1302d409c97b7",
}

def exigir(condicion, mensaje):
    if not condicion:
        raise AssertionError(mensaje)

def filas(ruta):
    with ruta.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def clave(fila):
    return fila["obra_W"], fila["ordinal_impreso_local"]

def blob_git(ruta):
    bytes_archivo = ruta.read_bytes()
    prefijo = f"blob {len(bytes_archivo)}".encode() + b"\0"
    return hashlib.sha1(prefijo + bytes_archivo).hexdigest()

def verificar():
    for ruta, esperado in ARCHIVOS.items():
        exigir(blob_git(ruta) == esperado, f"Captura histórica distinta: {ruta.name}")
    manifiesto = EXPEDIENTE / "SHA256SUMS.txt"
    entradas = {}
    for linea in manifiesto.read_text(encoding="utf-8").splitlines():
        huella, nombre = linea.split("  ", 1)
        exigir(nombre not in entradas and "/" not in nombre and ".." not in nombre,
               "Manifiesto no canónico")
        entradas[nombre] = huella
    exigir(set(entradas) == {"README.md", "listas-impresas.csv", "pares-historicos.csv",
            "candidatos-metadatos.csv", "cobertura.csv", "verificar.py"},
            "Manifiesto incompleto o con rutas inesperadas")
    for nombre, huella in entradas.items():
        exigir(hashlib.sha256((EXPEDIENTE / nombre).read_bytes()).hexdigest() == huella,
               f"Huella incorrecta: {nombre}")
    lista = filas(EXPEDIENTE / "listas-impresas.csv")
    exigir(len(lista) == 903 and len({clave(f) for f in lista}) == 903,
           "Cardinalidad o duplicación")
    exigir(Counter(f["obra_W"] for f in lista) == CONTEOS, "Conteos por obra")
    exigir(Counter(f["bloque"] for f in lista) == {"94": 94, "288": 288, "521": 521},
           "Conteos por bloque")
    exigir(set(lista[0]) == {"obra_W", "ordinal_impreso_local", "pagina_pdf",
           "pagina_impresa", "bloque", "clasificacion_ledger", "candidato_W", "tratamiento"},
           "Columnas fuera del alcance mínimo")
    for w, n in CONTEOS.items():
        exigir(sorted(int(f["ordinal_impreso_local"]) for f in lista if f["obra_W"] == w)
               == list(range(1, n + 1)), f"Ordinales no consecutivos en {w}")
    por_clave = {clave(f): f for f in lista}
    for f in lista:
        exigir(not f["candidato_W"] or re.fullmatch(r"W\d+(?:\|W\d+)*", f["candidato_W"]),
               "Identificador candidato no canónico")
        exigir(re.fullmatch(r"\d*", f["pagina_pdf"]) and re.fullmatch(r"\d*", f["pagina_impresa"]),
               "Localizador no canónico")
        k = clave(f)
        esperado = ("OBSERVACION_DIRIGIDA_HISTORICA_NO_RECONTAR" if k in PARES
                    else "DESTINO_EN_CRUCE_R6_SIN_PAR_DIRIGIDO_EN_R6" if k in CANDIDATOS
                    else "SIN_ARISTA_NUEVA_ACREDITADA")
        exigir(f["tratamiento"] == esperado, f"Tratamiento fuera de alcance en {k}")
    cobertura = filas(EXPEDIENTE / "cobertura.csv")
    exigir(len(cobertura) == 10 and {f["obra_W"]: int(f["entradas_impresas"]) for f in cobertura}
           == CONTEOS, "Cobertura incoherente")
    exigir(all(f["lista_indexada_propia"] == "NO_ACREDITADA_EN_ESTA_ADENDA"
               and f["recibo_entrante_propio"] == "NO_ACREDITADO_EN_ESTA_ADENDA"
               for f in cobertura), "Crédito nuevo no autorizado")
    historicos = filas(EXPEDIENTE / "pares-historicos.csv")
    exigir(len(historicos) == 7 and {
        (f["citante_W"], f["ordinal_impreso_local"]):
        (f["citado_W"], f["captura"], int(f["linea_inicio"]),
         int(f["pagina_indice"]), int(f["ordinal_indice"])) for f in historicos
    } == PARES, "Pares históricos o localizadores alterados")
    r6 = filas(R6 / "pares-entrantes-43.csv")
    exigir(len(r6) == 1497, "Cardinalidad de R6")
    g3 = json.loads((G3 / "pares-parte4.json").read_text(encoding="utf-8"))
    for k, (destino, captura, linea, pagina, ordinal) in PARES.items():
        exigir(por_clave[k]["candidato_W"] == destino, "Vínculo con entrada impresa")
        if captura == "R6":
            fila = r6[linea - 2]  # La línea 1 contiene la cabecera.
            exigir((fila["citing_openalex_id"], fila["seed_id"], int(fila["page"]),
                    int(fila["ordinal"])) == (k[0], destino, pagina, ordinal), "Par R6 distinto")
        else:
            exigir(any((f["w"], f["seed"], int(f["page"]), int(f["ordinal"])) ==
                        (k[0], destino, pagina, ordinal) for f in g3), "Par G3 no encontrado")
            linea_json = (G3 / "pares-parte4.json").read_text(encoding="utf-8").splitlines()
            exigir(f'"seed": "{destino}"' in linea_json[linea - 1] and
                   f'"w": "{k[0]}"' in linea_json[linea], "Localizador G3 distinto")
    candidatos = filas(EXPEDIENTE / "candidatos-metadatos.csv")
    exigir(len(candidatos) == 4 and {
        (f["citante_W"], f["ordinal_impreso_local"]):
        (f["candidato_W"], f["doi_candidato"], int(f["linea_cruce_R6"])) for f in candidatos
    } == CANDIDATOS, "Candidatos o localizadores alterados")
    cruce = filas(R6 / "cruce-identidades-entrantes.csv")
    for k, (destino, doi, linea) in CANDIDATOS.items():
        exigir(por_clave[k]["candidato_W"] == destino, "Vínculo candidato con entrada")
        fila = cruce[linea - 2]
        exigir(fila["citing_openalex_id"] == destino and
               fila["citing_doi"].removeprefix("https://doi.org/").lower() == doi,
               "Identidad W/DOI en cruce distinta")
        exigir(not any(f["citing_openalex_id"] == k[0] and f["seed_id"] == destino for f in r6),
               "El par figura en R6: revisar el límite")
    print("903 entradas impresas; diez listas; siete observaciones históricas; "
          "cuatro destinos en cruce; ningún crédito nuevo demostrado por esta adenda.")

if __name__ == "__main__":
    verificar()
