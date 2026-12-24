// Ejecutar desde una copia git que contenga las bases fijadas: node registro-investigacion/replicacion/fase-1-roles/verificar-adjudicacion-r4-d-20261222.mjs
import {readFileSync} from "node:fs";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {dirname,resolve} from "node:path";
const here=dirname(fileURLToPath(import.meta.url));
const root=resolve(here,"../../..");
function archived(ref,path){return execFileSync("git",["show",ref+":"+path],{cwd:root,encoding:"utf8",maxBuffer:10*1024*1024});}
const expected={
  "W4312367825": {
    "status": "E1",
    "src": "7939260004"
  },
  "W4385709040": {
    "status": "E1",
    "src": "7939260004"
  },
  "W4312659764": {
    "status": "E1",
    "src": "7939260004"
  },
  "W4411292743": {
    "status": "E1",
    "src": "7939260004"
  },
  "W7135479442": {
    "status": "E1",
    "src": "7939260004"
  },
  "W3208680605": {
    "status": "D",
    "src": "7939260004"
  },
  "W1702147533": {
    "status": "E1",
    "src": "7939309776"
  },
  "W4390048758": {
    "status": "E1",
    "src": "7939309776"
  },
  "W4416739650": {
    "status": "E1",
    "src": "7939309776"
  },
  "W4381163589": {
    "status": "E1",
    "src": "7939309776"
  },
  "W4390048787": {
    "status": "E1",
    "src": "7939309776"
  },
  "W7167409999": {
    "status": "E1",
    "src": "7939309776"
  },
  "W4321371992": {
    "status": "E1",
    "src": "7939309776"
  },
  "W4405775388": {
    "status": "I_PROPUESTA",
    "src": "7939309776"
  },
  "W4285187782": {
    "status": "E1",
    "src": "7939327392"
  },
  "W4377249609": {
    "status": "E1",
    "src": "7939327392"
  },
  "W4388201860": {
    "status": "E1",
    "src": "7939327392"
  },
  "W4284964619": {
    "status": "E1",
    "src": "7939327392"
  },
  "W3211870718": {
    "status": "E1",
    "src": "7939327392"
  },
  "W4396617375": {
    "status": "E1",
    "src": "7939327392"
  },
  "W4412097889": {
    "status": "E1",
    "src": "7939327392"
  },
  "W7222850024": {
    "status": "E1",
    "src": "7939327392"
  },
  "W4401023541": {
    "status": "E2",
    "src": "7939327392"
  },
  "W2740307432": {
    "status": "E1",
    "src": "7939348047"
  },
  "W4400614535": {
    "status": "E1",
    "src": "7939348047"
  },
  "W4390048733": {
    "status": "E1",
    "src": "7939348047"
  },
  "W4411096111": {
    "status": "E1",
    "src": "7939348047"
  },
  "W4405376833": {
    "status": "E1",
    "src": "7939348047"
  },
  "W7135899607": {
    "status": "E1",
    "src": "7939348047"
  },
  "W7120487231": {
    "status": "E1",
    "src": "7939348047"
  },
  "W4405931523": {
    "status": "E1",
    "src": "7939348047"
  },
  "W4313485721": {
    "status": "E1",
    "src": "7939348047"
  },
  "W2272042402": {
    "status": "I_PROPUESTA",
    "src": "7939348047"
  },
  "W4390048845": {
    "status": "I_PROPUESTA",
    "src": "7939348047"
  },
  "W4415421906": {
    "status": "I_PROPUESTA",
    "src": "7939348047"
  },
  "W4405931524": {
    "status": "I_PROPUESTA",
    "src": "7939348047"
  }
};
function parse(csv){const lines=csv.trimEnd().split("\n");return lines.map(l=>{const fields=[];let v="",q=false;for(let i=0;i<l.length;i++){const c=l[i];if(c==='"'){if(q&&l[i+1]==='"'){v+='"';i++}else q=!q;}else if(c===","&&!q){fields.push(v);v=""}else v+=c;}if(q)throw Error("CSV multilínea/quotes");fields.push(v);return fields;});}
function verify(d,p,a,doc,cola){
  const src=parse(d), ph=parse(p), out=parse(a);
  const cols=src.shift(), pi=ph.shift(), hi=out.shift();
  const id=cols.indexOf("id_openalex"), st=cols.indexOf("grupo_reconciliacion"), l=cols.indexOf("referencia_evidencia");
  const ix=pi.indexOf("id"), ie=pi.indexOf("etapa2");
  const srcMap=new Map(src.map(r=>[r[id],r])), form=new Map(ph.map(r=>[r[ix],r[ie]]));
  if(src.length!==47||srcMap.size!==47||out.length!==47||new Set(out.map(r=>r[0])).size!==47)throw Error("cohorte / duplicados");
  const counts={}; for(const row of out){
    const [key,decision,ref,link,duplicate]=row,s=srcMap.get(key);if(!s)throw Error("ID ajeno");
    if(ref!==s[l])throw Error("localizador alterado");
    const m=ref.match(/:L(\d+)(?:;|$)/); if(!m)throw Error("localizador inválido "+key);
    const evidence=doc.split("\n")[Number(m[1])-1]||"";
    if(decision==="A"){if(!evidence.includes(key))throw Error("A no localizada "+key);}
    else if(key==="W4401023541"){if(!evidence.startsWith("| W4390048845 |")||!evidence.includes("resumen IJCAI W4401023541"))throw Error("derivación no localizada");}
    else if(!new RegExp("^\\|\\s*"+key+"(?:\\s*\\||\\s*·)").test(evidence))throw Error("identidad de evidencia "+key);
    if(key==="W4405775388"&&(!ref.endsWith("cola-r4-cotejada-20261220.csv:L87")||!cola.split("\n")[86].startsWith('"W4405775388",')||!cola.split("\n")[86].includes("PSD2")))throw Error("evidencia PSD2");
    if(s[st]==="I_FORMAL_MAIN_REUTILIZABLE"){if(decision!=="I_MAIN"||form.get(key)!=="I")throw Error("I previa");}
    else if(s[st]==="PENDIENTE_REAL"){if(decision!=="A")throw Error("A previo");}
    else{const e=expected[key];if(!e||decision!==e.status||link!=="https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-"+e.src||form.has(key))throw Error("dictamen incorrecto "+key);}
    if((key==="W3208680605"&&duplicate!=="W7135479442")||(key!=="W3208680605"&&duplicate!==""))throw Error("duplicado sin destino");
    counts[decision]=(counts[decision]||0)+1;
  } const target={E1:29,D:1,E2:1,I_PROPUESTA:5,I_MAIN:5,A:6};
  if(Object.keys(target).some(k=>counts[k]!==target[k])||Object.keys(counts).length!==6)throw Error("balance");
  return counts;
}
const formalExpected={
  "W2272042402": [
    "P",
    "I",
    ""
  ],
  "W1702147533": [
    "P",
    "E1",
    ""
  ],
  "W2740307432": [
    "P",
    "I",
    ""
  ],
  "W4312367825": [
    "P",
    "E1",
    ""
  ],
  "W4390048758": [
    "P",
    "E1",
    ""
  ],
  "W4412097889": [
    "P",
    "E1",
    ""
  ],
  "W4385709040": [
    "P",
    "E1",
    ""
  ],
  "W4400614535": [
    "P",
    "E1",
    ""
  ],
  "W4411292743": [
    "P",
    "E1",
    ""
  ],
  "W4285187782": [
    "P",
    "E1",
    ""
  ],
  "W4405775388": [
    "P",
    "I",
    ""
  ],
  "W7135479442": [
    "P",
    "E1",
    ""
  ],
  "W4416739650": [
    "P",
    "E1",
    ""
  ],
  "W4381163589": [
    "P",
    "E1",
    ""
  ],
  "W4390048733": [
    "P",
    "E1",
    ""
  ],
  "W4390048845": [
    "P",
    "I",
    ""
  ],
  "W4411096111": [
    "P",
    "E1",
    ""
  ],
  "W4312659764": [
    "P",
    "E1",
    ""
  ],
  "W4377249609": [
    "P",
    "E1",
    ""
  ],
  "W4388201860": [
    "P",
    "E1",
    ""
  ],
  "W4284964619": [
    "P",
    "E1",
    ""
  ],
  "W3211870718": [
    "P",
    "E1",
    ""
  ],
  "W4401023541": [
    "P",
    "E2",
    ""
  ],
  "W4405376833": [
    "P",
    "E1",
    ""
  ],
  "W7135899607": [
    "P",
    "E1",
    ""
  ],
  "W4396617375": [
    "P",
    "E1",
    ""
  ],
  "W3208680605": [
    "D",
    "",
    "W7135479442"
  ],
  "W4321371992": [
    "P",
    "E1",
    ""
  ],
  "W4390048787": [
    "P",
    "E1",
    ""
  ],
  "W7120487231": [
    "P",
    "E1",
    ""
  ],
  "W4415421906": [
    "P",
    "I",
    ""
  ],
  "W7167409999": [
    "P",
    "E1",
    ""
  ],
  "W7222850024": [
    "P",
    "E1",
    ""
  ],
  "W4405931524": [
    "P",
    "I",
    ""
  ],
  "W4405931523": [
    "P",
    "E1",
    ""
  ],
  "W4313485721": [
    "P",
    "E1",
    ""
  ]
};
function formal(base,current,a){
 const b=parse(base), c=parse(current), header=b[0];
 if(JSON.stringify(c[0])!==JSON.stringify(header))throw Error("cabecera");
 const rows=new Map(c.slice(1).map(r=>[r[2],r]));
 const evidenceRows=new Map(parse(a).slice(1).map(row=>[row[0],row]));
 const evidenceRoot="https://github.com/xiidigital/PartyRole-Spec/blob/a7fdf6257aa3410bf8c3217aab93740993736a50/registro-investigacion/replicacion/fase-1-roles/conciliacion-dudosos-r4-20261220.md";
 const commentRoot="https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-";
 if(rows.size!==c.length-1)throw Error("ID repetido");
 for(const r of b.slice(1))if(JSON.stringify(r)!==JSON.stringify(rows.get(r[2])))throw Error("fila anterior alterada "+r[2]);
 const missing=Object.keys(formalExpected).filter(k=>!rows.has(k));if(missing.length)throw Error("faltantes "+missing);
 const additions=c.slice(1).filter(r=>!b.slice(1).some(v=>v[2]===r[2]));
 if(additions.length!==36)throw Error("adiciones");
 let counts={};
 for(const r of additions){const [id,stage1,stage2,dup]=[r[2],r[3],r[5],r[7]];
 const e=formalExpected[id];
 if(!e||JSON.stringify([stage1,stage2,dup])!==JSON.stringify(e))throw Error("dictamen "+id);
 const evidence=evidenceRows.get(id), history=expected[id];
 const location=evidence?.[2].match(/^conciliacion-dudosos-r4-20261220\.md:ID (W\d+):L(\d+)(?:;|$)/);
 if(!history||!location||location[1]!==id||evidence[3]!==commentRoot+history.src)throw Error("identidad de fuente formal "+id);
 const formalComment=id==="W2740307432"?"7956948925":history.src;
 const suffix=" ["+commentRoot+formalComment+"] ["+evidenceRoot+"#L"+location[2]+"]";
 if(!r[8].endsWith(suffix))throw Error("localizador/comentario formal exacto "+id);
 if(id==="W4405775388"&&(!evidence[2].endsWith("cola-r4-cotejada-20261220.csv:L87")||!r[8].includes("https://github.com/xiidigital/PartyRole-Spec/blob/3e1fbc91048a1f6a9b46e561f8b97c43aa4fff80/registro-investigacion/replicacion/fase-1-roles/cola-r4-cotejada-20261220.csv#L87")))throw Error("localizador formal PSD2");
 if(dup&&!rows.has(dup))throw Error("duplicado sin registro");
 if(id==="W2740307432"&&(stage2!=="I"||r[6]!==""||!r[8].includes("RQ-04/05/06/08")||!r[8].includes("no acredita ejercicio, autoridad ni identidad de unidad")||!r[8].includes("aristas R2/R4 no corroboradas")||!r[8].includes("EUMAS otra edición")))throw Error("límites del comparador WOA");
 if(id==="W2272042402"&&(!r[8].includes("W2076402187")||!r[8].includes("no corroboración independiente")||!rows.has("W2076402187")))throw Error("genealogía Helena");
 const label=stage1==="D"?"D":stage2||"P";counts[label]=(counts[label]||0)+1;
 }
 if(c.filter(r=>r[5]==="I").length!==57)throw Error("saldo I");
 return {filas_previas:b.length-1,filas_totales:c.length-1,I:c.filter(r=>r[5]==="I").length,counts};
}
function tests(d,p,a,doc,cola,base,current){
 const h=verify(d,p,a,doc,cola), t=formal(base,current,a);
 const again=JSON.stringify([verify(d,p,a,doc,cola),formal(base,current,a)])===JSON.stringify([h,t]);
 if(!again)throw Error("repetición");
 const neg={};
 const mutate=(id,fn)=>current.split("\n").map(line=>line.includes(',"'+id+'",')?fn(line):line).join("\n");
 for(const [key,fn] of Object.entries({
  id:()=>verify(d,p,a,doc.split("\n").map((line,i)=>i===183?line.replace("| W7222850024 |","| W9999999999 |"):line).join("\n"),cola),
  linea:()=>verify(d.replace("W7222850024:L184","W7222850024:L185"),p,a.replace("W7222850024:L184","W7222850024:L185"),doc,cola),
  decision:()=>formal(base,current.replace('"W2740307432","P"','"W2740307432","D"'),a),
  localizador_formal:()=>formal(base,mutate("W7222850024",line=>line.replace("#L184]","#L185]")),a),
  comentario_formal:()=>formal(base,mutate("W7222850024",line=>line.replace("issuecomment-7939327392]","issuecomment-7939348047]")),a),
  psd2_formal:()=>formal(base,mutate("W4405775388",line=>line.replace("cola-r4-cotejada-20261220.csv#L87","cola-r4-cotejada-20261220.csv#L88")),a),
  comentario_woa:()=>formal(base,mutate("W2740307432",line=>line.replace("issuecomment-7956948925]","issuecomment-7939348047]")),a),
  perdida:()=>formal(base,current.replace(/\n[^\n]*W2272042402[^\n]*/,""),a),
  historial:()=>formal(base,current.replace("Representación conceptual del rol","ALTERADO"),a)
 })) {try{fn();neg[key]=false}catch{neg[key]=true}}
 if(!Object.values(neg).every(Boolean))throw Error("negativo no detectado "+JSON.stringify(neg));
 return {historico:h,formal:t,repeticion:again,negativos:neg}
}
const d=readFileSync(resolve(here,"evaluacion-disposiciones-r4-d-20261222.csv"),"utf8");
const a=readFileSync(resolve(here,"adjudicacion-r4-d-20261222.csv"),"utf8");
const doc=archived("a7fdf6257aa3410bf8c3217aab93740993736a50","registro-investigacion/replicacion/fase-1-roles/conciliacion-dudosos-r4-20261220.md");
const cola=archived("3e1fbc91048a1f6a9b46e561f8b97c43aa4fff80","registro-investigacion/replicacion/fase-1-roles/cola-r4-cotejada-20261220.csv");
const p=archived("a7fdf6257aa3410bf8c3217aab93740993736a50","registro-investigacion/piloto.csv");
const base=archived("3e1fbc91048a1f6a9b46e561f8b97c43aa4fff80","registro-investigacion/piloto.csv");
const current=readFileSync(resolve(here,"../../piloto.csv"),"utf8");
console.log(JSON.stringify(tests(d,p,a,doc,cola,base,current)));
