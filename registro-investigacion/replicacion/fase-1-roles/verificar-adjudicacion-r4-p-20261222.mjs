// Node.js, desde cualquier directorio. Matriz y piloto fijados en c54dce4885a664064474b5c79de404f1d4500749.
import {readFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {dirname,resolve} from "node:path";
const here=dirname(fileURLToPath(import.meta.url));const expected={
  "W2790823473": {
    "src": "7939497594",
    "status": "I_PROPUESTA",
    "family": "Rumer"
  },
  "W2189000686": {
    "src": "7939497594",
    "status": "I_PROPUESTA",
    "family": "Scala roles"
  },
  "W4200230695": {
    "src": "7939497594",
    "status": "I_PROPUESTA",
    "family": "UFO"
  },
  "W4317615175": {
    "src": "7939497594",
    "status": "I_PROPUESTA",
    "family": "Transformación organizacional"
  },
  "W4390098418": {
    "src": "7939497594",
    "status": "E1",
    "family": "Metamodelado"
  },
  "W7214353445": {
    "src": "7939497594",
    "status": "E1",
    "family": "Metamodelado"
  },
  "W2057509737": {
    "src": "7939497594",
    "status": "E1",
    "family": "JavaStage"
  },
  "W2259473106": {
    "src": "7939497594",
    "status": "E1",
    "family": "JavaStage"
  },
  "W1529717444": {
    "src": "7939497594",
    "status": "D",
    "family": "JADE"
  },
  "W33605851": {
    "src": "7939506167",
    "status": "I_PROPUESTA",
    "family": "Compromisos MAS"
  },
  "W2130311044": {
    "src": "7939506167",
    "status": "I_PROPUESTA",
    "family": "Epsilon"
  },
  "W1515209525": {
    "src": "7939506167",
    "status": "I_PROPUESTA",
    "family": "JADE"
  },
  "W3102588535": {
    "src": "7939506167",
    "status": "I_PROPUESTA",
    "family": "Contextos relacionales"
  },
  "W1967195989": {
    "src": "7939506167",
    "status": "I_PROPUESTA",
    "family": "powerJava"
  },
  "W2324096654": {
    "src": "7939506167",
    "status": "I_PROPUESTA",
    "family": "Oragent"
  },
  "W2325923102": {
    "src": "7939506167",
    "status": "I_PROPUESTA",
    "family": "Dynamic Role Model"
  },
  "W4417539639": {
    "src": "7939506167",
    "status": "I_PROPUESTA",
    "family": "BFO realizables"
  },
  "W2059501804": {
    "src": "7939506167",
    "status": "E1",
    "family": "Delegación de software"
  },
  "W1495712467": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "Organización MAS"
  },
  "W2399729479": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "JADE"
  },
  "W1555191384": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "JADE"
  },
  "W2076402187": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "Helena"
  },
  "W4250862576": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "powerJava"
  },
  "W2103912058": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "Scala roles"
  },
  "W2167427590": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "powerJava"
  },
  "W1769989737": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "powerJava"
  },
  "W1982283142": {
    "src": "7939514428",
    "status": "I_PROPUESTA",
    "family": "Composición rol-componente"
  },
  "W86882898": {
    "src": "7939246518",
    "status": "A",
    "family": "JavaStage"
  },
  "W2012264922": {
    "src": "7939246518",
    "status": "A",
    "family": "Epsilon"
  },
  "W2100180274": {
    "src": "7939246518",
    "status": "A",
    "family": "Objetos rol"
  },
  "W2117520906": {
    "src": "7939246518",
    "status": "A",
    "family": "Epsilon"
  },
  "W2162152221": {
    "src": "7939246518",
    "status": "A",
    "family": "JavaStage"
  },
  "W10714571": {
    "src": "7939246518",
    "status": "A",
    "family": "JavaStage"
  },
  "W1584612305": {
    "src": "7939246518",
    "status": "A",
    "family": "JavaStage"
  },
  "W3206217478": {
    "src": "7939246518",
    "status": "A",
    "family": "COFRIS"
  }
};
function parse(csv){const lines=csv.trimEnd().split("\n");return lines.map(l=>{const fields=[];let v="",q=false;for(let i=0;i<l.length;i++){const c=l[i];if(c==='"'){if(q&&l[i+1]==='"'){v+='"';i++}else q=!q;}else if(c===","&&!q){fields.push(v);v=""}else v+=c;}if(q)throw Error("CSV multilínea/quotes");fields.push(v);return fields;});}
function verificar(source,pilot,out){const s=parse(source),p=parse(pilot),o=parse(out);
const sh=s.shift(),ph=p.shift(),oh=o.shift();const id=sh.indexOf("id_openalex"),pid=ph.indexOf("id");const ids=new Set(s.map(r=>r[id])),formal=new Set(p.map(r=>r[pid]));
if(s.length!==35||ids.size!==35||o.length!==35||new Set(o.map(r=>r[0])).size!==35)throw Error("cohorte / duplicados");
const counts={},fams=new Set();for(const [k,v,f,u,dup] of o){const e=expected[k];if(!ids.has(k)||formal.has(k)||!e||e.status!==v||e.family!==f||u!=="https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-"+e.src)throw Error("identidad/dictamen");if(v==="D"?dup!=="W2399729479"||k!=="W1529717444":dup!=="")throw Error("duplicado");counts[v]=(counts[v]||0)+1;if(v==="I_PROPUESTA")fams.add(f);}
const target={I_PROPUESTA:21,E1:5,D:1,A:8};if(Object.keys(target).some(k=>counts[k]!==target[k])||Object.keys(counts).length!==4)throw Error("balance");return {counts,familias_de_I_propuestas:fams.size};}
const s=readFileSync(resolve(here,"evaluacion-textual-r4-p-pendientes-20261221.csv"),"utf8"),p=readFileSync(resolve(here,"../../piloto.csv"),"utf8"),o=readFileSync(resolve(here,"adjudicacion-r4-p-20261222.csv"),"utf8");const a=verificar(s,p,o),b=verificar(s,p,o);if(JSON.stringify(a)!==JSON.stringify(b))throw Error("repetición");let neg=false;try{verificar(s,p,o.replace('"W1495712467"','"W9999999999"'))}catch{neg=true;}if(!neg)throw Error("negativo");console.log(JSON.stringify({resultado:a,repeticion:true,negativo_id:neg}));
