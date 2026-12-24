# Cotejo de 25 prioridades de la ronda dirigida

Cotejo de 25 prioridades exactas de la ronda archivada: 24 respuestas HTTP 200 concordantes, 17 índices presentes, 7 nulos y 1 intento sin respuesta verificable W7119525918, sin reintento. 25 P preliminares no adjudicadas, ninguna I/E1/E2; 474 prioridades diferidas del conjunto provisional de 499 sin coincidencia exacta, no ampliación del universo. Seis gestiones de texto exacto cerradas administrativamente según #131, comentario 8048815516, sin exclusión científica y sin texto íntegro recuperado; total de 112 cierres administrativos separados. Selección, piloto y fuentes intactos, 118 I, 555 decisiones definitivas de 2346 y 1791 pendientes. Fase 1 abierta.

Base exacta ebf31eebc0e4631a877f4edbe464ae4749956e61 (#277). Autorización de continuar el saldo identificado con revisión y de ronda dirigida, mensajes Sentinel_92c448c8651c8191b5d9a957abeabcc9 y Sentinel_ad9805322b2481918184b63b62d72046. Reclamos #76 comentario 8048729513 y #131 comentario 8048731090. Se conservaron 28 aristas bibliográficas de R7 ya publicadas. DOI esperado y DOI de respuesta se diferencian; el intento sin respuesta conserva sólo identidad esperada. No se reproducen índices ni resúmenes protegidos, huellas privadas, contactos ni rutas de custodia. Las razones son paráfrasis conceptuales breves, no evidencia de texto completo. Versión declarada por índice no equivale a versión editorial verificada. Fecha de recuperación 24-XII-2026; fecha de publicación reportada anterior al corte 2026-12-12.

`matriz.json` separa situación científica P preliminar de cierre de gestión textual. `alcance.json` fija el subconjunto de 25 y localizadores, mediante huella canónica; SHA del plan original conservada como referencia. Seis gestiones concluídas por acceso restringido o fallos de apertura sin HTTP expuesto, no por exclusión científica ni inexistencia del documento. La falta de resumen nulo no es prueba de irrelevancia. El fallo local inicial de W7119525918 no permite asignar estado de índice ni DOI de respuesta. No afirmar cobertura completa de 499.

## Reproducción offline

Desde raíz de checkout candidato con páginas de #277 disponibles:

```sh
D=registro-investigacion/replicacion/fase-1-roles/cotejo-prioridades25-20261224
R=registro-investigacion/replicacion/fase-1-roles/ronda-entrantes-dirigida-40W-20261224
python "$D/verificar.py" --matriz "$D/matriz.json" --alcance "$D/alcance.json" --ronda "$R"
python "$D/verificar.py" --matriz "$D/matriz.json" --alcance "$D/alcance.json" --ronda "$R"
```

Verifica estructura, cola de W/DOI, 28 páginas/ordinales archivados, huellas de página bibliográfica, fecha de respuesta y cuatro controles negativos. La comprobación de estructura no accede a los índices privados; la recuperación de 24 metadatos y la revisión científica preliminar se documentaron previamente. No realiza consulta ni escritura.
