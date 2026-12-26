# Citas entrantes dirigidas de cinco identificadores W

Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Corte de identificación: `1bc0efa80c7d75725ad5e12da762ad0cfe541acf` (#363). Captura del 26 de diciembre de 2026, 12:23 CDMX. Una primera página por cada W de las siete I posteriores al censo histórico de 198. No se consultaron otros identificadores, no se paginó la respuesta parcial y no se usó Scopus.

**Protocolo.** OpenAlex, recurso `/works`; filtro literal `cites:<W>,to_publication_date:2026-12-12`; `per_page=100`, `page=1`; selección `id,doi,title,publication_year,authorships`. El registro conserva URL sin credenciales, fechas, estado, total declarado, conteo devuelto, huella SHA-256 del original preservado privadamente y de su proyección publicada, y condición de continuidad. Los datos de autenticación no se conservan. El proveedor respondió mediante paginación por número de página; no apareció cursor opaco.

**Identidad y antecedentes.** Los cinco W tienen correspondencia documental en R2, blob `79875855b25c73aecfe463475dea9e38cecc441e`, con los localizadores exactos de `seed-identities.csv`. Las obras aparecían como citantes de otras semillas; esto no constituye recibo propio para ellas. El cotejo de las anclas del censo anterior se conserva en el expediente de delta de siete I. W3003391406 (2019) y W3003503245 (2018) son W independientes. W2166117557 identifica la obra bibliográfica del manuscrito de autor cotejado, no prueba equivalencia editorial con esa manifestación; W2108234081 es la tesis de Guizzardi, históricamente SRC-029. El registro de citas indexadas no equivale a cobertura por edición o a bibliografía impresa.

| Semilla | Total declarado | Filas devueltas p. 1 | Estado de la consulta |
|---|---:|---:|---|
| W3003391406 | 5 | 5 | Terminal respecto al total declarado y filtro de corte |
| W2098162728 | 39 | 39 | Terminal |
| W2166117557 | 34 | 34 | Terminal |
| W3003503245 | 3 | 3 | Terminal |
| W2108234081 | 1.361 | 100 | Parcial; no se pidió otra página |

Las cinco respuestas tienen HTTP 200. Resultan 181 apariciones de arista semilla→citante y 181 pares dirigidos distintos sobre 173 W citantes diferentes. Siete citantes aparecen bajo más de una semilla, sumando ocho apariciones repetidas entre listas; se conservan las relaciones dirigidas distintas. Los totales declarados suman 1.442, no equivalen a filas observadas ni a W únicos del universo global.

**Efecto documental.** Cuatro recibos terminales del índice se incorporan al corte ampliado de 205 I, partiendo de los 178 ya acreditados del histórico 198: 182/205 con recibo terminal del índice, 23 sin terminal acreditado, uno de esos 23 con primera página parcial comprobada (100/1.361; quedan 1.261 resultados declarados sin observar). Las siete incorporaciones del corte anterior y el censo de 198 no cambian como registro histórico; ninguna arista adjudica relevancia ni elegibilidad. El denominador científico 2.346 y las decisiones del piloto permanecen intactos; no se afirma saturación. No se confunden recibos propios, citas incidentales ni equivalencia editorial.

**Custodia y reproducción.** Las cinco respuestas completas del índice se conservan en el paquete privado autorizado con huellas del original. Por contener cadenas de afiliación y contacto personal no se redistribuyen. `proyeccion/` contiene únicamente los campos necesarios para reproducir las aristas: W, DOI, título, año, nombres bibliográficos y metadatos de conteo/página; se omiten todos los demás campos de autoría, afiliación y contacto. El registro `run.json` fija huellas originales y públicas y `citing-pairs.csv` registra los pares. La proyección no se presenta como respuesta cruda. Ejecutar:

    python verify.py
    sha256sum -c SHA256SUMS

Para comprobar además la identidad exacta contra R2, indicar la raíz del corte con `--snapshot-dir`. Los controles verifican el filtro, total, paginación, unicidad de pares y ausencia de credenciales en las URL. No repiten la consulta de red. `proyectar.py --private-originals-dir RUTA_AUTORIZADA` permite reproducir la proyección desde las cinco respuestas originales ya conservadas, sin publicarlas ni volver a consultarlas.
