# Tres inclusiones parciales de E-05 con manifestación y licencia fijadas

## Alcance

Sobre el candidato local reencadenado #470 (`ca6a54423bebd281a11231fac1b0371a9dec7617`), que conserva como ancestro su head público anterior, se proponen tres inclusiones parciales de etapa 2 para claves que permanecían P en la cohorte fija. La etapa 1 se conserva P. Las lecturas de pertinencia y sus límites constan en [#131, comentario 8206666652](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8206666652); las puertas pendientes de manifestación, acceso y derechos se resolvieron con archivos y páginas oficiales ya disponibles en la sesión. Los identificadores SRC-0455–0457 se reservaron en [#76, comentario 8208680029](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8208680029).

La propuesta no cambia el criterio E-05 ni añade obras al universo fijo. Tampoco afirma persistencia de una adscripción, autoridad jurídica, mandato, acto válido o ejecución real. Los mecanismos se presentan como evidencia parcial dentro del alcance de cada texto.

## Identidades y alcance propuesto

| Clave fija | Fuente y manifestación | Evidencia parcial delimitada | Límite expreso |
|---|---|---|---|
| **W7150830168 → SRC-0455** | Li, Liu, Pandey y Srikanth, *OntoKG: Ontology-Oriented Knowledge Graph Construction with Intrinsic-Relational Routing*, arXiv `2604.02618v1`, fechado el 3 de abril de 2026. DOI `10.48550/arXiv.2604.02618`. PDF de 16 páginas, 835.016 bytes; SHA-256 `4c749ba6aee4597f8d0f0fb0342f283508d89557c1d16ef249f33e143de610ef`. Licencia CC BY 4.0 declarada en la ficha de esa versión. | §§2.2, 3.1, 4.4 y 5.1: separación entre propiedades intrínsecas y relacionales, módulos, atributos y aristas; calificadores y campos de afiliación/cargo como ejemplos de propiedades. | Comparador de representación de propiedades y relaciones; no identifica una instancia persistente de adscripción ni prueba autoridad, mandato o acto. |
| **W4380086090 → SRC-0456** | Mämmelä, Riekki y Kiviranta, *Loose Coupling: An Invisible Thread in the History of Technology*, *IEEE Access* 11 (2023), pp. 59456–59482. DOI `10.1109/ACCESS.2023.3284685`. La ficha VTT identifica la versión final del editor. El PDF preservado contiene únicamente las páginas físicas 2–28 del archivo de 28 páginas del portal: las 27 páginas del artículo, impresas 59456–59482. 1.424.132 bytes; SHA-256 `067b4f80f6779148b9e1a2db8d30690092ba6d3a39226690c603e638ab85abd9`. La primera página del artículo declara CC BY 4.0. | §§I, II-B y V, pp. impresas 59457, 59464–59465 y 59476–59477: comparación de agentes y coordinación vertical y horizontal, con autonomía acotada. | No formula una adscripción de partes a roles. Se excluyó la cubierta institucional VTT; el texto extraído de las páginas 2–28 coincide byte a byte con la extracción del mismo tramo del archivo completo. No se consultó una segunda copia de Oulu porque el artículo exacto ya estaba preservado. |
| **W4406802503 → SRC-0457** | Bettaz y Maouche, *Towards an Ontological-based CIM Modeling Framework for IoT Applications*, *Informatica* 48(4) (2024), pp. 663–684. DOI `10.31449/inf.v48i4.5845`. PDF editorial OJS de 22 páginas, 849.927 bytes; SHA-256 `f6ea694bec6af99a2497709d191b858e762584da74d67e53053c4de67ce5d99f`. La ficha OJS declara CC BY 3.0. | §§5.3–5.7, 6, 7.3–7.5 y 10.2.1: trata roles, compromiso, `Assignment` frente a `Responsibility`, capacidad y operación. | Se conservan las tensiones entre la partición de proveedor/consumidor y el texto, y entre `Role`/`Subkind` y los predicados RDF impresos. No se afirma consistencia ni conformidad. La fila de metadatos de la identidad fija y la cita autogenerada OJS muestran 2025; el PDF y el volumen imprimen 2024. Se registran ambos años sin cambiar la identidad DOI/volumen. |

## Preservación y derechos

Los tres PDF se conservan bajo `ref/pub/` con sus identificadores SRC. No se incluyeron HTML de la ficha, credenciales ni fuentes restringidas.

- **SRC-0455**: PDF exacto de arXiv v1, bytes sin modificación; atribución a Yitao Li, Zhanlin Liu, Anuranjan Pandey y Muni Srikanth. Licencia CC BY 4.0: <https://creativecommons.org/licenses/by/4.0/>.
- **SRC-0456**: archivo del artículo reconstruido únicamente con las páginas físicas 2–28 del PDF VTT (eliminada la cubierta institucional de la página 1). La extracción conserva el contenido del artículo; con `pdftotext 25.03.0 -layout`, su texto (213.552 bytes; SHA-256 `7227cf48e40f52d1b4046fc5fa6790efd84072234ae18837450b7fa4aa5ce4ff`) coincide byte a byte con el tramo físico 2–28 del archivo VTT. Se extrajo con `pypdf 6.21.4`. Atribución a Aarne Mämmelä, Jukka Riekki y Markku Kiviranta. El artículo declara CC BY 4.0 en su primera página: <https://creativecommons.org/licenses/by/4.0/>. No se redistribuye la cubierta.
- **SRC-0457**: PDF OJS preservado sin modificar; atribución a Mohamed Bettaz y Mourad Maouche. La ficha de la revista declara CC BY 3.0: <https://creativecommons.org/licenses/by/3.0/>.

La versión, procedencia, evidencia de licencia, extracción de SRC-0456, tamaños y SHA-256 se registran en `manifest.json`. El manifiesto no convierte las fichas en licencias de otras manifestaciones.

## Otras trece propuestas que permanecen P

De las 16 I parciales separadas en el lote anterior, siguen P W1816593978, W4309648030, W2271630994, W7235830506, W2810426850, W2928296830, W7148305360, W136459803, W2298390610, W2939138998, W4396628904, W27809497 y SRC-S-1083. Sus límites pendientes de versión, acceso, autorización o equivalencia no se resuelven aquí. SRC-S-0358, SRC-S-1103 y SRC-S-1108 también permanecen P; en particular no se fuerza E2 para SRC-S-0358.

## Proyección condicionada y orden

El predecesor acumulado #470 proyecta 843/2.346 decisiones (285 I, 501 E1, 42 E2 y 15 D), 1.503 pendientes (1.492 P y 11 A), 316 I globales, 927 filas de piloto y 435 fuentes. Si se integra este delta, la proyección acumulada pasa a 846/2.346 (288 I, 501 E1, 42 E2 y 15 D), 1.500 pendientes (1.489 P y 11 A), 319 I globales, 930 filas de piloto y 438 fuentes. Son cifras condicionales, no el estado actual. No se modifican listas, recibos ni otras métricas de citas.

El verificador ancla al predecesor acumulado exacto #470 (`ca6a54423bebd281a11231fac1b0371a9dec7617`) y exige que el head publicado y reencadenado #471 (`d74937254d54f1b7a97bd60eef6599cb9d9fff20`) sea ancestro del candidato local, que contiene ese predecesor en su ascendencia real. Comprueba que la proyección condicional coincide campo por campo con los conteos calculados para el candidato. Las otras trece propuestas del paquete anterior permanecen P. No se publica como estado integrado. La revisión automática limpia de #470 en su head `9a7571678c73dd93e03908145d18175d2f2ddbcf` no es una aprobación formal ni una fusión.

## Conciliación de bitácora

El head publicado #471 `d74937254d54f1b7a97bd60eef6599cb9d9fff20` conserva una cola de 1.995 líneas; 1.992 repiten líneas que ya estaban en el historial de #470. La conciliación local mantiene intacto el prefijo del candidato #470 corregido (incluida la nota de IDs de #469) y conserva una vez el apunte histórico de 39 identidades de #470 y la entrada de #471. El verificador rechaza una copia duplicada de esa cola; el head publicado #471 permanece como segundo padre del merge local.

## Verificación

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/e05-i-parciales-licencia-20261230/verificar.py --pruebas
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-i-parciales-licencia-20261230/SHA256SUMS
```

El verificador usa solo la biblioteca estándar de Python y Git. Comprueba que las tres claves estaban P y sin fila de piloto en la base, que las filas añadidas conservan etapa 1 P y proponen etapa 2 I, que las demás filas maestras no cambiaron y que la base es antecesora del head exacto. La ejecución completa compara los PDF con el manifiesto leyendo los blobs del `HEAD` exacto; no necesita expandir los archivos PDF al árbol de trabajo. `--skip-pdf-bytes` omite esa comprobación de forma explícita y la salida lo marca como omitido. La comparación del texto de SRC-0456 se ejecutó por separado con `pdftotext -layout`; no es una validación científica adicional.
