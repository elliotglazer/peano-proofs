// Independent replay of the weighted Mathieu coset certificate, Node.js only.
// The two relators are numerical transcriptions in the order of B3/B3.md §4.
// Source: Tau Ceti, 8da081f38942c3b2b4930ac863f772106d6ef9d8,
// TauCeti/GroupTheory/SpecificGroups/CFSG/Sporadic/Mathieu.lean, lines 237–243.
// Copyright (c) 2026 The Tau Ceti contributors. All rights reserved.
// Distributed under the Apache License 2.0. See LICENSE in this directory.
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import assert from 'node:assert/strict'

const relators = ['2031312030', '211121222'].map(s => Array.from(s, Number))
const rotations = []
for (const word of relators) {
  for (const w of [word, word.slice().reverse().map(c => c ^ 1)]) {
    for (let i = 0; i < w.length; ++i) rotations.push(w.slice(i).concat(w.slice(0,i)))
  }
}
assert.equal(rotations.length, 38)

// Permutations as lists of images. The product x y applies y first.
// Base eleven gives an exact injective key below 11^11 < 2^53.
const identity = Array.from({length:11}, (_,i) => i)
const native = [[0,9,2,10,6,5,4,8,7,1,3], [3,4,7,2,5,8,6,0,1,9,10]]
const digits = ['3498705a162', '758634921a0']
const mul = (x,y) => y.map(i => x[i])
const key = x => x.reduce((a,d) => 11*a + d, 0)
const inv = x => identity.map(i => x.indexOf(i))
const residue = e => Number((e % 11n + 11n) % 11n)
function generate(gens) {
  for (const x of gens) assert.deepEqual(x.slice().sort((a,b) => a-b), identity, 'permutation')
  const all = new Set([key(identity)])
  const queue = [identity]
  for (let i = 0; i < queue.length; ++i) {
    for (const g of gens) {
      const h = mul(g,queue[i]), k = key(h)
      if (all.has(k)) continue
      assert(all.size < 7920, 'larger than native order')
      queue.push(h)
      all.add(k)
    }
  }
  return all
}
const model = generate(native)
assert.equal(model.size,7920)
function images(hex) {
  const generators = hex.map(s => Array.from(s,c => parseInt(c,16)))
  for (const g of generators) assert(model.has(key(g)), 'image outside native group')
  const alphabet = generators.flatMap(g => [g,inv(g)])
  for (const w of rotations) {
    const g = w.reduce((h,c) => mul(h,alphabet[c]),identity)
    assert.equal(key(g),key(identity),'relator fails')
  }
  const target = generate(generators)
  assert.equal(target.size,7920,'images do not generate')
  for (const k of target) assert(model.has(k))
  return alphabet
}
const alphabet = images(digits)
const powers = [identity]
for (let i = 1; i <= 11; ++i) powers.push(mul(alphabet[2],powers[i-1]))
assert.deepEqual(powers[11],identity)
assert.equal(new Set(powers.map(key)).size,11)
const imageOf = w => w.reduce((h,c) => mul(h,alphabet[c]),identity)
const powered = (e,h) => mul(powers[residue(e)],h)
function parse(text) {
  const lines = text.split(/\r?\n/)
  if (lines.at(-1) === '') lines.pop()
  return lines.map((line,n) => {
    assert(/^(0|[1-9][0-9]*) (0|-?[1-9][0-9]*)$/.test(line),'event syntax at '+(n+1))
    const [i,c] = line.split(' ').map(Number)
    assert(Number.isSafeInteger(i) && c >= -4 && c < rotations.length,'event range at '+(n+1))
    return [i,c]
  })
}

// Each class stores its entire list of members. Each member immediately
// points to its current representative, with u_i = b^offset_i u_rep.
// All weights in the deduction are integers. Only the independent native
// evaluation uses exponents modulo 11 before the explicit loop check.
function replay(text) {
  const events = parse(text), row = []
  let scans=0, merges=0, collisions=0, insertions=0, refiled=0, stale=0, stackMax=0
  let lo=0n, hi=0n
  function observe(v) {
    if (v < lo) lo=v
    if (v > hi) hi=v
  }
  function fresh(w) {
    const i = row.length
    row.push({word:w, image:imageOf(w), rep:i, offset:0n, members:[i], edges:[]})
    return i
  }
  // Stored endpoints may have been merged since the edge was installed.
  function read(i,c) {
    assert.equal(row[i].rep,i)
    const edge = row[i].edges[c]
    assert(edge,'missing prefix edge at '+i+' '+c)
    const t = row[edge.target]
    const z=edge.weight + t.offset
    observe(z)
    return [t.rep,z]
  }
  function impose(i,c,j,e) {
    const todo = [[i,c,j,e],[j,c^1,i,-e]]
    while (todo.length) {
      stackMax = Math.max(stackMax,todo.length)
      const [s,d,t,z] = todo.pop()
      const x=row[s].rep, y=row[t].rep
      const a=z+row[t].offset-row[s].offset
      observe(a)
      assert.equal(key(mul(row[x].image,alphabet[d])),key(powered(a,row[y].image)),
                   'inconsistent transported edge')
      if (!row[x].edges[d]) {
        row[x].edges[d]={target:y,weight:a}
        ++insertions
        continue
      }
      const [v,b]=read(x,d)
      if (v===y) {
        assert.equal(residue(a-b),0,'inconsistent coincidence')
        ++collisions
        continue
      }
      // b^a u_y = b^b u_v. Record u_drop = b^shift u_keep.
      const drop=Math.max(v,y), keep=Math.min(v,y)
      const shift=drop===y ? b-a : a-b
      observe(shift)
      ++merges
      for (const m of row[drop].members) {
        const item=row[m]
        assert.equal(item.rep,drop)
        item.rep=keep
        item.offset+=shift
        observe(item.offset)
        assert.equal(key(item.image),key(powered(item.offset,row[keep].image)),'class shift')
        row[keep].members.push(m)
      }
      row[drop].members=[]
      for (let a=0; a<4; ++a) {
        const edge=row[drop].edges[a]
        if (edge) {
          todo.push([drop,a,edge.target,edge.weight])
          ++refiled
        }
      }
      row[drop].edges=null
    }
  }
  function walk(x,w) {
    let z=0n
    for (const c of w) {
      const [y,e]=read(x,c)
      x=y
      z+=e
      observe(z)
    }
    return [x,z]
  }
  fresh([])
  impose(0,2,0,1n)
  for (const [i,code] of events) {
    assert(i<row.length,'unknown source row')
    const x=row[i].rep
    if (x!==i) ++stale
    if (code<0) {
      const c=-1-code
      const j=fresh(row[i].word.concat(c))
      impose(i,c,j,0n)
    } else {
      ++scans
      const w=rotations[code]
      const [s,e]=walk(x,w.slice(0,-1))
      impose(s,w.at(-1),x,-e)
    }
  }

const live = row.map((r,i) => r.rep===i ? i : -1).filter(i => i>=0)
  assert.equal(row.length,1858,'wrong number of definitions')
  assert.equal(live.length,720,'wrong number of live rows')
  assert.equal(live.length+merges,row.length)
  assert.equal(insertions+collisions+merges,2*(events.length+1)+refiled,'pending operations')
  assert.equal(insertions-refiled,4*live.length,'incomplete table')
  const deductionRange = [String(lo),String(hi)]
  assert.equal(live[0],0)
  assert.equal(row[39].rep,39)
  assert.deepEqual(walk(39,relators[0]),[39,11n],'R at row 39')
  let witness = 'u39='+row[39].word.join('')+'; 39', s=39
  for (const c of relators[0]) {
    const [j,e] = read(s,c)
    witness += ' --('+c+','+e+')--> '+j
    s=j
  }
  // R=1 proves u_39 = b^11 u_39, so b^11 = 1 in the presentation.
  const loopWeights=[new Map(),new Map()]
  function add(m,e) { m.set(String(e),(m.get(String(e)) ?? 0)+1) }
  let loops=0
  for (const i of live) for (let k=0; k<rotations.length; ++k) {
    const [j,e]=walk(i,rotations[k])
    assert.equal(j,i,'open relator')
    assert.equal(residue(e),0,'loop weight')
    if (k===0 || k===20) add(loopWeights[Number(k===20)],e)
    ++loops
  }
  // Check all literal row words, including dropped rows, by following the
  // final graph from the empty word. A second traversal checks the inverse
  // edge of every transition and then all 11 lifts in the native model.
  for (const r of row) {
    const [j,e]=walk(0,r.word)
    assert.equal(j,r.rep,'wrong literal representative')
    assert.equal(residue(e-r.offset),0,'wrong literal offset')
  }
  let transitions=0
  const normalForms=new Set()
  for (const i of live) {
    for (let r=0; r<11; ++r) {
      const g=mul(powers[r],row[i].image), k=key(g)
      assert(model.has(k) && !normalForms.has(k),'normal form collision')
      normalForms.add(k)
      for (let c=0; c<4; ++c) {
        const [j,e]=read(i,c), [h,z]=read(j,c^1)
        assert.equal(h,i)
        assert.equal(residue(e+z),0,'inverse weight')
        assert.equal(key(mul(g,alphabet[c])),key(powered(e+BigInt(r),row[j].image)),
                     'wrong native action')
        ++transitions
      }
    }
  }
  assert.equal(normalForms.size,model.size)
  assert.equal(transitions,31680)
  assert.equal(events.length,2624,'wrong number of events')
  return {
    nativeOrder:model.size, events:events.length, scans, rows:row.length, merges, live:live.length,
    stale, insertions, collisions, refiled, stackMax,
    maxLiteralLength:Math.max(...row.map(x=>x.word.length)),
    maxLiveLength:Math.max(...live.map(i=>row[i].word.length)),
    deductionRange, observed:[String(lo),String(hi)], loops, R:Object.fromEntries(loopWeights[0]),
    S:Object.fromEntries(loopWeights[1]), R39:'11', witness,
    normalForms:normalForms.size, transitions
  }
}

const data = readFileSync(new URL('cosets.txt',import.meta.url))
const input = data.toString('utf8')
assert.equal(process.argv.length,2,'usage: node replay.mjs')
const result = replay(input)
console.log(JSON.stringify({sha256:createHash('sha256').update(data).digest('hex'),...result},null,2))
const lines = input.trimEnd().split(/\r?\n/)
function change(i,s) {return lines.with(i,s).join('\n')}
function reject(label,action,pattern) {
  assert.throws(action,pattern,label)
  console.log('Rejected:',label)
}
reject('noncanonical source',()=>replay(change(0,'00 -2')),/event syntax/)
reject('undefined row',()=>replay(change(0,'1 -2')),/unknown source/)
reject('letter above 3',()=>replay(change(0,'0 -5')),/event range/)
reject('rotation above 37',()=>replay(change(8,'3 38')),/event range/)
reject('scan before definition',()=>replay(change(0,'0 0')),/missing prefix/)
reject('changed relator scan',()=>replay(change(8,'3 0')),/missing prefix/)
reject('truncated certificate',()=>replay(lines.slice(0,-1).join('\n')),/wrong number|missing prefix|incomplete table/)
reject('repeated penultimate scan',()=>replay(change(-1,lines.at(-2))),/wrong number|missing prefix|incomplete table/)
reject('trivial image satisfying both relators',()=>images(['0123456789a','0123456789a']),
       /images do not generate/)
reject('wrong signed generator',()=>images([inv(alphabet[0]).map(i=>i.toString(16)).join(''),digits[1]]),
       /relator fails/)
