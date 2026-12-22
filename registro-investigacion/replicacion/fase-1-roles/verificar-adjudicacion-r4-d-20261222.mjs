// Ejecutar: node verificar-adjudicacion-r4-d-20261222.mjs
// Entradas: matriz y piloto fijados en main a7fdf6257aa3410bf8c3217aab93740993736a50; propuestas de #131.
import {readFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {dirname,resolve} from "node:path";
const here=dirname(fileURLToPath(import.meta.url));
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
function verify(d,p,a){
  const src=parse(d), ph=parse(p), out=parse(a);
  const cols=src.shift(), pi=ph.shift(), hi=out.shift();
  const id=cols.indexOf("id_openalex"), st=cols.indexOf("grupo_reconciliacion"), l=cols.indexOf("referencia_evidencia");
  const ix=pi.indexOf("id"), ie=pi.indexOf("etapa2");
  const srcMap=new Map(src.map(r=>[r[id],r])), form=new Map(ph.map(r=>[r[ix],r[ie]]));
  if(src.length!==47||srcMap.size!==47||out.length!==47||new Set(out.map(r=>r[0])).size!==47)throw Error("cohorte / duplicados");
  const counts={}; for(const row of out){
    const [key,decision,ref,link,duplicate]=row,s=srcMap.get(key);if(!s)throw Error("ID ajeno");
    if(ref!==s[l])throw Error("localizador alterado");
    if(s[st]==="I_FORMAL_MAIN_REUTILIZABLE"){if(decision!=="I_MAIN"||form.get(key)!=="I")throw Error("I previa");}
    else if(s[st]==="PENDIENTE_REAL"){if(decision!=="A")throw Error("A previo");}
    else{const e=expected[key];if(!e||decision!==e.status||link!=="https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-"+e.src||form.has(key))throw Error("dictamen incorrecto "+key);}
    if((key==="W3208680605"&&duplicate!=="W7135479442")||(key!=="W3208680605"&&duplicate!==""))throw Error("duplicado sin destino");
    counts[decision]=(counts[decision]||0)+1;
  } const target={E1:29,D:1,E2:1,I_PROPUESTA:5,I_MAIN:5,A:6};
  if(Object.keys(target).some(k=>counts[k]!==target[k])||Object.keys(counts).length!==6)throw Error("balance");
  return counts;
}
const d=readFileSync(resolve(here,"evaluacion-disposiciones-r4-d-20261222.csv"),"utf8"),p=readFileSync(resolve(here,"../../piloto.csv"),"utf8"),a=readFileSync(resolve(here,"adjudicacion-r4-d-20261222.csv"),"utf8");
const result=verify(d,p,a),repeat=verify(d,p,a);if(JSON.stringify(result)!==JSON.stringify(repeat))throw Error("repetición");
let rejected=false;try{verify(d,p,a.replace('"W2272042402"','"W9999999999"'))}catch{rejected=true;}if(!rejected)throw Error("sustitución no detectada");console.log(JSON.stringify({result,repeticion:true,negativo_id:rejected}));
