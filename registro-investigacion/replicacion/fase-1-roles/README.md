# PR-12: primer lote de roles bajo E-05

[Criterios E-05](../../../01-protocolo-investigacion/enmiendas.md#e-05--recuperación-para-la-fase-1) · [Issue #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Índice](../../../incidencias/indice.md#pr-12) · [Bitácora de consultas](../../bitacora-busquedas.csv)

## Alcance, consultas y parada

El 16 de diciembre de 2026 se recuperó la primera página de cada índice mediante la cadena literal `"social roles" ontology`, con corte de publicación del 12 de diciembre de 2026. OpenAlex filtró título y resumen; Crossref consultó por título con orden de relevancia. Crossref no se interpreta como réplica exacta de OpenAlex ni se presupone que imponga una frase literal. [consultas.json](consultas.json) conserva la URL sin secretos, la hora de Ciudad de México, HTTP, el cursor recibido y el total declarado. No se usó `select` ni se conservan respuestas con resúmenes; las exportaciones locales retienen solo los campos bibliográficos.

| Índice | Total declarado | Página recuperada | Pertinentes | Dudosos | Ajenos | Resultado de la regla |
|---|---:|---:|---:|---:|---:|---|
| OpenAlex | 270 | 100 | 22 | 33 | 45 | 22 %: no se alcanza el umbral de parada. La página 2 devolvió HTTP 401 antes de entregar registros; se deja pendiente. |
| Crossref | 1 690 366 | 100 | 7 | 67 | 26 | 7 %: parada de E-05 al finalizar la primera página, porque es inferior a 10 %. Los 67 dudosos no se vuelven rechazos por esta parada. |

La página 2 de OpenAlex no es una respuesta vacía ni una condición de parada metodológica. El entorno no tenía clave; [la documentación de OpenAlex](https://help.openalex.org/api/paging/) indica que seguir el cursor más allá de la primera página requiere una clave. No se intentó continuar sin ella ni se consultó Scopus. Al reanudar, conservar el corte y el filtro; si el cursor ya no reproduce el borde de página, comenzar una corrida nueva con clave y registrar el cambio de total u orden sin reescribir este corte.

## Selección y conciliación

- **Pertinente:** el título identifica un rol como concepto, unidad de explicación, relación, función, contexto o compromiso. **Dudoso:** términos próximos o título genérico sin estructura comprobable. **Ajeno:** el tema del título no declara una unidad Party–Role comparable. La clasificación es manual; [decisiones.json](decisiones.json) enumera las decisiones y motivos de pertinentes y dudosos por posición, con un criterio explícito por defecto para los ajenos tras leer todos los títulos. No es un clasificador entrenado ni una decisión de texto completo.
- La [exportación OpenAlex](../../exportaciones/2026-12-16-openalex-roles-e05-pagina-1.csv) y la [exportación Crossref](../../exportaciones/2026-12-16-crossref-roles-e05-pagina-1.csv) contienen decisión y motivo por fila. [conciliacion.json](conciliacion.json) conserva los cuatro DOI comunes, con ambas procedencias y posiciones. Hay 200 filas y 196 grupos después de agrupar esos DOI, no un recuento exhaustivo de obras. La comparación conservadora de título, autor inicial y año no detectó cruces adicionales cuando faltaba DOI. Tres DOI comunes corresponden a títulos pertinentes en ambos índices: 29 filas pertinentes equivalen aquí a 26 entradas tras agrupar por DOI.
- Fales, Natanson y Asuquo reaparecen en los dos índices; Masolo reaparece en OpenAlex como W7250647378. Son controles contra el piloto, no nuevas incorporaciones ni prueba de acceso recuperado. El cuarto DOI común corresponde a un título genérico de ontología social.
- Contrastes a priorizar por título, pendientes de lectura: [A Foundational Ontology of Organizations and Roles](https://doi.org/10.1007/11961536_6) (rol y organización), [Ontology Design and Reuse with Conceptual Roles](https://doi.org/10.1007/978-3-540-88737-9_9) (reutilización conceptual) y [Towards an Ontology of Roles and States](https://doi.org/10.1007/s10670-025-01036-1) (rol y estado). Su presencia en un índice no valida definiciones, cobertura ni publicación primaria.

## Reproducción sin red

Desde la raíz del repositorio, con Python 3 estándar y un directorio de salida nuevo:

```sh
p=registro-investigacion/replicacion/fase-1-roles
python3 "$p/cribar.py" "$p/openalex-metadatos.csv" "$p/crossref-metadatos.csv" "$p/decisiones.json" /tmp/pr12-replica
cmp /tmp/pr12-replica/openalex-pagina-1.csv registro-investigacion/exportaciones/2026-12-16-openalex-roles-e05-pagina-1.csv
cmp /tmp/pr12-replica/crossref-pagina-1.csv registro-investigacion/exportaciones/2026-12-16-crossref-roles-e05-pagina-1.csv
cmp /tmp/pr12-replica/conciliacion.json "$p/conciliacion.json"
sha256sum -c "$p/SHA256SUMS"
```

Para una nueva descarga autorizada, `recuperar.py openalex DIRECTORIO_NUEVO` y `recuperar.py crossref DIRECTORIO_NUEVO` producen metadata y bitácora. El resultado de una nueva consulta puede variar aunque el filtro de publicación no cambie. No trasladar las decisiones por posición a una exportación distinta sin verificar sus IDs.

```mermaid
flowchart LR
  OA["OpenAlex: 22 de 100 pertinentes"] --> P["Página 2 pendiente: HTTP 401"]
  CR["Crossref: 7 de 100 pertinentes"] --> S["Parada E-05"]
  OA --> D["Conciliar por DOI sin perder procedencia"]
  CR --> D
  D --> E["Cotejar fuentes primarias; sin inclusión automática"]
```
