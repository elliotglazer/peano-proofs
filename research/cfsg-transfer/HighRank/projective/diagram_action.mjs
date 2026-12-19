// Paired literal tests for F23 and F24' in 48-diagrams.md. Node 24.
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'

function check(x,msg) { if(!x) throw Error(msg) }
function rejects(f) {
  let failed=false
  try { f() } catch { failed=true }
  check(failed,'negative control passed')
}
function catalogue(bytes) {
  check(createHash('sha256').update(bytes).digest('hex')===
        '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198','word bytes')
  return JSON.parse(bytes).rows
}
const data=catalogue(readFileSync(new URL('../../Shared/catalogue_data/words.json',import.meta.url)))
const alphabet='ABCDEFGHIJKL', n=12, N=306936
const letters=v=>[...v].map(c=>{ const j=alphabet.indexOf(c);check(j>=0,c);return j })
const edges='AB BC CD DE EF FG GJ DH HI AK KL'.split(' ')
const extra=['L'+'HFEDCBA'.repeat(9),'DCBAKLDEFGJDHI'.repeat(17),'DCBDEFDHI'.repeat(10)]
const rels=[]
for(let x=0;x<n;x++) for(let y=0;y<x;y++) {
  const s=alphabet[y]+alphabet[x]
  rels.push(s.repeat(edges.includes(s)?3:2))
}
rels.push(...extra)
check(rels.every(v=>v.length%2===0),'non-even ambient relation')

function enumerate(limit) {
  let count=1,lost=0
  const parent=new Int32Array(limit+1), table=new Int32Array(n*(limit+1))
  const q=[],j=[],seen=new Set(),rots=Array.from({length:n},()=>[])
  for(const v of rels) for(const s of [v,[...v].reverse().join('')]) for(let k=0;k<s.length;k++){
    const a=s.slice(k)+s.slice(0,k)
    if(seen.has(a)) continue
    seen.add(a)
    const w=letters(a)
    rots[w[0]].push(w.slice(1))
  }
  function root(x) {
    while(parent[x]) {
      const y=parent[x]
      if(parent[y]) parent[x]=parent[y]
      x=y
    }
    return x
  }
  function merge(x,y) { if(x!==y) j.push(x,y) }
  function link(x,a,y) {
    x=root(x);y=root(y)
    const k=x*n+a,v=table[k]
    if(v) { if(v!==y) merge(v,y);return }
    table[k]=y
    q.push(x,a)
  }
  function pair(x,a,y) { link(x,a,y);link(y,a,x) }
  function settle() {
    while(q.length || j.length) {
      while(j.length) {
        let x=root(j.pop()),y=root(j.pop())
        if(x===y) continue
        if(x>y) [x,y]=[y,x]
        lost++
        parent[y]=x
        for(let a=0;a<n;a++) if(table[y*n+a]) link(x,a,table[y*n+a])
      }
      if(!q.length) continue
      const a=q.pop(),x=q.pop()
      if(parent[x]) continue
      const y=root(table[x*n+a]);table[x*n+a]=y
      for(const w of rots[a]) {
        let l=y,r=x,k=0,h=w.length-1
        while(k<=h && table[l*n+w[k]]) {
          const p=l*n+w[k++]
          l=table[p]=root(table[p])
        }
        if(k>h) { merge(l,r);continue }
        while(k<h && table[r*n+w[h]]) {
          const p=r*n+w[h--]
          r=table[p]=root(table[p])
        }
        if(k===h) pair(l,w[k],r)
      }
    }
  }
  // Right cosets of <A,...,J,L>. Every deduction is forced.
  for(const a of letters('ABCDEFGHIJL')) pair(1,a,1)
  settle()
  for(let x=1;x<=count;x++) for(let a=0;a<n;a++) {
    if(parent[x]) break
    if(table[n*x+a]) continue
    check(count<limit,'row cap')
    pair(x,a,++count)
    settle()
  }
  check(count===307881 && lost===945 && count-lost===N,'enumeration totals')
  const idx=new Int32Array(count+1),t=Array.from(alphabet,()=>new Int32Array(N))
  let k=0
  for(let x=1;x<=count;x++) if(!parent[x]) idx[x]=k++
  for(let x=1;x<=count;x++) if(!parent[x]) for(let a=0;a<n;a++) {
    const y=root(table[x*n+a])
    check(y>0,'missing entry')
    t[a][idx[x]]=idx[y]
  }
  console.log('allocated, merged, action',count,lost,k)
  return t
}

function inverse(g) {
  const h=new Int32Array(N)
  for(let i=0;i<N;i++) h[g[i]]=i
  for(let i=0;i<N;i++) check(g[h[i]]===i,'permutation')
  return h
}
function product(a,b) {
  const v=new Int32Array(N)
  for(let i=0;i<N;i++) v[i]=b[a[i]]
  return v
}
function testWords(t,words) {
  for(const w of words) {
    check(w.length>0 && w.every(j=>Number.isInteger(j) && 0<=j && j<t.length),'bad word')
    const f=w.map(j=>t[j])
    for(let i=0;i<N;i++) {
      let x=i
      for(let j=0;j<f.length;j++) x=f[j][x]
      check(x===i,'unsatisfied word')
    }
  }
}
function literal(t,index,name,size) {
  const row=data[index]
  check(row.name===name && row.words.length===size && t.length===row.generators,'wrong row')
  const g=t.flatMap(v=>[v,inverse(v)])
  testWords(g,row.words)
  rejects(()=>testWords(g,[[0]]))
  console.log(row.name,size,'literal relators')
}
function tree(g,point) {
  const parent=new Int32Array(N).fill(-1),last=new Int32Array(N)
  const height=new Int32Array(N),pts=[point]
  parent[point]=point
  let depth=0
  for(const x of pts) for(let j=0;j<g.length;j++) {
    const y=g[j][x]
    if(parent[y]!==-1) continue
    parent[y]=x;last[y]=j;height[y]=height[x]+1
    depth=Math.max(depth,height[y])
    pts.push(y)
  }
  return {g,pts,parent,last,depth,inv:g.map(inverse),point}
}
function steps(level,y,back) {
  const {g,parent,last,inv,depth,point}=level
  const path=[]
  while(y!==point) {
    check(parent[y]>=0 && path.length<depth,'missing path')
    path.push((back?inv:g)[last[y]])
    y=parent[y]
  }
  return back?path:path.reverse()
}
function equal(a,b) {
  for(let i=0;i<N;i++) if(a[i]!==b[i]) return false
  return true
}
function samples(level) {
  const {g,pts}=level,chosen=[]
  const unit=Int32Array.from({length:N},(_,x)=>x)
  for(let j=1;j<=89 && chosen.length<7;j++) {
    const y=pts[(108*j+19*j*j)%pts.length],f=g[(j+1)%g.length]
    const w=steps(level,y,false).concat([f],steps(level,f[y],true))
    const v=w.reduce(product,unit)
    if(!equal(v,unit) && !chosen.some(a=>equal(a,v))) chosen.push(v)
  }
  return chosen
}

function centralBase(t) {
  const pts=new Int32Array(12).fill(-1)
  pts[11]=0
  for(const s of ['LK','KA','AB','BC','CD','DE','EF','FG','GJ','DH','HI']) {
    const [i,j]=letters(s)
    check(pts[i]>=0 && pts[j]<0,'diagram path')
    pts[j]=t[i][t[j][pts[i]]]
  }
  check(pts.join()==='8,16,34,75,167,347,646,169,360,1226,3,0','central base')
  return Array.from(pts)
}
function strip(level,b,k) {
  const {parent,last,depth,inv,point}=level
  let i=0
  while(b[k]!==point) {
    const x=b[k]
    check(parent[x]>=0 && i++<depth,'unreached residue')
    const a=inv[last[x]]
    for(let j=k;j<b.length;j++) b[j]=a[b[j]]
  }
}
function chain(gs,centres) {
  const spec=[[8,10,31671,48],[11,7,28160,15],[15,7,3159,7],[22,7,288,4],
              [30,7,35,3],[32,7,3,1],[41,7,8,2],[56,4,3,1],[85,1,2,1]]
  const levels=[],base=spec.map(a=>a[0]).concat(centres)
  let size=1n
  for(const [point,m,order,depth] of spec) {
    const i=levels.length
    check(gs.length===m,'sample count')
    for(const g of gs) for(let j=0;j<i;j++) check(g[base[j]]===base[j],'earlier point')
    const v=tree(gs,point)
    check(v.pts.length===order && v.depth===depth,'orbit profile')
    levels.push(v)
    size*=BigInt(order)
    gs=samples(v)
  }
  check(gs.length===0,'samples continue')
  const orbit=levels[0]
  for(const k of spec) check(orbit.parent[k[0]]>=0,'base outside orbit')
  const third=tree(levels[1].g,34)
  check(orbit.parent[34]>=0 && levels[1].parent[34]<0 && third.pts.length===3510,
        'rank three suborbits')
  check(gs.length===0 && orbit.g[0][34]===34 && orbit.g[0][11]!==11,'suborbit distinction')
  for(let i=levels.length-1;i>=0;i--) {
    const level=levels[i],{g,pts,point,parent,last}=level
    const images=new Int32Array(N*base.length),b=new Int32Array(base)
    images.set(base,point*base.length)
    for(const x of pts) {
      const at=x*base.length
      if(x!==point) {
        const prev=parent[x]*base.length,gen=g[last[x]]
        for(let k=0;k<base.length;k++) images[at+k]=gen[images[prev+k]]
      }
      for(const gen of g) {
        for(let k=0;k<base.length;k++) b[k]=gen[images[at+k]]
        for(let k=i;k<levels.length;k++) strip(levels[k],b,k)
        for(let k=0;k<base.length;k++) check(b[k]===base[k],'residual moved a point')
      }
    }
    console.log('all stabilizer edges pass',i,g.length,pts.length)
  }
  check(size===4089470473293004800n,'Fi23 order')
  check(size*BigInt(N)===1255205709190661721292800n,'Fi24 derived order')
  console.log('images of 19,20',size.toString(),(size*BigInt(N)).toString())
}

rejects(()=>catalogue(new Uint8Array(3)))
rejects(()=>enumerate(32))
rejects(()=>inverse(new Int32Array(N)))
const t=enumerate(307881)
testWords(t,Array.from(alphabet,c=>letters(c+c)).concat(rels.map(letters)))
const centres=centralBase(t)
const h=t.slice(0,10).map(x=>product(x,t[11]))
const u=t.slice(1).map(x=>product(t[0],x))
literal(h,19,'Fi23',57)
literal(u,20,'Fi24Prime',136)
check(tree(u,0).pts.length===N,'even group transitivity')
chain(h,centres)
