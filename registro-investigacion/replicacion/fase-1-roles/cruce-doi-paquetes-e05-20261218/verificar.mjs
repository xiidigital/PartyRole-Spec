import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

const archivos = [
  "registro-investigacion/exportaciones/2026-12-16-openalex-roles-e05-pagina-1.csv",
  "registro-investigacion/replicacion/fase-1-roles/openalex-pagina-2.csv",
  "registro-investigacion/exportaciones/2026-12-16-crossref-roles-e05-pagina-1.csv",
  "registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/deduplicacion_trazable.csv"
];
const blobs = [
  "7ac2350072ee7c1bd7fe6abd02a93a4ea1578433",
  "46bbaf1d46f8ee27d192f7456d2f48f8f14b8cfc",
  "e056c2c5fe08d4914b3e4cf6b23d8919da41ab5a",
  "0ed7253478afc6304d03901d1b6fda5deb176f36"
];
const textos = archivos.map((archivo, i) => {
  const bytes = readFileSync(archivo);
  const blob = createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex');
  if (blob !== blobs[i]) throw Error('Blob distinto del corte fijado: ' + archivo);
  return bytes.toString('utf8');
});
const cruzar = (fs)=>{
function parse(src) {
  const rows=[]; let row=[],field="",q=false;
  for(let i=0;i<src.length;i++){let c=src[i];if(c==='"'){if(q&&src[i+1]==='"'){field+='"';i++;}else q=!q;}else if(!q&&c===','){row.push(field);field="";}else if(!q&&(c==='\n'||c==='\r')){if(c==='\r'&&src[i+1]==='\n')i++;row.push(field);if(row.some(Boolean))rows.push(row);row=[];field="";}else{field+=c;}}
  if(q)throw Error("CSV con comillas incompletas");
  if(row.length||field){row.push(field);rows.push(row);}
  const h=rows.shift();if(rows.some(r=>r.length!==h.length))throw Error("anchura CSV inesperada");
  return rows.map(r=>Object.fromEntries(h.map((x,i)=>[x,r[i]])));
}
const groups=fs.map(parse);
if(groups.map(g=>g.length).join(",")!=="100,100,100,600")throw Error("denominador inesperado");
const doi=v=>String(v||"").trim().toLowerCase().replace(/^https?:\/\/(?:dx\.)?doi\.org\//,"");
const gs=groups.slice(0,3).flat(), concept=groups[3];
const A=new Set(gs.map(x=>doi(x.doi)).filter(Boolean));
const B=new Set(concept.map(x=>doi(x.doi_normalizado)).filter(Boolean));
const I=[...A].filter(x=>B.has(x)).sort();
return {filas:groups.map(g=>g.length),filasConDOI:[gs.filter(x=>doi(x.doi)).length,concept.filter(x=>doi(x.doi_normalizado)).length],doiDistintos:[A.size,B.size],doiComunes:I.length,doiUnion:new Set([...A,...B]).size,coincidencias:I.map(k=>({doi:k,primerLote:gs.filter(x=>doi(x.doi)===k).map(x=>x.clasificacion_titulo),conceptual:concept.filter(x=>doi(x.doi_normalizado)===k).length}))};
};
const cruzarOpenAlex = (fs)=>{
function parse(src) {
  const rows=[]; let row=[],field="",q=false;
  for(let i=0;i<src.length;i++){let c=src[i];if(c==='"'){if(q&&src[i+1]==='"'){field+='"';i++;}else q=!q;}else if(!q&&c===','){row.push(field);field="";}else if(!q&&(c==='\n'||c==='\r')){if(c==='\r'&&src[i+1]==='\n')i++;row.push(field);if(row.some(Boolean))rows.push(row);row=[];field="";}else{field+=c;}}
  if(q)throw Error("CSV con comillas incompletas");
  if(row.length||field){row.push(field);rows.push(row);}
  const h=rows.shift();if(rows.some(r=>r.length!==h.length))throw Error("anchura CSV inesperada");
  return rows.map(r=>Object.fromEntries(h.map((x,i)=>[x,r[i]])));
}
const all=fs.map(parse); const w=s=>String(s||"").trim().replace(/^https?:\/\/openalex.org\//i,"").toUpperCase().match(/^W\d+$/)?.[0]||"";
const first=all.slice(0,3).flat().map(x=>({k:w(x.id_indice),doi:String(x.doi||"").trim()})).filter(x=>x.k);
const second=all[3].filter(x=>x.proveedor==="openalex").map(x=>({k:w(x.id_proveedor),doi:String(x.doi_normalizado||"").trim()})).filter(x=>x.k);
const a=new Set(first.map(x=>x.k)),b=new Set(second.map(x=>x.k));
const cross=[...a].filter(x=>b.has(x));
const left=first.filter(x=>!x.doi),right=second.filter(x=>!x.doi);
return {groups:all.map(x=>x.length),firstW:a.size,secondW:b.size,cross:cross.map(k=>({k,a:first.filter(x=>x.k===k),b:second.filter(x=>x.k===k)})),noDoiA:[left.length,new Set(left.map(x=>x.k)).size],noDoiB:[right.length,new Set(right.map(x=>x.k)).size],bOpenAlex:second.length};};
const baseOpenAlex = cruzarOpenAlex(textos);
const copia = textos.slice();
const idOriginal = 'W4414000528';
const idDelSegundoPaquete = 'W4391931807';
if (!copia[1].includes(',' + idOriginal + ',')) throw Error('No se encontró la fila fijada para el control');
copia[1] = copia[1].replace(',' + idOriginal + ',', ',' + idDelSegundoPaquete + ',');
const mutacion = cruzarOpenAlex(copia);
const detalle = mutacion.cross.map(x => x.k);
if (baseOpenAlex.cross.length !== 0 || detalle.join(',') !== idDelSegundoPaquete ||
    mutacion.groups.join(',') !== baseOpenAlex.groups.join(',')) {
  throw Error('El cruce no detecta el único ID compartido que se introdujo');
}
const controlMutacionId = {
  idsComunesBase: baseOpenAlex.cross.length,
  idsComunesMutacion: detalle.length,
  denominadoresIguales: true
};
const result = { ...cruzar(textos), controlOpenAlex: baseOpenAlex, controlMutacionId };
process.stdout.write(JSON.stringify(result, null, 2) + '\n');
