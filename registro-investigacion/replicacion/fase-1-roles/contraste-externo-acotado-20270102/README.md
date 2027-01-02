# Contraste externo acotado: permiso, compromiso, adscripción y reificación

## Estado y alcance

Este expediente prepara una comparación bibliográfica para discusión de fase 1 y el issue #3. No es una implementación ni una decisión de E-05. El universo fijo permanece en 815/2346; no se agregan decisiones, no se alteran maestros y no se proponen cambios a ramas o PR existentes.

El expediente cruza tres frentes distintos:

1. RBAC 1995 y Comma 2012: asignación usuario–rol, activación de sesión, permisos, compromisos, delegación y ejecución observada.
2. AgentCoRe 2008: agente, rol actual, capacidades, asignación reificada de tarea y relación de supervisión.
3. W7147738205: identidad bibliográfica y segunda lectura de la versión HTML primaria, con límites de interpretación y métricas sin reconciliar.

Los fixtures son datos sintéticos nuevos. No se atribuyen a los autores ni pretenden reproducir sus implementaciones. Los resultados del verificador son comprobaciones de distinciones internas, no evaluaciones experimentales de los modelos originales.

## Archivos

- `section-A.md`: síntesis RBAC/Comma y cinco casos sintéticos.
- `section-B.md`: observaciones localizadas del manuscrito AgentCoRe y tres fixtures.
- `section-C.md`: identidad, segunda lectura de W7147738205 y límites sobre adscripción, métricas y reproducibilidad.
- `fixtures.json`: ocho datos sintéticos A/B, un control histórico de suficiencia y un registro de segunda lectura para C.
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

El verificador no accede a la red, no abre archivos de artículos y no ejecuta software de los autores. Los 18 controles originales siguen intactos; se añadió un control sintético que separa el número de etiquetas del número e identidad de asignaciones. Los negativos cubren también pertenencia/ejecución, obligación/permiso, delegación/cumplimiento y autoridad/asignación.

## Licencias y custodia

No se incluyen PDFs ni copias textuales de fuentes. El manuscrito UvA de AgentCoRe se consultó individualmente; su ficha señala submitted manuscript y aviso sin licencia abierta. W7147738205 se leyó en su HTML arXiv v1; la ficha declara CC BY 4.0, pero no se adjunta el artículo. Los fixtures y síntesis originales de este expediente se distribuyen como documentación propia del expediente.

## Estado de integración

La rama local `codex/phase1-contrast-rbac-comma-agentcore-20270102` contiene solo este expediente sobre la base verificada `0498893659c6c6902c9e68d26f0ab86e7dd92849`. La publicación remota y el PR borrador quedan separados de los maestros y de las otras ramas.
