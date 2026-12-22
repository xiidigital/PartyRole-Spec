// Verifica la integración de las adjudicaciones R4-P sin consultas de red.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const root = 'registro-investigacion/';
const input = root+'piloto.csv';
const prior = execFileSync('git',['show','972e4dc55ff833672e90890c32ce9b83bddc5788:'+input],{encoding:'utf8'});
const matrix = readFileSync(root+'replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv','utf8');
const candidate = readFileSync(input,'utf8');
function parse(s) {
  const rows=[]; let row=[],v='',quoted=false;
  for (let i=0;i<s.length;i++) {
    const c=s[i];
    if (quoted) {
      if (c==='"' && s[i+1]==='"') { v+='"'; i++; }
      else if(c==='"') quoted=false; else v+=c;
    } else if(c==='"' && v==='') quoted=true;
    else if(c===',') {row.push(v);v='';}
    else if(c==='\n') {row.push(v.replace(/\r$/,''));rows.push(row);row=[];v='';}
    else v+=c;
  }
  assert(!quoted,'CSV con comillas sin cerrar');
  if (v||row.length) {row.push(v);rows.push(row);}
  return rows;
}
const origin=parse(prior);
const expected=parse(matrix).slice(1);
assert.equal(expected.length,35);
assert.equal(new Set(expected.map(r=>r[0])).size,35);
function verify(text) {
  assert(text.startsWith(prior),'alteración del registro histórico');
  const rows=parse(text);assert.equal(rows.length,origin.length+35);
  assert.deepEqual(rows.slice(0,origin.length),origin);
  const data=rows.slice(1), extra=rows.slice(origin.length), ids=new Set(data.map(r=>r[2]));
  assert.equal(ids.size,data.length,'ID duplicado');
  assert.equal(origin.length-1,37);
  const counts={I:0,E1:0,A:0,D:0};
  const byId=new Map(extra.map(r=>[r[2],r]));
  for (const [id,decision,,url,alias] of expected) {
    const r=byId.get(id);assert(r,'ID faltante: '+id);assert.equal(r.length,9);assert(r[4].includes('P histórica preservada'));
    const key=decision==='I_PROPUESTA'?'I':decision;
    if (key==='D') {
      assert.equal(r[3],'D');assert.equal(r[5],'');assert.equal(r[7],alias);assert(ids.has(alias));
    } else {
      assert.equal(r[3],'P');assert.equal(r[5],key);assert.equal(r[7],'');
      if(key==='A') assert(r[6].length>0);else assert.equal(r[6],'');
    }
    assert(r[8].includes(url) && r[8].length>url.length+20);
    counts[key]++;
  }
  // Exactamente los IDs de #243, no solo igual cardinalidad.
  assert.deepEqual([...byId.keys()].sort(),expected.map(r=>r[0]).sort());
  assert.deepEqual(counts,{I:21,E1:5,A:8,D:1});
  assert.equal(data.filter(r=>r[5]==='I').length,51);
  return {previas:37,nuevas:35,total:72,adjudicaciones:counts,incluidas:51};
}
const result=verify(candidate);
assert.deepEqual(result,verify(candidate));
const tail=candidate.slice(prior.length);
assert.throws(()=>verify(prior+tail.replace('"W1495712467"','"W9999999999"')));
assert.throws(()=>verify(candidate.replace('Representación conceptual del rol','Cambio histórico')));
assert.throws(()=>verify(prior+tail.replace('"W2399729479","Duplicado verificado','"W0000000000","Duplicado verificado')));
console.log(JSON.stringify({resultado:result,repeticion:true,negativo_id:true,negativo_historia:true,negativo_alias:true}));
