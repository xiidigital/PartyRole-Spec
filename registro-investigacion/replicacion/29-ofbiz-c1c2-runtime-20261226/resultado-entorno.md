# Resultado del aprovisionamiento aislado de OFBiz 24.09.09

Corte: 2026-12-26. Continuación del preflight `README.md`. No se ejecutaron los casos C1/C2 ni se alteró la selección E-05. El checkout y la herramienta Java sí quedaron preparados; la inicialización OFBiz se detuvo por conectividad de Java antes de ejecutar Gradle.

| Paso | Resultado observado | Prueba |
|---|---|---|
| Obtener código oficial Apache | `git fetch --depth=1 origin refs/tags/release24.09.09:refs/tags/release24.09.09` terminó 0 sobre `https://github.com/apache/ofbiz-framework.git`; checkout detached | Commit `71067f24d15fb567b00af4dedba5b6a626d2051b`, idéntico al fijado; `git status --short --untracked-files=no` no muestra cambios; 121 MB de checkout |
| JDK17 local completo | Temurin `17.0.21.1+2`, `javac 17.0.21.1` comprobado; extracción en directorio de prueba, sin instalación global | Archivo de 193.630.735 bytes `OpenJDK17U-jdk_x64_linux_hotspot_17.0.21.1_2.tar.gz`, SHA-256 `0b0ac5eab6db6abaec68c9913bcddb31321e5da411c45073d520d9c125e6f7b4` coincide con [metadatos oficiales de Adoptium](https://api.adoptium.net/v3/assets/latest/17/hotspot?architecture=x64&image_type=jdk&os=linux&vendor=eclipse) conservados y [distribución oficial exacta](https://github.com/adoptium/temurin17-binaries/releases/download/jdk-17.0.21.1%2B2/OpenJDK17U-jdk_x64_linux_hotspot_17.0.21.1_2.tar.gz). |
| Gradle wrapper oficial | `sh gradle/init-gradle-wrapper.sh` exit 0, descarga de distribución 8.14.7 y comprobación de checksum correcta. | `gradle-wrapper.jar` SHA-256 `ad16bca46cb71bb5887c546860d93992aeee35c1fdaf4a242b0a612375d937e0`; `gradle-wrapper.properties` SHA-256 `f7f24aa76dd378bee20fd4a12ff328b5e762a9c0f3445ef8e6b051ea5a1a404c` |
| `./gradlew --no-daemon --no-scan --max-workers=2 cleanAll loadAll` | Exit 1 antes de ejecutar tareas: el wrapper Java intenta descargar `https://services.gradle.org/distributions/gradle-8.14.7-bin.zip` y recibe `java.net.SocketException: Network is unreachable`. | `loadAll.log` |
| Configurar Java para usar el mismo proxy HTTP(S) local ya suministrado por el entorno | Exit 1, misma excepción inmediata. No se cambió IP, sesión o fuente; no se hizo un tercer intento. | `loadAll-proxy.log` |

El comando de inicialización del wrapper había usado el mecanismo de red habitual del entorno (curl) y verificado la distribución; eso no demuestra que las tareas Gradle o la JVM puedan resolver dependencias. Se detuvo el aprovisionamiento al persistir el bloqueo de conectividad, sin utilizar rutas alternativas ni eludir límites. No se arrancó OFBiz, no se creó instancia DB validada, no se modificaron fuentes upstream ni se instalaron servicios permanentes. No se escribió GitHub. Los binarios del JDK, el checkout y los registros íntegros se mantienen en el directorio privado de prueba, **no se publican**. Los errores registrados no son prueba de comportamiento OFBiz.

## Huellas de traza local

- `retrieval.log`: `381a09f9dc7aa0d5a154fe458f054652485618f3fc155b06f673ed356e0d7ba3`
- `jdk17-official-metadata.json`: `a148198c6a22f5d68072131eec6a79c2682ad22ff10230932e2b8f2fd6635811`
- `jdk-download.log`: `5705edb25d881ea233659fd328117039744124af7c49d569c2de181e4861a618`
- `wrapper-init.log`: `57e1fb2db73d8c80adae61aac27b1807b07b8f4a3d065e272ca46158d64dba4a`
- `loadAll.log`: `aa6816e9a16aefa53feb2256303b5b8dbc68541376f90edc981793dc37f9ee14`
- `loadAll-proxy.log`: `a27d4af45cafb796bcdb00bb09be4f9b6917f9c238b2f58cd5b3650b8e231dc0`

Siguiente requisito material: disponibilidad de conectividad Java/Gradle autorizada para la distribución y dependencias de la versión, o distribución y caché completas ya suministradas por vía legítima. Luego, bootstrapping real y suite local C1/C2 con trazas de servicios, DB y persistencia posterior a reinicio descritas en el preflight.

**Estado científico: 0/6 comportamiento C1/C2 acreditado; OFBiz continúa pendiente de ejecución.**
