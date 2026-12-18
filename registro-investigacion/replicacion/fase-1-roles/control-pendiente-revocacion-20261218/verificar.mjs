import { readFileSync } from 'node:fs';
const casos = JSON.parse(readFileSync(new URL('./casos.json', import.meta.url), 'utf8'));
const clasificar = (c)=>{
  const {t,asignacion:a,instrumento:i,pendiente}=c;
  const asignacion = t<a.desde ? 'no_iniciada' : t>=a.hasta ? 'terminada' : 'vigente';
  const evidencia = !i ? 'ausente' : i.verificado===false ? 'sin_verificar' : 'verificada_en_fixture';
  const facultad = evidencia!=='verificada_en_fixture' ? 'no_acreditada'
    : i.revocadaEn!==null && t>=i.revocadaEn ? 'revocada'
    : t<i.desde ? 'no_iniciada' : t>=i.hasta ? 'vencida' : 'vigente_en_el_registro';
  return {asignacion,facultad,pendiente,evidencia};
};
const verificar = (casos, clasificar)=>{
  const mismo=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const base=casos.map(c=>({id:c.id,...clasificar(c),coincide:mismo(clasificar(c),c.esperado)}));
  const mutacion=casos.filter(c=>{
    const r=clasificar(c);
    const alterada={...r,facultad:r.pendiente==='abierto'?'vigente_en_el_registro':r.facultad};
    return !mismo(alterada,c.esperado);
  }).map(c=>c.id);
  if(!base.every(x=>x.coincide)||mutacion.join(',')!=='C2,C3,C5,C7,C8')throw Error('El control lógico no distingue facultad de pendiente');
  return {casos:base,control_negativo:{regla_erronea:'pendiente abierto implica facultad vigente',detectado_en:mutacion}};
};
process.stdout.write(JSON.stringify(verificar(casos, clasificar), null, 2) + '\n');
