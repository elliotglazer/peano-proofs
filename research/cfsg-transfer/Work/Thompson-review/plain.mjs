// Two ordinary coset calculations on the signed words, retaining distinct
// columns even for the two signs of a known involution. No compression.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'

const bytes = readFileSync(new URL('../../Shared/catalogue_data/words.json', import.meta.url))
assert.equal(createHash('sha256').update(bytes).digest('hex'),
             '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198')
const data = JSON.parse(bytes).rows[23]
const inv = x => x^1
function enumerate(n, rootLoops, cap) {
  const m = 2*n, rel = data.words.filter(w => w.every(x => x < m))
  const rules = Array.from({length:m}, () => [])
  for (const v of rel) {
    // Every starting point is used. An inverse rotation is already scanned
    // at the corresponding reverse edge, but we keep both scans.
    for (const w of [v, v.map(inv).reverse()]) {
      for (let j=0; j<w.length; ++j) {
        const tail = w.slice(j+1).concat(w.slice(0,j))
        if (!rules[w[j]].some(s => s.toString() === tail.toString())) rules[w[j]].push(tail)
      }
    }
  }
  const next = Array.from({length:m}, () => new Uint32Array(cap+1))
  const redirect = new Uint32Array(cap+1)
  let labels = 1, merges = 0
  const queue = []
  function root(x) {
    while (redirect[x] !== 0) x = redirect[x]
    return x
  }
  function install(x, a, y) {
    x = root(x)
    y = root(y)
    if (!next[a][x]) {
      next[a][x] = y
      queue.push([x, a, y])
    } else if (root(next[a][x]) !== y) {
      queue.push([next[a][x], -1, y])
    }
  }
  function pair(x, a, y) {
    install(x, a, y)
    install(y, inv(a), x)
  }
  function settle() {
    // FIFO. Even queued scans on merged representatives are valid because
    // their original directed step remains a true equality.
    for (const [p,a,q] of queue) {
      if (a < 0) {
        const x = root(p), y = root(q)
        if (x === y) continue
        const big = Math.max(x,y), small = Math.min(x,y)
        redirect[big] = small
        ++merges
        for (let i=0; i<m; ++i) if (next[i][big]) install(small,i,next[i][big])
      } else {
        for (const tail of rules[a]) {
          let x = root(q), y = root(p), i = 0, j = tail.length-1
          while (i<=j && next[tail[i]][x]) x = root(next[tail[i++]][x])
          if (i>j) {
            if (x !== y) queue.push([x,-1,y])
            continue
          }
          while (j>i && next[inv(tail[j])][y]) y = root(next[inv(tail[j--])][y])
          if (i === j) pair(x,tail[i],y)
        }
      }
    }
    queue.length = 0
  }
  for (const a of rootLoops) pair(1,a,1)
  settle()
  for (let p=1; p<=labels; ++p) {
    for (let i=0; i<m && !redirect[p]; ++i) if (!next[i][p]) {
      if (labels === cap) throw new Error("label cap")
      pair(p,i,++labels)
      settle()
    }
  }
  function follow(p,a) {
    const q = root(next[a][p])
    assert.notEqual(q,0)
    return q
  }
  let live = 0
  for (let p=1; p<=labels; ++p) if (!redirect[p]) {
    ++live
    for (let a=0; a<m; ++a) assert.equal(follow(follow(p,a), inv(a)),p)
    for (const w of rel) assert.equal(w.reduce(follow,p),p)
  }
  for (const a of rootLoops) assert.equal(follow(1,a),1)
  assert.equal(live,labels-merges)
  console.log("columns", m, "words", rel.length, "labels", labels,
              "merged", merges, "closed index", live)
  return live
}
assert.throws(() => enumerate(5, [], 10), /label cap/)
assert.throws(() => enumerate(7, [0,2,4,6,8,12], 10), /label cap/)
const b = enumerate(5, [], 200000)
const k = enumerate(7, [0,2,4,6,8,12], 500000)
assert.equal(b, 12096)
assert.equal(k, 17472)
assert.equal(b*3*k, 634023936)
console.log("two low caps rejected, H order bound", b*3*k)
