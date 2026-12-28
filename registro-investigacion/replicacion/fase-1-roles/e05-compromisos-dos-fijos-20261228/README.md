# E-05 · Tres inclusiones parciales y una reserva; dos identidades fijas

Base [#444](https://github.com/xiidigital/PartyRole-Spec/pull/444), commit `3aa2db2a6b5848cde1e6af646985f146d6a9cd18`. Las dos primeras identidades están en la priorización por título de #442, fuera de la cohorte fija y sin dictamen de selección previo. Se cotejaron dos originales completos y una lectura independiente de los mismos ejemplares; no se publican los PDF ni extractos protegidos.

## W2139056146 · El-Menshawy, Bentahar y Dssouli

*Verifiable Semantic Model for Agent Interactions Using Social Commitments*, LADS 2009, LNAI 6039 (2010), pp. 128–152. [Copia alojada por el coautor](https://users.encs.concordia.ca/~bentahar/Publications/LADS%202010%20%28Springer%29.pdf), HTTP 200, 25 pp, 555.210 bytes, SHA-256 `a043a93c27930ff0b38c5da8f47a9ae69ba58807d2a78472c261a37e412deb06`. El DOI de índice `10.1007/978-3-642-13338-1_8` no consta impreso en el ejemplar; no se afirma equivalencia de versión o binaria con VOR. Copyright Springer-Verlag Berlin Heidelberg 2010, sin licencia de redistribución acreditada.

§2, PDF pp. 4–5 / impresas 131–132: distinción deudor/acreedor y estados de compromiso. §3, PDF pp. 13–14 / impresas 140–141: asignación y delegación se modelan mediante compromisos nuevos con contrapartes y condiciones relacionadas. §5: verificación del modelo, no ejecución real. **I parcial conceptual externa**, etapa 2; RQ-03/04/05, P en etapa 1. No demuestra identidad persistente de una parte, regla general de instancia de rol, autoridad jurídica ni ejercicio efectivo.

## W2795096336 · Papi, Hübner y de Brito

*Instrumenting Accountability in MAS with Blockchain*, CEUR-WS Vol. 2051, paper 2 (2017), [PDF de actas](https://ceur-ws.org/Vol-2051/paper2.pdf), HTTP 200, 15 pp, 492.421 bytes, SHA-256 `4d603d1fe5fe5fcfc13d3d74afea76b7fadd0f38241a37348acca924d19edb0a`. Sin DOI impreso o indicado en la proyección de #442; licencia particular de redistribución no acreditada, original conservado fuera de Git. §3, PDF pp. 5–11, aborda infraestructura de registros y responsabilidad; §4 pp. 11–12, propone un ejemplo de constructores y compromisos; §5 p. 13, límites de infraestructura sin modelo organizacional. No acredita modelado formal autónomo de party-role ni verdad de lo registrado, identidad persistente, mandato o acto real. **P provisional como comparador externo de accountability**; no se agrega al piloto ni al catálogo ni cuenta como I. La lectura independiente confirmó esa reserva. La huella comunicada inicialmente para este miembro contenía una errata de un carácter; el ZIP íntegro cotejado y los bytes de ambos ejemplares son consistentes con las huellas de este expediente.

## W2908020756 · Martina De Sanctis (cohorte fija)

*Dynamic Adaptation of Service-Based Systems: a Design for Adaptation Framework*, tesis, febrero de 2018. [Registro institucional exacto](https://iris.unitn.it/handle/11572/368603) (DOI de índice 10.15168/11572_368603, derechos reservados) y [PDF del sitio de la autora](https://martinadesanctis.bitbucket.io/publications/PhD-Thesis_MartinaDeSanctis.pdf), HTTP 200, 274 páginas físicas, 3.423.993 bytes, SHA-256 `816ed00d12da2ab5f1286f478e66a377bf30ac3e751172931aedfe8a1573b7b8`. DOI no impreso en el PDF; coincidencia bibliográfica no prueba equivalencia binaria. El archivo no se redistribuye.

Dos lecturas concordantes: §6.4.1, definiciones 20–24, impresas 150–152/PDF 168–170, define entidad capaz de múltiples roles, tipos de rol e instancias identificadas con su estado y acciones, y tipos/instancias de ensamble que agrupan instancias. **I parcial** RQ-03/04/05; no resuelve identidad persistente del actor, continuidad tras cambios o rectificación, mandato, autoridad jurídica ni ejercicio real. W de la cohorte fija, P en etapa 1, I en etapa 2.

## W3013986085 · Capezzuto, Tarapore y Ramchurn (cohorte fija)

*Anytime and Efficient Coalition Formation with Spatial and Temporal Constraints*, preprint [arXiv 2003.13806](https://arxiv.org/abs/2003.13806), v3 (13-08-2020), ficha con licencia CC BY 4.0; [sitio del autor](https://lcpz.gitlab.io/) vincula preprint y capítulo EUMAS 2020, pp. 589–606, DOI editorial de índice 10.1007/978-3-030-66412-1_38. [PDF arXiv](https://arxiv.org/pdf/2003.13806), HTTP 200, 18 pp, 267.330 bytes, SHA-256 `296808c80e134149d73d36751fc162954ebf5cee9378f4aea643be800954ba70`. El DOI no aparece impreso; no se atribuye licencia ni equivalencia binaria del preprint a la versión editorial.

§1 nota 1 y §2.1–2.2 (PDF pp. 1–3) conceptualiza coalición de agentes orientada a tarea y distingue asignaciones agente–tarea y coalición–tarea con contexto temporal. La segunda lectura inicialmente propuso E2 por ausencia de rol independiente, pero al cotejar el criterio explícito del precedente [#436](https://github.com/xiidigital/PartyRole-Spec/pull/436), W3138187926 (2021), concluyó que el mecanismo de agrupación y adscripción contextual se aceptó allí como I parcial aun sin rol reificado. La aplicación consistente es **I parcial comparativa, no independiente**, RQ-03/04. Se conserva la relación temática y autoral con 2021, con distinto título y canal; no hay equivalencia documental entre ambos trabajos ni doble crédito conceptual. No se reproduce algoritmo ni se infiere rol reificado, persistencia, mandato o ejercicio. W fija P en etapa 1, I en etapa 2.

## Resultado condicionado

Tres altas exactas en piloto y catálogo (SRC-0435/0436/0437); una reserva externa no se incorpora a maestros. De integrarse: 892 filas de piloto, 308 I globales, 420 fuentes; 280 I fijas y 28 externas. Selección fija **812/2.346 (34,61 %), 1.534 P/A** (1.523 P, 11 A), dos nuevas I fijas. La proporción de cohorte no mide toda la Fase 1. Citas acreditadas de #444: 288/308 recibos y 289/308 listas en el nuevo denominador; sin nuevas capturas ni saturación. Originales resguardados; tesis y manuscrito Springer privados, preprint separado sujeto a licencia de su versión.

Reproducción sin red desde el checkout:

```sh
python registro-investigacion/replicacion/fase-1-roles/e05-compromisos-dos-fijos-20261228/verificar.py --repo . --candidate-dir . --pruebas
```

El verificador ancla la base exacta, conserva filas históricas, comprueba pertenencia fija por identidad (el estado de la instantánea histórica no sirve por sí solo para calcular el corte vigente), separación I/P, vínculo bibliográfico, prioridad externa y huellas de maestros. Los dos W fijos no aparecen en el piloto ni el catálogo de base; no se vuelve a contar W3138187926. No necesita originales protegidos ni sustituye la lectura científica.
