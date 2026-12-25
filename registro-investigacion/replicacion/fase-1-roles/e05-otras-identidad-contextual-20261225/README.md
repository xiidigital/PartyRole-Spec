# E-05 · identidad por dominio y roles contextuales · 25-12-2026

Este bloque parte del `main` `0610fe5ca7f977aaea6efc901eb3217c30bc019d`, tras integrar #329. Revisa únicamente identidades ya capturadas y evidencia exacta existente o públicamente legible. No abre búsquedas, no consulta proveedores ni Scopus, no reintenta Library/403 y no incorpora originales, hashes privados, rutas de custodia o URLs firmadas. Se proponen tres I parciales de etapa 2 y se conserva P en etapa 1 en las tres.

## Dictámenes candidatos

| Identidad histórica | Etapa 1 | Etapa 2 | Evidencia y alcance | Límite |
| --- | --- | --- | --- | --- |
| SRC-S-0681 · Benito Müller, “Identity and Ontology” (1997) | P | I parcial | §1, pp. 189–194; §§2.2–2.3, pp. 195–196: predicados de identidad vinculados a dominios y comparaciones no aplicables. | Comparador formal de identidad relativa a dominio. No modela partes organizativas, roles, asignación o autoridad. |
| SRC-S-0808 / W1551910683 · Joseph Naimo, “Ontology that Matters: Binding Relations” (2011) | P | I parcial | Cap. 24, pp. 262–263, p. 265 y pp. 267–270: pertenencia de clase frente a aplicabilidad predicativa; relaciones de enlace en individuación/persistencia. | Comparador relacional de identidad e individuación. No especifica rol institucional, asignación ni autoridad. |
| W2927031970 · van Capelleveen et al., “The recommender canvas” (2019) | P | I parcial | §3.2.1, p. 101: actores y rol/interés dentro de características de dominio; Fig. 3, p. 111: aplicación del canvas a Sharebox. | Modelo aplicado de actores y posiciones contextuales; no generaliza una ontología de identidad ni reglas de mandato/autoridad. |

Las lecturas adicionales de Müller y Naimo fueron realizadas por el responsable y no se presentan como una revisión independiente. El texto de van Capelleveen se consultó directamente en la versión final alojada por UvA-DARE. Las tres decisiones se limitan a comparadores parciales; ninguna establece equivalencia general con PartyRole.

## Evidencia y derechos

- Müller: la página pública indica acceso abierto; no se localizó una licencia de redistribución. El rango del catálogo es pp. 189–224, mientras el PDF visible termina en p. 223; la diferencia se mantiene explícita. No se publica el PDF.
- Naimo: el volumen *An Anthology of Philosophical Studies*, vol. 5 (2011), cap. 24, declara derechos reservados. Se leyó en visor público y no se incorpora el original.
- van Capelleveen: UvA-DARE identifica la versión final publicada y consigna acceso bajo la enmienda Taverne; sus términos limitan la redistribución a otros y permiten uso personal individual. Se revisó en línea sin conservar el archivo en Git.

## Casos que permanecen pendientes

- SRC-S-0246 / W4406978847 se mantiene P: el texto ya revisado presenta participación y una estructura institucional, pero la transferencia a partido/rol/asignación sigue sin resolverse y una revisión independiente previa llegó a la misma reserva. No se repite la lectura ni se cambia su categoría.
- W2912402120 / DOI `10.3233/ao-190205` permanece P. La edición identificada es “Water features and their parts”; la gestión previa del PDF editorial recibió 403. No se reintentó ni se usa el título o un fragmento para excluir.

## Conciliación candidata

La base conserva 671 filas de piloto y 260 fuentes. El candidato añade tres filas y tres fuentes: 674/263; las nuevas filas mantienen P en etapa 1 y elevan I de 166 a 169. En la cohorte histórica fija de 2.346, la proyección es 621 decisiones definitivas y 1.725 pendientes. Las tres identidades reducen OTRAS en dos y MATRIZ en una, según sus categorías exactas de origen. Recibos propios: corte base 160/166; el denominador candidato sube a 169, con 160 terminales y nueve sin resolver (incluido Müller, sin W exacto). No hubo nuevas consultas de recibos y no se infiere cero. No se declara saturación ni cierre.

## Pruebas

Desde la raíz del repositorio:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-otras-identidad-contextual-20261225/verificar.py --repo .
python3 registro-investigacion/replicacion/fase-1-roles/e05-otras-identidad-contextual-20261225/verificar.py --repo . --self-test
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-otras-identidad-contextual-20261225/SHA256SUMS
git diff --check
```

El verificador comprueba prefijos exactos, identidades/DOI, etapa, localizadores, fuentes, pendientes, conteos y ausencia de binarios. Las pruebas negativas rechazan omisiones, duplicación, sustitución de identidad/DOI, cambio de etapa/localizador y pérdida del prefijo histórico.

## Referencias de seguimiento

Avance candidato: [PR #330](https://github.com/xiidigital/PartyRole-Spec/pull/330). E-05 y seguimiento general: [issue #131](https://github.com/xiidigital/PartyRole-Spec/issues/131). Evidencia previa de Müller: [#131/8073266469](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8073266469); Naimo: [#131/8073815335](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8073815335); lectura previa de Brodaric et al. y van Capelleveen et al.: [#131/8075064392](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8075064392).
