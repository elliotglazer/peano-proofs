// Recheck the three numerical assertions used in HSFLitGHCert.
// Read only the four named blobs of AxiomMath/CFSG a41915e0ff87cecea74bdae2913db9b498a39c90.
import {readFileSync} from 'node:fs'
import {join} from 'node:path'
import {createHash} from 'node:crypto'
import {execFileSync} from 'node:child_process'
import assert from 'node:assert/strict'

const files = [
  ['CFSG/Blueprint/Data/HSG1-f2r20B0.m1', '9dd11cb3f749cbfd2bfc0ef653101dd2daadb36e'],
  ['CFSG/Blueprint/Data/HSG1-f2r20B0.m2', 'cd35e2eafedd6bc773a00333f7c88084af831a4d'],
  ['CFSG/LocalAnalysis/ComponentClassification/HSFLitGHCertCheckInputs.lean', 'eaa251f5b625da0915dcd517e279dde83096eb7c'],
  ['CFSG/LocalAnalysis/ComponentClassification/HSFLitKDSkeleton.lean', '0edc54c80f0a99d0f3f1b5b2a6255ef005cd1d78']
]
const [root, mode] = process.argv.slice(2)
assert(root && (!mode || mode === '--objects'), 'node hs.mjs CHECKOUT, or node hs.mjs REPOSITORY --objects')
const [A, B, data, presentation] = files.map(([path, hash]) => {
  const bytes = mode
    ? execFileSync('git', ['-C', root, 'cat-file', 'blob', hash],
                   {env: {...process.env, GIT_NO_LAZY_FETCH:'1'}, windowsHide:true})
    : readFileSync(join(root, path))
  const actual = createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')
  assert.equal(actual, hash, 'Unexpected source or line endings in '+path)
  return bytes.toString('utf8').split('\n')
})

function decode(file) {
  const bits = file.slice(1).join('').replace(/\s/g,'')
  assert.match(bits, /^[01]{400}$/)
  return bits.match(/.{20}/g).map(row => parseInt([...row].reverse().join(''), 2))
}

const I = Array.from({length:20}, (_, j) => 1 << j)
function mul(a, b) {
  return a.map(r => b.reduce((x, v, j) => x ^ ((r >> j & 1) ? v : 0), 0))
}
function inv(a) {
  const b = a.slice(), t = I.slice()
  for (let j = 0; j < 20; ++j) {
    let i = j
    while (i < 20 && !(b[i] >> j & 1)) ++i
    assert(i < 20, 'singular')
    for (const m of [b, t]) [m[j], m[i]] = [m[i], m[j]]
    for (let s = 0; s < 20; ++s) if (s !== j && (b[s] >> j & 1)) {
      b[s] ^= b[j]
      t[s] ^= t[j]
    }
  }
  assert.deepEqual(mul(a,t), I)
  assert.deepEqual(mul(t,a), I)
  return t
}

const paired = a => [a, inv(a)]
const evaluate = (g, word) =>
  word.reduce((m,s) => mul(m, g[Math.abs(s)-1][Number(s<0)]), I)
function relations(lines) {
  return JSON.parse(lines.join('').replace(/\((\d+), (true|false)\)/g,
    (_, k, t) => (Number(k)+1)*(t === 'true' ? 1 : -1)))
}

const rels = relations(data.slice(18,64))
assert.deepEqual(rels, relations(presentation.slice(58,104)))
assert.equal(rels.length, 45)
assert.equal(rels.flat().length, 198)
const words = JSON.parse(data.slice(66,81).join(''))
assert.deepEqual(words.map(w => w.length), [1,27,30,32,27,27,33,31,31])
const seeds = [A,B].map(decode).map(paired)
const G = words.map(w => paired(evaluate(seeds,w)))
for (const w of rels) {
  assert.deepEqual(evaluate(G,w), I)
  assert.notDeepEqual(evaluate(G,w.concat(1)), I)
}
const key = m => m.join(',')
const orders = G.map(([m]) => {
  let s = I
  for (let n = 1; n <= 4; ++n) {
    s = mul(s,m)
    if (key(s) === key(I)) return n
  }
  assert.fail('order exceeds four')
})
assert.deepEqual(orders, [2,4,4,4,4,4,2,2,2])

const indices = Array.from({length:9}, (_,i) => i+1)
const normal = Array.from({length:512}, (_,k) =>
  evaluate(G, indices.filter(i => k >> (i-1) & 1)))
const all = new Set(normal.map(key))
assert.equal(all.size, 512)
let transitions = 0
for (const m of normal) for (const s of G.flat()) {
  assert(all.has(key(mul(m,s))))
  ++transitions
}
assert.equal(transitions, 9216)
console.log('HS relators='+rels.length+' distinct='+all.size+
            ' transitions='+transitions+' rejected='+rels.length)
