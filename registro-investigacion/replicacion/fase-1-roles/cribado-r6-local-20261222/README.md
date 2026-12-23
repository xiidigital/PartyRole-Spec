# Cribado local de R6: 1.467 identidades

Corte reproducible, todavía no integrado. Fuente: `cruce-identidades-entrantes.csv`, blob Git `a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc`, SHA-256 `19b472aba718fd17760ee7ba91c3ed1fb3a295a4a38604ab1a6d4630323bb2a1`. La captura contiene identificador OpenAlex, DOI cuando existe, título, autor y año; no contiene `abstract_inverted_index` ni texto completo.

## Saldo

- 1.467 identidades exactas: 136 coincidencias históricas por ID y 1.331 nuevas. Las históricas se conservan sin emitir decisión ni volver a sumarlas al conjunto nuevo.
- Entre las 1.331 nuevas se marcaron 145 propuestas recibidas para cribado de título: 76 `E1_ETAPA1_PROPUESTA` y 69 `P_PENDIENTE`. Otras 1.186 nuevas identidades siguen `P_PENDIENTE` porque no formaron parte de esas 145 propuestas.
- Las 14 coincidencias adicionales con R1–R5 están listadas aparte en `coincidencias-adicionales-14.csv`; ninguna coincide con las 145 propuestas. Se conserva para cada una la disposición previa; una coincidencia exacta no crea una decisión nueva.
- Saldo de las 1.467 filas: 136 históricas preservadas, 76 E1 propuestas de etapa 1 y 1.255 P pendientes.

Las E1 se apoyan exclusivamente en el título exacto capturado, que nombra un objeto de dominio o algoritmo sin señal estructural explícita. No representan lectura de resumen o texto ni una decisión formal. Se dejaron en P los títulos con indicios de identidad, participación, rol, actor, agente, relación, organización, ontología o modelado, así como los casos dudosos. No se infirió pertinencia a partir de citas o de palabras clave aisladas.

## Reproducción

Desde la raíz del repositorio, sin red:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222/verificar.py
(cd registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222 && sha256sum -c SHA256SUMS)
```

El verificador comprueba el hash y blob de la fuente, 1.467 filas, unicidad e igualdad exacta de IDs y DOI, 136 históricas, 1.331 nuevas, saldo de propuestas, cero solapamiento entre las 14 coincidencias adicionales y las 145 candidatas, y rechaza sustitución de ID, omisión, duplicación, decisión nueva sobre histórica y conversión de P estructural a E1.

## Límite de procedencia

El corte R6 conserva diez discontinuidades de cursor opaco reportadas en el inventario previo. Este expediente usa solo la captura ya disponible; no reconstruye ni certifica continuidad para esos diez cursores y no vuelve a consultar proveedores. No declara saturación, cobertura completa ni cierre de etapa 1. El paquete no modifica `piloto.csv`. Las 76 E1 y las 69 P son propuestas de etapa 1 para revisión; no son decisiones formales ni altas del piloto.
