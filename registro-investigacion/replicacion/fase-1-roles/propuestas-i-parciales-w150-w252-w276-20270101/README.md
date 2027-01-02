# Tres propuestas I parciales de etapa 2

**Estado:** propuesta científica versionada, no integrada. Este expediente contiene exactamente W1506846451, W2528111572 y W2761999636. Conserva sus P históricas de etapa 1 y registra las propuestas I parciales de etapa 2 como no integradas.

## Base y duplicados

Este expediente da seguimiento a la comparación metodológica registrada en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

Se preparó sobre `main` `0498893659c6c6902c9e68d26f0ab86e7dd92849`. En ese corte, `02-bibliografia/fuentes.csv` y `registro-investigacion/piloto.csv` no contienen filas para estos tres Work IDs. El cotejo de las adiciones de #468–#477, #479 y #480 tampoco encontró propuestas de estos IDs. La ausencia de fila actual no cambia la P histórica ni implica exclusión.

## Dictámenes propuestos

- **W1506846451 — Sharpanskykh y Treur (2010), _A Temporal Trace Language for Formal Modelling and Analysis of Agent Systems_.** I parcial comparativa. La lectura previa localiza una función abstracta de rol separada del agente, subroles e interacciones. Esto permite contraste conceptual; no acredita asignación contextual persistente, continuidad, autoridad jurídica, mandato ni acto. Localizadores: §4.2, tabla 2, figura 2, pp. físicas 1 y 12–15. El DOI se conserva como metadato bibliográfico y no se afirma que aparezca impreso en la manifestación examinada.

- **W2528111572 — Andrews, Pritchett y Woolcock (2016), _Scaling PDIA Solutions through Broad Agency, and Your Role_, CID Working Paper No. 315.** I parcial instrumental/comparativa. La lectura previa distingue funciones, personas que podrían desempeñarlas y mecanismos de movilización; no prueba facultad jurídica. Localizadores: tablas 1–3, pp. físicas 1–3 y 16–24, páginas impresas 15–23. La copia procesada para la segunda lectura no se declara byte a byte idéntica al archivo histórico; no se transfieren afirmaciones entre manifestaciones.

- **W2761999636 — Gerlein, McGinnity, Belatreche y Coleman (2017), _Network on Chip Architecture for Multi-Agent Systems in FPGA_.** I parcial como comparador de estructura conceptual. El modelo denomina roles a subobjetivos, coloca agentes en hojas y descompone comportamientos. Un subobjetivo llamado rol no equivale a la adscripción de una parte. Localizadores: §3, pp. físicas 1 y 5–8, páginas impresas 4–7. No se afirma identidad persistente, autoridad, mandato, ejercicio ni equivalencia editorial.

Las paráfrasis y los localizadores sintetizan cotejos ya registrados; este PR no hace una lectura nueva. No contiene citas textuales, PDF, huellas de originales privados ni URLs de adquisición.

## Identificadores y maestros

No se asignan identificadores SRC. Los marcadores provisionales del paquete anterior no se reutilizan; la reserva se hará en #76 después de la conciliación correspondiente. `adenda-maestros-pendiente.json` enumera las rutas que requerirían una conciliación futura. Ninguna se modifica aquí.

El expediente no añade una fila al catálogo o al piloto, no cambia STATUS, el índice ni la bitácora y no modifica el saldo E-05. La propuesta no cuenta como decisión integrada. El saldo se actualizaría solo después de revisión, reserva de identidad e integración válida.

## Reproducción

Con Python 3 estándar, sin red ni archivos de fuente:

```sh
sha256sum -c SHA256SUMS
python3 -B verificar.py
```

El verificador confirma las tres claves, P histórica, propuestas I parciales, ausencia de IDs SRC asignados y estado pendiente de la adenda futura.
