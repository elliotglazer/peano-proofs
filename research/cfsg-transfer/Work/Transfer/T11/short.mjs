// FixedData.md, ten-letter calculation. Run with node short.mjs.
// Only input: the repository's signed word list. Right actions, zero-based points.
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {readFileSync} from 'node:fs'

const sha = b => createHash('sha256').update(b).digest('hex')
const data = readFileSync(new URL('../../../Shared/catalogue_data/words.json', import.meta.url))
assert.equal(sha(data), '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198')
const row = JSON.parse(data).rows[19]
assert.equal(row.name, 'Fi23')
assert.equal(row.generators, 10)
const letters = 'ABCDEFGHIJ'
const S = 'DCBDEFDHI'.repeat(10), z = 'ABCDEFH'.repeat(9)
const edges = new Set('AB BC CD DE EF FG GJ DH HI'.split(' '))
const pairs = []
for (const a of letters) for (const b of letters) if (a < b)
  pairs.push((a+b).repeat(edges.has(a+b) ? 3 : 2))
const even = [...letters].map(a => a+a).concat(pairs, S)
assert(even.every(w => w.length % 2 === 0) && z.length === 63)
const expected = even.concat(z).map(w => [...w].map(a => 2*letters.indexOf(a)).join(',')).sort()
const compare = words => assert.deepEqual(words.map(w => w.join(',')).sort(), expected)
assert.equal(row.words.length, 57)
assert.equal(row.words.flat().length, 371)
assert(row.words.flat().every(j => Number.isInteger(j) && 0 <= j && j < 20))
compare(row.words)
const altered = row.words.map(w => w.slice())
altered[0][0] ^= 1
assert.throws(() => compare(altered), assert.AssertionError)
assert.throws(() => compare(row.words.slice(1)), assert.AssertionError)

// A completed table gives an upper index by the forced-coset invariant.
// The group on each smaller diagram maps onto the corresponding subgroup.
// Keep the rule and stack order of Work/T11/subdiagram.mjs for identical labels.
// Squares are installed by reverse edges. Relators here exclude z.
function cosets(nodes, drop, cap) {
  const d = nodes.length
  assert(nodes.includes(drop) && d <= 10 && cap > 0 && cap <= 236886)
  const rels = pairs.concat(S).filter(w => [...w].every(a => nodes.includes(a)))
  const rotations = Array.from(nodes, () => new Set())
  for (const w of rels) for (const v of [w, [...w].reverse().join('')])
    for (let i=0; i<v.length; ++i)
      rotations[nodes.indexOf(v[i])].add(v.slice(i+1)+v.slice(0,i))
  const rules = rotations.map(L => Array.from(L, w => Array.from(w, a => nodes.indexOf(a))))
  // Names start at one. Zero denotes a missing entry.
  const to = new Int32Array((cap+1)*d), down = new Int32Array(cap+1)
  const pending = [], equal = []
  let n = 1, lost = 0
  function root(x) {
    while (down[x]) x = down[x]
    return x
  }
  function put(x,a,y) {
    const k = d*root(x)+a
    y = root(y)
    if (to[k] === 0) {
      to[k] = y
      pending.push(k)
    } else if (root(to[k]) !== y) equal.push(to[k],y)
  }
  function edge(x,a,y) { put(x,a,y); put(y,a,x) }
  function finish() {
    while (equal.length || pending.length) {
      if (equal.length) {
        const x = root(equal.pop()), y = root(equal.pop())
        if (x === y) continue
        const keep = Math.min(x,y), remove = Math.max(x,y)
        down[remove] = keep
        lost++
        for (let a=0; a<d; ++a) {
          const y = to[d*remove+a]
          if (y) put(keep,a,y)
        }
        continue
      }
      const k = pending.pop(), start = Math.floor(k/d)
      if (down[start]) continue
      for (const w of rules[k%d]) {
        let x = root(to[k]), y = start, l = 0, h = w.length
        while (l<h && to[x*d+w[l]]) x = root(to[x*d+w[l++]])
        if (l === h) {
          if (x !== start) equal.push(x,start)
          continue
        }
        while (h>l+1 && to[y*d+w[h-1]]) y = root(to[y*d+w[--h]])
        if (h === l+1) edge(x,w[l],y)
      }
    }
  }
  for (let i=0; i<d; ++i) if (nodes[i] !== drop) edge(1,i,1)
  finish()
  for (let x=1; x<=n; ++x) for (let i=0; i<d && !down[x]; ++i) {
    if (to[d*x+i]) continue
    if (n === cap) throw Error('coset cap')
    edge(x,i,++n)
    finish()
  }
  assert.equal(n, cap)
  const size = n-lost, name = new Int32Array(n+1).fill(-1)
  assert(0 < size && size <= 31671)
  let r = 0
  for (let x=1; x<=n; ++x) if (!down[x]) name[x] = r++
  assert.equal(r, size)
  const action = Array.from(nodes, () => new Uint16Array(size))
  for (let x=1; x<=n; ++x) if (!down[x]) for (let i=0; i<d; ++i) {
    const y = root(to[d*x+i])
    assert(y && name[y]>=0 && root(to[d*y+i]) === x)
    action[i][name[x]] = name[y]
  }
  for (let i=0; i<d; ++i) if (nodes[i] !== drop) assert.equal(action[i][0], 0)
  for (const w of rels) {
    const steps = Array.from(w, a => action[nodes.indexOf(a)])
    for (let x=0; x<size; ++x) {
      let y=x
      for (const g of steps) y=g[y]
      assert.equal(y,x)
    }
  }
  return action
}
assert.throws(() => cosets('BCDEF','F',2), /coset cap/)
const caps = [236886,119750,12483,1562,72,6,5,4,3,2]
const indices = [31671,28160,728,243,72,6,5,4,3,2]
const drops = 'JGAIHFEDCB'
let upper = 1n, nodes = letters, F
for (let i=0; i<10; ++i) {
  const a = cosets(nodes,drops[i],caps[i])
  assert.equal(a[0].length, indices[i])
  upper *= BigInt(a[0].length)
  if (!i) F = a
  nodes = nodes.replace(drops[i],'')
}
assert.equal(nodes,'')
assert.equal(upper,8178940946586009600n)
const N = F[0].length
// Concatenate all ten lists of images as unsigned little-endian 16-bit integers.
// The reference digest is that of fi23Action() in Work/T11/subdiagram.mjs.
const packed = Buffer.alloc(2*N*10)
F.forEach((g,i) => g.forEach((x,j) => packed.writeUInt16LE(x,2*(i*N+j))))
const digest = sha(packed)
assert.equal(digest,'cea160d7e4b354cb6c71cef23d3d3784f11ef2266a441a347d69840d0d176013')
console.log('Y432 indices',indices.join(' '),'upper',upper.toString())
console.log('Fi23 action SHA256',digest)

// Direct checks on all points. For right actions (ab)[i] = b[a[i]].
const I = Uint16Array.from({length:N}, (_,i) => i)
function same(a,b) {
  for (let i=0; i<N; ++i) if (a[i] !== b[i]) return false
  return true
}
function inverse(a) {
  assert.equal(a.length,N)
  const b = new Uint16Array(N)
  for (let i=0; i<N; ++i) {
    assert(a[i]<N)
    b[a[i]]=i
  }
  for (let i=0; i<N; ++i) if (a[b[i]] !== i) throw Error('not a permutation')
  return b
}
function product(steps) {
  const a = I.slice()
  for (const g of steps) for (let i=0; i<N; ++i) a[i]=g[a[i]]
  return a
}
const value = w => product(Array.from(w,a => F[letters.indexOf(a)]))
const signed = F.flatMap(g => [g,inverse(g)])
assert.throws(() => inverse(new Uint16Array(N)), /not a permutation/)
for (const w of row.words) assert(same(product(w.map(i => signed[i])), I))
assert(!same(value('ABCDEFG'.repeat(9)), I))
assert(F.every(g => !same(g,I)))
assert(pairs.every(w => !same(value(w.slice(0,2)),I)))
console.log('Row 19 relators',row.words.length,'letters',row.words.flat().length)

function tree(g,p) {
  const parent = new Int32Array(N).fill(-1), last = new Uint8Array(N)
  const orbit = [p]
  parent[p] = p
  for (const x of orbit) for (let i=0; i<g.length; ++i) {
    const y = g[i][x]
    if (parent[y]>=0) continue
    parent[y] = x
    last[y] = i
    orbit.push(y)
  }
  function path(x) {
    const letters = []
    while (x !== p) {
      assert(parent[x]>=0 && letters.length<orbit.length)
      letters.push(last[x])
      x = parent[x]
    }
    return letters.reverse()
  }
  return {orbit,path}
}
const C = F.slice(0,9)
const degree = tree(F,0).orbit.length
assert.equal(degree,N)
const orbits = [0,1,53].map(x => tree(C,x).orbit)
const sizes = orbits.map(o => o.length)
assert.deepEqual(sizes,[1,28160,3510])
assert.equal(new Set(orbits.flat()).size,N)
assert(sizes.slice(1).every(k => N%(1+k) !== 0))
console.log('Degree',degree,'suborbits at 0 1 53',...sizes)

// Only inclusions in successive stabilizers are needed. Each selected word
// fixes p by construction. Earlier points are checked again at every level.
function sample(g,tree,p) {
  const inv = g.map(inverse), next = [], o = tree.orbit
  for (let t=1; t<=100 && next.length<9; ++t) {
    const x = o[(108*t+19*t*t)%o.length], j = (t+1)%g.length
    const fwd = tree.path(x).map(i => g[i])
    const back = tree.path(g[j][x]).reverse().map(i => inv[i])
    const v = product([...fwd,g[j],...back])
    assert.equal(v[p],p)
    if (!same(v,I) && !next.some(h => same(v,h))) next.push(v)
  }
  return next
}
const profile = [[1,9,28160],[2,9,3159],[3,9,288],[4,9,35],
                 [5,9,12],[6,9,3],[7,3,2],[8,1,2]]
const fixed = [0], measured = []
let g = C, lower = 1n
for (const spec of profile) {
  assert(g.every(a => fixed.every(i => a[i] === i)))
  const p = I.find(i => g.some(a => a[i] !== i))
  assert(p !== undefined)
  const tr = tree(g,p)
  const triple = [p,g.length,tr.orbit.length]
  assert.deepEqual(triple,spec)
  measured.push(triple.join(','))
  lower *= BigInt(tr.orbit.length)
  g = sample(g,tr,p)
  fixed.push(p)
}
assert.equal(g.length,0)
assert.equal(lower,129123503308800n)
const m = lower*BigInt(degree)
assert.equal(m,4089470473293004800n)
assert.equal(2n*m,upper)
assert.equal(upper/BigInt(degree),258247006617600n)
console.log('Stabilizer triples',...measured)
console.log('C lower',lower.toString(),'F lower',m.toString(),'Y332 order',(2n*lower).toString())

// The normal generator R belongs to C. Killing R kills J by the cube and
// square relations, then propagates along all edges. The odd word kills
// the abelianization. The subdegrees above rule out nontrivial blocks.
const R = value('DHICEFG'.repeat(9)), J = F[9]
assert(same(product([R,R]),I) && R[1] !== 1)
assert(C.every(a => same(product([R,a]),product([a,R]))))
assert(orbits[2].every(x => R[x] === x))
assert(!same(R,J) && same(product([R,J,R,J,R,J]),I))
const reached = new Set('J')
for (const x of reached) for (const e of edges) if (e.includes(x))
  reached.add(e.replace(x,''))
assert.equal(reached.size,10)
console.log('R central in C, moves 1, fixes 3510 orbit, RJ order 3')
console.log('PASS')
