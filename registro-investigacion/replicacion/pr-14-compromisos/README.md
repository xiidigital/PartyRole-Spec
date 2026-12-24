# PR-14 · Control dirigido de compromisos sociales y roles

[Issue #135](https://github.com/xiidigital/PartyRole-Spec/issues/135) · [PR #137](https://github.com/xiidigital/PartyRole-Spec/pull/137) · [Coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76) · [Fuente primaria SRC-0175](../../../02-bibliografia/SRC-0175.md) · [Análisis](../../../02-bibliografia/compromisos-sociales-agentes.md)

La [traza S-0267](S-0267.json) registra la ruta editorial (HTTP 403), el registro de DOI Crossref (HTTP 200) y la copia pública alojada por un autor (HTTP 200, 43 páginas, SHA-256). La copia de autor consultada históricamente llevaba aviso de derechos reservados y la versión final no se confirmó. El 2026-12-24 el titular autorizó preservar privadamente el objeto exacto ya poseído en su biblioteca Git: 374385 bytes, 43 páginas, SHA-256 concordante con la traza histórica y segunda lectura local. Se comprobaron 13 anclas de localización (páginas físicas 1–2, 6–8, 20–25, 26–29 y 31–34). S-0267 conserva identificación del blob y registro de custodia. No se reincorpora el PDF reservado al candidato ni se afirma derecho de redistribución.

## Control estructural

`casos.json` transcribe dirección, contenido y estado del ejemplo de solicitud, rechazo y propuesta condicional de §4.4. El programa comprueba que:

- las instancias del mismo agente en sesiones/tipos distintos no se colapsan;
- la solicitud asigna debtor al receptor y creditor al emisor;
- el rechazo cancela ese compromiso dirigido;
- la propuesta condicional conserva dos compromisos de dirección y contenido distintos.

Este control verifica la tabla transcrita y sus invariantes estructurales; no implementa Role-SL, no valida las reglas epistémicas ni sustituye la lectura de la fuente.

Desde la raíz del repositorio, con Python 3 estándar:

```sh
p=registro-investigacion/replicacion/pr-14-compromisos
python3 "$p/contrastar.py" "$p/casos.json" /tmp/pr14-compromisos
cmp /tmp/pr14-compromisos "$p/resultado.json"
sha256sum -c "$p/SHA256SUMS"
```

El mismo agente puede hablar como proponente y oponente en diálogos distintos; la continuidad de sus actitudes entre esas sesiones queda fuera del modelo de la fuente. La lectura y sus límites están en [compromisos-sociales-agentes.md](../../../02-bibliografia/compromisos-sociales-agentes.md).

El manifiesto público verifica los artefactos textuales presentes. El ejemplar privado `SRC-0175.pdf` queda bajo control del titular; solicítese acceso autorizado y compruébese independientemente sin red ni redistribución (sustituir `COPIA_PRIVADA` por la ruta local del ejemplar autorizado):

```sh
printf '%s  %s\n' 'cfdeb01ad0dfdc1d2fc2e3fa4313778bb8de3e4f70ea50b3737a4d6430389f74' "$COPIA_PRIVADA" | sha256sum -c -
pdfinfo "$COPIA_PRIVADA" | grep -E 'Pages:|File size:'
```

Se esperan 43 páginas y 374385 bytes. La huella y los localizadores se registran en S-0267.json. La validación de bytes es distinta del control estructural y no convierte la copia autoral en versión editorial final. No se reintenta el 403 editorial.
