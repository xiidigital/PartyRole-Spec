#!/usr/bin/env node
"use strict";

// Control de R1/R2 por semilla, dirección y estado de elegibilidad.
// Solo lee blobs Git fijados; no llama a proveedores ni escribe archivos.

const { execFileSync } = require("node:child_process");
const assert = require("node:assert/strict");

const R1 = "12155fd4f7fa385188c1c9360a3d0e4aa411f543";
const R2 = "465404299015010c2c24b6c63ab327fb311614a5";
const P1 = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/";
const P2 = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/";
const PINNED = {
  r1Pairs: [R1, P1 + "pares-semilla-citante.csv", "56891540a6363417d72965901e9e8146c31ee3ca"],
  r1Unique: [R1, P1 + "obras-citantes-unicas.csv", "bd9857fd3bd5982139e0fce1cce32973b531ee01"],
  r1Screen: [R1, P1 + "cribado-163-obras.csv", "24dcbaa73dcc914e91d74dde736f712424c98393"],
  r1Summary: [R1, P1 + "resumen-ronda1.json", "a8d4226bf60755a7bad1744e00e3db97c4cd108e"],
  r2Pairs: [R2, P2 + "citing_pairs.jsonl", "79875855b25c73aecfe463475dea9e38cecc441e"],
  r2Crosswalk: [R2, P2 + "crosswalk-181.csv", "57aa38bc42354ffa011df8b70361ffb7bfe75396"],
  r2Manifest: [R2, P2 + "seed_cites_manifest.json", "f493dcbf3acab964097aa2d16c6150d5a24c4ef6"],
};
const BATCH_BLOBS = [
  "7cdc0af744b94c894f28cbe732fc5a3beae68950",
  "b5f34d77cda6bc168dfb9415ef74b47d7548929c",
  "e68a5b090d35e386323f92e6262194a6fd887164",
  "b31df62a4bf27acb0f64be1fcd2a60465ff2d73b",
  "1bda246b89e0cc440745881443870afec27c5ff2",
  "a07c2a66310d2dba6f81f5876febb99fd88b086f",
  "00b156dc4e6f3da1db5985b7c821dd3349d483fa",
  "1a533123f5d5527aac1fc26c2734630e96fab188",
];

function blobAt(ref, path, expected) {
  const data = execFileSync("git", ["show", ref + ":" + path]);
  const actual = execFileSync("git", ["hash-object", "--stdin"], { input: data, encoding: "utf8" }).trim();
  assert.equal(actual, expected, "blob no coincide: " + path);
  return data.toString("utf8");
}
function csv(text) {
  const rows = [];
  let row = [], field = "", quoted = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (quoted) {
      if (ch === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (ch === '"') quoted = false;
      else field += ch;
    } else if (ch === '"') quoted = true;
    else if (ch === ",") { row.push(field); field = ""; }
    else if (ch === "\n") { row.push(field); rows.push(row); row = []; field = ""; }
    else if (ch !== "\r") field += ch;
  }
  if (field || row.length) { row.push(field); rows.push(row); }
  const headers = rows.shift();
  return rows.filter(r => r.length > 1 || r[0] !== "").map(r =>
    Object.fromEntries(headers.map((h, i) => [h, r[i] === undefined ? "" : r[i]]))
  );
}
function countBy(rows, keyOf) {
  const out = {};
  for (const row of rows) { const key = keyOf(row); out[key] = (out[key] || 0) + 1; }
  return Object.fromEntries(Object.entries(out).sort(([a], [b]) => a.localeCompare(b)));
}
function normDoi(value) {
  return String(value || "").trim().toLowerCase().replace(/^https?:\/\/doi\.org\//, "").replace(/^doi:\s*/, "");
}
function requireCrosswalkMember(id, r1Works, r2Works) {
  assert(r1Works.has(id), "crosswalk ID absent in R1");
  assert(r2Works.has(id), "crosswalk ID absent in R2");
}
function requireCrosswalkEdge(row, manifestBySrc, r2PairKeys) {
  const seed = manifestBySrc.get(row.seed_src);
  assert(seed, "crosswalk source is absent from R2 manifest");
  assert.equal(row.seed_openalex_id, seed.identity_record.openalex_id, "crosswalk seed ID mismatch");
  const key = [row.seed_src, row.seed_openalex_id, Number(row.page), Number(row.position), row.citing_openalex_id].join("\u0000");
  assert(r2PairKeys.has(key), "crosswalk row does not match the fixed per-seed R2 pair");
}
function analyze(raw) {
  const r1Pairs = csv(raw.r1Pairs);
  const r1Unique = csv(raw.r1Unique);
  const r1Screen = csv(raw.r1Screen);
  const r1Summary = JSON.parse(raw.r1Summary);
  const r2Pairs = raw.r2Pairs.trim().split(/\r?\n/).filter(Boolean).map(JSON.parse);
  const crosswalk = csv(raw.r2Crosswalk);
  const manifest = JSON.parse(raw.r2Manifest);
  const r2Batches = raw.r2Batches.map(csv).flat();

  const r1Works = new Set(r1Pairs.map(x => x.citing_openalex_id));
  const r2Works = new Set(r2Pairs.map(x => x.citing_work.openalex_id));
  const r1Seeds = new Set(r1Pairs.map(x => x.seed_openalex_id));
  const r2Seeds = new Set(manifest.seeds.map(x => x.identity_record.openalex_id));
  const r1DoiById = new Map(r1Unique.map(x => [x.citing_openalex_id, normDoi(x.doi_normalizado)]));
  const r1Doi = new Set(r1Unique.map(x => normDoi(x.doi_normalizado)).filter(Boolean));
  const r2Doi = new Set(r2Pairs.map(x => normDoi(x.citing_work.doi)).filter(Boolean));
  const r2DoiById = new Map(r2Pairs.map(x => [x.citing_work.openalex_id, normDoi(x.citing_work.doi)]));
  const manifestBySrc = new Map(manifest.seeds.map(x => [x.src, x]));
  const r2PairKeys = new Set(r2Pairs.map(x => [x.src, x.seed_id, x.page, x.position, x.citing_work.openalex_id].join("\u0000")));
  const pairsBySeed = countBy(r2Pairs, x => x.src);
  const crossBySeed = {};
  for (const x of crosswalk) {
    crossBySeed[x.seed_src] ||= { rows: 0, doiExact: 0, idOnly: 0 };
    crossBySeed[x.seed_src].rows++;
    if (x.match_basis === "ID+DOI_exact") crossBySeed[x.seed_src].doiExact++;
    else if (x.match_basis === "ID_exact_only") crossBySeed[x.seed_src].idOnly++;
    else throw new Error("clasificación de crosswalk inesperada");
    requireCrosswalkMember(x.citing_openalex_id, r1Works, r2Works);
    requireCrosswalkEdge(x, manifestBySrc, r2PairKeys);
    const doi1 = r1DoiById.get(x.citing_openalex_id) || "";
    const doi2 = r2DoiById.get(x.citing_openalex_id) || "";
    if (x.match_basis === "ID+DOI_exact") assert(doi1 && doi1 === doi2, "DOI exacto no coincide");
    if (x.match_basis === "ID_exact_only") assert(!doi1 && !doi2, "ID-only requires DOI absent in both");
  }

  const r1Edges = new Set(r1Pairs.map(x => x.seed_openalex_id + "\u0000" + x.citing_openalex_id));
  const sharedEdges = r2Pairs.filter(x => r1Edges.has(x.seed_id + "\u0000" + x.citing_work.openalex_id)).length;
  const stage1 = countBy(r1Screen, x => x.stage1_label);
  const pendingR1P = r1Screen.filter(x => x.stage1_label === "P" && String(x.stage2_state).startsWith("Pendiente:")).length;
  const b1 = r2Batches.filter(x => String(x.batch || "").includes("prioridad"));
  const ordinalRows = r2Batches.filter(x => Boolean(x.canonical_ordinal));
  const formalValues = new Set(r2Batches.map(x => x.formal_inclusion));
  const ordinals = ordinalRows.map(x => Number(x.canonical_ordinal)).sort((a, b) => a - b);
  const rowsByR2Seed = Object.fromEntries(manifest.seeds.map(s => [s.src, r2Pairs.filter(p => p.src === s.src)]));
  const newIdsBySeed = Object.fromEntries(manifest.seeds.map(s => {
    const unique = new Set(rowsByR2Seed[s.src].map(p => p.citing_work.openalex_id));
    return [s.src, unique.size - (crossBySeed[s.src]?.rows || 0)];
  }));
  const r1CountBySeed = countBy(r1Pairs, x => x.seed_openalex_id);
  const idIntersection = [...r1Works].filter(id => r2Works.has(id)).length;
  const newR2Ids = [...r2Works].filter(id => !r1Works.has(id)).length;
  const sharedDoi = [...r1Doi].filter(doi => r2Doi.has(doi)).length;

  assert.equal(r1Pairs.length, 167);
  assert.equal(r1Works.size, 163);
  assert.deepEqual(r1CountBySeed, {
    W2099405401: 68, W2121939662: 87, W2760571717: 11, W2804814898: 1
  });
  assert.equal(stage1.D, 4); assert.equal(stage1.E1, 12); assert.equal(stage1.P, 147);
  assert.equal(pendingR1P, 147);
  assert.equal(r1Summary.new_inclusion_decisions, 0);
  assert.equal(r2Pairs.length, 467); assert.equal(r2Works.size, 467);
  assert.equal(manifest.seeds.length, 3);
  for (const seed of manifest.seeds) {
    assert.equal(seed.cites_complete, true);
    assert.equal(seed.window_drift_detected, false);
    assert.equal(seed.continuity_error_detected, false);
    assert.equal(seed.opaque_cursor_values_persisted, false);
    assert.equal(seed.cites_filter.split(",").at(-1), "to_publication_date:2026-12-12");
    assert.equal(seed.cites_pages.reduce((n, p) => n + p.rows_returned, 0), seed.cites_rows_total);
    assert.equal(seed.cites_rows_total, Number(pairsBySeed[seed.src] || 0));
  }
  assert.equal(crosswalk.length, 43);
  assert.equal(crosswalk.filter(x => x.match_basis === "ID+DOI_exact").length, 28);
  assert.equal(crosswalk.filter(x => x.match_basis === "ID_exact_only").length, 15);
  assert.equal(idIntersection, 43); assert.equal(newR2Ids, 424); assert.equal(sharedEdges, 0);
  assert.equal(r1Seeds.size, 4); assert.equal(r2Seeds.size, 3);
  assert([...r1Seeds].every(id => !r2Seeds.has(id)), "seed cohorts should be disjoint");
  assert.equal(r1Doi.size, 115); assert.equal(r2Doi.size, 338);
  assert.equal(sharedDoi, 28); assert.equal(new Set([...r1Doi, ...r2Doi]).size, 425);
  assert.equal(r2Batches.length, 424); assert.equal(b1.length, 30); assert.equal(ordinalRows.length, 394);
  const batchIds = new Set(r2Batches.map(x => x.openalex_id));
  assert.equal(batchIds.size, 424);
  assert([...batchIds].every(id => r2Works.has(id) && !r1Works.has(id)), "screening IDs must be new R2 works");
  assert([...r2Works].filter(id => !r1Works.has(id)).every(id => batchIds.has(id)), "every new R2 ID must have one screening row");
  assert.deepEqual(ordinals, Array.from({ length: 394 }, (_, i) => i + 1));
  assert(formalValues.size <= 2 && [...formalValues].every(x => ["no decidida", "not decided"].includes(x)));
  assert.equal(new Set(r2Batches.map(x => x.openalex_id)).size, newR2Ids);
  assert.deepEqual(newIdsBySeed, { "SRC-0001": 419, "SRC-0002": 0, "SRC-0003": 5 });

  const oneR1 = r1Pairs.filter(x => x.seed_openalex_id === "W2804814898");
  const zeroR2 = manifest.seeds.filter(x => x.cites_rows_total === 0);
  assert.equal(oneR1.length, 1);
  assert.equal(zeroR2.length, 1);
  const toyR1 = r1Pairs.filter(x => x.citing_openalex_id === "W3135634956" && x.seed_openalex_id === "W2121939662").length;
  const toyR2 = r2Pairs.filter(x => x.citing_work.openalex_id === "W3135634956" && x.seed_id === "W2038429440").length;
  const toyAsSeed = r2Pairs.filter(x => x.seed_id === "W3135634956").length;
  assert.equal(toyR1, 1); assert.equal(toyR2, 1); assert.equal(toyAsSeed, 8);

  return {
    r1: { pairs: r1Pairs.length, ids: r1Works.size, citationsBySeed: r1CountBySeed, stage1: stage1, pendingTextP: pendingR1P },
    r2: { pairs: r2Pairs.length, ids: r2Works.size, citationsBySeed: pairsBySeed, newIdsBySeed: newIdsBySeed },
    crosswalk: { ids: idIntersection, sameDoi: sharedDoi, idOnlyBothDoiMissing: 15, r2NewIds: newR2Ids, sameDirectedPairs: sharedEdges },
    zeroToOne: { sameSeedTransitionProved: false, r1One: { seed: "W2804814898", pairs: 1 }, r2Zero: zeroR2[0].identity_record.openalex_id },
    knownWorkNewEdge: { openalexId: "W3135634956", r1Edge: 1, r2Edge: 1, r2AsSeedIncomingCitations: 8 },
    selection: { r2ScreenedRows: 424, r2B1: 30, r2Ordinals: 394, formalInclusionDecided: false, r1PendingTextP: 147 },
    e05RoundComplete: false,
    reason: "solo citas entrantes; semillas R1/R2 disjuntas; falta revisar textos/decisiones y referencias salientes de las incorporaciones"
  };
}
function loadAll() {
  const raw = {};
  for (const [name, [ref, path, sha]] of Object.entries(PINNED)) raw[name] = blobAt(ref, path, sha);
  raw.r2Batches = BATCH_BLOBS.map((sha, i) => blobAt(
    R2, P2 + "screening-batch-" + String(i + 1).padStart(2, "0") + ".csv", sha
  ));
  return raw;
}
function main() {
  const raw = loadAll();
  const result = analyze(raw);
  const r1Works = new Set(csv(raw.r1Pairs).map(x => x.citing_openalex_id));
  const r2Works = new Set(raw.r2Pairs.trim().split(/\r?\n/).map(JSON.parse).map(x => x.citing_work.openalex_id));
  const rows = csv(raw.r2Crosswalk);
  rows[0].citing_openalex_id = "W-FAKE";
  assert.throws(() => requireCrosswalkMember(rows[0].citing_openalex_id, r1Works, r2Works), /crosswalk ID absent/);
  const manifest = JSON.parse(raw.r2Manifest);
  const pairs = raw.r2Pairs.trim().split(/\r?\n/).map(JSON.parse);
  const manifestBySrc = new Map(manifest.seeds.map(x => [x.src, x]));
  const pairKeys = new Set(pairs.map(x => [x.src, x.seed_id, x.page, x.position, x.citing_work.openalex_id].join("\u0000")));
  const wrongSeed = { ...csv(raw.r2Crosswalk)[0], seed_openalex_id: "W-FAKE" };
  assert.throws(() => requireCrosswalkEdge(wrongSeed, manifestBySrc, pairKeys), /crosswalk seed ID mismatch/);
  console.log(JSON.stringify(result, null, 2));
  console.log("Negativos aprobados: ID ajeno rechazado; seed ID permutado respecto al manifiesto rechazado.");
}
main();
