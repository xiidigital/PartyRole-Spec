// Control sintético conceptual, no reproducción del artículo. Ejecutar: node verificar-woa-compatibilidad-contextual-20261222.mjs
function syntheticWOA(){
 const slot={type:"review",context:"C1"};
 const candidates=[{party:"P1",type:"review",output:"validated"},{party:"P2",type:"review",output:"provisional"},{party:"P3",type:"other",output:"validated"}];
 function check(p){
  const local=p.type===slot.type;
  const next=local?p.output==="validated"&&slot.context==="C1":null;
  return [local,next,next===true,false,false];
 }
 const results=candidates.map(check);
 const expected=[[true,true,true,false,false],[true,false,false,false,false],[false,null,false,false,false]];
 if(JSON.stringify(results)!==JSON.stringify(expected))throw new Error("Control WOA no reproduce");
 return {clase:"control sintético, no reproducción literal del artículo",campos:["compatible_local","precondicion_posterior","traza_derivada_compatible","ejercicio_acreditado","autoridad_acreditada"],slot,candidates,results};
}
console.log(JSON.stringify(syntheticWOA(),null,2));
