# Cotejo de resúmenes públicos · 18 IDs R5

**Fecha de cotejo:** 21-12-2026, Ciudad de México.
**Alcance cerrado:** los 18 IDs enumerados en la autorización de #222; no se incorporó otro caso. Se revisaron solo resúmenes HTML de páginas primarias accesibles (Springer y JDIM), y se registraron sin rodeos los accesos sin resumen. No se descargó ni abrió ningún PDF, y no se consultó OpenAlex, Scopus ni índices de citas.

La matriz resumenes-18.csv mantiene el título, DOI, autor inicial, año y procedencia de R5; enlaza la URL o el locator directo intentado; conserva el resultado del acceso; y separa la comprobación editorial, la paráfrasis del resumen, la pertinencia técnica y el límite interpretativo. Para las obras sin resumen accesible, la clasificación es sin_acceso: no se asignó pertinencia ni exclusión a partir del título.

## Resultado

| Resultado del resumen | IDs | Lectura permitida |
|---|---:|---|
| Mecanismo técnico directo | 4 | Baldoni et al. (rol como affordance en interacción), Aslam et al. (roles/objetos/permisos en control de acceso), Schwengber (identidad/constitución relacional de la organización) y Tulinayo et al. (transformación de diagramas causales a ORM). Son comparadores a partir del resumen, no inclusiones formales. |
| Solo contexto | 0 | Ningún resumen accesible quedó solo en esta categoría. |
| Fuera de alcance | 0 | No se usó falta de acceso ni título para excluir una obra. |
| Sin resumen accesible | 14 | Cinco 403 de página/editor/repositorio, dos errores de túnel 403, tres respuestas IEEE 202 sin contenido de ficha, un 503, una página genérica 200 y dos localizadores oficiales que conducían solo a PDF; estos no se abrieron. |

En los cuatro casos con resumen, el título y autoría coinciden con el registro R5. Las ediciones verificadas son:

- Baldoni, Boella y van der Torre: KSEM 2006, pp. 42–54, LNCS/LNAI 4092.
- Aslam et al.: Multimedia Tools and Applications 79, pp. 34363–34384 (2020).
- Schwengber: Advances in Relational Economics, pp. 47–62. La ficha Springer registra primera publicación en línea el 5-ene-2025, frente a 2024 en el registro R5. La diferencia queda abierta; no se modifica el original.
- Tulinayo, van Bommel y Proper: Journal of Digital Information Management 10(3), junio de 2012. La ficha editorial usa “stepwise” en el título, con diferencia solo de capitalización frente al registro.

Los resúmenes sugieren mecanismos comparables; no prueban que una party real tenga una identidad, tipo, rol, autoridad o facultad determinados. En particular, el mecanismo ROP de Aslam pertenece al control de acceso de software y no acredita autoridad jurídica. No se afirma texto completo, pasaje interno, elegibilidad E-05 ni inclusión. La selección oficial, las etiquetas históricas y el protocolo permanecen intactos. La huella global de fase 1 se verificó en esta revisión; se corrigieron únicamente las cuatro entradas vigentes del manifiesto, sin editar los documentos.

## Fuentes primarias accesibles

- [Springer, Baldoni et al., resumen y metadatos de KSEM 2006](https://link.springer.com/chapter/10.1007/11811220_5), ficha editorial en líneas 21–38 y resumen en líneas 42–45.
- [Springer, Aslam et al., resumen en líneas 39–42 y metadatos de OBAC en líneas 11–32](https://link.springer.com/article/10.1007/s11042-020-08764-2).
- [Springer, Schwengber, edición en líneas 11–23 y resumen en líneas 28–31](https://link.springer.com/chapter/10.1007/978-3-031-75725-9_3).
- [JDIM, volumen 10, número 3, ficha y resumen de Tulinayo et al., líneas 38–46](https://www.dline.info/jdim/pages/previous-issue/v10i32012/v10i32012.php).

## Reproducción

Desde la raíz del repositorio:

    p=registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221/resumenes-18-20261221
    (cd "$p" && sha256sum -c SHA256SUMS)
    python3 -B "$p/verificar_resumenes_18.py"

El verificador es de solo lectura. Comprueba los 18 IDs exactos, una fila por ID, cuatro resúmenes utilizables y los cuatro balances de clasificación. Incluye negativos en memoria para omisión, duplicación y cambio de etiqueta.
