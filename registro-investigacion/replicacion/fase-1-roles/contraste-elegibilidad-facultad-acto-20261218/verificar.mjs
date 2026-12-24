import { readFileSync } from "node:fs";

// Control sintético: no valida instrumentos legales ni autenticidad externa.
function evaluar(entrada) {
  const {cualificaciones, asignaciones, instrumentos, trazas, controles} = entrada;
  const vigente = (r, fecha) => /^\d{4}-\d{2}-\d{2}$/.test(fecha) && r.desde <= fecha && fecha < r.hasta;
  const coincide = (registro, dato, campos) => campos.every(c => registro[c] === dato[c]);
  const iAsignacion = new Map(asignaciones.map(a => [a.id, a]));
  const iInstrumento = new Map(instrumentos.map(i => [i.id, i]));
  const iTraza = new Map(trazas.map(t => [t.id, t]));
  if ([iAsignacion.size, iInstrumento.size, iTraza.size].some((n,i)=>n!==[asignaciones,instrumentos,trazas][i].length)) throw Error("Identificador duplicado");
  const facultad = (a, fecha) => {
    const i = a && iInstrumento.get(a.instrumento);
    return Boolean(a && i && vigente(a, fecha) && vigente(i, fecha)
      && coincide(i, a, ["parte", "contexto", "accion"]));
  };
  function resolver(c) {
    switch(c.pregunta) {
      case "cualificacion": return cualificaciones.some(q => coincide(q,c,["parte","rol","contexto"]));
      case "asignacion": return asignaciones.some(a => (!c.asignacion || c.asignacion===a.id) && coincide(a,c,["parte","rol","contexto"]) && vigente(a,c.fecha));
      case "facultad": return facultad(iAsignacion.get(c.asignacion), c.fecha);
      case "acto_registrado": {
        const t=iTraza.get(c.traza);
        return Boolean(t && t.tipo==="ACTO" && coincide(t,c,["parte","contexto","accion","fecha"]));
      }
      case "acto_enlazado": {
        const t=iTraza.get(c.traza);
        const a=t && iAsignacion.get(t.asignacion);
        return Boolean(t && a && t.tipo==="ACTO" && coincide(t,c,["parte","contexto","accion","fecha"])
          && coincide(a,t,["parte","contexto","accion","instrumento"]) && facultad(a,t.fecha));
      }
      default: throw Error("Pregunta no definida: "+c.pregunta);
    }
  }
  const resultados=controles.map(c=>({id:c.id,pregunta:c.pregunta,esperado:c.esperado,obtenido:resolver(c)}));
  return {total:resultados.length,correctos:resultados.filter(r=>r.esperado===r.obtenido).length,resultados};
}

const ruta = process.argv[2] ?? new URL("./casos.json", import.meta.url);
const entrada = JSON.parse(readFileSync(ruta, "utf8"));
const salida = evaluar(entrada);
process.stdout.write(JSON.stringify(salida, null, 2) + "\n");
if (salida.correctos !== salida.total) process.exitCode = 1;
