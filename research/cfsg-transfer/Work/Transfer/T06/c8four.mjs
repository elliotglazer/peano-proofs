// LocalAnalysis/LargeEvenClassification/C8FourActionCertificate.lean 145–171.
// Run with node c8four.mjs. No dependencies or data files.
function check(x) { if (!x) throw Error('check failed') }
const range = n => Array.from({length:n}, (_,i) => i)
const X = range(32), G = range(128)
const pack = (x,y) => (x&7) + 8*(y&3)
const add = (x,y) => pack((x&7)+(y&7), (x>>3)+(y>>3))
const doubles = X.map(x => add(x,x))
const coeff = G.map(g => [1+2*(g>>5), (g>>3)&3, (g>>1)&3, 1+2*(g&1)])
const perm = coeff.map(([a,b,c,d]) => X.map(u => {
  const x = u&7, y = u>>3
  return pack(a*x+2*b*y, c*x+d*y)
}))
const code = new Map(G.map(i => [perm[i].join(),i]))
check(code.size === 128 && perm.every(p => new Set(p).size === 32))
const m = perm.map(p => perm.map(q => {
  const r = code.get(q.map(x => p[x]).join())
  check(r !== undefined)
  return r
}))
const bit = i => 1n << BigInt(i)
const mask = A => A.reduce((s,a) => s | bit(a), 0n)
const subs = new Map([[1n,[0]]])
// Extend along all index-two steps. Each nontrivial 2-group has such a predecessor.
for (const [maskH,H] of subs) {
  for (const g of G) {
    if (maskH & bit(g) || !(maskH & bit(m[g][g]))) continue
    const gH = H.map(h => m[g][h]), coset = mask(gH)
    if (!H.every(h => coset & bit(m[h][g]))) continue
    if (!subs.has(maskH|coset)) subs.set(maskH|coset,H.concat(gH))
  }
}
check(subs.size === 896)
function rank(Q) {
  const squares = [...new Set(Q.map(x => m[x][x]))], Fr = new Set([0])
  for (const s of Fr) for (const y of squares) Fr.add(m[s][y])
  let d = 0
  while ((Fr.size << d) < Q.length) d++
  check((Fr.size << d) === Q.length)
  return d
}
const info = G.map(g => {
  const norm = X.map(x => add(x,perm[g][x]))
  const fixed = X.filter(x => perm[g][x] === x)
  const parities = fixed.map(x => (x&1) + 2*((x>>3)&1)).filter(x => x)
  return {
    invol: g!==0 && m[g][g]===0,
    kernel: X.every(x => (norm[x]===0)===(doubles[x]===0)),
    fixedNorm: fixed.every(x => norm.includes(x)),
    ontoDoubles: doubles.every(x => norm.includes(x)), parities
  }
})
function kappa(h,k) {
  const [,,c,d] = coeff[h], [,b,,e] = coeff[k]
  const z = 10*c*((3*b)&3)+d*e-coeff[m[h][k]][3]
  return (z&7)>>2
}
function compatible(H) {
  const basis = []
  function insert(row) {
    for (const i of H) if (row & bit(i+1)) {
      if (!basis[i]) { basis[i]=row; return true }
      row ^= basis[i]
    }
    return row===0n
  }
  insert(bit(1))
  insert(bit(65))
  for (const h of H) for (const k of H) {
    const row = bit(1+h)^bit(1+k)^bit(1+m[h][k])^BigInt(kappa(h,k))
    if (!insert(row)) return false
  }
  return true
}
const ranks = new Map([...subs].map(([s,Q]) => [s,rank(Q)]))
const rejected = [0,0,0], histogram = [0,0,0,0,0]
let admitted = 0
for (const [s,H] of subs) {
  const center = H.filter(g => H.every(h => m[g][h]===m[h][g]))
  const central = center.filter(g => info[g].invol && info[g].kernel)
  if (central.some(g => info[g].fixedNorm)) { rejected[0]++; continue }
  if (H.includes(64)) {
    if (center.includes(4)) { rejected[1]++; continue }
    if (!compatible(H)) { rejected[2]++; continue }
  }
  admitted++
  for (const [t,Q] of subs) if ((s&t)===t) {
    const d = ranks.get(t)
    check(d<=4)
    histogram[d]++
    if (d<3) continue
    const good = central.filter(g => Q.includes(g) && info[g].ontoDoubles)
    check(good.length>0)
    if (d===4) {
      check(good.some(g => good.some(h => info[g].parities.every(x => !info[h].parities.includes(x)))))
    }
  }
}
check(rejected.join()==='161,62,141' && admitted===532)
check(histogram.join()==='532,2779,2424,407,11')
console.log({rejected, admitted, histogram})
