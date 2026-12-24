# Adenda: seis orígenes del corte sin traza

**Fecha:** 21-12-2026, CDMX. **Base:** `e100806a54bb57946e4c581c8aec23cebda83429`. **Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#241](https://github.com/xiidigital/PartyRole-Spec/pull/241).

Reutilicé los [cuatro pares ya documentados en la adjudicación de main](https://github.com/xiidigital/PartyRole-Spec/blob/a7fdf6257aa3410bf8c3217aab93740993736a50/registro-investigacion/replicacion/fase-1-roles/adjudicacion-cohorte-15-20261220/README.md#L64-L75) y cotejé directamente las bibliografías editoriales o la copia institucional ya identificada. No abrí nuevas consultas en índices ni repetí la selección.

| Citante | Destino incluido | Localizador |
| --- | --- | --- |
| `W2213201536` | `W2121939662` | [Springer, ref. 4: Loebe 2007, página final discrepante](https://link.springer.com/chapter/10.1007/978-3-642-33876-2_21#Sec10) |
| `W2019546779` | `W2121939662` | [Copia Twente, ref. 4, §I.B/fig. 4](https://ris.utwente.nl/ws/portalfiles/portal/5529644/towards.pdf) |
| `W2130485792` | `SRC-0001` | [Springer, ref. 10; no confundir refs. 11–12](https://link.springer.com/chapter/10.1007/978-3-540-25975-6_10) |
| `W2171475148` | `SRC-0002` | [Springer, ref. 4](https://link.springer.com/chapter/10.1007/11926078_58) |
| `W2171475148` | `SRC-0001` | [Springer, ref. 13; corresponde a R2 p1:89](https://link.springer.com/chapter/10.1007/11926078_58) |
| `W1577370705` | `SRC-0002` | [Springer, ref. 15, DALT 2006](https://link.springer.com/chapter/10.1007/11961536_6) |
| `W1577370705` | `SRC-0001` | [Springer, ref. 20, página final impresa anómala; título/año/revista coinciden](https://link.springer.com/chapter/10.1007/11961536_6) |
| `W3161906559` | `SRC-0001` | [ScienceDirect, primera referencia visible, artículo de 2000](https://www.sciencedirect.com/science/article/pii/S0169023X21000185) |
| `W3161906559` | `W2130485792` | [ScienceDirect, referencia visible con título y autores; introducción [11] confirma los cuatro autores y el trabajo de perfil UML](https://www.sciencedirect.com/science/article/pii/S0169023X21000185) |

Los primeros cuatro pares se recuperan de la adjudicación existente; los otros cinco se identifican por la bibliografía visible. La referencia a Guizzardi 2004 en el trabajo de 2021 es un enlace de identidad conceptual y bibliográfica (no iguala los dos perfiles). Las seis obras son orígenes distintos de los ocho de la adenda anterior.

### Denominadores y límites

- Bibliografías con enumeración completa visible en estas páginas: Kozaki 12, Meertens 7, Guizzardi 2004 30, Fukazawa 13, Boella DALT 22: **84 entradas**. No se declaran 84 decisiones de selección.
- La página de Guizzardi 2021 anuncia 75 referencias, pero muestra una lista parcial. No trato las entradas ocultas como revisadas.
- No confundo Hozo 2007 con el informe de 2004; ni powerJava SAC 2006 con el artículo JOT 2007; ni los otros dos trabajos de Steimann de la bibliografía de 2004 con la semilla 2000.
- El cruce alude a **34 pares distintos** (13 + 12 + 9): da alguna evidencia a **14 de 16** orígenes que el corte marcó sin traza. Quedan sin una relación en estas capas `W4206325157` y `W4387492937`. Para ambos se comprobó el enlace ya identificado: la página editorial FOIS 2021 y el PDF institucional de Derave no mostraron las referencias en este acceso. No es un cero bibliográfico ni un plazo de cierre.
- Mantengo íntegros los CSV originales, las huellas y los estados históricos. Ni el recuento ni estos pares constituyen adjudicación completa de todas las referencias ni parada E-05.

### Verificación del cruce

Código ejecutado en dos pasadas con los contenidos fijados; la sustitución del último par por el duplicado del anterior fue rechazada. El recuento normaliza solo los alias de semillas, no las identidades por similitud de título.

```js
function check(csv, previous, next, cohort) {
  const aliases = {W2038429440:"SRC-0001",W7250647378:"SRC-0002",W3135634956:"SRC-0003"};
  const norm = x => aliases[x] || x;
  const key = ([a,b]) => norm(a)+">"+norm(b);
  const md = s => [...s.matchAll(/^\| \x60(W\d+|SRC-\d+)\x60 \| \x60(W\d+|SRC-\d+)\x60 \|/gm)].map(m=>m.slice(1,3));
  const orig = csv.trim().split(/\r?\n/).slice(1).map(l=>l.split(",").slice(0,2));
  const p=md(previous), n=md(next);
  const merged = new Set([...orig,...p,...n].map(key));
  const origins = new Set([...p,...n].map(x=>x[0]));
  const noTrace = cohort.split(/\r?\n/).filter(l=>l.includes(",sin_traza_saliente_local_en_el_corte,")).map(l=>l.split(",")[0]);
  const remaining = noTrace.filter(id=>!origins.has(id));
  if(orig.length!==13 || p.length!==12 || n.length!==9 || merged.size!==34 ||
     noTrace.length!==16 || remaining.length!==2) throw Error("Cambió el corte o hay duplicados");
  return {pares:merged.size,recuperados:noTrace.length-remaining.length,restantes:remaining};
}
```

Para reproducir desde el directorio de este expediente, leer como UTF-8 `referencias-dirigidas.csv`, `adenda-12-pares-documentales.md`, esta adenda y `cohorte-30i.csv`; pasar sus contenidos a `check` en ese orden. Salida: `{"pares":34,"recuperados":14,"restantes":["W4206325157","W4387492937"]}`. El código comprueba el recuento y la ausencia de duplicados en este cruce, no la pertinencia de las obras.
