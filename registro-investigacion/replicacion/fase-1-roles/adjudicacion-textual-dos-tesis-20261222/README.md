# Adjudicación textual de dos tesis R6 · E-05

## Alcance

Este paquete resuelve solamente las dos identidades indicadas en #131: OpenAlex W1485087672 (sin DOI en la captura R6) y W1677686081 (DOI 10.4995/thesis/10251/28588). No hizo búsquedas nuevas ni consultó citas. Se recuperaron los textos exactos desde los repositorios institucionales indicados en el CSV. No se guardaron PDFs en Git. Las identidades se cotejan con las líneas físicas 32 y 109 de `../salientes-43-nuevas-20261222/cruce-identidades-entrantes.csv` (SHA-256 `19b472aba718fd17760ee7ba91c3ed1fb3a295a4a38604ab1a6d4630323bb2a1`).

La consulta fue dirigida a distinguir identidad/entidad, rol, admisión o asignación, contrato y autoridad; no se trató el resumen ni el uso de la palabra “rol” como prueba suficiente.

## Resultados propuestos

- **W1485087672 — I de etapa 2 propuesta.** Lekeas (2011) formaliza una solicitud para ocupar uno o más roles, la verificación de competencia comunicativa frente a los protocolos y la decisión de admisión de una Authority Agent. La tesis distingue de la admisión la asignación/participación societaria posterior y la entrega de descripciones de protocolo. §5.4 descompone el protocolo en roles constituyentes, pero no se trata como prueba de una regla general de asignación contextual de agentes a roles. §1.2, pp. 3–5; §3.9 p. 50; §3.10 p. 55; §5.4 p. 89. La tesis se enfoca en acceso/admisión; no demuestra mandato ni autoridad jurídica general. El repositorio llama a la copia “unspecified version” y avisa que puede diferir de la publicada.
- **W1677686081 — I de etapa 2 propuesta.** García Marqués (2013) formaliza roles, ocupantes, contratos de rol y de relación, derechos/deberes y normas. §3.3.3, pp. 84–85 y fig. 3.27 p. 89; §5.2.2, pp. 134–137. En mWater, Government Authority y Basin Authority se relacionan por autoridad, pero el modelo atribuye sus términos a legislación vigente y no a negociación de los agentes. No se extiende ese caso a una regla jurídica universal.

La primera fila de etapa 1 queda `P` y su etapa 2 `I`; se preserva la distinción entre superar el título y la inclusión textual. No se suman como mecanismos independientes ni se altera el corte de citas.

## Archivos, versiones y reproducibilidad

`adjudicacion.csv` conserva autor, año, DOI/ID, enlaces institucionales, versión, bytes, SHA-256, localizadores, derechos y motivo. Los hashes corresponden a los PDFs verificados el 22-12-2026, hora America/Mexico_City; ninguno se añade a Git ni se redistribuye. La copia local de investigación de Lekeas se conserva en `ref/pub/SRC-0180_lekeas-2011.pdf` (1788517 bytes, SHA-256 `a802f7cb2157d1d0964e6e26d9c62f05ac4f023c6d7bea9b45b856870bb0bfea`). La regla específica en `.gitignore` confirma que esa ruta se mantiene fuera del repositorio público. El aviso del repositorio permite investigación/estudio personal con atribución. Para UPV no se verificó licencia de redistribución; la tesis no se publica.

`verificar.py` comprueba las dos filas, la conciliación con `piloto.csv` y la preservación byte a byte de las 377 filas anteriores desde el SHA fijado de `origin/main`. Sus negativos prueban omisión, duplicación, sustitución de identidad y dictamen indebido. `SHA256SUMS` fija los artefactos de texto del paquete.

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/adjudicacion-textual-dos-tesis-20261222/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/adjudicacion-textual-dos-tesis-20261222/SHA256SUMS
git diff --check
```

Este avance es una propuesta E-05 sujeta a revisión del PR. No declara completa la ronda de citas, saturación ni fase 1.
