# Conservación local de los expedientes #194, #195 y #196

Corte de auditoría `f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b`. El manifiesto mapea **33 rutas originales** a 22 archivos históricos exactos, cinco proyecciones públicas redactadas y seis referencias sin copia en un único archivo de referencias. Ninguna modificación de piloto, fuentes, decisiones históricas o revisión.

- `historicos/`: bytes exactos del head de origen, texto propio, metadatos, recibos o verificadores públicos. Los `SHA256SUMS` antiguos se conservan como evidencia histórica, **no** como verificadores globales de este nuevo directorio. Los enlaces relativos originales pertenecen al expediente de su rama; no se presume recuperación íntegra.
- `derivados/`: proyecciones documentales, explícitamente no equivalentes a los originales. Se eliminan huellas y tamaños de custodia privada, identificadores lógicos/rutas y referencias de acceso privado sin borrar el registro de estado, fechas, permisos y límites. No hay textos íntegros o resúmenes originales redistribuidos.
- `referencias-no-replay.json`: tres verificadores históricos cuya ejecución exige los bytes originales, uno con metadatos lógicos privados que no se traslada, y dos rutas de rescate separado Steimann. Se identifican por head, ruta y blob sin reproducir datos reservados.

## Controles offline

En este directorio:
```sh
python3 verificar-preservacion.py --paquete . --self-test
```

La comprobación valida los 28 archivos de conservación mapeados (22+5+1) y la disjunción de 33 rutas, los hashes Git/SHA-256, que las redacciones no se presenten como bytes originales, los recuentos y ausencia de campos privados en derivados. No consulta red ni ejecuta verificadores históricos incompatibles.

Dos controles originales adicionales se ejecutaron por duplicado en fixture aislado, exclusivamente con CSV fuente públicos exactos fijados en #184: #194 verificar_procedencia.py (270 valores, negativo de ID) y #196 verify_package.py (690 valores, 23 campos × 30 registros). Ambas dobles salidas coincidieron byte a byte con sus recibos históricos. Esto no prueba los resúmenes/editoriales originales ausentes, derechos de publicación, ni custodia privada contemporánea.

**P1 siguen abiertos en #194, #195, #196.** No se reconstruyen fuentes faltantes, no se duplican rescates, no se infiere supersesión ni se autoriza fusión/cierre por esta conservación parcial.
