# Verificación pública de las copias consultadas en PR-13

[Issue de integración #139](https://github.com/xiidigital/PartyRole-Spec/issues/139) · [lectura PR-13](../../../02-bibliografia/roles-contexto-fase-1.md) · [manifest de recuperación original](lecturas.json) · [#134](https://github.com/xiidigital/PartyRole-Spec/pull/134)

SRC-0172 y SRC-0173 se descargaron de las URL públicas consignadas en `lecturas.json` para la lectura dirigida. Sus bytes locales fueron comparados con el manifiesto canónico. El control de este directorio vuelve a solicitar esas mismas URLs, sin autenticación, y compara HTTP, firma PDF, tamaño y SHA-256. Por defecto no deja copias en disco:

```sh
python3 registro-investigacion/replicacion/fase-1-roles-contexto/verificar_copias_publicas.py
```

Salida reproducible de referencia: [verificacion-2026-12-16.json](verificacion-2026-12-16.json). En esa corrida (CDMX 01:49:58): SRC-0172, HTTP 200, 100084 bytes, SHA-256 `e0a4495eeefe9827817da2c0c03d0775176bed83f6386cbc65edf64ea8f40892`; SRC-0173, HTTP 200, 307984 bytes, SHA-256 `ac5d5754e31e158f8a5bb2b6a7050279c390bf0fd47f045d48784c5f7b6c9904`. Los mismos hashes están registrados en [lecturas.json](lecturas.json). La consulta comprueba la disponibilidad y la identidad actual de los bytes; no demuestra persistencia histórica de los servidores.

Para mantener una copia solo en una carpeta local elegida por quien ejecuta, sin añadirla al repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles-contexto/verificar_copias_publicas.py --guardar-en /tmp/partyrole-ref-pub
sha256sum /tmp/partyrole-ref-pub/*.pdf
```

El directorio de salida es optativo. No se incorporan estos PDF al árbol versionado: el acceso público no prueba permiso de redistribución y no se encontró licencia explícita para las copias. La corrida histórica solo acreditaba copias efímeras. El 24 de diciembre de 2026 se recuperaron las dos copias públicas exactas con autorización del titular para investigación privada. El [registro de custodia](custodia-privada-2026-12-24.json) conserva nombres lógicos, tiempos, tamaños y hashes idénticos; una segunda lectura local confirmó ambos. No se publican ni se acredita permiso de redistribución. Para repetir el control sin red, el titular puede ejecutar `sha256sum "$CUSTODIA_PRIVADA/SRC-0172.pdf" "$CUSTODIA_PRIVADA/SRC-0173.pdf"` en la custodia privada y comparar con el registro. Los comandos HTTP anteriores son la reproducción histórica, no instrucciones para reintentar sin autorización.

```mermaid
flowchart LR
  U[URL pública registrada] --> H[HTTP y firma PDF]
  H --> D[Tamaño y SHA-256]
  D -->|coinciden| L[Recuperación local opcional]
  D --> L2[Custodia privada verificada el 24 dic 2026]
  R[Derechos no verificados] -. restringe .-> P[No publicar el PDF]
```
