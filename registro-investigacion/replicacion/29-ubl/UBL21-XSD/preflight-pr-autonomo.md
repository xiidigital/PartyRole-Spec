# Verificación reproducible del paquete UBL 2.1

Esta carpeta acompaña el cotejo de UBL 2.1 ya registrado en [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) y su subticket [#118](https://github.com/xiidigital/PartyRole-Spec/issues/118). El paquete se integra como directorio autónomo sobre `main` observado en `523d22f1da2ef3d444486a645cdbd3b7331ea386`; los esquemas y ejemplos fuente ya versionados se identifican por separado en el [README](README.md) y los manifiestos.

```mermaid
flowchart LR
  B[main 523d22f] --> I[insumos UBL ya versionados]
  I --> R[ejecutor y resultados de este paquete]
  R --> Q[dos corridas: 39/39 expectativas]
  R -. no incluye .-> S[copias del estándar o de sus ejemplos]
```

## Resultado de verificación

El comando de validación se ejecutó dos veces desde la raíz de un clon limpio. Cada corrida examinó 39 casos (36 ejemplos y 3 mutaciones sintéticas) y coincidió con las 39 expectativas; las salidas normalizadas fueron iguales tras retirar únicamente `generated_utc`. Ambas salidas de error estándar quedaron vacías. El entorno fue Python 3.12.14, `lxml` 6.1.1 y libxml2 2.14.6, sin instalación de dependencias durante la repetición. El XSD Invoice conservó SHA-256 `40fae8cb436f3a9506d7acce65ba162caef3b0bed4d5cbc0992b2153ded4edf4`.

Desde la raíz del repositorio:

```sh
ubl_out=$(mktemp -d .ubl21-xsd.XXXXXX)
python3 registro-investigacion/replicacion/29-ubl/UBL21-XSD/run_ubl21_xsd.py --out "$ubl_out/run-1"
python3 registro-investigacion/replicacion/29-ubl/UBL21-XSD/run_ubl21_xsd.py --out "$ubl_out/run-2"
```

La comparación normalizada de las dos salidas y la inspección del resto de inventarios constan en el [README](README.md) y en `results/repeatability.json`. `SHA256SUMS` cubre los archivos del paquete salvo el propio manifiesto. No se añadieron PDF, ZIP, XSD, XML ni otros archivos fuente de terceros; los casos de mutación son fixtures sintéticos descritos en el README.

El resultado verifica únicamente el comportamiento de este control local frente a los XSD e instancias identificados. No representa una validación EN 16931/Peppol, una prueba de un servicio ni evidencia de identidad longitudinal, asignación persistente, ejercicio, mandato o continuidad.
