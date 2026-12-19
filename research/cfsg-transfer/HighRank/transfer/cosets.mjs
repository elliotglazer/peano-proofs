// Coset upper bounds for six fixed signed presentations. Node 24.
// No guessed coset equality is used. Read Presentations.md for the invariant.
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
const path=process.argv[2] || new URL('../../Shared/catalogue_data/words.json',import.meta.url)
const data=read(readFileSync(path))
const parameters = [
  // index, label, b order, row cap, final rows
  [3,'M23',4,700000,443520],
  [4,'M24',3,13500000,10200960],
  [5,'J1',3,30000,25080],
  [9,'HS',5,9500000,3696000],
  [10,'McL',5,3500000,22275],
  [7,'J3',3,4000000,2643840]
]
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
  if (idx===3 || idx===5 || idx===7) {
    rel(pow(cat(a,b),idx===3?23:idx===5?7:19))
    return [cat(a,b)]
  }
  if (idx===4 || idx===9) {
    const v=idx===4?b:bb
    rel(pow(comm(a,v),idx===4?12:6))
    return [a,adj(a,v)]
  }
  require(idx===10,'unexpected index')
  rel(pow(cat(a,b),11))
  rel(pow(comm(a,b),5))
  const c=cat(b,pow(comm(a,b),2))
  const d=cat(BB,a,bb,a,B,a,b,pow(cat(a,bb),2),a,b,a,B)
  rel(comm(a,d))
  function half(w,k) {
    const u=pow(comm(a,w),k)
    rel(pow(u,2))
    return u
  }
  // [a,b^(-2)] is conjugate to the inverse of [a,b^2].
  const z=[half(bb,3),pow(comm(a,BB),3),half(cat(BB,a,b,a,b,a,bb),1),
           half(cat(b,a,bb,a,bb,a,bb),1),half(cat(bb,a,b,a,bb,a,bb),1),
           half(cat(bb,a,bb,a,B,a,bb),1),half(cat(bb,a,b),2),half(cat(bb,a,bb),2)]
  return [a,...z,...z.map(w=>adj(w,c)),...z.map(w=>adj(w,d))]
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

function enumerate(entry,par,cap=par[3],visitor=null) {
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
  if (visitor) {
    require(par[0]===7 && r===3, 'action at index 7 only')
    const id=new Int32Array(count), a=new Int32Array(live), b=new Int32Array(live)
    let k=0
    for(let x=0;x<count;x++) if(root(x)===x)id[x]=k++
    require(k===live,'compact action')
    for(let x=0;x<count;x++) if(root(x)===x){
      a[id[x]]=id[view(x)]
      b[id[x]]=id[advance(x,1)]
    }
    visitor(a,b,entry.words)
  }
  return [par[0],entry.name,r,loops.length,shifts.length,count,adjoins,filled,live]
}

reject(()=>read(Buffer.from('[]')))
const test=data[10]
reject(()=>setup({...test,words:test.words.slice(1)},parameters[4]))
reject(()=>setup({...test,words:test.words.filter((_,i)=>i!==5)},parameters[4]))
reject(()=>setup({...test,words:[...test.words,[4]]},parameters[4]))
reject(()=>enumerate(test,parameters[4],5))
reject(()=>enumerate(data[5],[...parameters[2].slice(0,4),25079]))
console.log('negative checks 6')
console.log('index name exponent loops shifts allocated adjoins writes live')
const chosen=parameters.filter(p=>!process.argv[3] || p[0]===Number(process.argv[3]))
require(chosen.length>0,'index')
let visitor=null
if (process.argv[4]) {
  require(process.argv[3]==='7' && process.argv[4]==='action','action option')
  visitor=(await import('./janko3.mjs')).checkJanko
}
for (const p of chosen) console.log(enumerate(data[p[0]],p,p[3],visitor).join(' '))
