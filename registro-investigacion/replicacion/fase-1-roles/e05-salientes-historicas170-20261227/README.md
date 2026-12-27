# Auditoría de salientes indexadas — 170 inclusiones históricas sin lista localizada

Seguimiento [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Complementa el censo histórico de [#363](https://github.com/xiidigital/PartyRole-Spec/pull/363); no repite las 28 listas explícitas ya acreditadas (26 no vacías y dos vacías) en las 198 I de aquel corte. No se modifica el piloto, la selección, los recibos ni los criterios de E-05.

## Alcance y resultado

La base congelada es #394, commit `b53d5588f8b1ff6db6f89f65f99cc2ea47156aa6`; se recuperó la tabla de cobertura 198 y el censo individual 220 por blob exacto. El barrido de archivos posteriores a #363 revisó 59 JSON versionados identificados en los listados de cambios de PR #364–398 (52 hasta #394 y siete posteriores). No encontró ningún miembro JSON llamado `referenced_works`; tampoco una lista explícita vacía susceptible de acreditarse como nueva. Todas las rutas y Git blob exactos constan en `manifest.json`. Los 52 archivos del corte #394 se resuelven por commit y ruta; el bloque posterior se congela por sus siete objetos Git exactos recuperados entonces, sin depender del contenido actual de main. No es un inventario exhaustivo del árbol completo ni de toda posible custodia externa.

En las 170 filas sin lista localizada, 159 tienen W controlado en el censo de recibos de 220. Diez W sí aparecen como registros citantes en las cinco proyecciones de [#365](https://github.com/xiidigital/PartyRole-Spec/pull/365) (181 apariciones, 173 W distintos). Sin embargo, `run.json` especifica la lista de campos seleccionados: identificador, DOI, título, año y autoría, que no incluye `referenced_works`. Las proyecciones tampoco contienen dicho campo. Una arista entrante no equivale a la lista completa de referencias de la obra citante. Las filas registran las coincidencias y localizadores precisos.

**Resultado acotado: 0 listas indexadas nuevas acreditadas; 170 conservan la falta de campo localizado.** No se afirma que esas obras tengan cero citas, cero referencias, ni que la ronda esté completa. La condición objetiva para actualizar el estado es disponer de un registro exacto y asignable a la manifestación con el array explícito, verificando sus identificadores; no basta el metadato bibliográfico, una bibliografía impresa ni una arista incidente. No se reintentan proveedores.

## Observación local separada

El rastreo de archivos ya materializados en directorios de expedientes examinó 123 JSON sueltos y 75 miembros JSON de 78 ZIP distintos; no halló la cadena del campo. Este resultado **solo describe ese conjunto local inspeccionado**. No forma parte del verificador reproducible del repositorio; no se conservan rutas privadas en el paquete, no se adjuntan JSON crudos ni archivos originales y no se acredita inspección de custodia remota no materializada.

## Reproducción

Desde un checkout que disponga de los objetos Git congelados, sin efectuar consultas a índices ni descargar textos:

```sh
python3 /ruta/al/expediente/verificar.py
sha256sum -c /ruta/al/expediente/SHA256SUMS  # ejecutar desde el directorio del expediente
```

También es posible utilizar una materialización exacta de rutas y objetos indicados en el manifiesto:

```sh
python3 /ruta/al/expediente/verificar.py --base /ruta/al/snapshot
python3 /ruta/al/expediente/verificar.py --base /ruta/al/snapshot --output /ruta/a/censo-170.csv
```

El modo estricto exige los 59 objetos de entrada, verifica Git blob y recuentos de campos por JSON (distingue campo ausente, array vacío y array no vacío), reconstruye las coincidencias de las cinco proyecciones y valida la pertenencia e igualdad de bytes de las 170 filas. Incluye controles negativos de ausencia, array vacío y no vacío. No hace recolección ni comparación de títulos.

Comprobación de esta preparación: la lectura original mediante el conector fijó los 59 JSON. El diagnóstico inicial reprodujo el censo con 6/59 objetos y verificó el rechazo de entradas ausentes. A continuación se materializaron localmente los 59 blobs exactos por las rutas y revisiones autorizadas, sin copiar raws al paquete. La ejecución estricta `--base` pasó: 170/170 filas regeneradas byte a byte y 59/59 JSON comprobados sin campo explícito. El barrido local separado sigue siendo una observación acotada, no una prueba exhaustiva del acceso remoto.

No se infiere una nueva elegibilidad, cierre de citas ni saturación; el [protocolo, L106](https://github.com/xiidigital/PartyRole-Spec/blob/b53d5588f8b1ff6db6f89f65f99cc2ea47156aa6/01-protocolo-investigacion/protocolo-investigacion.md#L106) mantiene la parada condicionada a una ronda completa sin nuevas obras elegibles.
