#!/usr/bin/env node
"use strict";

// Read-only reconciliation of the exact shared-work IDs in fixed R1/R2 blobs.
// No network calls, provider queries, or file writes.

const { execFileSync } = require("node:child_process");
const assert = require("node:assert/strict");

const R1 = "12155fd4f7fa385188fa05d01e09eb8a8ab04c5c";
const R2 = "465404299015010c2c24b6c63ab327fb311614a5";
const MAIN = "972e4dc55ff833672e90890c32ce9b83bddc5788";
const P1 = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/";
const P2 = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/";
const PILOT = "registro-investigacion/piloto.csv";
const B1_README = "registro-investigacion/replicacion/fase-1-roles/evaluacion-r1-b1-candidatas-20261220/README.md";
const PINNED = {
  r1Unique: [R1, P1 + "obras-citantes-unicas.csv", "bd9857fd3bd5982139e0fce1cce32973b531ee01"],
  r1Pairs: [R1, P1 + "pares-semilla-citante.csv", "56891540a6363417d72965901e9e8146c31ee3ca"],
  r1Screen: [R1, P1 + "cribado-163-obras.csv", "24dcbaa73dcc914e91d74dde736f712424c98393"],
  r2Pairs: [R2, P2 + "citing_pairs.jsonl", "79875855b25c73aecfe463475dea9e38cecc441e"],
  r2Crosswalk: [R2, P2 + "crosswalk-181.csv", "57aa38bc42354ffa011df8b70361ffb7bfe75396"],
};
const BATCH_BLOBS = [
  ["screening-batch-01.csv", "7cdc0af744b94c894f28cbe732fc5a3beae68950"],
  ["screening-batch-02.csv", "b5f34d77cda6bc168dfb9415ef74b47d7548929c"],
  ["screening-batch-03.csv", "e68a5b090d35e386323f92e6262194a6fd887164"],
  ["screening-batch-04.csv", "b31df62a4bf27acb0f64be1fcd2a60465ff2d73b"],
  ["screening-batch-05.csv", "1bda246b89e0cc440745881443870afec27c5ff2"],
  ["screening-batch-06.csv", "a07c2a66310d2dba6f81f5876febb99fd88b086f"],
  ["screening-batch-07.csv", "00b156dc4e6f3da1db5985b7c821dd3349d483fa"],
  ["screening-batch-08.csv", "1a533123f5d5527aac1fc26c2734630e96fab188"],
];
const TEXT_COMMENT = new Set(["W1949805628", "W2793643377", "W1895539387"]);
const TEXT_PR = new Set(["W4206325157"]);
const PARTIAL = new Set(["W2652434462"]);
const LATER_STAGE2 = new Set(["W2998269553", "W2133727307", "W3204449497"]);
const PILOT_I = new Set(["W2133727307", "W3204449497", "W4206325157"]);
const DUPLICATE = new Set(["W2195035250", "W3135634956", "W3208105654"]);
const E1 = new Set(["W2207711637", "W1467069366"]);

function blob(ref, path, expected) {
  const bytes = execFileSync("git", ["show", `${ref}:${path}`]);
  const actual = execFileSync("git", ["hash-object", "--stdin"], { input: bytes }).toString("utf8").trim();
  assert.equal(actual, expected, `blob changed: ${ref}:${path}`);
  return bytes.toString("utf8");
}
function parseCsv(text) {
  const out = [];
  let row = [], field = "", quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i], next = text[i + 1];
    if (quoted) {
      if (c === '"' && next === '"') { field += '"'; i++; }
      else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n") { row.push(field); out.push(row); row = []; field = ""; }
    else if (c !== "\r") field += c;
  }
  if (field.length || row.length) { row.push(field); out.push(row); }
  const header = out.shift();
  return out.filter(r => r.length > 1).map(r => Object.fromEntries(header.map((k, i) => [k, r[i] || ""])));
}
function normalizedDoi(value) { return (value || "").trim().toLowerCase(); }

const r1Unique = parseCsv(blob(...PINNED.r1Unique));
const r1Pairs = parseCsv(blob(...PINNED.r1Pairs));
const r1Screen = parseCsv(blob(...PINNED.r1Screen));
const r2Pairs = blob(...PINNED.r2Pairs).trim().split("\n").map(line => JSON.parse(line));
const crosswalk = parseCsv(blob(...PINNED.r2Crosswalk));
const mainPilot = parseCsv(blob(MAIN, PILOT, "547e1628706e6a5a21453d0bd40fca32cf3e2f65"));
const b1Text = blob(MAIN, B1_README, "f27a618e14de1a025d6aad369356481a22d21552");
const batches = BATCH_BLOBS.flatMap(([name, sha]) =>
  parseCsv(blob(R2, P2 + name, sha))
);

assert.equal(crosswalk.length, 43);
assert.equal(new Set(crosswalk.map(x => x.citing_openalex_id)).size, 43);
assert.equal(r1Unique.length, 163);
assert.equal(r1Pairs.length, 167);
assert.equal(r2Pairs.length, 467);
assert.equal(batches.length, 424);
assert.equal(new Set(batches.map(x => x.openalex_id)).size, 424);

const uniqueById = new Map(r1Unique.map(x => [x.citing_openalex_id, x]));
const screenById = new Map(r1Screen.map(x => [x.openalex_id, x]));
const r1EdgesById = new Map();
for (const edge of r1Pairs) {
  if (!r1EdgesById.has(edge.citing_openalex_id)) r1EdgesById.set(edge.citing_openalex_id, []);
  r1EdgesById.get(edge.citing_openalex_id).push(edge);
}
const newR2Ids = new Set(batches.map(x => x.openalex_id));
const seedCounts = {};
let r1EdgeTotal = 0;
const r1StageCounts = {};
const matches = new Set();
for (const row of crosswalk) {
  const id = row.citing_openalex_id;
  assert(!matches.has(id), `duplicate crosswalk row: ${id}`);
  matches.add(id);
  const prior = uniqueById.get(id);
  assert(prior, `crosswalk ID absent from R1 unique inventory: ${id}`);
  const oldDoi = normalizedDoi(prior.doi_normalizado);
  const newDoi = normalizedDoi(row.citing_doi);
  assert.equal(oldDoi, newDoi, `DOI differs for exact ID ${id}`);
  assert.equal(row.match_basis, newDoi ? "ID+DOI_exact" : "ID_exact_only");
  const screen = screenById.get(id);
  assert(screen, `R1 screen missing ID ${id}`);
  assert.equal(row.prior_r1_stage1_label, screen.stage1_label);
  assert.equal(row.prior_r1_duplicate_class || "", screen.duplicate_class || "");
  assert.equal(row.prior_r1_duplicate_of || "", screen.duplicate_of || "");
  r1StageCounts[screen.stage1_label] = (r1StageCounts[screen.stage1_label] || 0) + 1;
  const edges = r1EdgesById.get(id) || [];
  assert.equal(edges.length, Number(prior.n_pares_semilla_citante), `R1 edge count differs for ${id}`);
  const expectedR1Seeds = (prior.semillas_a_las_que_cita || "").split(";").filter(Boolean).sort();
  const actualR1Seeds = edges.map(edge => edge.seed_openalex_id).sort();
  assert.deepEqual(actualR1Seeds, expectedR1Seeds, `R1 seed edges differ for ${id}`);
  assert(edges.length > 0);
  for (const edge of edges) assert.equal(normalizedDoi(edge.doi), newDoi, `R1 edge DOI differs for ${id}`);
  r1EdgeTotal += edges.length;
  seedCounts[row.seed_src] = (seedCounts[row.seed_src] || 0) + 1;
  const r2Matches = r2Pairs.filter(p =>
    p.src === row.seed_src &&
    p.seed_id === row.seed_openalex_id &&
    p.page === Number(row.page) &&
    p.position === Number(row.position) &&
    p.citing_work.openalex_id === id &&
    normalizedDoi(p.citing_work.doi) === newDoi
  );
  assert.equal(r2Matches.length, 1, `R2 pair not uniquely preserved for ${id}`);
  assert(!newR2Ids.has(id), `shared ID incorrectly appears as new R2 screening candidate: ${id}`);
}
assert.deepEqual(seedCounts, { "SRC-0001": 40, "SRC-0003": 3 });
assert.deepEqual(r1StageCounts, { P: 38, D: 3, E1: 2 });
assert.equal(r1EdgeTotal, 46);
const multiEdgeIds = [...matches].filter(id => (r1EdgesById.get(id) || []).length > 1).sort();
assert.deepEqual(multiEdgeIds, ["W1796076224", "W2276825710", "W2998269553"]);
for (const row of crosswalk) assert.equal(r2Pairs.filter(p => p.citing_work.openalex_id === row.citing_openalex_id).length, 1);
assert.equal([...DUPLICATE, ...E1, ...TEXT_COMMENT, ...TEXT_PR, ...PARTIAL].length, 10);
for (const id of [...DUPLICATE, ...E1, ...TEXT_COMMENT, ...TEXT_PR, ...PARTIAL]) assert(matches.has(id));
assert.equal([...TEXT_COMMENT].length, 3);
assert.equal([...TEXT_PR].length, 1);
assert.equal([...PARTIAL].length, 1);
assert.equal([...DUPLICATE].length, 3);
assert.equal([...E1].length, 2);
assert.equal(LATER_STAGE2.size, 3);
for (const id of LATER_STAGE2) {
  assert(matches.has(id), `later text-stage-2 work absent from crosswalk: ${id}`);
  assert(b1Text.includes(`| ${id} ·`) && b1Text.includes("**P etapa 2.**"), `versioned stage-2 follow-up missing: ${id}`);
}
const pilotById = new Map(mainPilot.map(row => [row.id, row]));
for (const id of PILOT_I) {
  const row = pilotById.get(id);
  assert(row, `formal pilot identity missing from pinned main: ${id}`);
  assert.equal(row.etapa1, "P", `historical stage-1 label changed for ${id}`);
  assert.equal(row.etapa2, "I", `later formal pilot state changed for ${id}`);
  assert(matches.has(id), `formal pilot identity absent from crosswalk: ${id}`);
}
assert.equal([...PILOT_I].length, 3);
assert.equal([...new Set(crosswalk.map(x => x.citing_doi).filter(Boolean))].length, 28);
assert.equal(crosswalk.filter(x => !x.citing_doi).length, 15);

console.log([
  "PASS: 43 shared IDs; exact ID/DOI reconciliation; blank DOI kept blank.",
  "PASS: 46 R1 edges and 43 exact R2 edges preserved; 3 shared IDs have two R1 edges.",
  "PASS: 40 SRC-0001 + 3 SRC-0003 crosswalk rows; none enters the 424 new R2 screening rows.",
  "PASS: R1 stage-1 labels for the shared works: P=38, D=3, E1=2.",
  "PASS: 3 later stage-2 follow-ups and 3 separate formal I states match the pinned main/B1 records; historical R1 labels remain P.",
  "NOTE: textual-evidence categories are manually cross-referenced in README; this script does not decide eligibility or formal inclusion."
].join("\n"));
