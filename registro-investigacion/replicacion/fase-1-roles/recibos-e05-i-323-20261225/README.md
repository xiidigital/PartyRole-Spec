# Recibos entrantes propios de las I incorporadas por #323

Este expediente registra el corte de citas entrantes para las tres inclusiones de #323 que tienen un identificador OpenAlex exacto. No cambia el piloto ni adjudica las obras citantes.

## Corte y resultado

Se reutiliza el corte público de OpenAlex al 12-12-2026. Las tres consultas fueron no autenticadas y terminaron en una página HTTP 200 cada una:

| Semilla exacta | Fuente del piloto | DOI registrado | Resultado terminal |
|---|---|---|---:|
| `W7235365858` | `SRC-0263` | `10.48550/arxiv.2611.18952` | 0 citantes |
| `W4400932824` | `SRC-0264` | — | 7 citantes |
| `W3029173285` | `SRC-0265` (`SRC-097`) | `10.11591/ijeecs.v12.i3.pp1394-1400` | 2 citantes |

El paquete conserva 3 páginas crudas, 9 pares dirigidos y 9 IDs citantes distintos. El resultado cero de `W7235365858` sí es terminal. `SRC-S-0285` no tiene un W exacto comprobado; no se contó como cero. Con el corte anterior de 153/154, las cuatro I incorporadas por #323 elevan el denominador a 158. Los tres recibos de este paquete dejan 156/158 terminales; permanecen pendientes ECGI y `SRC-S-0285` sin W exacto. Cobertura de recibos y decisión científica son medidas distintas.

## Segunda lectura de las propuestas OTRAS/R6 de #131

Se consultaron únicamente los comentarios [8067279117](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8067279117), [8067868571](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8067868571) y [8068496899](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8068496899), y se cotejaron el archivo privado de Library materializado y el inventario local `private-evidence/partyrole`. No se localizaron allí copias exactas verificables por identidad/edición de las quince obras descritas en esos comentarios, ni se descargaron fuentes. Por eso no se presenta una segunda lectura como si se hubiera realizado y no se cambia ninguna propuesta o P:

- #8067279117: `W137437123`, `W1498444112` y `W1711794216` permanecen como propuestas I sin segunda lectura local independiente.
- #8067868571: `SRC-S-0196`, `SRC-S-0316` y `SRC-S-0332` permanecen como propuestas I/E2 pendientes de contraste independiente; `SRC-S-0638`, `SRC-S-0921` y `SRC-S-0657` conservan P.
- #8068496899: `SRC-S-0920` conserva E2 propuesta; `SRC-S-0933`, `SRC-S-0717`, `SRC-S-0719`, `SRC-S-0806` y `SRC-S-0943` conservan P.

Los localizadores y límites ya asentados en esos comentarios siguen siendo el registro de la primera lectura; no los presentamos como una segunda lectura. Para adjudicar las siete propuestas I/E2 basta con hacer accesibles sus ediciones exactas: `W137437123`, `W1498444112`, `W1711794216`, `SRC-S-0196`, `SRC-S-0316`, `SRC-S-0332` y `SRC-S-0920`. Las otras ocho permanecen P y no requieren nueva gestión para conservar ese estado. No se reintentaron rutas denegadas ni se amplió el corpus.

## Reproducción

Desde la raíz del repositorio:

```sh
python3 registro-investigacion/replicacion/fase-1-roles/recibos-e05-i-323-20261225/verificar.py --repo . --self-test
cd registro-investigacion/replicacion/fase-1-roles/recibos-e05-i-323-20261225
sha256sum -c SHA256SUMS
```

El verificador reconstruye `pares-entrantes.csv` desde cada JSON, concilia identidad/DOI/fuente con los dictámenes I de la base de #323, contrasta el ledger con el manifiesto y rechaza siete mutaciones de ID, huella, omisión de par, terminalidad, ruta cruda, destino y URL. Las respuestas brutas y sus hashes están en `raw/` y `manifest.json`. El expediente no contiene PDFs ni copias privadas.

## Base y límites

Base exacta: `d35184fde97598ca0259fa60a6277dba67576df3` (#323 integrado). El piloto permanece en 662 filas y 158 I; el catálogo de fuentes permanece en 251. El expediente no acredita bibliografía impresa, elegibilidad de citantes, exhaustividad fuera del proveedor ni saturación. No cambia E-05, el saldo de selección, las fuentes o el piloto.
