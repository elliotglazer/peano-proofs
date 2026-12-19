// Run with Node.js, without packages. Paths are resolved from this file.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import "../../B8/frame_checks.mjs";
import {allWords, spell, I, key, mul, G, inv, same} from "../../B8/co1_checks.mjs";

function sha(s) {
  return createHash("sha256").update(s).digest("hex");
}
for (const file of ["B8/co1.json","B8/co1_checks.mjs","B8/frame_checks.mjs","Shared/catalogue_data/words.json"]) {
  console.log(file, sha(readFileSync(new URL("../../"+file, import.meta.url))));
}

const data = JSON.parse(readFileSync(new URL("../../Shared/catalogue_data/words.json", import.meta.url)));
const row = data.rows[15];
const alphabet = "aAbBcCdDeEfFgGhH";
const code = c => alphabet.indexOf(c);
const inverse = w => [...w].reverse().map(c => alphabet[code(c)^1]).join("");
const positive = w => w.toLowerCase();
const decode = w => w.map(a => {
  assert(Number.isInteger(a) && a >= 0 && a < 16);
  return alphabet[a];
}).join("");

function match(r) {
  assert.equal(r.name, "Co1");
  assert.equal(r.generators, 8);
  const signed = r.words.map(decode);
  assert.equal(signed.length, 45);
  assert.equal(signed.join("").length, 611);
  assert.deepEqual(signed.map(positive).sort(), [...allWords].sort());
  for (const c of "abcdefgh") assert(signed.includes(c+c));
  assert.equal(new Set(signed.map(positive)).size, 45);
  const matrices = G.flatMap(x => [x,inv(x)]);
  for (const w of signed)
    assert(same([...w].reduce((g,c) => mul(g,matrices[code(c)]), I), I));
  return signed;
}
const signed = match(row);
const rawOf = new Map(signed.map(w => [positive(w),w]));
const longIndex = signed.findIndex(w => w.length===351);
assert.equal(positive(signed[longIndex]), allWords.at(-1));
const inversePositions = signed.flatMap((w,j) => [...w].flatMap((c,i) => code(c)%2?[[j,i]]:[]));
console.log("Signed catalogue", row.name, row.generators, signed.length,
            signed.join("").length, "long word", longIndex, "inverse positions", JSON.stringify(inversePositions));

// Independent elementary-move checker with no matrix or coset operations.
const atoms = new Set([...signed,...signed.map(inverse),
                      ...[...alphabet].map(c => c+inverse(c))]);
function validStep(u,v) {
  if (u.length > v.length) [u,v] = [v,u];
  const delta = v.length-u.length;
  for (let i=0; i<=u.length; ++i)
    if (atoms.has(v.slice(i,i+delta)) && u===v.slice(0,i)+v.slice(i+delta)) return true;
  return false;
}
function checked(trace,src,dst) {
  assert(trace.length > 0 && trace[0]===src && trace.at(-1)===dst);
  for (const w of trace) for (const c of w) assert(code(c)>=0);
  for (let i=1;i<trace.length;i++)
    assert(validStep(trace[i-1],trace[i]), JSON.stringify([trace[i-1],trace[i]]));
}

// Generate a trace v from the positive spelling of a relator to the empty word.
function direct(w) {
  let cur = positive(w);
  const trace = [cur];
  for (let i=0;i<w.length;i++) if (cur[i]!==w[i]) {
    const l = cur.slice(0,i), a = cur[i], r = cur.slice(i+1);
    trace.push(l+inverse(a)+a+a+r);
    cur = l+inverse(a)+r;
    trace.push(cur);
  }
  trace.push("");
  checked(trace,positive(w),"");
  return trace;
}
const basic = new Map([...rawOf].map(([p,w])=>[p,direct(w)]));
function rotation(word,k) {
  const u = word.slice(0,k), v = word.slice(k);
  const trace = [v+u];
  for (let i=1;i<=u.length;i++) {
    // Insert an inverse pair in the middle of the previous inverse-suffix block.
    const suffix = u.slice(-i);
    trace.push(inverse(suffix)+suffix+v+u);
  }
  for (const w of basic.get(word).slice(1)) trace.push(inverse(u)+w+u);
  for (let i=1;i<=u.length;i++) trace.push(inverse(u.slice(i))+u.slice(i));
  checked(trace,v+u,"");
  return trace;
}

// Generate cyclic cuts on the first alphabet abcf for a separate move-by-move check.
const lower = "abcf";
const rules = [];
for (const word of allWords) if ([...word].every(c=>lower.includes(c))) {
  for (let k=0;k<word.length;k++) {
    const rid = rotation(word,k);
    const rot = rid[0];
    for (let i=1;i<=rot.length;i++) {
      const from = rot.slice(0,i), left = rot.slice(i), to = positive(inverse(left));
      if (from!==to) rules.push({from,to,rid,left});
    }
  }
}
function expand(rule) {
  const {from,to,left,rid} = rule;
  const path = [from];
  for (let i=1;i<=left.length;i++) {
    const u = left.slice(0,i);
    path.push(from+u+inverse(u));
  }
  for (const x of rid.slice(1)) path.push(x+inverse(left));
  let cur = inverse(left);
  for (let i=0;i<cur.length;i++) {
    path.push(cur.slice(0,i+1)+to[i]+to[i]+cur.slice(i+1));
    cur = to.slice(0,i+1)+cur.slice(i+1);
    path.push(cur);
  }
  checked(path,from,to);
  return path;
}
for (const rule of rules) rule.trace = expand(rule);

const reps = new Map([[key(I),""]]);
for (const u of reps.values()) for (const c of lower) {
  const k = key(spell(u+c));
  if (!reps.has(k)) reps.set(k,u+c);
}
assert.equal(reps.size,120);
assert.equal(Math.max(...[...reps.values()].map(w=>w.length)),8);
const rulesByFirst = new Map([...lower].map(c=>[c,rules.filter(r=>r.from[0]===c).sort((a,b)=>a.to.length-b.to.length)]));
function reduce(src,dst) {
  if (src===dst) return [src];
  for (let slack=0;slack<=3;slack++) {
    const limit = Math.max(src.length,dst.length)+slack;
    const parents = new Map([[src,null]]);
    outer: for (const w of parents.keys()) for (let i=0;i<w.length;i++) {
      for (const rule of rulesByFirst.get(w[i])) {
        const {from,to}=rule;
        if (w.length-from.length+to.length>limit || !w.startsWith(from,i)) continue;
        const next = w.slice(0,i)+to+w.slice(i+from.length);
        if (parents.has(next)) continue;
        parents.set(next,[w,rule,i]);
        if (next===dst) break outer;
      }
    }
    if (!parents.has(dst)) continue;
    const stack=[];
    for (let v=dst; v!==src;) {
      const [w,r,i] = parents.get(v);
      stack.push(r.trace.slice(1).map(x=>w.slice(0,i)+x+w.slice(i+r.from.length)));
      v=w;
    }
    return [src,...stack.reverse().flat()];
  }
  throw Error("Cut path not found "+src+" to "+dst);
}
const digest = createHash("sha256");
let count=0, steps=0, peak=0, largest=0;
for (const u of reps.values()) for (const c of lower) {
  const v = reps.get(key(spell(u+c)));
  const path = reduce(u+c,v);
  for (const a of [c,inverse(c)]) {
    const trace = a===c ? path : [u+a,u+a+c+c,...path];
    checked(trace,u+a,v);
    // JSON on integer letter codes, one compact path per LF-terminated line.
    digest.update(JSON.stringify(trace.map(w=>[...w].map(code)))+"\n");
    count++; steps+=trace.length-1;
    peak = Math.max(peak,trace.length-1);
    largest = Math.max(largest,...trace.map(w=>w.length));
  }
}
assert.equal(count,960);
console.log("abcf transitions",count,"moves",steps,"max moves",peak,"max letters",largest);
console.log("transition digest",digest.digest("hex"));

// Negative checks test spelling, involutory substitutions and individual move validation.
assert.throws(()=>match(data.rows[14]));
const short = structuredClone(row);
short.words[longIndex].splice(342);
assert.throws(()=>match(short));
const bad = structuredClone(row);
bad.words[0][1]=1;
assert.throws(()=>match(bad));
assert.throws(()=>checked(["A","a"],"A","a"));
assert.throws(()=>checked(["acac","ac"],"acac","ac"));
assert.throws(()=>checked(["aa",""],"a",""));
assert.throws(()=>checked(["A","Aaa","a"],"A","b"));
console.log("Rejected wrong row, power 38, wrong square, and four invalid paths.");

// Fixed divisibility tests used for the 8-dimensional binary space.
const odd = Array.from({length:7},(_,i)=>(1n<<BigInt(i+5))-1n).reduce((a,b)=>a*b);
assert.equal(odd,67680026672805855n);
const rr = d => Number(odd%BigInt(d));
assert.deepEqual(Array.from({length:9},(_,j)=>rr(449+140*j)),
                 [195,434,405,121,524,1059,15,1030,717]);
assert.deepEqual([311,759,1207].filter(n=>!rr(n)),[759]);
assert.equal(759*16*20160,244823040);
assert.equal(759*280/(15*8),1771);
assert.equal(3*2048*244823040/(1771*65536*18),720);
console.log("Orbit exclusions and sextet indices verified.");

