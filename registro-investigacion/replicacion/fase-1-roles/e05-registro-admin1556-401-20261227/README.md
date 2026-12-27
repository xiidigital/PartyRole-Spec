# Registro administrativo de 1.556 pendientes E-05

Corte congelado de gestión #401, piloto #397 commit 12bcb17bc62a86b36b8c3f4afd27f86570d311ca (858 filas), sin cambios científicos en #400/#401. No se incorpora ninguna decisión de un corte posterior. La unión de las tres capas de gestión anteriores al #394 intersectada con los pendientes actuales contiene 963 claves; el residual 596 de #394 consta de 593 pendientes y tres E1 ya formalizadas #397. Los dos grupos son disjuntos. Total: 1545 P y 11 A =1556; 790 definitivas del universo 2346.

| Gestión primaria (exclusiva por clave) | Cantidad |
|---|---:|
| Cierre de gestión / ruta de acceso respaldado | 359 |
| Otro cierre histórico, no atribuir a acceso | 25 |
| Reserva de edición | 29 |
| Reserva de alcance explícita en ledger | 44 |
| Custodia/copia previa, no repetir | 30 |
| D histórica de insuficiencia, no formal | 41 |
| Impedimento heredado sin causa de acceso acreditada | 13 |
| Lectura o resumen previo insuficiente | 676 |
| Selección previa sin lectura certificada | 29 |
| Traza metadata sin resumen asignable | 298 |
| Otra traza sin evidencia de cierre acceso | 1 |
| A preexistente, no reabrir | 11 |

Los 359 son cierre administrativo de gestión de ruta, no científico: 319 con cierre y motivo de acceso explícitos en ledger histórico; 40 con barrera explícita, indicación de terminalidad/no reintento en la gestión posterior y sin señal de recuperación. En ningún caso se afirma inaccesibilidad universal ni se da de alta E1/E2/A. No volver a consultar sin nueva vía legítima exacta; puede reabrirse gestión si surge evidencia material nueva. Una falta de resumen no equivale a barrera de acceso textual. No se convierte una D histórica de insuficiencia en duplicidad ni se formaliza sin pareja exacta. Los indicadores de reserva, edición, custodia, barrera y antigua instrucción de no reintentar son independientes; no sumarlos. La precedencia de clasificación primaria se documenta en el código. Los 149 indicadores de impedimento heredado sin causa de acceso acreditada por sí solos no se reclasifican como cierre de acceso. Se conserva el código y ordinal de cada antecedente en lugar de reproducir su contenido o una ruta.

El resultado es un inventario conservador de trazas, no una revisión científica nueva, un censo exhaustivo de barreras, una declaración de asequibilidad del original, o una afirmación de cierre de fase/saturación. El alcance de las reservas se toma de señales explícitas en los ledgers consolidados, no de una lectura nueva ni inferencia desde el título. El campo de lectura/resumen previo no certifica texto completo. Los 29 de selección previa no se presentan como lectura individual. No incluye títulos, abstracts, originales, rutas privadas ni identificadores Library.

## Reproducción

Materializar exclusivamente los archivos CSV de la tabla en un directorio local, con el nombre de alias indicado y extensión .csv. Se fijan las veinte huellas SHA-256 de los insumos en el script y manifest. La ruta original de archivo Git o expediente ya publicado puede variar según la materialización. No se requieren originales ni red. Ejecutar:

    python3 consolidar.py --base <directorio-insumos> --output <directorio-nuevo>
    python3 consolidar.py --base <directorio-insumos> --output <directorio-nuevo> --verify

El segundo comando compara bytes exactos; el primero no sobreescribe. Reproducción y verificación probadas.

| Alias | Archivo exacto de origen |
|---|---|
| frozen390 | conciliacion-1653.csv, expediente conciliación #390 |
| saldo378 | saldo-1653.csv, conciliación #378 |
| pilot397 | registro-investigacion/piloto.csv, #397 |
| ledger420 | seguimiento-420.csv, #393 |
| ledger73 | seguimiento-73.csv, #394 |
| ledger596 | seguimiento-596.csv, #397 |
| sem | adjudicacion-semantica-1708.csv, archivo histórico |
| inv | inventario-pd-1969.csv, archivo histórico |
| admin322 | ledger ADMIN322 de expediente saldo #378 |
| admin56 | ledger GESTIONES56 de expediente saldo #378 |
| admin7 | ledger CIERRES7 de expediente saldo #378 |
| gestion385 | gestiones-89.csv, #385 |
| gestion387 | gestiones-36.csv, #387 |
| gestion388 | gestiones-97.csv, #388 |
| gestion389 | gestiones-56.csv, #389 |
| gestion390 | gestiones-65.csv, #390 |
| acta | acta histórica consolidada, insumo fuentes de expediente 161 |
| act137 | actas-137.csv, expediente 161 |
| res24 | resumenes-24.csv, expediente 161 |
| cust13 | custodia-13.csv, expediente 161 |

La tabla indica procedencia conceptual y el código verifica la identidad exacta por huella. El ordinal CSV cuenta encabezado como registro uno. Se publica únicamente el registro derivado de metadatos.

### Anclas versionadas, modo Git y delta #402

Los veinte aliases se resolvieron **todos** a objetos versionados en el commit fijo 12bcb17bc62a86b36b8c3f4afd27f86570d311ca. El fichero insumos-git.json registra para cada alias la ruta exacta, commit, Git blob SHA-1 consultado en modo lectura y SHA-256 del insumo materializado. Se comprobó que el cálculo Git blob sobre los bytes locales coincide con el identificador recuperado del repositorio en los 20 casos. No hay insumos exclusivamente locales ni originales privados necesarios.

Desde un clon con el commit fijo:

    python3 consolidar.py --output <directorio-nuevo>
    python3 consolidar.py --output <directorio-nuevo> --verify

Sin --base, el código usa git show COMMIT:RUTA para los veinte objetos. Opcionalmente --base acepta una materialización con las rutas Git exactas o los aliases CSV de la tabla anterior. Se fijan y comprueban ambas huellas para cualquier modo. Las dos modalidades de materialización se probaron contra el CSV y manifest congelados; no se ejecutó git show nativo en un clon durante esta comprobación, pero los veinte blobs Git se verificaron por lectura del conector y de sus bytes locales. No se crea ni se distribuye una copia adicional de los insumos.

**Adenda posterior, separada del registro:** #402, integración d953011b64d44888d5013fecb64ba4bb2c3372fb, formalizó una I parcial nueva de W3135312249. En el registro congelado #401, esa clave consta P, LECTURA_O_RESUMEN_PREVIO_INSUFICIENTE, NO_CIERRE_ACCESO, saldo ordinal 1225, semántica ordinal 1156, seguimiento420 ordinal 52. El saldo científico posterior pasa a 791/2.346 definitivas y 1.555 pendientes. El CSV de 1.556 y sus cifras administrativas no se modifican ni se extrapolan al corte posterior. Se requiere una conciliación explícita si se desea otro corte.
