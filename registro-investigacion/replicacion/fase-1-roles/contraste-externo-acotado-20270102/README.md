# Contraste externo acotado: permiso, compromiso, adscripción y reificación

## Estado y alcance

Este expediente prepara una comparación bibliográfica para discusión de fase 1 y el issue #3. No es una implementación ni una decisión de E-05. El universo fijo permanece en 815/2346; no se agregan decisiones, no se alteran maestros y no se proponen cambios a ramas o PR existentes.

El expediente cruza tres frentes distintos:

1. RBAC 1995 y Comma 2012: asignación usuario–rol, activación de sesión, permisos, compromisos, delegación y ejecución observada.
2. AgentCoRe 2008: agente, rol actual, capacidades, asignación reificada de tarea y relación de supervisión.
3. W7147738205: identidad bibliográfica y estado de la evidencia primaria preservada. El expediente previo contiene solo una nota de lectura y metadatos; no cuenta como segunda lectura independiente del texto completo.

Los fixtures son datos sintéticos nuevos. No se atribuyen a los autores ni pretenden reproducir sus implementaciones. Los resultados del verificador son comprobaciones de distinciones internas, no evaluaciones experimentales de los modelos originales.

## Archivos

- `section-A.md`: síntesis RBAC/Comma y cinco casos sintéticos.
- `section-B.md`: observaciones localizadas del manuscrito AgentCoRe y tres fixtures.
- `section-C.md`: identidad, evidencia disponible y límite de lectura de W7147738205.
- `fixtures.json`: ocho datos sintéticos A/B y un control de suficiencia de evidencia para C.
- `verify.py`: verificaciones conceptuales sintéticas y controles negativos.
- `matrix.csv`: matriz CSV de conceptos, localizadores y límites, sin citas extensas.
- `issue-3-summary.md`: borrador de resumen publicable, sujeto a coordinación; no se publicó.
- `result.json`: resultado reproducible del verificador y limitaciones verificadas.
- `SHA256SUMS`: huellas de los archivos del expediente, sin incluir el propio manifiesto.

## Reproducción

Desde este directorio:

```sh
python3 verify.py
sha256sum -c SHA256SUMS
```

El verificador no accede a la red, no abre archivos de artículos y no ejecuta software de los autores. Los checks incluyen inferencias negativas que deben permanecer falsas: pertenencia no prueba ejecución, obligación no concede permiso, delegación no prueba cumplimiento y autoridad no crea por sí sola una asignación de tarea.

## Licencias y custodia

No se incluyen PDFs ni copias textuales de fuentes. El manuscrito UvA de AgentCoRe se consultó individualmente; su ficha señala submitted manuscript y aviso sin licencia abierta. El expediente previo anota CC BY 4.0 para W7147738205, pero su artículo no se incluye. Los fixtures y síntesis originales de este expediente se distribuyen como documentación propia del expediente.

## Estado de integración

No se editó el repositorio PartyRole-Spec, sus maestros, ramas, issues ni PRs. Tras validación, puede prepararse una rama local nueva con solo estos archivos, sobre una base real verificada, y esperar coordinación antes de cualquier publicación.
