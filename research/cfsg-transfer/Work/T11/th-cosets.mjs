// Todd--Coxeter calculation with orbits of a group of order 504.
// The only input words are the literal signed row. No matrix model.
import { readFileSync,openSync,writeSync,readSync,closeSync,renameSync } from 'node:fs'
import { createHash } from 'node:crypto'
function check(ok,why) { if (!ok) throw new Error(why) }
function reject(f,msg) {
  try { f() } catch(e) { check(e.message===msg,'unexpected rejection'); return }
  throw new Error('invalid test accepted')
}
const data=readFileSync(new URL('../../Shared/catalogue_data/words.json',import.meta.url))
check(createHash('sha256').update(data).digest('hex')===
      '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198','word digest')
const row=JSON.parse(data).rows[23], alpha='aAbBcCdDeEsStTuU'
check(row.name==='Th' && row.generators===8 && row.words.length===39,'row')
const words=row.words.map(w=>w.map(i=>alpha[i]).join(''))
const N=504, B=512, M=511
const W=[], wd=[], keys=new Map()
const mul=new Int32Array(B*B), inv=new Int32Array(B)
// S4 on 0..3 times the affine maps x -> ax+b over F7 for a in {1,2,4}.
const generators={a:[1,0,2,3,1,0], b:[0,2,1,3,1,0], c:[0,1,3,2,1,0],
                  s:[0,1,2,3,1,1], t:[0,1,2,3,2,0]}
function product(x,y) {
  return [y[x[0]],y[x[1]],y[x[2]],y[x[3]],(x[4]*y[4])%7,(x[5]*y[4]+y[5])%7]
}
function record(x,w) {
  if (keys.has(x.join())) return
  keys.set(x.join(),W.length)
  W.push(x)
  wd.push(w)
}
record([0,1,2,3,1,0],'')
for (let i=0;i<W.length;i++) for (const l in generators)
  record(product(W[i],generators[l]),wd[i]+l)
check(W.length===N,'W size')
for (let i=0;i<N;i++) for (let j=0;j<N;j++) {
  const k=keys.get(product(W[i],W[j]).join())
  check(k!==undefined,'W product')
  mul[B*i+j]=k
  if (!k) inv[i]=j
}
const gen={}
for (const l in generators) {
  gen[l]=keys.get(generators[l].join())
  gen[l.toUpperCase()]=inv[gen[l]]
}
function value(w) {
  let y=0
  for (const l of w) { check(l in gen,'internal letter'); y=mul[B*y+gen[l]] }
  return y
}
function rev(w) {
  return [...w].reverse().map(x=>alpha[alpha.indexOf(x)^1]).join('')
}

function bottom(cap) {
  // Ordinary right-coset enumeration of the five-letter group over 1.
  const gens='abcde'
  const relations=words.filter(w=>/^[abcde]+$/i.test(w)).map(w=>w.toLowerCase())
  check(relations.length===14 && [...gens].every(x=>relations.includes(x+x)),'five-letter row')
  const rotations=Array.from(gens,()=>new Set())
  for (const v of relations) for (const w of [v,[...v].reverse().join('')])
    for (let j=0;j<w.length;j++) rotations[gens.indexOf(w[j])].add(w.slice(j+1)+w.slice(0,j))
  const rules=rotations.map(r=>Array.from(r,w=>[...w].map(x=>gens.indexOf(x))))
  const table=new Int32Array(5*(cap+1)), parent=new Int32Array(cap+1)
  const tasks=[], conflicts=[]
  let n=1,lost=0
  function root(x) { while (parent[x]) x=parent[x]; return x }
  function link(x,i,y) {
    const k=5*root(x)+i
    y=root(y)
    if (table[k]) {
      if (root(table[k])!==y) conflicts.push(table[k],y)
    } else { table[k]=y; tasks.push(k) }
  }
  function fill(x,i,y) { link(x,i,y); link(y,i,x) }
  for (let x=1;x<=n;x++) for (let i=0;i<5 && !parent[x];i++) {
    if (table[5*x+i]) continue
    check(n<cap,'five-letter cap')
    fill(x,i,++n)
    while (tasks.length || conflicts.length) {
      if (conflicts.length) {
        const a=root(conflicts.pop()), b=root(conflicts.pop())
        if (a===b) continue
        const u=Math.min(a,b),v=Math.max(a,b)
        parent[v]=u
        lost++
        for (let j=0;j<5;j++) if (table[5*v+j]) link(u,j,table[5*v+j])
        continue
      }
      const k=tasks.pop(),start=Math.floor(k/5)
      if (parent[start]) continue
      for (const w of rules[k%5]) {
        let l=root(table[k]),r=start,j=0,m=w.length-1
        while (j<=m && table[5*l+w[j]]) l=root(table[5*l+w[j++]])
        if (j>m) { if (l!==r) conflicts.push(l,r); continue }
        while (j<m && table[5*r+w[m]]) r=root(table[5*r+w[m--]])
        if (j===m) fill(l,w[j],r)
      }
    }
  }
  for (let x=1;x<=n;x++) if (!parent[x]) for (let i=0;i<5;i++)
    check(root(table[5*x+i])!==0,'five-letter gap')
  console.log('five-letter rows',n,'lost',lost,'order bound',n-lost)
  return n-lost
}
const ext='deu', sq=[0,0,value('ac')]
const K=[], phi=[], reps=[], slots=new Int32Array(3*B), twist=new Int32Array(3*B)
const col=[], letter=[]
for (const [q,src,dst] of [[0,'abst','abSt'],[1,'abct','abct'],[2,'act','acT']]) {
  const map=new Int32Array(N).fill(-1)
  const list=[0]
  map[0]=0
  for (const i of list) for (let k=0;k<src.length;k++) {
    const j=mul[B*i+gen[src[k]]], image=mul[B*map[i]+gen[dst[k]]]
    if (map[j]===-1) {map[j]=image;list.push(j)}
    check(map[j]===image,'bad conjugation')
  }
  check(list.length===[126,72,12][q] && list.every(j=>map[map[j]]===j),'subgroup size')
  K.push(list)
  phi.push(map)
  const rs=[]
  const seen=new Set()
  for (let i=0;i<N;i++) if (!seen.has(i)) {
    rs.push(i)
    for (const s of list) {
      const j=mul[B*i+s]
      check(!seen.has(j),'right decomposition')
      seen.add(j)
      slots[q*B+j]=col.length
      twist[q*B+j]=map[s]
    }
    col.push(i)
    letter.push(q)
  }
  reps.push(rs)
}
check(col.length===53,'edge count')
// For q=d,e,u use x q=rep q twist, x in W, twist=phi(rep^{-1} x).
function decompose(w) {
  const pairs=[]
  let t=0
  for (const c of w) {
    const q=ext.indexOf(c.toLowerCase())
    if (q<0) t=mul[B*t+gen[c]]
    else {
      pairs.push([t,q])
      t=(c===ext[q]?0:sq[q])
    }
  }
  return {pairs,t}
}
function normal(pairs,t,left,right) {
  const steps=[]
  let s=left
  for (const [w,q] of pairs) {
    const v=q*B+mul[B*s+w]
    steps.push(q*B+col[slots[v]])
    s=twist[v]
  }
  return [steps,mul[B*mul[B*s+t]+right]]
}
function rules(rel) {
  const out=[[],[],[]], seen=new Set()
  for (const v of rel) for (const w of [v,rev(v)]) {
    const parts=decompose(w)
    if (!parts.pairs.length) check(!parts.t,'relation in W')
    for (let k=0;k<w.length;k++) {
      const q=ext.indexOf(w[k].toLowerCase())
      if (q<0) continue
      const {pairs,t}=decompose((w[k]===ext[q]?'':wd[sq[q]])+w.slice(k+1)+w.slice(0,k))
      for (const s of K[q]) {
        // x rep q=y  implies  y phi(s) remainder s^-1 = x rep.
        const [path,last]=normal(pairs,t,phi[q][s],inv[s])
        const key=[q,...path,last].join()
        if (seen.has(key)) continue
        seen.add(key)
        const backward=path.map(a=>mul[B*sq[a>>9]+inv[a&M]])
        out[q].push({path,backward,end:inv[last],source:v})
      }
    }
  }
  return out
}
const shortened=words.slice()
const kLong=shortened.indexOf('us'.repeat(3)+'SUsu'.repeat(4))
check(kLong>=0 && words.includes('acSUSUSU'),'shortening')
shortened[kLong]='ac'+'SUsu'.repeat(4)
const all=rules(shortened)
console.log('W',W.length,'columns',...reps.map(a=>a.length),'rules',...all.map(a=>a.length))
if(process.argv.includes('--rules')) {
  for (const w of shortened) console.log(w,...all.map(a=>a.filter(v=>v.source===w).length))
}

function enumerate(mode,cap,opt=0) {
  const isH=mode==='H', countCols=isH?11:53
  const sub=all.map((a,q)=>a.filter(({source:v})=>{
    if (isH) return !/[uU]/.test(v)
    if (q===2) return true
    if (opt===1) return v.length<20
    if (opt===2) return !/[uU]/.test(v)
    return true
  }).sort((a,b)=>a.path.length-b.path.length))
  const table=new Int32Array((cap+1)*countCols)
  const parent=new Int32Array(cap+1)
  const stab=new Map(), edges=[], merges=[]
  let rows=1,lost=0,scans=0,first=1
  // Optional restart aid. A verification replay always begins without --resume.
  const file=process.argv.find(s=>s.startsWith('--checkpoint='))?.slice(13)
  const digest=createHash('sha256').update(readFileSync(new URL(import.meta.url))).digest('hex')
  function checkpoint(r) {
    check(!edges.length && !merges.length,'open checkpoint')
    const rec=Buffer.from(JSON.stringify([digest,opt,r,rows,lost,scans,
      [...stab].map(([i,s])=>[i,s.gens,s.members])]))
    const fd=openSync(file+'.next','w')
    for (const block of [Int32Array.of(rec.length),rec,
        parent.subarray(0,rows+1),table.subarray(0,(rows+1)*countCols)]) {
      check(writeSync(fd,block)===block.byteLength,'short checkpoint')
    }
    closeSync(fd)
    renameSync(file+'.next',file)
  }
  function restart() {
    const fd=openSync(file,'r')
    function read(b) {
      check(readSync(fd,b)===b.byteLength,'short read')
      return b
    }
    const len=read(new Int32Array(1))[0]
    check(len>0 && len<50000000,'checkpoint header')
    const [d,o,r,n,k,j,subgroups]=JSON.parse(read(Buffer.alloc(len)).toString())
    check(o===opt && d===digest && n<=cap,'wrong checkpoint')
    first=r; rows=n; lost=k; scans=j
    for (const [i,gens,members] of subgroups) {
      const set=new Uint8Array(N)
      for (const m of members) set[m]=1
      stab.set(i,{gens,members,set})
    }
    read(parent.subarray(0,n+1))
    read(table.subarray(0,(n+1)*countCols))
    closeSync(fd)
  }
  const adj=(x,v)=>(x&~M)+mul[(x&M)*B+v]
  function root(x) {
    while (parent[x>>9]) x=adj(parent[x>>9],x&M)
    return x
  }
  function eq(x,y) {
    if (x!==y) merges.push(x,y)
  }
  function link(x,q,y) {
    x=root(x)
    const pos=q*B+(x&M), ix=(x>>9)*countCols+slots[pos]
    const z=adj(y,inv[twist[pos]])
    if (table[ix]) eq(table[ix],z)
    else { table[ix]=z; edges.push(ix) }
  }
  function pair(x,q,y) {
    link(x,q,y)
    link(y,q,adj(x,sq[q]))
  }
  function stabilize(r,g) {
    if (!g) return
    let st=stab.get(r)
    if (!st) {
      const set=new Uint8Array(N)
      set[0]=1
      st={gens:[],members:[0],set}
      stab.set(r,st)
    }
    if (st.set[g]) return
    st.gens.push(g)
    for (const x of st.members) for (const s of st.gens) {
      const y=mul[B*x+s]
      if (!st.set[y]) {st.members.push(y);st.set[y]=1}
    }
    // All newly equivalent source slots have equal images.
    for (let i=0;i<countCols;i++) if (table[r*countCols+i])
      link(B*r+mul[B*g+col[i]],letter[i],table[r*countCols+i])
  }
  function merge(x,y) {
    x=root(x); y=root(y)
    if (x===y) return
    if (x<y) { const t=x; x=y; y=t }
    const r=x>>9, s=y>>9, a=mul[B*(y&M)+inv[x&M]]
    if (r===s) {stabilize(r,a); return}
    lost++
    parent[r]=B*s+a
    for (let i=0;i<countCols;i++) if (table[r*countCols+i])
      link(B*s+mul[B*a+col[i]],letter[i],table[r*countCols+i])
    const st=stab.get(r)
    if (st) {
      for (const t of st.gens) stabilize(s,mul[B*mul[B*a+t]+inv[a]])
      stab.delete(r)
    }
  }
  function step(x,q) {
    const j=q*B+(x&M), k=(x>>9)*countCols+slots[j]
    let v=table[k]
    if (!v) return 0
    if (parent[v>>9]) v=table[k]=root(v)
    return adj(v,twist[j])
  }
  function scan(x,y,{path,backward,end}) {
    let i=0, last=path.length-1, z=y
    while (i<=last) {
      const a=path[i]
      const l=adj(z,a&M)
      z=step(l,a>>9)
      if (!z) {
        let t=adj(x,end)
        while (i<last) {
          const h=step(t,path[last]>>9)
          if (!h) return
          t=adj(h,backward[last--])
        }
        pair(l,a>>9,t)
        return
      }
      i++
    }
    eq(z,adj(x,end))
  }
  function settle() {
    while (edges.length || merges.length) {
      if (merges.length) {
        merge(merges.pop(),merges.pop())
        continue
      }
      const k=edges.pop(),r=Math.floor(k/countCols), i=k-r*countCols
      if (parent[r]) continue
      const q=letter[i],x=B*r+col[i],y=table[k]=root(table[k])
      const st=stab.get(r)
      if (st) for (const g of st.gens)
        link(B*r+mul[B*g+col[i]],q,y)
      for (const rule of sub[q]) scan(x,y,rule)
      scans++
    }
  }
  if (!isH && file && process.argv.includes('--resume')) restart()
  else {
  if (isH) {
    // Root subgroup <a,b,c,d,e,t> has known W-stabilizer containing <a,b,c,t>.
    for (const c of 'abct') stabilize(1,gen[c])
  } else {
    for (const c of 'abcst') stabilize(1,gen[c])
  }
  pair(B,0,B)
  pair(B,1,B)
  settle()
  }
  for (let r=first;r<=rows;r++) {
    if (!isH && file && r%50000===0 && r!==first) checkpoint(r)
    if (!isH && (r===25 || r===250 || r===2500 || r%10000===0))
      console.log('processed',r,'created',rows,'alive',rows-lost,'scans',scans)
    for (let i=0;i<countCols && !parent[r];i++) {
      if (table[countCols*r+i]) continue
      check(rows<cap,'row cap')
      pair(B*r+col[i],letter[i],B*(++rows))
      settle()
    }
  }
  let size=0,nonfree=0
  for (let r=1;r<=rows;r++) if (!parent[r]) {
    const st=stab.get(r)
    if (st) nonfree++
    size+=st?N/st.members.length:N
    for (let i=0;i<countCols;i++) {
      const x=B*r+col[i],q=letter[i],y=step(x,q)
      check(y!==0,'missing edge')
      const t=step(y,q), v=adj(x,sq[q])
      check(t===v || ((t>>9)===r && st && st.set[mul[B*(t&M)+inv[v&M]]]),'inverse')
    }
  }
  console.log(mode,'rows',rows,'lost',lost,'nonfree',nonfree,'index bound',size,'scans',scans)
  return size
}

if (process.argv.includes('--small')) {
  reject(()=>bottom(5),'five-letter cap')
  check(bottom(100000)===12096,'five-letter order')
  reject(()=>enumerate('H',2),'row cap')
  check(enumerate('H',5000)===17472,'small index')
}
if (process.argv.includes('--large')) {
  check(enumerate('T',1200000,1)===143127000,'large index')
}
