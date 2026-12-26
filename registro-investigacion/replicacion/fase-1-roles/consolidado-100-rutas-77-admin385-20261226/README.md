# Conciliación de 100 candidatos, 77 rutas y siete gestiones 403

**Base:** `main` `2b81d8842719b62a72e967951205c509f3e99f1d` · **seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · **coordinación:** [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76).

## Alcance

Esta adenda conserva y concilia dos lotes ya ejecutados de 50 identidades cada uno. No reitera rutas, no hace solicitudes nuevas y no cambia `piloto.csv` ni `02-bibliografia/fuentes.csv`. Incluye tablas de bibliografía y metadatos de ruta saneados; no incorpora HTML, resúmenes, texto de fuentes, PDFs, credenciales, enlaces firmados ni identificadores de Library.

## Resultado del cotejo

- Los lotes contienen **100 identidades únicas** y 85 DOI literales no vacíos; el campo normalizado sin puntuación solo sirve para detectar posibles colisiones. Los cruces usan el DOI literal, tras quitar únicamente el prefijo DOI de URL y pasar a minúsculas; nunca usan el campo sin puntuación para enlazar identidades. Hay **77 respuestas de ruta** asociadas a 77 identidades y 23 candidatas sin un recibo nuevo en estos dos lotes.
- Estados observados en las 77 respuestas: 29 HTTP 200, 21 HTTP 202, 12 HTTP 403, 2 HTTP 429, 9 HTTP 503 y 4 fallos de transporte sin estado HTTP. Los 429/503/transporte son observaciones temporales; 200/202 no acreditan texto completo ni constituyen ceros. De los 200, 28 fueron respuestas HTML limitadas y uno fue solo una cabecera PDF; no se leyó su cuerpo. Diez lecturas PDF fueron efímeras y ninguna copia quedó conservada.
- El cruce exacto contra el registro administrativo anterior encuentra **7 coincidencias con ADMIN322** y **ninguna con las 56 gestiones de #348**. Solo una de las 100 identidades tiene estado definitivo actual: W4407139466, E1. Las otras 99 no tienen decisión definitiva por identidad/DOI; una gestión administrativa previa no se interpreta como decisión científica.
- Las 12 observaciones HTTP 403 se separan en **siete rutas exactas nuevas** y cinco que no se cierran aquí. Cuatro DOI `10.65109` redirigieron a DOI `10.5555` sin equivalencia de identidad verificada. W4391682072 ya tenía un antecedente de cotejo. No se presentan esos cinco casos como nuevas gestiones exactas.
- Las siete rutas nuevas son disjuntas de ADMIN378 y de las decisiones definitivas actuales. Las siete aparecen en el saldo histórico como MATRIZ/P_PENDIENTE. El delta propone cerrar administrativamente **solo el intento exacto** que devolvió HTTP 403; esto no afirma indisponibilidad universal ni cambia el estado científico P. La disposición histórica clasificó cuatro como `resumen_asignable_mecanismo_plausible` y tres como `resumen_asignable_otra_categoria`; esas etiquetas no son dictámenes.
- Si se integra la propuesta, el saldo administrativo de trabajo pasaría de **378 a 385**. Las siete identidades se trasladarían de MATRIZ a ADMIN para evitar doble conteo: MATRIZ 828→821; ADMIN 378→385; NO_ASIGNABLE 285, OTRAS 118, ASIGNABLE_SIN_MATRIZ 50 y A 12 sin cambio. El total pendiente de selección seguiría en **1.671**; el corte seguiría en **675/2.346**. Hasta la integración, 378/828 son las cifras vigentes. La propuesta no modifica el instrumento.

## Recibos propios

El agregado vigente **178/197 (19 pendientes)** se conserva como cifra publicada. El cotejo local encuentra 19 registros potenciales: 18 identidades sin destino propio mapeado y W4381888725 con resultado de intento desconocido. W2514588022 no forma parte de ese conjunto: el manifiesto y sus 15 páginas versionadas prueban que ya tiene una captura terminal de 1.440 resultados, incluida en el corte base. Aunque el conjunto local y el agregado tengan el mismo tamaño, no se afirma que sean las mismas 19 identidades. Para determinarlo hace falta la tabla de correspondencias exacta de los 18 casos previos y resolver la pertenencia del intento W4381888725 al denominador. No se usan citas incidentales como recibos propios.

Los tres recibos terminales ya contabilizados de los lotes recientes (W7167065144, W4283322020 y W4414847913) se contrastan con los objetos Git versionados, sus hashes, `meta.count`, cantidad de resultados y cursor terminal. Además, W2514588022 ya tenía un recibo terminal previo en el expediente R7: el manifiesto registra 15 páginas, 1.440 resultados y una página final terminal; el verificador contrasta las 15 huellas, los 1.440 identificadores únicos, cada cantidad de resultados y cada `meta.count` con los JSON versionados. Esa captura ya está incluida en el corte y no se vuelve a sumar. El conjunto local de posibles pendientes pasa a **19**: 18 sin destino exacto mapeado y un intento de W4381888725 con resultado desconocido. Su número coincide con el agregado de 19 pendientes, pero no identifica por fila la lista oficial ni prueba que ambos conjuntos sean iguales. Los conteos de cuatro semillas de R3 tampoco se usan para elevar la cobertura de recibos propios.

## Archivos y reproducción

- `candidatos-100.csv` y `recibos-ruta-77.csv`: los dos lotes y sus metadatos saneados.
- `coincidencias-admin322.csv` y `admin56-cruce.csv`: cruces con los registros previos.
- `lecturas-pdf-efimeras-10.csv`: metadatos de lecturas no conservadas, sin texto.
- `403-rutas-nuevas.tsv`, `403-rutas-excluidas.tsv` y `cierres-admin-403-7.csv`: las 12 observaciones, su separación y las siete gestiones de alcance estrecho.
- `recibos-terminales-propios.csv` y `reconstruccion-recibos-propios.md`: tres respuestas terminales recientes y el recibo previo W2514588022 ya incluido en el corte, con el límite del agregado 178/197.
- `resumen.json`, `verificar.py` y `SHA256SUMS`: resumen, controles offline y huellas del expediente.

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/consolidado-100-rutas-77-admin385-20261226/verificar.py
cd registro-investigacion/replicacion/fase-1-roles/consolidado-100-rutas-77-admin385-20261226 && sha256sum -c SHA256SUMS
```

El verificador no usa red ni modifica maestros; lee las fuentes base del commit `HEAD` para que también funcione en un checkout que no haya materializado todas las rutas. Comprueba filas, uniones exactas, ausencia de colisiones, procedencia de las siete gestiones, los cuatro recibos terminales (tres recientes y uno previo) y las proyecciones separadas. Esta adenda está preparada para revisión; no se presenta el cambio administrativo como integrado. La fase 1 permanece abierta.
