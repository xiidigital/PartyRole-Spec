import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

const archivo = '02-bibliografia/rastreo-semillas.md';
const esperado = '0394e077910867a4a795a4bbcfb12b24603a9b2f';
const bytes = readFileSync(archivo);
const blob = createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex');
if (blob !== esperado) throw Error('El inventario histórico no coincide con el corte fijado');
const verificar = (historico, control)=>{
  const celdas = l => l.split('|').slice(1,-1).map(x=>x.trim());
  const a = historico.split(/\r?\n/).filter(l=>/^\| SRC-000[23] /.test(l)).map(celdas);
  const b = control.split(/\r?\n/).filter(l=>/^\| M\d{2} \/ O\d{2} \|/.test(l)).map(celdas);
  if(a.length!==14||b.length!==15) throw Error('Denominador del corte inesperado');
  if(a.some(x=>x.length!==3)||b.some(x=>x.length!==5)) throw Error('Tabla incompleta');
  const cuenta=new Map(),lecturas=new Set();let locFinoPendiente=0;
  b.forEach(([clave,loc,titulo,nivel],i)=>{
    const [m,o]=clave.split(' / ');
    if(m!==('M'+String(i+1).padStart(2,'0'))) throw Error('Secuencia de menciones no preservada');
    const indice=Number(o.slice(1))-1;
    const fila=a[indice];
    if(!fila||titulo!==fila[1]||!(loc===fila[0]||loc.startsWith(fila[0]+' (')))throw Error('Desajuste con referencia histórica: '+m);
    const fine=loc.includes('sin localizador fino propio');
    if((o==='O12')!==fine)throw Error('Estado de los localizadores finos no preservado');
    if(fine)locFinoPendiente++;
    cuenta.set(o,(cuenta.get(o)||0)+1);
    if(!nivel.startsWith('Original sin cotejo registrado'))lecturas.add(o);
  });
  if(cuenta.size!==14||cuenta.get('O12')!==2||[...cuenta].some(([k,n])=>k!=='O12'&&n!==1))throw Error('Identidad o repetición inesperada');
  const lecturasEsperadas = ['O01','O02','O04','O06','O07','O10','O11','O13'];
  const clavesLeidas = [...lecturas].sort();
  if(clavesLeidas.join(',')!==lecturasEsperadas.join(',')||locFinoPendiente!==2)throw Error('Nivel de evidencia por obra distinto del corte');
  return {menciones:b.length,obras:cuenta.size,obras_con_cotejo_directo_documentado:lecturas.size,obras_sin_cotejo_directo_documentado:cuenta.size-lecturas.size,localizadores_finos_pendientes:locFinoPendiente,claves_con_cotejo_directo:clavesLeidas,obra_repetida:'O12',ocurrencias_de_obra_repetida:cuenta.get('O12')};
};
const result = verificar(bytes.toString('utf8'), readFileSync('02-bibliografia/seguimiento-salientes-corte-20261218.md', 'utf8'));
process.stdout.write(JSON.stringify(result, null, 2) + '\n');
