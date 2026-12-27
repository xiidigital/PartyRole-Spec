# Dos pistas institucionales de Bolonia · #275

El [balance de #425](ronda-cobertura-parcial-no-saturacion.md) dejaba dos obras en comprobación. El [control de ResearchGate](e05-275-dos-controles-20261227/README.md) se detuvo antes de solicitar los documentos por las condiciones del servicio. Este cotejo examina por separado dos resultados universitarios. De las direcciones de Bolonia solo se abrió la ficha bibliográfica de CRIS, una vez. No se solicitaron los PDF ni se repitieron las gestiones históricas.

## Procedencia y alcance

El 27 de diciembre de 2026, hacia las 04:41:45 UTC, la búsqueda pública de metadatos produjo estas dos pistas. Se conservan las cadenas literales y los localizadores de la sesión para distinguir los registros del buscador de la evidencia bibliográfica.

1. `site:unibo.it "Semi-Automatic Design of Agent Organisations" Karageorgos Thompson Mehandjiev` · resultado `turn925292916search12`, actas universitarias.
2. `site:unibo.it "Scholarly publishing and linked data" "Peroni" "Shotton" Vitali 2012 repository` · resultado `turn925292916search0`, ficha CRIS, identificador 11585/123088.

La comprobación partió de los [antecedentes A58](e05-gestiones-58-externas-20261227/disposiciones-58.csv) y del [seguimiento de #275](https://github.com/xiidigital/PartyRole-Spec/issues/275#issuecomment-8110384578). Se buscaron el dominio con la ruta, el identificador y las huellas de las direcciones en la historia Git de #424 y se revisó el cambio de #425. La búsqueda pública del repositorio no bastó para identificar los intentos. Se contrastaron las direcciones literales con los campos de los manifiestos conservados en custodia.

- **W2137901434 · DOI 10.1145/508791.508853.** La dirección de las actas coincide exactamente con el campo `source` de DOC-02. Es la ruta institucional que ya devolvió HTTP 503. Sigue cerrada.
- **W2054509941 · DOI 10.1145/2362499.2362502.** El campo `url_attempt` de DOC-03 confirma el HTTP 503 de la ruta de autor. La ficha CRIS es distinta. El 503 de la ruta de autor no se atribuye a CRIS.

## Verificación posterior de la ficha de W2054509941

El 27 de diciembre de 2026, hacia las 04:46 UTC, se consultó una sola vez la [ficha pública de la Universidad de Bolonia](https://cris.unibo.it/handle/11585/123088). En el registro de consulta `turn406984233view0` (96 líneas), la línea 11 y las líneas 25–51 identifican el trabajo de Peroni et al. de 2012 en i-Semantics, pp. 9–16, con DOI 10.1145/2362499.2362502. Las líneas 56–60 indican que los posibles adjuntos no están expuestos y que los derechos se reservan. La línea 67 advierte que la universidad no ha validado los datos.

La consulta aporta un cotejo bibliográfico. No acredita la versión de una copia ni el contenido del artículo. No se siguió el DOI ni se intentó acceder a adjuntos. W2137901434 conserva el 503 histórico sin nueva petición.

## Huellas de control

SHA-256 sobre los bytes originales de cada manifiesto y sobre cada dirección literal codificada en UTF-8 sin salto final. Los índices de `no_original` empiezan en cero.

| Evidencia | SHA-256 |
|---|---|
| Manifiesto DOC-02, localizador `no_original[0]` | `39f7e6c0fe7d0ec9672896cffe404f2b836498dc45a4071e402553c2da43f491` |
| Actas y ruta registrada en DOC-02 | `d52480575e2d9f2c2aba5ccabd4f96d9e769bd86249c4fe235e067ca33300bcf` |
| Manifiesto DOC-03, localizador `no_original[1]` | `4cf703cb9cc9d1c022c4059ad2dea6908f8ab5c6440f4bfbeacf0a0572bc6e87` |
| Ruta de autor de DOC-03 | `a0893e3549a105d878b875eca9f0520e83a5de5dfe6c4fa05365485e862b2312` |
| Ficha CRIS | `9852f3adf29f8ef2c585848240bd7fcf70d1009b7b5df41877e3dfb709ff6839` |

El verificador público conserva su alcance sobre #424. Reproducir la igualdad literal institucional requiere los manifiestos privados y las direcciones de origen. Las huellas permiten cotejar esos insumos sin difundirlos. Las dos prioridades externas siguen P. El control de acceso no aporta evidencia para inclusión, exclusión o saturación.
