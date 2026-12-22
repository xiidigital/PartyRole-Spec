# Adenda: los dos últimos orígenes de la cola sin arista

**Base:** `97dd4f25d454adc4d6321c41191733294689aaae` · **Fecha:** 21-12-2026, CDMX · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131).

Tras el acceso parcial registrado en la adenda anterior, localicé otras presentaciones accesibles de las **mismas obras**, mediante DOI exacto; no se amplió la búsqueda bibliográfica en índices ni se repitió la selección. No asumí igualdad binaria entre copias.

| Citante | Destino incluido | Localizador |
| --- | --- | --- |
| `W4206325157` | `SRC-0003` | [FOIS 2021, ref. [20], pp. 75–76 §4.2; Toyoshima 2021 Applied Ontology 16(2), no confundir ICBO 2019](https://pdfs.semanticscholar.org/16df/e67fe3e0f36ad8dc1e7df210889d7a58073f.pdf#page=1) |
| `W4206325157` | `SRC-0002` | [FOIS 2021, ref. [45], §4.2 p.75; Masolo KR 2004](https://pdfs.semanticscholar.org/16df/e67fe3e0f36ad8dc1e7df210889d7a58073f.pdf#page=1) |
| `W4206325157` | `W2121939662` | [FOIS 2021, ref. [46], §4.2 pp.75–76; Loebe 2007](https://pdfs.semanticscholar.org/16df/e67fe3e0f36ad8dc1e7df210889d7a58073f.pdf#page=1) |
| `W4387492937` | `W3161906559` | [Derave 2024, bibliografía editorial visible, sexta entrada de la lista visible: Guizzardi et al. 2021](https://www.sciencedirect.com/science/article/pii/S0306437923001291) |

Para **W4206325157**, la copia maquetada de las actas, DOI 10.3233/FAIA210371, alojada por un tercero, muestra referencias consecutivas [1]–[52] en pp. 77–78, y aviso de licencia CC BY-NC 4.0. El [editor](https://journals.sagepub.com/doi/full/10.3233/FAIA210371) confirma dicha obra. No se deposita ni se presume identidad de bytes con el ejemplar editorial de #229. Los trabajos referidos [23] y [24] sobre género no se incorporan por la sola mención. [19] es Families of roles de 2015, no el capítulo de Kozaki 2012; [44] no es el capítulo DALT 2006 y [49] no es el artículo powerJava JOT 2007.

Para **W4387492937**, la [página editorial](https://www.sciencedirect.com/science/article/pii/S0306437923001291), artículo 102293, volumen 120, DOI 10.1016/j.is.2023.102293, anuncia 70 referencias, pero solo muestra parte de la lista. La referencia indicada es bibliográfica; no atribuyo la función de la cita en el cuerpo ni lectura de las 70. La coincidencia se hace por autoría, título, revista y año.

## Balance de los cortes

En conjunto, los 13 pares originales, 12 y 9 de las adendas previas y estos cuatro suman **38 pares dirigidos distintos**. Los **16 de 16 orígenes** que aparecían sin traza en el corte original tienen ahora al menos una relación con una obra ya incluida. Este resultado cierra únicamente aquella comprobación de presencia de arista. No significa que se hayan dictaminado todas las referencias de las 30 I, no modifica selección ni satisface la parada E-05.

```js
function verify(csv, a, b, c, cohort) {
  const alias={W2038429440:"SRC-0001",W7250647378:"SRC-0002",W3135634956:"SRC-0003"};
  const md=s=>[...s.matchAll(/^\| \x60(W\d+|SRC-\d+)\x60 \| \x60(W\d+|SRC-\d+)\x60 \|/gm)].map(m=>m.slice(1,3));
  const key=([x,y])=>(alias[x]||x)+">"+(alias[y]||y);
  const first=csv.trim().split(/\r?\n/).slice(1).map(l=>l.split(",").slice(0,2));
  const groups=[first,md(a),md(b),md(c)];
  const keys=new Set(groups.flat().map(key));
  const origins=new Set(groups.slice(1).flat().map(p=>p[0]));
  const missing=cohort.split(/\r?\n/).filter(l=>l.includes(",sin_traza_saliente_local_en_el_corte,")).map(l=>l.split(",")[0]).filter(x=>!origins.has(x));
  if(groups.map(g=>g.length).join(",")!=="13,12,9,4"||keys.size!==38||missing.length!==0||origins.size!==16) throw Error("Cruce incongruente");
  return {pares:keys.size,origenes_reconciliados:origins.size,sin_arista_en_este_cruce:missing};
}
```

Ejecuté esta función dos veces con las tablas fijadas y obtuve `{"pares":38,"origenes_reconciliados":16,"sin_arista_en_este_cruce":[]}`. Sustituir el tercer par de esta adenda por un duplicado del primero hace fallar el control. Para repetir, pasar los contenidos UTF-8 de `referencias-dirigidas.csv`, `adenda-12-pares-documentales.md`, `adenda-seis-origenes.md`, esta adenda y `cohorte-30i.csv` en ese orden. Es una prueba de integridad y conteo, no una decisión de elegibilidad.
