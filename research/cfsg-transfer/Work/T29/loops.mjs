// Adapted from HighRank/transfer/cosets.mjs at a353e31. See Central.md.
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'

function require(test,msg) {
  if (!test) throw Error(msg)
}
function reject(f) {
  let caught=false
  try { f() } catch { caught=true }
  require(caught,'negative control accepted')
}
const digest='49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198'
function read(raw) {
  require(createHash('sha256').update(raw).digest('hex')===digest,'word file')
  return JSON.parse(raw).rows
}

const data=read(readFileSync(new URL('../../Shared/catalogue_data/words.json',import.meta.url)))
const a=[0], b=[2], B=[3], bb=[2,2], BB=[3,3]
const inv=w=>[...w].reverse().map(t=>t^1)
const cat=(...parts)=>parts.flat()
const pow=(w,n)=>Array.from({length:n},()=>w).flat()
const adj=(x,y)=>cat(inv(y),x,y)
const comm=(x,y)=>cat(inv(x),adj(x,y))

function setup(entry,[idx,label,r]) {
  require(entry.name===label && entry.generators===2,'row')
  require(entry.words.every(w=>w.length && w.every(t=>Number.isInteger(t) && t>=0 && t<=3)),
          'signed alphabet')
  const rel=w=>require(entry.words.some(v=>v.join('.')===w.join('.')),'literal relator')
  rel(pow(a,2))
  rel(pow(b,r))
  if(idx===11){
    rel(pow(cat(a,b),17))
    const w=cat(b,a,b,a,B,a,b,a,b)
    rel(comm(a,w))
    const v=pow(b,3)
    rel(pow(comm(a,b),6))
    rel(pow(comm(a,v),5))
    return [a,w,pow(comm(a,b),3),cat(v,pow(comm(a,v),2)),pow(comm(a,B),3),cat(inv(v),pow(comm(a,inv(v)),2))]
  }
  if(idx===18){
    rel(pow(cat(a,b),11))
    const z=[a]
    for(const [w,n] of [[b,3],[bb,3],[pow(b,3),3],[pow(b,4),2],[pow(b,5),3],[cat(b,a,bb),3],
                         [cat(B,a,BB),2],[cat(b,a,pow(b,5)),2],[cat(bb,a,pow(b,5)),2]]){
      const q=comm(a,w); rel(pow(q,n))
      z.push(n===3?cat(w,q):q)
    }
    return z
  }
  if(idx===16){
    rel(pow(cat(a,bb),9))
    const z=[a]
    for(const [w,n] of [[b,4],[bb,4],[cat(b,a,b),3],[cat(b,a,bb,a,b),2],
                        [cat(b,a,BB),3],[cat(BB,a,b,a,BB),2]]){
      const q=comm(a,w)
      rel(pow(q,n))
      z.push(n===3?cat(w,q):pow(q,n/2))
    }
    return z
  }
  throw Error('index')
}

function reduceWord(w,r,cyclic) {
  const s=[]
  for (const g of w) {
    let k=g<2?0:g===2?1:r-1
    if (!s.length || !!k!==!!s.at(-1)) s.push(k)
    else if (!k) s.pop()
    else {
      k=(s.pop()+k)%r
      if(k) s.push(k)
    }
  }
  if (cyclic) {
    while (s.length>1 && !!s[0]===!!s.at(-1)) {
      if (!s[0]) { s.pop(); s.shift() }
      else {
        const k=(s.shift()+s.pop())%r
        if (k) s.unshift(k)
      }
    }
    if (s[0]) s.push(s.shift())
    require(s.length%2===0,'unexpected pure torsion')
  }
  return s
}

function rotations(entry,r) {
  const seen=new Set(), shifts=[]
  for (const w of entry.words) for (const v of [w,inv(w)]) {
    const R=reduceWord(v,r,true).filter(Boolean)
    for (let j=0;j<R.length;j++) {
      const z=R.slice(j).concat(R.slice(0,j)), key=z.join('.')
      if (seen.has(key)) continue
      shifts.push(z)
      seen.add(key)
    }
  }
  return shifts.sort((x,y)=>x.length-y.length)
}

function enumerate(entry,par,cap=par[3]) {
  const loops=setup(entry,par)
  const r=par[2], shifts=rotations(entry,r)
  require(Number.isInteger(cap) && cap>0 && cap<2**30,'excess cap')
  // Consecutive blocks model b cycles. Collisions may shorten them.
  // Zero in either array is the absent marker. Store all targets plus one.
  const parent=new Int32Array(cap), edge=new Int32Array(cap), scans=[], joins=[]
  let count=0,lost=0,adjoins=0,filled=0,nscans=0

  function root(x) {
    while (parent[x]) {
      let y=parent[x]-1
      if (parent[y]) parent[x]=parent[y]
      x=y
    }
    return x
  }
  function turn(x,j) {
    let v=x%r+j
    if (v>=r) v-=r
    return x-(x%r)+v
  }
  function advance(x,j) { return root(turn(x,j)) }
  function fresh() {
    const y=count
    require(count+r<=cap,'row cap')
    count+=r
    return y
  }
  function view(x) { return edge[x]?root(edge[x]-1):-1 }
  function link(x,y) {
    x=root(x)
    y=root(y)
    if (!edge[x]) {
      edge[x]=y+1
      scans.push(x)
      filled++
    } else if (root(edge[x]-1)!==y) joins.push(edge[x]-1,y)
  }
  function pair(x,y) { link(x,y); link(y,x) }
  function identify() {
    while (joins.length) {
      let x=root(joins.pop()), y=root(joins.pop())
      if (x===y) continue
      if (y<x) { let z=x; x=y; y=z }
      parent[y]=x+1
      lost++
      if (edge[y]) { link(x,edge[y]-1); edge[y]=0 }
      joins.push(turn(y,1),turn(x,1))
    }
  }
  function scan(x,y,rel) {
    // First edge x a = y. rel records the b turns after successive a edges.
    const n=rel.length
    let f=advance(y,rel[0]), i=1
    while (i<n && edge[f]) {
      f=advance(root(edge[f]-1),rel[i])
      i++
    }
    if (i===n) {
      if (x!==f) { joins.push(x,f); identify() }
      return
    }
    let t=x
    for (let j=n-1;j>=i;j--) {
      t=advance(t,r-rel[j])
      if (j===i) { pair(f,t); identify(); return }
      if (!edge[t]) return
      t=root(edge[t]-1)
    }
  }
  function close() {
    identify()
    while (scans.length) {
      let x=root(scans.pop()),y=view(x)
      nscans++
      require(y>=0,'missing edge')
      for (let i=0;i<shifts.length;i++) scan(root(x),root(y),shifts[i])
    }
  }
  fresh()
  for (const w of loops) {
    let x=0
    for (const s of reduceWord(w,r,false)) {
      if (s) { x=advance(x,s); continue }
      if (!edge[x]) pair(x,fresh())
      x=view(x)
    }
    joins.push(x,0)
    identify()
  }
  close()
  for (let x=0;x<count;x++) {
    if (parent[x] || edge[x]) continue
    adjoins++
    pair(x,fresh())
    close()
  }
  let live=0
  for (let x=0;x<count;x++) {
    let t=root(x)
    require(t<=x && t>=0 && edge[t] && view(view(t))===t &&
            advance(x,1)===advance(t,1),'incomplete or incompatible table')
    if (t===x) live++
  }
  require(!scans.length && !joins.length && nscans===filled &&
          live===count-lost && live===par[4],'unexpected final counts')

  return [par[0],entry.name,r,loops.length,shifts.length,count,adjoins,filled,live]
}
const p=[16,'Co2',5,300000,56925]
const entry=data[p[0]]
reject(()=>read(Buffer.from('[]')))
reject(()=>setup({...entry,words:entry.words.slice(1)},p))
reject(()=>setup({...entry,words:entry.words.filter(w=>w.length!==30)},p))
reject(()=>setup({...entry,words:[...entry.words,[4]]},p))
reject(()=>enumerate(entry,p,10))
reject(()=>enumerate(entry,[...p.slice(0,4),56924]))
console.log('negative checks 6')
console.log('index name exponent loops shifts allocated adjoins writes live')
console.log(enumerate(entry,p).join(' '))
for(const q of [[11,'He',7,2700000,24990],[18,'Fi22',13,1700000,3510]]){
  reject(()=>enumerate(data[q[0]],q,20))
  console.log(enumerate(data[q[0]],q).join(' '))
}
