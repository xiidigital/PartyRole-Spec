# E-05 · Trece decisiones de recuperación exacta

Base integrada [#383](https://github.com/xiidigital/PartyRole-Spec/commit/089e558d95b6cbb204dbad7417cdcf84d46c8651); [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3). La cohorte fija tiene 2.346 claves. Se incorporan **9 I parciales, 3 D bibliográficas y 1 E1**. Se conservan explícitamente los tres supervivientes P. 16 filas nuevas en el piloto, no 16 decisiones; tres filas P no cuentan como definitivas.

## Inclusiones parciales

- **W2574801296 / SRC-0336**: Network Organization Paradigm: Synergistic Effect on the Productivity of a Collaborative Organization. pp.2–4 Defs. 2–5,9. W2574801296.
- **SRC-S-0087 / SRC-0337**: Theorizing Regulatory Intermediaries: The RIT Model. p.3; §§1.1–1.2 pp.8–10; §§2,3.2 pp.13–16,20–22. SRC-S-0087 / W2596228668.
- **W2647408970 / SRC-0338**: Verteilte kontinuierliche Einsatzplanung in Dynamischen Virtuellen Kraftwerken. §9.2.1 pp243–244/PDF263–264, tabla9.1. W2647408970.
- **W7166687330 / SRC-0339**: Toward an Effective Organizational Adaptation in Multi-Agent Systems: A Model Based on Markov Decision Processes. §2 p3, §3.2 p7, p21. W7166687330.
- **W3211445425 / SRC-0340**: VAST: Value Function Factorization with Variable Agent Sub-Teams. §4.1 p4. W3211445425.
- **W2183829215 / SRC-0341**: Genetic Algorithm Aided Optimization of Hierarchical Multi-Agent System Organization. §1 p2, §3.1 pp5–6, §§7.1–7.2 pp28–29. W2183829215.
- **SRC-S-0672 / SRC-0342**: Locke on Individuation and Identity. §§1–3 pp237–242/PDF2–7. SRC-S-0672 / W3176030388.
- **W28160164 / SRC-0343**: Evolutionary Organizational Search (Extended Abstract). §1 p1329/PDF1, §2 p1330/PDF2. W28160164.
- **W4309569911 / SRC-0344**: Étude de différentes configurations d’autoconsommation collective de l’énergie à l’échelle du quartier et à l’aide de la simulation multi-agent. §4.2–4.2.1 pp486–487/PDF11–12, §5.1 p489/PDF14. W4309569911.

Los motivos completos, límites, DOI, versiones y pasajes constan en los CSV y `fuentes-textuales.json`. Se hizo segunda lectura directa de los mismos bytes exactos de cada original; no se presume descarga independiente ni equivalencia de manifestaciones. Las dos copias CC BY 4.0 se preservan en `ref/pub/pdf/`, idénticas al original, con atribución; las otras siete permanecen en custodia privada, no se redistribuyen.

## Duplicados y exclusión

- SRC-S-0019 → SRC-S-0021 y SRC-S-0878 → SRC-S-0872: cuatro DOI deliberadamente cotejados en Crossref y registros archivados, metadatos bibliográficos concordantes, ambas parejas con DOI distintos, no duplicado de archivos. Se registra discrepancia de fecha en Ugwu y primer folio JSTOR. Los cuatro DOI se conservan.
- W2250713304 → W2268617385: mismo trabajo AAMAS 2015, título abreviado vs título de actas y cuatro autores, pp.1705–1706, resumen idéntico corroborado en raw. No se acredita identidad binaria ni texto íntegro.
- W2508474423: etapa 1 E1 basada en objeto inequívoco del resumen de edición exacta, no en título ni denegación del PDF. Cotejo independiente por SHA de resumen. W1480865297 mantiene P porque el resumen permite asignación de un conjunto de argumentos a un agente; no se excluye por objeto sin aclarar el mecanismo.

Otros P: W4391591831 (diferencia de autores y título entre raw y preprint), SRC-S-0707 (HTML pertinente, falta copia verificable/permiso), W4214893372 (agrupación descriptiva sin mecanismo transferible), SRC-S-1071 (libro restringido prioritario). Ni una gestión de acceso ni una reserva equivalen a decisión científica.

## Proyección y reproducibilidad

**710/2.346 (30,26%), 1.636 pendientes**, 776 filas del piloto, 327 del catálogo, 232 I globales, 182/232 recibos terminales y 50 sin terminal. Histórico 178/198 inalterado. Las bibliografías textuales (por ejemplo 22 referencias CEUR, 67 RIT, 21 TR y 6 abstract AAMAS) son localizadores, no consultas de citas entrantes ni nuevos recibos. No declarar cero referencias, saturación ni cierre de fase. `verificar.py` comprueba el prefijo, las 13 decisiones, las claves de cohorte, extractos de alias y las dos copias públicas exactas sin red. Las copias privadas no están en Git y se verificaron aparte; no reconstruir ni solicitar descargar de nuevo.
