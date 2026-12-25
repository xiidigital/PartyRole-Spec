# E-05 · seis identidades MATRIZ y cuatro recibos propios · 25-12-2026

Este lote parte de `main` `34d274100923a55c950d495798acbdd084a29103`, con #320 integrado. El cruce de identidad usa OpenAlex ID y DOI normalizado; no fusiona versiones ni infiere coincidencias por título. Las decisiones nuevas descritas aquí son propuestas del PR de este lote; todavía no modifican `main`.

Publicadas para revisión en [PR #321](https://github.com/xiidigital/PartyRole-Spec/pull/321); su estado queda condicionado a la revisión del head exacto.

## Selección y decisión

Las seis identidades constan como `MATRIZ / SIN_FILA_DEFINITIVA / P_PENDIENTE` en el corte congelado. El cruce con `cribado-1467.csv` encuentra una fila por ID, categorizada `NUEVA_SIN_COINCIDENCIA_EXACTA`, sin coincidencia en las 145 propuestas, R1–R5, piloto 326, 907, 364 ni E05_2241. En el piloto de `main` y el catálogo de fuentes no había filas para estos seis IDs.

| ID y DOI | Dictamen propuesto | Evidencia y alcance | Límite / estado |
| --- | --- | --- | --- |
| W111219300 · `10.1007/978-3-642-40972-1_30` | I, etapa 2 | Copia de autor completa; §2 y §2.1, p.2 interna; §2.2, pp.3–4; §2.3, pp.4–5; conclusión, p.7. Distingue roles, relaciones organizativas, ocupantes y cardinalidades, y especifica patrones de interacción. Segunda lectura independiente concordante. | El ejemplar de siete páginas no acredita identidad binaria con el capítulo editorial ni declara licencia. Comparador de roles y participación; no prueba identidad legal, autoridad, mandato ni reasignación dinámica. Copia no redistribuible, privada. |
| W1496126757 · `10.1007/978-3-642-10203-5_9` | P | Metadatos del capítulo de LNCS 5881, pp.98–112. | No hay resumen ni texto primario local; no se decide por título. |
| W1502679004 · `10.1007/978-3-642-03973-7_22` | P | Metadatos exactos y resumen secundario sobre dependencias en actividades de contratos electrónicos. | El resumen secundario no permite verificar partes, cláusulas ni mecanismo; no hay texto primario. |
| W1564001577 · `10.1007/978-3-540-85029-8_12` | P | Metadatos exactos y una ruta institucional para la versión publicada. | El único intento previo a esa ruta fue HTTP 503. Se conserva P y no se reintenta. |
| W1594773397 · `10.1007/978-3-319-11245-9_14` | I, etapa 2 | Preprint institucional TUD-SERG-2014-023, identificado como preprint del capítulo SLE 2014. §3.1, p.4 impresa; §3.2, pp.8–9; §§4–5, pp.10–13; §6, pp.16–17, según paginación interna. Formaliza roles ordenados/nombrados en relaciones, multiplicidades, tipos, restricciones y semántica que vincula nombres de rol con referencias de participantes. Segunda lectura independiente concordante. | Es preprint, no versión editorial. Comparador de modelado relacional y participación; no establece identidad persistente, asignación contextual/temporal, autoridad, mandato ni ejercicio. Derechos reservados; copia privada, no redistribuible. |
| W1597487941 · `10.1007/978-3-540-75254-7_20` | P | Metadatos editoriales del capítulo de LNCS 4696, pp.193–203. | El intento exacto a CiteSeerX respondió HTTP 404 y no produjo archivo. Una tesis relacionada no sustituye esta edición. No se reintentó. |

La selección y las dos I propuestas se apoyan en estructura afirmativa inspeccionable; los límites impiden trasladar sus resultados a identidad legal o autoridad general. Las cuatro P conservan el estado pendiente por los impedimentos individuales indicados. No se promueve ninguna por metadatos o falta de acceso. Las fichas con versión, pasajes, custodia y huellas están en `decisiones.csv`.

## Custodia

Los textos completos de W111219300 y W1594773397 permanecen en custodia privada de investigación; no se incluyen binarios en este paquete ni en Git. Ninguno ofrece licencia que permita redistribuir las copias cotejadas. El primero es una copia de autor que no acredita igualdad binaria con el VOR. El segundo se identifica explícitamente como preprint y su front matter reserva derechos. No se transfieren paginaciones del preprint a la edición editorial.

## Recibos entrantes de las cuatro I añadidas por #320

Se recuperó una página pública y no autenticada por cada ID: filtro `cites:<W>,to_publication_date:2026-12-12`, `per_page=100`, cursor inicial `*`, selección `id,doi,title,publication_year,authorships`. Las respuestas fueron HTTP 200 y terminales:

| Semilla | Resultados | SHA-256 de respuesta |
| --- | ---: | --- |
| W4386998813 | 3 | `47c5b2ec65565889f81b76a7dd4e0bed2402f0013d52ff91a813515d60e91395` |
| W4360845889 | 15 | `d21438c0986a29b99a277e8ac34c3cddc337d493fab41583ebe6fa9857d27aee` |
| W4285794235 | 16 | `edafb82bfb23c525d1e7602704c1a45d2ebb33d331dc73881d2855fa6bd82b18` |
| W2737869184 | 1 | `6adb25023b63ac034792fdd3136cfc8556adf1b9237f6a865e96d2372391c53b` |

El expediente conserva 35 pares dirigidos y 35 IDs citantes distintos; no hay claves de par duplicadas dentro de estas cuatro respuestas. W4360845889 cita W4285794235, que pertenece a la misma línea de trabajo anterior; esa arista no se cuenta como un modelo independiente. El cruce no examina elegibilidad de las obras citantes ni demuestra que una bibliografía esté completa. Para las 152 I que resultan tras #320, la cobertura es 151/152: queda pendiente ECGI. Si se integran las dos I propuestas aquí, el denominador posterior será 154; la cobertura proyectada es 151/154 y quedan tres recibos pendientes: ECGI, W111219300 y W1594773397. El manifiesto y el ledger deben coincidir en cada nombre de archivo bruto, byte, huella y total. Esta cobertura es distinta de decisiones de selección y no demuestra saturación.

## Balance

El saldo congelado anterior a #320 contenía 883 identidades MATRIZ. #320 integró cinco decisiones de esas filas y dejó 878 pendientes; las seis identidades de este lote están dentro de esas 878. Si las dos I propuestas se integran, MATRIZ quedaría en 876 pendientes y el histórico en 604/2.346 decisiones definitivas, con 1.742 pendientes. El piloto candidato pasa de 655 a 657 filas; el catálogo de fuentes, de 245 a 247. Los conteos candidatos del piloto serían 154 I, 473 E1, 14 E2, 3 D y 13 A; A se mantiene separado del denominador definitivo. Estos valores dependen de la revisión e integración del PR y no cambian `main` mientras tanto.

## Reproducción

Desde la raíz del repositorio:

```bash
python registro-investigacion/replicacion/fase-1-roles/matriz-e05-lote6-textos-recibos-20261225/verificar.py --repo .
python registro-investigacion/replicacion/fase-1-roles/matriz-e05-lote6-textos-recibos-20261225/verificar.py --repo . --self-test
(cd registro-investigacion/replicacion/fase-1-roles/matriz-e05-lote6-textos-recibos-20261225 && sha256sum -c SHA256SUMS)
git diff --check
```

El verificador lee los cortes R6 y saldo directamente del commit base congelado para funcionar también en un checkout sparse. Comprueba IDs/DOIs, prefijos byte por byte de `piloto.csv` y `fuentes.csv`, fuentes propuestas, conteos, cuatro respuestas y el conjunto exacto de 35 pares. Siete mutaciones negativas deben fallar: omisión, duplicado, sustitución de ID, sustitución de DOI, sustitución del destino citado, cambio de hash de respuesta y sustitución de una ruta `raw_file` del manifiesto. `SHA256SUMS` cubre todos los archivos del paquete salvo el propio archivo de sumas.
