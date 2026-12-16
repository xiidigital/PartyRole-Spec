# FIX 4.4 EP311 · ¿Qué se repite en Parties?

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#documento-y-relación) · [SRC-0135](registro-fuentes.md#fix-44-ep311) · [S-0237](../registro-investigacion/bitacora-busquedas.csv)

## Evidencia de fuente

RQ-03, RQ-05 y RQ-06. FIX Protocol Ltd., [OrchestraFIX44](https://github.com/FIXTradingCommunity/orchestrations/blob/ed111f1bd84bb4e7209e52f939aefe83b86cbc7f/FIX%20Standard/OrchestraFIX44.xml#L19894-L19923), versión interna `FIX.4.4_EP311`, 2026-09-08, Orchestra v1.0. Lectura dirigida del 2026-12-13. SHA-256 del XML descargado por la API de contenidos en formato original, `a36262895e90bbcad2948e0c98072173a571a253ba63107a89617441c67a9f86`. El repositorio indica Apache-2.0 y el XML reserva derechos. Se conserva la referencia sin redistribuir la copia.

El grupo 1012 describe partes en el contexto del mensaje. En la anotación de `NoPartyIDs` (453), *should* recomienda combinaciones únicas dentro del grupo repetitivo. Las notas de los tres campos indican presencia requerida con contador positivo. El [diccionario, líneas 15986–15990](https://github.com/FIXTradingCommunity/orchestrations/blob/ed111f1bd84bb4e7209e52f939aefe83b86cbc7f/FIX%20Standard/OrchestraFIX44.xml#L15986-L15990) define `PartyID` (448) como código de parte. Su discriminador `PartyIDSource` (447) distingue la clase de código. `PartyRole` (452) expresa la función. La nota de 453 no establece una clave global ni un rechazo automático. Tampoco extiende la comparación a otros grupos del mensaje.

## Control local

Un grupo por mensaje ficticio. Proyección en orden 448, 447, 452. El contador se supone igual a la longitud de cada lista. Los conjuntos 447 y 452 del XML (líneas 7358–7378 y 7490–7517) distinguen D, código propio, de C, identificador de participante aceptado en el mercado, y 1, firma ejecutora, de 4, firma compensadora. Cambiar la fuente prueba solo la comparación literal.

```mermaid
flowchart LR
  A[Dos entradas idénticas] --> B[Un grupo]
  A --> C[Dos mensajes con una entrada cada uno]
  B --> D[Una repetición local]
  C --> E[Cero repeticiones locales]
  E -.-> F[Hipótesis abierta sobre continuidad]
```

Ejecutar en Python 3. Cada resultado cuenta entradas que exceden la primera aparición de una terna dentro de su grupo.

```python
a = ("FICT-7", "D", 1)
casos = {
    "duplicado": [[a, a]],
    "otro rol": [[a, ("FICT-7", "D", 4)]],
    "otra fuente": [[a, ("FICT-7", "C", 1)]],
    "dos mensajes": [[a], [a]],
}
observado = {k: sum(len(g) - len(set(g)) for g in grupos)
             for k, grupos in casos.items()}
print(observado)
assert observado == {"duplicado": 1, "otro rol": 0,
                     "otra fuente": 0, "dos mensajes": 0}
```

**Resultado observado.** Coincidencia con los cuatro valores esperados. Si se concatenan los dos mensajes antes de contar, aparece una repetición artificial para esta regla.

**Contraejemplo e inferencia.** Una función continua y dos nombramientos separados por una interrupción producen las mismas dos ternas observadas. Distinguirlos requeriría evidencia adicional del vínculo y sus intervalos. La prueba cuenta declaraciones. Quedan fuera los perfiles bilaterales, la conformidad del mensaje completo, la identidad jurídica, la autorización y el comportamiento de un receptor. No se emitieron mensajes.
