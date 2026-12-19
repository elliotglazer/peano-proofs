// Independent audit of every rule built for the two compressed runs.
// The reviewed module is exposed in memory only after checking its digest.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'

assert.equal(process.argv.length, 2)
const file = new URL('../T11/th-cosets.mjs', import.meta.url)
const bytes = readFileSync(file)
assert.equal(createHash('sha256').update(bytes).digest('hex'),
             'ea0e93b2ade4bff6d7631408c54191c5f5793ce8b8fb2a7bc73c1424a24d2342')
const src = bytes.toString().replaceAll('import.meta.url', JSON.stringify(file.href))
const code = src + '\nexport {W,wd,mul,inv,gen,K,phi,slots,twist,col,letter,sq,all,shortened,words}\n'
const target = await import('data:text/javascript;base64,' + Buffer.from(code).toString('base64'))

// W as literal permutations of eleven points. The last seven points are
// 4,...,10, corresponding to the residues 0,...,6.
const id = [...Array(11).keys()]
const apply = (x, y) => x.map(i => y[i])
const inverse = x => id.map(i => x.indexOf(i))
const swap = j => id.map(i => i === j ? j + 1 : i === j + 1 ? j : i)
const on7 = f => id.map(i => i < 4 ? i : 4 + f(i - 4))
const letters = {a: swap(0), b: swap(1), c: swap(2),
                 s: on7(x => (x + 1) % 7), t: on7(x => 2*x % 7)}
const index = new Map([[id.toString(), 0]])
const group = [id], names = ['']
for (let r = 0; r < group.length; ++r) {
  for (const [key, perm] of Object.entries(letters)) {
    const p = apply(group[r], perm)
    if (!index.has(p.toString())) {
      index.set(p.toString(), group.length)
      group.push(p)
      names.push(names[r] + key)
    }
  }
}
assert.equal(group.length, 504)
assert.deepEqual(names, target.wd)
function key(p) {
  const k = index.get(p.toString())
  assert.notEqual(k, undefined)
  return k
}
const gen = {}
for (const [l, p] of Object.entries(letters)) {
  gen[l] = key(p)
  gen[l.toUpperCase()] = key(inverse(p))
}
assert.deepEqual(gen, target.gen)
const inv = group.map(p => key(inverse(p)))
const mul = group.map(p => group.map(q => key(apply(p, q))))
for (const [j,p] of group.entries()) {
  const w = target.W[j]
  assert.deepEqual(p, w.slice(0,4).concat(on7(x => (w[4]*x+w[5]) % 7).slice(4)))
  assert.equal(inv[j], target.inv[j])
  for (let k=0; k<504; ++k) assert.equal(mul[j][k], target.mul[512*j+k])
}
const ext = 'deu'
const sq = [0, 0, mul[gen.a][gen.c]]
assert.deepEqual(target.sq, sq)

// K_d fixes point 3, K_e fixes 4, K_u fixes 4 and preserves {0,1}.
// Hence the preimages of the indicated points and sets encode left cosets.
// For d conjugate by negation on F_7. For u conjugate by inversion on F_7^*.
const conj = [on7(x => (7-x)%7), id, on7(x => [0,1,4,5,2,3,6][x])]
const signature = [
  pi => pi[3],
  pi => pi[4],
  pi => [pi[4], Math.min(pi[0], pi[1]), Math.max(pi[0], pi[1])].join()
]
const K = [], twists = [], reps = []
let col = 0
for (let q = 0; q < 3; ++q) {
  const first = new Map(), fn = signature[q]
  const kk = [], tw = [], vv = []
  for (const [w,p] of group.entries()) {
    const sig = fn(inverse(p))
    if (sig === fn(id)) kk.push(w)
    if (!first.has(sig)) {
      assert.equal(target.col[col], w)
      assert.equal(target.letter[col], q)
      first.set(sig, [w, col++])
    }
    const [v, j] = first.get(sig)
    const k = mul[inv[v]][w]
    assert.equal(fn(group[k]), fn(id))
    const b = key(apply(apply(conj[q], group[k]), conj[q]))
    assert.equal(target.phi[q][k], b)
    assert.equal(target.slots[q*512+w], j)
    assert.equal(target.twist[q*512+w], b)
    tw.push(b)
    vv.push(v)
  }
  assert.deepEqual(new Set(kk), new Set(target.K[q]))
  K.push(kk)
  twists.push(tw)
  reps.push(vv)
}
assert.equal(col, 53)
console.log("permutation products", 504*504, "left coset factorizations", 3*504,
            "subgroups", ...K.map(k => k.length))

// Generate ordinary signed rotations, moving every new coefficient through
// the following external letter by the independent permutation test above.
const data = JSON.parse(readFileSync(new URL('../../Shared/catalogue_data/words.json', import.meta.url)))
const words = data.rows[23].words.map(w => w.map(i => 'aAbBcCdDeEsStTuU'[i]).join(''))
assert.deepEqual(words, target.words)
const orig = 'ususus'+'SUsu'.repeat(4)
assert.ok(words.includes(orig) && words.includes('acSUSUSU'))
const basis = words.map(w => w === orig ? 'ac'+'SUsu'.repeat(4) : w)
assert.deepEqual(basis, target.shortened)
const lower = c => c.toLowerCase()
const change = c => lower(c) === c ? c.toUpperCase() : lower(c)
let raw = 0
const normalized = [new Map(), new Map(), new Map()]
for (const source of basis) {
  for (const w of [source, [...source].reverse().map(change).join('')]) {
    for (const [i, start] of [...w].entries()) {
      const q = ext.indexOf(lower(start))
      if (q === -1) continue
      for (const k of K[q]) {
        ++raw
        const path = []
        let t = twists[q][k]
        if (start !== lower(start)) t = mul[t][sq[q]]
        for (let j = 1; j < w.length; ++j) {
          const a = w[(i+j) % w.length], l = ext.indexOf(lower(a))
          if (l === -1) {
            t = mul[t][gen[a]]
          } else {
            path.push(l*512 + reps[l][t])
            t = twists[l][t]
            if (a !== lower(a)) t = mul[t][sq[l]]
          }
        }
        const end = mul[k][inv[t]]
        const sig = [end, ...path].join()
        if (!normalized[q].has(sig)) normalized[q].set(sig, source)
      }
    }
  }
}
function verifyRule(q, {source,path,backward,end}) {
  assert.equal(normalized[q].get([end, ...path].join()), source)
  assert.equal(backward.length, path.length)
  for (let j = 0; j < path.length; ++j) {
    const l = Math.floor(path[j]/512)
    // The backward correction follows q. Multiplying it by v must give q^2.
    assert.equal(mul[backward[j]][path[j]%512], sq[l])
  }
}
for (let q = 0; q < 3; ++q) {
  const seen = new Set()
  for (const rule of target.all[q]) {
    verifyRule(q, rule)
    seen.add([rule.end, ...rule.path].join())
  }
  assert.equal(seen.size, normalized[q].size)
  assert.equal(seen.size, target.all[q].length)
}
const h = target.all.map(list => list.filter(rule => !/[uU]/.test(rule.source)).length)
const t = target.all.map((list,q) => list.filter(rule => q === 2 || rule.source.length < 20).length)
console.log("signed anchor choices", raw, "deduplicated", ...normalized.map(m => m.size))
console.log("retained H", ...h, "T", ...t)
const test = target.all[2].find(r => r.path.some(a => Math.floor(a/512) === 2))
const bad = test.backward.slice()
const j = test.path.findIndex(a => Math.floor(a/512) === 2)
bad[j] = inv[test.path[j]%512]
assert.throws(() => verifyRule(2,{...test, backward:bad}), assert.AssertionError)
assert.throws(() => verifyRule(2,{...test, end:504}), assert.AssertionError)
assert.throws(() => verifyRule(2,{...test, source:'uu'}), assert.AssertionError)
console.log("rejected missing square, invalid endpoint and wrong source")
