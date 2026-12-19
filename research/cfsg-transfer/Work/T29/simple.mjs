// Simplicity in the two column models. See Conway.md K6.
import assert from 'node:assert/strict'
import {conway} from './binary.mjs'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'

const raw=readFileSync(new URL('../../HighRank/balance/binary_ap.json',import.meta.url))
assert.equal(createHash('sha256').update(raw).digest('hex'),
             '3395c9742c53bc6ab499cdba113e311fab170d6b2ecd1eda8ad58b1b8bd8a424')

function span(A){
  const R=new Map()
  for(let v of A)while(v){
    const j=v&-v
    if(!R.has(j)){R.set(j,v);break}
    v^=R.get(j)
  }
  return [...R.values()]
}

function orbit({act,mul,G,id},x,n){
  const L=[{v:x,a:id}]
  const pos=new Map([[x,0]])
  for(const {v,a} of L)for(const g of G){
    const w=act(g,v)
    if(!pos.has(w)){
      assert(L.length<n)
      pos.set(w,L.length)
      L.push({v:w,a:mul(g,a)})
    }
  }
  assert.equal(L.length,n)
  return {L,pos}
}

function divisors(sizes,n){
  assert.equal(sizes[0],1)
  assert.equal(sizes.reduce((a,b)=>a+b,0),n)
  const d=[1]
  for(const s of sizes.slice(1))d.push(...d.map(j=>j+s))
  assert.deepEqual(d.filter(j=>!(n%j)),[1,n])
}
assert.throws(()=>divisors([1,2,3],6))

function primitive(i,K,x,n,edges,sizes){
  const {act,mul,inv,G}=K
  const {L,pos}=orbit(K,x,n)
  const rank=span(L.map(t=>t.v)).length
  assert.equal(rank,22)
  const parent=Int32Array.from(L,(_,i)=>i)
  function find(i){while(parent[i]!==i)i=parent[i]=parent[parent[i]];return i}
  for(const b of edges){
    const {v,a}=L[Math.floor(b/G.length)],g=G[b%G.length]
    const w=act(g,v),h=mul(inv(L[pos.get(w)].a),mul(g,a))
    assert.equal(act(h,x),x)
    for(let j=0;j<n;j++){
      const image=pos.get(act(h,L[j].v))
      assert(image!==undefined)
      const u=find(j),t=find(image)
      if(u!==t)parent[t]=u
    }
  }
  const counts=Array(n).fill(0)
  for(let j=0;j<n;j++)counts[find(j)]++
  const actual=counts.filter(Boolean).sort((a,b)=>a-b)
  assert.deepEqual(sizes,actual)
  divisors(actual,n)
  console.log(i,'spanning orbit',n,'rank',rank,'stabilizer subgroup orbits',...actual)
}

// Binary row equations on the 484 row-major entries of X.
function kernel(Q){
  const k=22*22
  const unit=Array.from({length:k},(_,j)=>1n<<BigInt(j))
  const d=new Map()
  for(const g of Q)for(let i=0;i<22;i++)for(let j=0;j<22;j++){
    let x=0n
    for(let s=0;s<22;s++){
      if(g[s]&(1<<j))x^=unit[22*i+s]
      if(g[i]&(1<<s))x^=unit[22*s+j]
    }
    while(x){
      const b=x&-x
      if(!d.has(b)){d.set(b,x);break}
      x^=d.get(b)
    }
  }
  const free=unit.filter(t=>!d.has(t))
  assert(free.length<=9)
  const coords=Array.from({length:k},(_,j)=>unit[j])
  for(let j=k-1;j>=0;j--){
    const y=d.get(unit[j])
    if(y){
      let v=0n
      for(let h=j+1;h<k;h++)if(y&unit[h])v^=coords[h]
      coords[j]=v
    }
  }
  return free.map(t=>Array.from({length:22},(_,i)=>{
    let x=0
    for(let j=0;j<22;j++)if(coords[22*i+j]&t)x|=1<<j
    return x
  }))
}

function central(i,K,label,x,n,d,m){
  const {act,mul,inv,row,G,id,eq,text,signed}=K
  const q=JSON.parse(raw)[label]
  const L=G.slice()
  for(const [a,b] of q.prog){
    assert(L[a]&&L[b])
    L.push(mul(L[a],L[b]))
  }
  const Q=q.Q.map(j=>L[j]),z=Q[0]
  let A=id
  while(A.length){
    const B=span(A.flatMap(v=>Q.map(g=>row(v,g)^v)))
    assert(B.length<A.length)
    A=B
  }
  const B=kernel(Q)
  assert.equal(B.length,d)
  const {L:P,pos}=orbit(K,x,n)
  const candidates=[]
  let involutions=0
  for(let w=1;w<1<<d;w++){
    const X=Array(22).fill(0)
    for(let j=0;j<d;j++)if(w&(1<<j))
      for(let r=0;r<22;r++)X[r]^=B[j][r]
    assert(X.some(Boolean))
    assert(Q.every(g=>eq(mul(g,X),mul(X,g))))
    if(eq(X,id)||!eq(mul(X,X),id))continue
    involutions++
    if(P.every(({v})=>pos.has(act(X,v))))candidates.push(X)
  }
  assert.equal(involutions,m)
  assert.deepEqual(candidates,[z])
  const conj=(a,b)=>mul(inv(b),mul(a,b))
  if(i===16){
    const u=text(signed(G),'bab'),v=mul(conj(G[0],u),z)
    assert(eq(conj(G[0],mul(u,mul(v,v))),z))
  }else{
    const [j,s,t]=q.proof
    assert.equal(j,4)
    assert(eq(L[t],inv(L[s])))
    const v=mul(conj(z,L[s]),L[j])
    assert(eq(conj(z,mul(L[s],mul(v,mul(v,v)))),G[4]))
  }
  console.log(i,'kernel dimension',d,'involutions',m,'preserving orbit',n,candidates.length,
              'conjugate to',i===16?'a':'e')
}
const c2=conway(16),c3=conway(17)
primitive(16,c2,40,2300,[16,20,106,108],[1,891,1408])
primitive(17,c3,1,11178,[438,1022,1168,1241,1387],[1,352,1100,4125,5600])
central(16,c2,'Co2',40,2300,4,7)
central(17,c3,'Co3',1,11178,9,63)
