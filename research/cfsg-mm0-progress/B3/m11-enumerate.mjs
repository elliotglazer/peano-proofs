// Deterministic Felsch search for a proof of the M11 presentation bound.
// This program is untrusted. m11-verify.mjs can check its output on its own.
// The two signed relators are numerical transcriptions of Tau Ceti data.
// Copyright (c) 2026 The Tau Ceti contributors. See LICENSE and B3.md.
import {writeFileSync} from 'node:fs'
import assert from 'node:assert/strict'

const rels = ['2031312030','211121222']
const rotations = []
for (const w of rels) for (const r of [w,[...w].reverse().map(a=>a^1).join('')])
  for (let k=0;k<r.length;k++) rotations.push(r.slice(k)+r.slice(0,k))
const scans = [[],[],[],[]]
for (const r of rotations) scans[r[0]].push([...r].map(Number))

const table = [], parent = [], queue = [], pairs = [], events = []
function addRow() {
  const i=table.length
  assert(i<100000)
  parent.push(i)
  table.push([-1,-1,-1,-1])
  return i
}
function root(i) {
  while(parent[i]!==i) i=parent[i]=parent[parent[i]]
  return i
}
function connect(i,a,j) {
  i=root(i)
  j=root(j)
  const k=table[i][a], m=table[j][a^1]
  if (k!==-1) {
    if (root(k)!==j) pairs.push(k,j)
  } else if (m!==-1) pairs.push(i,m)
  else {
    table[i][a]=j
    table[j][a^1]=i
    queue.push(4*i+a)
  }
}
function identify(i,j) {
  i=root(i)
  j=root(j)
  if (i===j) return
  if (i>j) [i,j]=[j,i]
  parent[j]=i
  for(let a=0;a<4;a++){
    const b=table[j][a]
    if (b===-1) continue
    if (table[b][a^1]===j) table[b][a^1]=-1
    connect(i,a,b)
  }
  for(let a=0;a<4;a++) if(table[i][a]!==-1) queue.push(4*i+a)
}
function scan(i,a) {
  i=root(i)
  const t=table[i][a]
  if (t===-1) return
  for(const r of scans[a]) {
    let l=1, h=r.length-1, p=root(t), q=i
    while(l<=h) {
      const u=table[p][r[l]]
      if (u===-1) break
      p=root(u)
      l++
    }
    while(l<=h) {
      const u=table[q][r[h]^1]
      if (u===-1) break
      q=root(u)
      h--
    }
    if(l>h && p!==q) {
      const cycle=r.slice(l).concat(r.slice(0,l)).join('')
      events.push([q,rotations.indexOf(cycle)])
      pairs.push(p,q)
    } else if(l===h) {
      const cycle=r.slice(l+1).concat(r.slice(0,l+1)).join('')
      events.push([q,rotations.indexOf(cycle)])
      connect(p,r[l],q)
    }
  }
}
function close() {
  while(pairs.length||queue.length) {
    if(pairs.length) identify(pairs.pop(),pairs.pop())
    else {
      const e=queue.pop()
      scan(e>>2,e&3)
    }
  }
}
addRow()
for (let i=0;i<table.length;i++) for (let a=0;a<4;a++)
  if (root(i)===i&&table[i][a]===-1) {
    events.push([i,-1-a])
    connect(i,a,addRow())
    close()
  }
const live=parent.filter((p,i)=>p===i).length
assert.equal(live,7920)
const proof={
  images:['3498705a162','758634921a0'],
  events
}
console.log({created:table.length,live,events:events.length})
writeFileSync(new URL('m11-proof.json',import.meta.url),JSON.stringify(proof)+'\n')
