// Row 8, with the exact row 4 subgroup. See JankoFour.md.
// The degree 112 lower comparison is checked separately by j4/verify.mjs.
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
function data(n,digest){
 const raw=readFileSync(new URL('../../'+n,import.meta.url))
 assert.equal(createHash('sha256').update(raw).digest('hex'),digest)
 return JSON.parse(raw)
}
const W=data('Shared/catalogue_data/words.json','49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198').rows
const row=W[8],names='aAbBcC'
assert.deepEqual(row.words.filter(w=>w.every(j=>j<4)),W[4].words)
const [a,b]=data('B5/eights.json','5d3a69d9b29b60a8b900ad3c90763c12c2dfe394e6e8b826e1a1178e5a1ce75a').M24.perms
const id=Array.from(a,(_,i)=>i)
const mul=(x,y)=>y.map(i=>x[i])
function inv(x){
 let v=[]
 for(let i=0;i<24;i++)v[x[i]]=i
 return v
}
for(const g of [a,b]){
 assert.equal(g.length,24)
 assert.deepEqual(mul(g,inv(g)),id)
 assert.deepEqual(mul(inv(g),g),id)
}
const letters={a,b,A:inv(a),B:inv(b)}
const val=w=>Array.from(w,x=>letters[x]).reduce(mul,id)
const str=x=>x.map(v=>v.toString(24)).join('')
const rels=row.words.map(w=>w.map(i=>names[i]).join(''))

for(let w of rels)if(!/[cC]/.test(w))assert.deepEqual(val(w),id)
assert.deepEqual(rels.filter(w=>/[cC]/.test(w)).slice(2),['cc','CAca','CBABABAbAbABABcbabaBaBababab'])
const central='babaBaBababab'
const negative=w=>[...w].reverse().map(c=>names[names.indexOf(c)^1]).join('')
assert.equal(rels.at(-1),'C'+negative(central)+'c'+central)
const cgen=val(central)

function first(g){
 for(let i=0;i<24;i++)if(g[i]!==i)return i
 return 24
}
function chain(gens=[]){
 const base=Array.from(id,i=>({gen:[],orbit:[i],rep:[],back:[]}))
 for(let i of id)base[i].rep[i]=base[i].back[i]=id
 function sift(g,i=0){
   for(;i<24;i++)if(g[i]!==i){
     const p=base[i].back[g[i]]
     if(!p)return g
     g=mul(p,g)
   }
   return id
 }
 function add(g){
   g=sift(g)
   if(g===id)return false
   outer:for(;;){
     const k=first(g)
     assert(k<24)
     for(let i=0;i<=k;i++){
       const d=base[i]
       d.gen.push(g)
       for(let j of d.orbit)for(let u of d.gen)if(!d.rep[u[j]]){
         const r=mul(u,d.rep[j])
         d.rep[u[j]]=r
         d.back[u[j]]=inv(r)
         d.orbit.push(u[j])
       }
     }
     for(let i=23;i>=0;i--){
       const d=base[i]
       for(let j of d.orbit)for(let u of d.gen){
         g=sift(mul(d.back[u[j]],mul(u,d.rep[j])),i+1)
         if(g!==id)continue outer
       }
     }
     return true
   }
 }
 const size=()=>base.reduce((n,d)=>n*d.orbit.length,1)
 for(let g of gens)add(g)
 return {base,size,add,sift}
}
assert.equal(chain([a,b]).size(),244823040)

const V=[id],vs=new Set([str(id)])
for(let v of V)for(let g of [a,cgen]){
 const y=mul(v,g),k=str(y)
 if(!vs.has(k)){vs.add(k);V.push(y);assert(V.length<=64512)}
}
assert.equal(V.length,64512)
// Initial trio, with points numbered by digits in base 24.
const mask=s=>Array.from(s,c=>1<<parseInt(c,24)).reduce((x,y)=>x|y,0)
const P=['1278cfil','359abdjm','046eghkn'].map(mask)
assert.equal(P[0]|P[1]|P[2],16777215)
assert.equal(P[0]+P[1]+P[2],16777215)
function perm(q,g){
 let r=0
 for(let v=q;v;v&=v-1)r|=1<<g[31-Math.clz32(v&-v)]
 return r
}
const key=(p,q,r)=>Math.min(p,q,r)*16777216+Math.max(p,q,r)
const act=(T,g)=>key(perm(T[0],g),perm(T[1],g),perm(T[2],g))
const T=[P],rep=[id],labels=new Map([[key(...P),0]])
for(let g of [a,cgen])assert.equal(act(P,g),key(...P))
for(let i=0;i<T.length;i++)for(let g of [a,b]){
 const j=act(T[i],g)
 if(!labels.has(j)){
   assert(T.length<3795)
   labels.set(j,T.length)
   rep.push(mul(g,rep[i]))
   T.push(T[i].map(q=>perm(q,g)))
 }
}
assert.equal(T.length,3795)
const image=(g,j)=>labels.get(act(T[j],g))
function factor(w){
 let p=id,L=[]
 for(let c of w){
  if(c==='c'||c==='C')L.push(image(p,0))
  else p=mul(p,letters[c])
 }
 return [L,inv(p)]
}
const R=[factor(rels[7]),factor(rels[6])]
assert.deepEqual(R[0],[[60,77,47],id])
assert.deepEqual(R[1][0],[0,2250,0,547])
assert.equal(str(R[1][1]),'418d0bgf29a5c3n76kijhlme')
const Z=factor(('b'+'Ab'+'AB'.repeat(4)+'c'+'ba'.repeat(4)+'Ba').repeat(3))

assert.deepEqual(Z,[[162,142,126],id])
const orbitIdx=new Uint16Array(3795),oro=[]
for(let i=0;i<T.length;i++)if(!orbitIdx[i]){
 let I=new Set([i]);oro.push([...I])
 for(let j of I){
  orbitIdx[j]=oro.length
  for(let g of [a,cgen])I.add(image(g,j))
 }
 oro[oro.length-1]=[...I].sort((a,b)=>a-b)
}
const dist=(i,j)=>oro[orbitIdx[image(inv(rep[i]),j)]-1][0]
assert.deepEqual(oro.map(o=>[o[0],o.length]),[[0,1],[1,1008],[4,2688],[7,56],[15,42]])
console.log('U',244823040,'V',V.length,'trio orbit lengths',oro.map(o=>o.length).join(' '))

const tabs={}
for(let [L,w] of R){
 const p=inv(rep[L[0]]),W=L.map(i=>image(p,i)),u=mul(p,mul(w,inv(p)))
 assert.equal(dist(0,W[1]),L.length===3?15:1)
 for(let v of V){
   const j=image(v,W[1]),k=image(v,W.at(-1))
   if(!tabs[j])tabs[j]=[k,mul(v,mul(u,inv(v)))]
 }
}
function tri(i,j){
 const [k,r]=tabs[image(inv(rep[i]),j)],p=rep[i]
 return [image(p,k),mul(p,mul(r,inv(p)))]
}

function fan(i,j){
 assert.equal(dist(i,j),15)
 const [k,h]=tri(i,j)
 assert.deepEqual(h,id)
 return k
}
function checkFour(i,j,k,h){
 assert.equal(dist(i,j),1)
 assert.deepEqual(mul(h,h),id)
 for(let x of [i,j,k])assert.equal(image(h,x),x)
}
// Deduce t_7 t_0 t_7=t_0.
assert.equal(fan(15,481),0)
const [l0,h0]=tri(7,15),[l1,h1]=tri(7,481)
checkFour(7,15,l0,h0)
checkFour(7,481,l1,h1)
assert.deepEqual([l0,image(h0,l1)],[3401,1033])
assert.deepEqual(mul(h0,h1),id)
assert.equal(fan(3401,1033),0)
const four=[]
for(let j of oro[3])four.push([j,0,j,id])
for(let j of oro[1]){
 let [k,h]=tabs[j],[l,g]=tri(j,0)
 checkFour(0,j,k,h)
 checkFour(j,0,l,g)
 four.push([j,0,k,h],[j,l,j,g])
}
for(let j of oro[4])fan(0,j)
assert.equal(four.length,2072)
assert.throws(()=>fan(0,1))
assert.notEqual(act(P,val('BabaBaBababab')),key(...P))

// A sextet has 15 trios. Its fan relations are reduced in F_2^15.
const sext=(i,j)=>T[i].flatMap(x=>T[j].map(y=>x&y).filter(Boolean)).sort((a,b)=>a-b)
function trios(s){
 const out=[]
 assert.equal(s.length,6)
 assert.equal(s.reduce((x,y)=>x^y,0),16777215)
 assert(s.every(x=>x.toString(2).split('1').length===5))
 for(let i=1;i<6;i++){
  const rem=s.filter((x,k)=>k>0&&k!==i)
  for(let j=1;j<4;j++){
    const p=s[0]|s[i],q=rem[0]|rem[j],r=16777215^p^q
    const t=labels.get(key(p,q,r))
    assert(t!==undefined)
    out.push(t)
  }
 }
 assert.equal(new Set(out).size,15)
 return out.sort((a,b)=>a-b)
}
function quotient(A){
 const basis=new Array(15).fill(0)
 function reduce(x,adjoin=false){
   for(let i=14;i>=0;i--)if(x&(1<<i)){
    if(!basis[i]){if(adjoin){basis[i]=x;break}continue}
    x^=basis[i]
   }
   return x
 }
 const vec=x=>{let k=A.indexOf(x);assert(k>=0);return 1<<k}
 const sum=w=>w.reduce((z,i)=>z^vec(i),0)
 for(let i of A)for(let j of A)if(i<j){
   const d=dist(i,j)
   assert(d===7||d===15)
   if(d===15)reduce(sum([i,j,tri(i,j)[0]]),true)
 }
 assert.equal(basis.filter(x=>!x).length,5)
 return w=>reduce(sum(w))
}
const sx=(s,g)=>s.map(x=>perm(x,g)).sort((a,b)=>a-b)
const s0=sext(0,7),S=[s0],M=new Map([[s0.join(),0]]),Zwords=[[0,7,1664]]
const zero=g=>str(g)===str(id)
const onS=(g,i)=>M.get(sx(S[i],g).join())
for(let i=0;i<S.length;i++)for(let g of [a,b]){
 const s=sx(S[i],g)
 if(!M.has(s.join())){
    assert(S.length<1771)
    M.set(s.join(),S.length);S.push(s)
    Zwords.push(Zwords[i].map(j=>image(g,j)))
 }
}
assert.equal(S.length,1771)
const Q=S.map(s=>quotient(trios(s)))
function validate(i,w){
 assert(i!==undefined)
 const q=Q[i]
 assert(q(w)!==0 && q(w)===q(Zwords[i]))
}
for(let i=0;i<S.length;i++)for(let g of [a,b]){
 validate(onS(g,i),Zwords[i].map(j=>image(g,j)))
}
validate(M.get(sext(162,142).join()),Z[0])
assert.throws(()=>validate(0,[0,7,7]))

// A direct line equation. Bring a list of letters from trios
// sharing a block with trio 0 into increasing block order.
const ord=i=>i===0?0:1+T[0].findIndex(u=>T[i].includes(u))
function collect(w){
 let g=id,iter=0
 for(;;){
  assert(w.every(i=>i===0||ord(i)>0))
  let flag=false
  for(let k=0;k<w.length-1;k++){
    let i=w[k],j=w[k+1],d=dist(i,j)
    let a=ord(i),b=ord(j)
    if(a<b)continue
    flag=true;assert(++iter<100)
    if(i===j)w.splice(k,2)
    else if(a===b)w.splice(k,2,fan(i,j))
    else if(d===7||d===15)w.splice(k,2,j,i)
    else{
      const [l,h]=tri(i,j)
      checkFour(i,j,l,h)
      w.splice(k,2,l,i)
      for(let q=k+2;q<w.length;q++)w[q]=image(h,w[q])
      g=mul(h,g)
    }
    break
  }
  if(!flag)break
 }
 assert(zero(g))
 return w
}
const i1=M.get(sext(0,8).join()),i2=M.get(sext(0,460).join())
const L=[0,319,583,712],Rhs=[0,284,920,29]
validate(0,L)
validate(i1,Rhs)
const result=collect(L.concat(Rhs))
assert.deepEqual(result,[103,660,450])
validate(i2,result)
const lines=[],seen=new Set(),adj=S.map(()=>new Map())
function addLine(w){
 const t=w.sort((a,b)=>a-b)
 if(!seen.has(t.join())){
   assert(lines.length<26565)
   seen.add(t.join());lines.push(t)
   for(let i of t)for(let j of t)if(i!==j){
     const k=t[0]+t[1]+t[2]-i-j
     assert(!adj[i].has(j))
     adj[i].set(j,k)
   }
 }
}
addLine([0,i1,i2])
for(let t of lines)for(let g of [a,b])addLine(t.map(i=>onS(g,i)))
assert.equal(lines.length,26565)
assert(adj.every(d=>d.size===90))
console.log('sextets',S.length,'line',0,i1,i2,'orbit',lines.length,'neighbors',adj[0].size)

// Ordered products equal by insertion of the same middle letter twice.
// Propagate equality of conjugates on the remaining vertices.
const good=new Set([0]),counts=new Map()
for(let i=1;i<S.length;i++){
 const states=[[0,i]],reached=new Set([i])
 for(let [j,k] of states)for(let [m,u] of adj[j])if(adj[k].has(m)){
    const v=adj[k].get(m),code=S.length*u+v
    if(!reached.has(code)){
      assert(states.length<90)
      reached.add(code);states.push([u,v])
    }
 }
 let finish=reached.has(i*S.length)
 if(finish)good.add(i)
 const key=states.length+'-'+Number(finish)
 counts.set(key,(counts.get(key)??0)+1)
}
assert.deepEqual([...counts].sort(),[['20-1',240],['4-0',1440],['90-1',90]])
const other=new Set([S.findIndex((_,i)=>!good.has(i))])
for(let j of other)for(let [m,k] of adj[j])if(good.has(m))other.add(k)
assert.equal(other.size,1440)
assert([...other].every(i=>!good.has(i)))
const witness=lines.find(t=>t.every(i=>other.has(i)))
assert(witness)
console.log('known centralizers',good.size,'same conjugate',other.size,'triple',witness.join(' '))

// Rank of line relations over F2, using greatest index pivots.
const piv=[]
for(let l of lines){
 let x=l.reduce((m,j)=>m^1n<<BigInt(j),0n)
 while(x){
   let i=x.toString(2).length-1
   if(piv[i])x^=piv[i]
   else {piv[i]=x;break}
 }
}
assert.equal(piv.filter(Boolean).length,1760)
console.log('line rank',1760,'dimension',11)

// One conjugation of a translation suffices for normal generation.
const w0=[403,844,879],i0=M.get(sext(403,844).join())
validate(i0,w0)
let tail=id,out=[]
for(let j of w0){
 let k=j,v=id
 if(dist(0,j)===1){
   ;[k,v]=tri(0,j)
   checkFour(0,j,k,v)
 }else assert([7,15].includes(dist(0,j)))
 out.push(image(tail,k))
 tail=mul(tail,v)
}
assert.deepEqual(out,[1972,844,1073])
validate(i0,out)
assert.equal(str(tail),'412503h78a9dcbnfk6imglje')
assert(!zero(tail))
const normal=chain(),conj=[tail]
for(let v of conj){
 normal.add(v)
 if(normal.size()===244823040)break
 assert(conj.length<65)
 for(let u of [a,b])conj.push(mul(u,mul(v,inv(u))))
}
assert.equal(normal.size(),244823040)
console.log('translation index',i0,'tail',str(tail),'normal generation after',(conj.length+1)/2,'terms')

// Linear action from the independently verified affine model.
const raw=data('HighRank/quasithin/j4/certificate.json','4731b5b51d39da3f175d8e654e715e132d725e5f2741f51e8508b8719b03074d')
const C=raw.g.map(s=>Array.from({length:12},(_,i)=>parseInt(s.slice(33-3*i,36-3*i),16)))
assert(C.slice(0,2).every(x=>x[11]===2048&&x.slice(0,11).every(y=>y<2048)))
assert.deepEqual(C[2],Array.from({length:12},(_,i)=>i?1<<i:2049))
function actCol(A,x){
 let w=0
 for(let i=0;i<11;i++)if((A[i]&x).toString(2).split('1').length%2===0)w|=1<<i
 return w
}
const sizes=[],used=new Set()
for(let j=1;j<2048;j++)if(!used.has(j)){
 let O=new Set([j])
 for(let v of O)for(let g of C.slice(0,2))O.add(actCol(g,v))
 for(let v of O)used.add(v)
 sizes.push(O.size)
}
assert.deepEqual(sizes,[1771,276])
const div=[]
for(let i=0;i<=2;i++)for(let j=0;j<=1;j++)for(let k=0;k<=1;k++)for(let l=0;l<=1;l++){
 let d=11**i*29**j*31**k*37**l
 if(d%43===1)div.push(d)
}
assert.deepEqual(div,[1])
assert.equal(11**2*29*31*37*43,173067389)
console.log('linear orbits',sizes.join(' '),'possible Sylow 43 counts',div.join())

// The first 160 mixed scans suffice, including all 56 commutations.
const shortlist=four.slice(0,160)
function tc(cap){
 const n=T.length,S=[null],G=[null],E=[null],scans=[],newslots=[],pairs=[]
 const X=i=>[i,id],rows=[]
 let nscan=0,nlink=0,nadd=0,nstep=0
 function fresh(){
   let r=E.length
   assert(r<=cap,'row cap')
   E.push(new Array(n));G.push([]);S.push(chain());rows.push(r)
   return X(r)
 }
 function by(x,g){
   return g===id?x:[x[0],x[1]===id?g:mul(x[1],g)]
 }
 function relate(r,i,y){
   if(E[r][i]){pairs.push(y,E[r][i]);return false}
   E[r][i]=y;newslots.push(r,i);nlink++
   return true
 }
 function slot(x,i,y){
   const [r,g]=x
   return relate(r,image(g,i),by(y,inv(g)))
 }
 function link(x,i,y){
   if(slot(x,i,y))scans.push(x,i,y)
   if(slot(y,i,x))scans.push(y,i,x)
 }
 function prop(r,i,s,v){
   relate(r,image(s,i),by(E[r][i],v))
 }
 function stabilize(r,g){
   if(!S[r].add(g))return
   nadd++
   const h=inv(g)
   G[r].push([g,h])
   for(let i=0;i<n;i++)if(E[r][i])prop(r,i,g,h)
 }
 function match(x,y){
   assert.equal(x[0],y[0],'unexpected row coincidence')
   stabilize(x[0],mul(y[1],inv(x[1])))
 }
 function step(x,i){
   nstep++
   const [r,g]=x,y=E[r][image(g,i)]
   return y&&by(y,g)
 }
 function scan(x,i,y){
   nscan++
   // Move index i to 0 by multiplying both cosets by rep[i].
   const p=rep[i]
   x=by(x,p);y=by(y,p)

   const [r,g]=x,[s,h]=y
   for(let j of oro[4]){
     const k=tabs[j][0],u=E[s][image(h,j)],v=E[r][image(g,k)]
     if(u&&v)continue
     if(u)link(x,k,by(u,h))
     else if(v)link(y,j,by(v,g))
   }
   for(let [j,l,k,u] of shortlist){
     const a=E[s][image(h,j)],b=E[r][image(g,k)]
     if(a){
        const c=E[a[0]][image(a[1],image(h,l))]
        if(c&&b)continue
        const z=by(x,u),p=by(a,h)
        if(b)link(p,l,by(b,z[1]))
        else if(c)link(z,k,by(c,p[1]))
     }else if(b){
        const z=by(x,u),p=by(b,z[1])
        const c=step(p,l)
        if(c)link(y,j,c)
     }
   }
 }
 function drain(){
   while(pairs.length||newslots.length||scans.length){
     if(pairs.length){
       const y=pairs.pop(),x=pairs.pop()
       match(x,y);continue
     }
     if(newslots.length){
       const i=newslots.pop(),r=newslots.pop()
       for(let [s,v] of G[r])prop(r,i,s,v)
       continue
     }
     const y=scans.pop(),i=scans.pop(),x=scans.pop()
     scan(x,i,y)
   }
 }
 let x=fresh()
 stabilize(1,a);stabilize(1,b)
 link(x,0,fresh())
 drain()
 let y=step(x,0)
 link(y,7,step(x,1664));drain()
 for(let r of rows)for(let i=0;i<n;i++){
   if(E[r][i])continue
   link(X(r),i,fresh());drain()
 }
 const index=rows.map(i=>244823040/S[i].size())
 const total=index.reduce((x,y)=>x+y,0)
 console.log('row indices',index.join(' '))
 console.log('rows',rows.length,'add',nadd,'links',nlink,'scan',nscan,'step',nstep,'total',total)
 assert.deepEqual(index,[1,3795,318780,5100480,1912680,81607680,15301440,40803840,1275120,7650720,478170,12241152,2550240,2550240,212520,967680,53130,11385,26565,1771])
 assert.deepEqual([rows.length,nadd,nlink,nscan,nstep,total],[20,64,75900,6378,91677,173067389])
 for(let r of rows)assert.equal(E[r].filter(Boolean).length,n)
}
assert.throws(()=>tc(2),/row cap/)
tc(20)
console.log('rejected changed centralizer sign, wrong pair orbit, repeated trio, row cap')
