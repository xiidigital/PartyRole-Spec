#!/usr/bin/env python3
"""Construye una capa editorial titular, aditiva y no oficial, para los 373 IDs R5."""
import csv
import re
import subprocess
import unicodedata
from pathlib import Path

R = Path(__file__).resolve().parent
OUT = R / "evaluacion-titular-integral-r5.csv"
SOURCE = R / "disposicion-editorial-r5.csv"

# Casos cuya señal titular identifica un objeto claramente ajeno al mecanismo
# Party–Role. Son propuestas de etapa 1, no cambios del instrumento oficial.
E1 = {
    "W1489344808": "El objeto declarado es navegación de vídeo guiada por tareas web; el título no plantea una party, una asignación de rol ni una relación organizacional.",
    "W1524616072": "El registro es un número especial sobre tecnologías de aprendizaje permanente; el título identifica una sede temática, no un modelo de parties y roles.",
    "W1537278682": "El objeto es la autoevaluación de un departamento universitario entre 2003 y 2008; el título no formula un mecanismo formal de party–role.",
    "W1570376067": "El mecanismo declarado es recomendación de servicios web mediante redes bayesianas temporales; no se enuncia una relación de party con rol.",
    "W1562857857": "El título restringe la ontología a contenido de cursos; no presenta una estructura de parties, roles, asignación o participación.",
    "W1870449140": "El objeto es enriquecer jerarquías dimensionales de almacenes de datos con WordNet; no se enuncia un mecanismo Party–Role transferible.",
    "W1961999596": "El objeto declarado es una plataforma para promover comportamiento sostenible centrado en usuarios; el título no indica un modelo formal de parties y roles.",
    "W1974636474": "El título trata la adquisición de conocimiento empírico sobre calidad del desarrollo de software; no identifica un mecanismo de identidad o asignación de rol.",
    "W1999502867": "El objeto es recomendar servicios conscientes del contexto en un clúster; no se presenta una relación de party con rol.",
    "W2000861765": "El título modela actividades de usuarios inferidas de la web para recuperación semántica; no anuncia un modelo de parties y roles.",
    "W2008814601": "El objeto es minería de temas para orquestación de servicios web; el título no sitúa a parties ni roles como unidad del modelo.",
    "W2027426835": "El objeto es recomendación de servicios para dispositivos conectados móviles; no se enuncia una relación Party–Role.",
    "W2060640309": "El trabajo presenta una transición contextual basada en eventos para un lenguaje de programación; el objeto explícito es comportamiento de software.",
    "W2090124836": "El objeto explícito es diseñar transiciones de contexto en programación; el título no plantea asignación de roles a parties.",
    "W2223449523": "La ontología se restringe a descripciones macroscópicas de rocas carbonáticas y evaporíticas; no se anuncia mecanismo de parties o roles.",
    "W2249812142": "La ontología se restringe a dominios de imágenes y primitivas textuales/pictóricas; el título no presenta parties, roles ni participación.",
    "W2294941583": "El mecanismo declarado aprende modelos jerárquicos de tareas para recuperación de información; no modela parties ni asignación de roles según el título.",
    "W2662725": "El objeto son dificultades cognitivas de modeladores al usar diagramas UML; no se anuncia una estructura formal de parties y roles.",
    "W2737814077": "El título delimita el modelo ontológico a vigilancia epidemiológica; no presenta una relación de party con rol ni una distinción organizacional transferible.",
    "W2789880791": "El modelo se limita a tareas de operaciones agrícolas de caña de azúcar; el título no enuncia un mecanismo general de parties y roles.",
    "W2910701250": "El objeto es visualización personalizada de ontologías aplicada a diabetes; no se anuncia una estructura Party–Role.",
    "W2972564846": "La aplicación construye una ontología sobre componentes de sangre humana; el título no identifica roles de parties ni relaciones organizacionales.",
    "W3110324995": "La ontología se restringe al dominio de datos de predicción meteorológica numérica; no se anuncia un mecanismo Party–Role.",
    "W3183471112": "El objeto son cartas de secuencia para validar sistemas ciberfísicos automotrices colaborativos; el título no identifica parties ni asignación de roles.",
    "W4240430559": "El título sitúa el modelado flexible en agricultura y ambiente; no anuncia una relación de parties, roles o participación.",
    "W4387627259": "El registro es el volumen de actas de una conferencia general sobre descubrimiento e ingeniería del conocimiento, no una propuesta Party–Role identificable.",
    "W4388555827": "Las ‘múltiples funciones’ del título corresponden a ontologías en IA explicable; ‘role’ aquí no indica rol de una party.",
    "W4409418953": "El título estudia dinámicas de género y adopción de marcas tecnológicas desde una perspectiva sociocultural; no anuncia un mecanismo formal transferible de parties y roles.",
    "W4409521072": "El objeto es una revisión filosófica de enriquecimiento entre trabajo y familia; no presenta modelado formal de parties, roles o asignaciones.",
    "W4411614679": "El título describe un ecosistema de e-learning para alfabetización digital y sanitaria de adultos mayores; no anuncia mecanismo Party–Role.",
    "W4413518319": "El título trata límites éticos difusos en IA, sin identificar parties, asignación o ejercicio de roles como mecanismo.",
    "W4413680168": "El objeto es un marco colectivo de evaluación ética de IA; el título no especifica una estructura de parties, roles o participación.",
    "W4415369499": "El título clasifica startups de crowdfunding; no anuncia modelado de una relación Party–Role.",
    "W4415584801": "El objeto es explicación teleológica para evaluar IA de propósito general; no se enuncia un modelo de parties y roles.",
    "W4415727275": "El título ofrece una perspectiva de ciclo de vida para sistemas de IA; no identifica una estructura de parties, roles o autoridad.",
    "W4416148489": "El caso trata la disciplina de ingeniería de software y sus silos, no un modelo conceptual de parties y roles.",
    "W4416148550": "El registro son actas de una conferencia interdisciplinaria de humanismo digital; el título no identifica un mecanismo Party–Role.",
    "W4416665968": "El título discute filosóficamente a ingenieros y aprendizaje automático, sin un mecanismo explícito de identidad o asignación de roles.",
    "W4414647764": "El objeto es una revisión multivocal sobre sostenibilidad y transición digital; no se anuncia modelado de parties y roles.",
    "W7130622159": "Reutilizo la E1 titular ya registrada en R4: predicción de sepsis es el objeto explícito y no aparece un mecanismo Party–Role transferible.",
    "W7131117440": "El objeto es una ontología de salud de ecosistemas forestales, plagas y árboles; no se enuncia una relación de parties y roles.",
    "W7139962046": "El trabajo automatiza ingestión de datos heterogéneos en un dataspace; el título no identifica parties, roles o participación como mecanismo.",
    "W7141531196": "El título es una revisión de pedagogía y evaluación de educación ética en IA; no modela parties ni roles.",
    "W7152533562": "El objeto es promover una dieta vegetal en niños pequeños; el título no plantea un modelo formal de parties y roles.",
    "W7153315843": "El título trata definiciones y requisitos de interoperabilidad de materiales y manufactura; no identifica estructura Party–Role.",
    "W7155171902": "El objeto son enfoques de verificación semántica de resultados de minería financiera; no se anuncia modelado de parties y roles.",
    "W7162413334": "El tema es la simbolización en cultura digital; el título no presenta parties, roles o participación como mecanismo formal.",
    "W7165110032": "El marco contextualiza manifestaciones de síntomas de TDAH; el objeto es clínico y no se enuncia una estructura Party–Role.",
    "W7167098610": "El registro trata terminología de sistemas operativos Windows en diccionarios; no modela parties ni roles.",
    "W7167806904": "El título estudia género, turismo y perspectiva laboral; no anuncia un mecanismo formal transferible de parties y roles.",
    "W7170089580": "El objeto es modelar unidades fraseológicas; el título no identifica parties, roles ni relaciones organizacionales.",
    "W7196985574": "El registro es un estudio etnosemántico de léxico medicinal de una cultura concreta; no anuncia un mecanismo formal Party–Role.",
    "W7197011458": "El objeto es diálogo social y bienestar laboral en turismo; el título no presenta mecanismo formal de parties y roles.",
    "W7203565745": "El título describe monitoreo de pacientes con trastorno bipolar; no se anuncia modelado de parties y roles.",
    "W7203788056": "El registro es una obra general de métodos de investigación en línea; no identifica mecanismo Party–Role.",
    "W7204083777": "El objeto es desarrollar libros digitales de referencia para una economía verde; no se enuncia estructura de parties y roles.",
    "W7210035215": "El título identifica un volumen de memorias institucionales, no una obra o mecanismo Party–Role concreto.",
    "W7213455835": "El trabajo es un análisis bibliométrico de adopción de IA, sin mecanismo de parties, roles o participación anunciado.",
    "W7214152392": "El objeto es probar sesgos en modelos de lenguaje; el título no anuncia una estructura de parties y roles.",
    "W7214658866": "El mecanismo es un modelo de transformadores para razonamiento temporal; no se enuncian parties, roles ni relaciones organizacionales.",
    "W7221749373": "El objeto es recuperar documentación técnica con RAG y modelos de lenguaje; no se anuncia un mecanismo Party–Role.",
    "W7222275395": "El título estudia estructuras cognitivas de consumidores de moda y búsqueda de recomendaciones; no modela parties y roles.",
    "W7226018768": "El objeto es conciencia e integración de información; no se enuncia una relación de parties y roles.",
    "W7239573396": "El título restringe el modelo a reconstrucción de modelos metabólicos genómicos; no se enuncia mecanismo de parties y roles.",
    "W7239659522": "El objeto es modelar información de terapia CAR T; el título no presenta una estructura Party–Role.",
    "W7240209020": "El registro es la introducción a un taller de ingeniería de requisitos colectiva, no una propuesta de parties y roles identificable.",
    "W7250545197": "El trabajo extrae términos tecnocientíficos de documentos; el título no anuncia modelado de parties y roles.",
}

def norm(v):
    v = unicodedata.normalize("NFKD", v or "").casefold()
    return " ".join(re.findall(r"[a-z0-9]+", v))

def doi(v):
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", (v or "").strip(), flags=re.I).lower()

def main():
    source = list(csv.DictReader(SOURCE.open(encoding="utf-8-sig")))
    rows = [r for r in source if r["disposicion_editorial"] == "RESUMEN_TEXTO_NECESARIO"]
    idmap = {r["citante_id"].lower(): r["citante_id"] for r in rows}
    doimap = {doi(r["doi"]): r["citante_id"] for r in rows if doi(r["doi"])}
    titlekeys = {r["citante_id"]: (norm(r["titulo"]), norm(r["autor_inicial"]), r["anio"]) for r in rows}
    root = R.parents[3]
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    refs = {r["citante_id"]: set() for r in rows}
    basis = {r["citante_id"]: set() for r in rows}
    for f in filter(None, files):
        if f.startswith(str(R.relative_to(root))):
            continue
        p = root / f
        if p.suffix not in {".csv", ".tsv", ".json", ".jsonl", ".md", ".txt", ".yaml", ".yml", ".toml", ".xml"}:
            continue
        try:
            raw = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        low = raw.lower()
        fids = set(re.findall(r"\bw\d{5,12}\b", low)) & idmap.keys()
        for i in fids:
            refs[idmap[i]].add(f)
            basis[idmap[i]].add("ID exacto")
        fdois = set(re.findall(r"10\.\d{4,9}/[^\s\"<>;,\]\}]+", low))
        for d in fdois:
            d = doi(d.rstrip("."))
            if d in doimap:
                refs[doimap[d]].add(f)
                basis[doimap[d]].add("DOI normalizado exacto")
        nt = norm(raw)
        for i, (t, a, y) in titlekeys.items():
            if t and t in nt and (not a or a in nt) and (not y or y in nt):
                refs[i].add(f)
                basis[i].add("título+autor inicial+año exactos")
    out = []
    for r in rows:
        i = r["citante_id"]
        ars = ";".join(sorted(refs[i]))
        match = ";".join(sorted(basis[i]))
        if i in E1:
            decision, reason = ("E1_REUTILIZADA_R4" if i == "W7130622159" else "E1_PROPUESTA_TITULAR"), E1[i]
        elif i in {"W1591703124", "W1598846611", "W1751493610", "W1967415000", "W1975495902", "W1987823353", "W2022138333", "W2029781600", "W2075514678", "W2148584286", "W2222225726", "W2257198024", "W2523020607", "W2606728753", "W2776146009", "W2792930145", "W4243668134", "W4246608295", "W4414985106", "W4416361313", "W4416414570", "W4417170182", "W54407795", "W7141548799", "W7197693621", "W7208725494", "W7239533292", "W7242604840", "W80044280"}:
            decision = "P_TITULAR_A_RESUMEN"
            reasons = {
                "W1591703124": "El título combina interoperabilidad organizacional, sistemas multiagente y desarrollo dirigido por modelos; hay una estructura organizacional potencial que debe verificarse en el resumen.",
                "W1598846611": "El título trata explícitamente roles como affordances en la interacción entre objetos; falta determinar si el rol es una relación transferible a parties o una noción interna del modelo de objetos.",
                "W1751493610": "El contraste ontológico entre organizaciones y personas jurídicas puede precisar identidad de party y nivel colectivo; el título no basta para fijar el mecanismo.",
                "W1967415000": "La minería de roles para recomendación de servicios plantea una asignación computacional; el resumen debe aclarar si el rol se asigna a un usuario/party o solo agrupa perfiles para recomendación.",
                "W1975495902": "El análisis de colaboración e interacción en groupware puede modelar participantes y relaciones; falta comprobar si define esos elementos formalmente.",
                "W1987823353": "La minería de roles consciente del contexto puede implicar asignación a usuarios; falta comprobar si modela parties reales o clústeres de recomendación.",
                "W2022138333": "La minería escalable de roles en servicios podría ofrecer reglas de asignación; el resumen debe distinguir roles de parties de clases latentes de recomendación.",
                "W2029781600": "El título combina rol y recomendación contextual; falta identificar si el rol es una relación de una party o una categoría algorítmica de preferencias.",
                "W2075514678": "El lenguaje se basa en organizaciones; el resumen debe mostrar cómo representa agentes, membresía y funciones dentro de la organización.",
                "W2148584286": "El modelo de trabajo colaborativo y productos en groupware puede distinguir participantes y funciones; faltan sus definiciones y relaciones concretas.",
                "W2222225726": "El título diferencia roles funcionales y semánticos en modelado conceptual; falta el pasaje que defina portador, asignación y alcance de cada noción.",
                "W2257198024": "La organización escalable de agentes puede aportar estructura, membresía o roles; el resumen debe separar agentes de parties organizacionales.",
                "W2523020607": "El algoritmo de minería de roles para recomendación es una señal técnica; falta verificar si modela asignación de roles a parties o solamente segmentos de usuarios.",
                "W2606728753": "El título anuncia actualización de roles con contexto; falta comprobar el sujeto de asignación, las condiciones y la semántica del rol.",
                "W2776146009": "La actualización contextual de roles para IoT podría modelar cambios de asignación; falta identificar parties, vigencia y diferencia entre rol y perfil de servicio.",
                "W2792930145": "Una ontología jurídica nuclear basada en relaciones jurídicas puede distinguir sujetos y posiciones; faltan clases y relaciones exactas del texto.",
                "W4243668134": "El modelado AOR y la ingeniería orientada a agentes pueden formalizar actores, relaciones y procesos; falta identificar el mecanismo reutilizable para parties y roles.",
                "W4246608295": "El título vuelve a anunciar actualización de roles en minería contextual; debe cotejarse como obra/edición independiente y revisar si sus asignaciones se aplican a parties.",
                "W4414985106": "El modelo pregunta quién sabe qué dentro de organizaciones de software; puede distinguir parties y capacidades, pero faltan los tipos y relaciones definidos.",
                "W4416361313": "Los requisitos de supervisión humana y brechas de responsabilidad pueden afectar asignación y ejercicio; falta verificar si el texto formaliza parties, roles y responsabilidades.",
                "W4416414570": "La taxonomía de intermediarios financieros podría delimitar tipos de participantes y funciones; debe comprobarse si describe mecanismos formales y no solo arquetipos conductuales.",
                "W4417170182": "El trabajo de equipos humano–IA con árboles de comportamiento podría asignar funciones a agentes; falta distinguir agentes artificiales de parties y responsabilidades humanas.",
                "W54407795": "El título enlaza un diagrama causal con un Object-Role Model; falta comprobar qué clases de objetos y relaciones adopta y si son aplicables a parties.",
                "W7141548799": "La autenticación de identidad autosoberana puede aclarar identidad y credenciales de una party; falta comprobar si también modela roles o relaciones de participación.",
                "W7197693621": "El título identifica vendedores como participantes de plataformas; falta saber si el valor de actor se representa como tipo/rol y cómo se asigna a la party.",
                "W7208725494": "La entrega fija una versión de ontologías jurídicas; falta identificar sus clases de party, tipos jurídicos y relaciones antes de determinar pertinencia.",
                "W7239533292": "La ontología núcleo jurídica aplicada a contabilidad puede formalizar sujetos y relaciones; el texto debe precisar qué distinciones son transferibles.",
                "W7242604840": "La combinación de ontologías y sistemas multiagente en un gemelo digital podría contener tipos de agentes y relaciones; falta comprobar si representa parties organizacionales.",
                "W80044280": "El marco Nomos de requisitos jurídicos puede formalizar obligaciones y sus titulares; falta determinar si el modelo distingue parties, roles y autoridad.",
            }
            reason = reasons[i] + " No es inclusión formal: permanece como pase titular sujeto a lectura."
        else:
            decision = "AMBIGUA_A_RESUMEN_TEXTO"
            reason = f"El título ({r['titulo']}) no basta para decidir pertinencia ni exclusión. Falta resumen o texto que muestre si el objeto o método formaliza una party, identidad, rol, asignación, relación o participación; no infiero el contenido ausente."
        prior = {
            "W7130622159": "E1 de etapa 1 por título en citas-entrantes-r4-20261220/cribado-r4.csv; se reutiliza sin nueva lectura.",
            "W2154107215": "DUDOSO_EN_ESPERA en consultas-modelado-conceptual-20261218/decisiones_titulo.csv; pendiente de resumen/texto.",
            "W2016310468": "DUDOSO_TITULO en registro-segunda-lectura.csv; D→P aparece solo como propuesta no final, no como decisión de selección.",
        }.get(i, "Coincidencia de identidad en artefactos de búsqueda/cobertura; no se localizó otro dictamen de selección reutilizable.")
        out.append({
            "fecha_revision_cdmx": "2026-12-21",
            "citante_id": i, "doi": r["doi"], "titulo": r["titulo"], "anio": r["anio"],
            "autor_inicial": r["autor_inicial"], "semillas_origen": r["semillas_origen"],
            "localizador_r5": r["localizador_r5"], "coincidencia_archivada": match or "sin coincidencia ID/DOI/título+autor+año exacta",
            "archivos_archivados": ars, "disposicion_previa_archivada": prior,
            "decision_titular_aditiva": decision, "motivo_titular": reason,
            "limite": "Capa editorial no oficial; no modifica cribado, recibos, selección ni E-05.",
        })
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader(); w.writerows(out)
    print(f"generado {OUT.name}: {len(out)} filas")

if __name__ == "__main__":
    main()
