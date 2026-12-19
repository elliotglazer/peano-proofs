const assert=require('node:assert/strict')
const {readFileSync}=require('node:fs')
const s0=readFileSync(process.argv[2]+'/B6/half-data.json','utf8').replaceAll('\r','')
assert.equal(require('node:crypto').createHash('sha256').update(s0).digest('hex'),
  '2d32474f65c8df3663b4d2866001be7f04206c1e12e3e800ac0561ae272c964b')
const {roots}=JSON.parse(s0).F4
const I=Array.from({length:26},(_,j)=>1<<j),key=x=>x.join(',')
function mul(...f){
  return f.reduce((A,B)=>A.map(r=>{
    let v=0
    for(let a=r;a;a&=a-1)v^=B[31-Math.clz32(a&-a)]
    return v
  }))
}
const same=(x,y)=>x.every((v,i)=>v===y[i])
const comm=(x,y)=>same(mul(x,y),mul(y,x))
function letter(i,d) {
  const t=roots.find(([e,j])=>e===d&&i===j),A=I.map(()=>0)
  for(const b of t.slice(2))for(const [h,k,c] of b)A[h]^=(c&1)<<k
  assert(same(mul(A,A),I));return A
}
const x=[0,1,2,3].map(i=>letter(i,1)),w=x.map((g,i)=>mul(g,letter(i,-1),g))
const s=mul(x[0],x[3]),r=mul(x[1],x[2],w[2],x[1],w[2])
const S=mul(w[0],w[3]),R=mul(w[1],w[2],w[1],w[2])
const u=[]
let h=I,k=I
for(let i=0;i<8;i++){
  u.push(mul(h,i%2?r:s,k))
  const d=i%2?R:S
  h=mul(h,d); k=mul(d,k)
}
const z=mul(u[3],u[3])
const T=[I],bit=[0]
u.forEach((m,i)=>{
  const n=T.length
  for(let j=0;j<n*(i%2?3:1);j++){
    T.push(mul(T[j],m));bit.push(bit[j]^(i%2))
  }
})
const ids=new Map(T.map((m,i)=>[key(m),i]))
const idx=m=>ids.get(key(m))
assert.equal(ids.size,4096)
const range=n=>Array.from({length:n},(_,i)=>i)
const el=range(4096), inv=el.filter(i=>i&&same(mul(T[i],T[i]),I))
const c3=mul(s,S)
const pow4=x=>mul(x,x,x)
const square=i=>idx(mul(T[i],T[i]))
const c5=mul(s,r,R,r,s)
function order(x,n){
  let y=x
  for(let i=1;i<n;i++){assert(!same(y,I));y=mul(y,x)}
  assert(same(y,I))
}
order(c5,5);order(c3,3);order(R,2);order(S,2)
u.forEach((a,i)=>order(a,i%2?4:2))
assert.equal(idx(z),32)
for(const i of el)for(let j=0;j<8;j++)
  assert.equal(bit[idx(mul(T[i],u[j]))],bit[i]^(j%2))
assert.deepEqual(el.filter(i=>idx(mul(h,T[i],k))!==undefined),[0])
assert.deepEqual(el.filter(i=>u.every(m=>comm(m,T[i]))),[0,32])
function coset(g,d) {
  const reps=[I]
  for(let j=1;j<d;j++)reps.push(mul(g,reps[j-1]))
  function act(y,b) {
    return reps.map(t=>{
      const col=mul(y,t),dest=[]
      for(let i=0;i<d;i++){
        const v=idx(mul(reps[(d-i)%d],col))
        if(v!==undefined){assert.equal(bit[v],b);dest.push(i)}
      }
      assert.equal(dest.length,1);return dest[0]
    })
  }
  const q=d===5?R:S
  const actions=[...u,q].map((m,j)=>act(m,j%2))
  assert(u.every(m=>idx(m)!==undefined))
  assert.equal(bit[idx(r)],1)
  assert.equal(bit[idx(s)],0)
  const tr=act(g,0)
  assert.deepEqual(tr,range(d).map(i=>(i+1)%d))
  assert.deepEqual(act(I,0),range(d))
  assert(actions.every(v=>v.every((a,i)=>a===(v[0]+(d+v[1]-v[0])*i)%d)))
  let full=el.filter(i=>reps.every((t,j)=>idx(mul(reps[(d-j)%d],T[i],t))!==undefined))
  assert.equal(full.length,4096/(d-1))
  let even=full.filter(i=>!bit[i])
  assert.equal(even.length,full.length/2)
  assert(even.some(i=>!comm(T[i],g)))
  return [full,even]
}
const [P,P0]=coset(c5,5),[K,K0]=coset(c3,3)
console.log('kernels',P.length,P0.length,K.length,K0.length)
function generators(A){
  const G=[],X=[0],seen=new Set(X)
  for(const t of A)if(!seen.has(t)){
    G.push(T[t])
    for(const i of X)for(const a of G){
      const j=idx(mul(T[i],a))
      if(!seen.has(j)){seen.add(j);X.push(j)}
    }
  }
  assert.equal(X.length,A.length);return G
}
const even=el.filter(i=>!bit[i])
const generatorsEven=generators(even)
assert.deepEqual(even.filter(i=>generatorsEven.every(m=>comm(m,T[i]))),[0,32])
function center(A) {
  const pg=generators(A)
  return A.filter(i=>pg.every(m=>{
    const y=mul(m,T[i]),w=mul(T[i],m)
    return same(y,w)||same(y,mul(z,w))
  }))
}
assert([...u,R].every(a=>comm(z,a)))
const E=center(P)
assert.equal(E.length,32)
assert.deepEqual(center(P0),E)
assert(E.every(i=>!square(i)&&E.every(j=>comm(T[i],T[j]))))
const F=P.filter(i=>E.every(j=>comm(T[i],T[j])))
assert.equal(F.length,64)
assert.deepEqual(F.filter(i=>!square(i)),E)
assert.deepEqual(F.filter(i=>!bit[i]),E)
assert.deepEqual(P0.filter(i=>comm(T[i],c5)),[0,32])
const invol=A=>A.filter(i=>!square(i))
const lift=new Set(invol(P0).map(i=>Math.min(...E.map(j=>idx(mul(T[i],T[j]))))))
assert.equal(lift.size,6)
console.log('E F nonzero-lifts',E.length,F.length,lift.size-1)
function orbit(root,letters) {
  const seen=new Set([root])
  for(const i of seen)for(const a of letters){
    const j=idx(mul(a,T[i],pow4(a)))
    if(j!==undefined)seen.add(j)
  }
  return seen
}
const gens=[...u,R,S],large=orbit(64,gens),small=orbit(32,gens)
assert(comm(T[64],c3))
assert.equal(large.size,116)
assert.equal(small.size,27)
assert(inv.length===143&&inv.every(i=>!bit[i]&&large.has(i)!==small.has(i)))
const sq=new Set(even.map(square).filter(i=>small.has(i))),back=orbit(32,[...u,S])
assert(sq.size===3&&[...sq].every(i=>back.has(i)))
assert(bit[16]&&square(16)===32)
console.log('fusion',large.size,small.size,'even squares',[...sq].sort((a,b)=>a-b).join(' '))
assert.throws(()=>assert.deepEqual(orbit(32,u),back),assert.AssertionError)
assert.throws(()=>assert.equal(square(17),32),assert.AssertionError)
