// Bounded arithmetic checks for the binary hexagon, 18 December 2026.
// Node.js only.  Bit matrices are stored as lists of columns, left actions.
import assert from 'node:assert/strict'
const range=n=>Array.from({length:n},(_,i)=>i)
const id=n=>range(n).map(i=>1<<i)
const map=(A,x)=>{let y=0;for(let i=0;x;i++,x>>>=1)if(x&1)y^=A[i];return y}
const dot=(x,y)=>{let z=x&y;return (z^(z>>1)^(z>>2))&1}
const cross=(x,y)=>{let z=0;for(let i=0;i<3;i++){
  let j=(i+1)%3,k=(i+2)%3
  z|=((((x>>j)&(y>>k))^((x>>k)&(y>>j)))&1)<<i
}return z}
const mulZ=(x,y)=>{
  let a=x&1,b=x>>7,u=x>>1&7,v=x>>4&7
  let c=y&1,d=y>>7,w=y>>1&7,z=y>>4&7
  return (a*c^dot(u,z))|((a*w^d*u^cross(v,z))<<1)|
    ((c*v^b*z^cross(u,w))<<4)|((b*d^dot(v,w))<<7)
}
const rank=(V)=>{let p=[],r=0;for(let x of V)while(x){
  const i=31-Math.clz32(x)
  if(!p[i]){p[i]=x;r++;break}
  x^=p[i]
}return r}
const I=id(8), one=129
// Coordinates (left idempotent, c, a, dbar, cbar, abar, d, right idempotent).
const A=[1^4,2^64,4,8^16,16,32^4^one,64,128^4]
const B=[1,2,4^2,8,16^32,32,64,128]
const flip=[128,16,32,64,2,4,8,1]
const mul=(a,b)=>b.map(x=>map(a,x))
const conj=(s,a)=>mul(s,mul(a,s))
const negA=conj(flip,A),negB=conj(flip,B)
const s=conj(A,negA),r=conj(B,negB),C=conj(r,A),D=conj(s,C),E=conj(s,B),L=conj(r,E)
for(const M of [A,B,negA,negB]){
  assert.deepEqual(mul(M,M),I)
  for(let x of I)for(let y of I)assert.equal(mulZ(map(M,x),map(M,y)),map(M,mulZ(x,y)))
  assert.equal(map(M,one),one)
  for(let x of I)assert.equal((map(M,x)^(map(M,x)>>7))&1,(x^(x>>7))&1)
}
const key=a=>String.fromCharCode(...a)
const addKey=(a,b)=>a.map((x,i)=>x^b[i])
const ord=(a,op=mul,o=I)=>{let x=a,j=1;while(key(x)!==key(o)){x=op(x,a);j++;assert(j<=100)}return j}
const close=(gens,o=I,op=mul,limit=12096)=>{
  let V=[o],d=new Map([[key(o),0]])
  for(let i=0;i<V.length;i++)for(const a of gens){
    const x=op(V[i],a),k=key(x)
    if(!d.has(k)){d.set(k,V.length);V.push(x);assert(V.length<=limit)}
  }
  return V
}
const hex=[A,B,negA,negB]
const G=close(hex)
assert.equal(G.length,12096)
const all=new Map(G.map((x,i)=>[key(x),i])),idx=x=>all.get(key(x))
const sign=[0];for(let i=0;i<G.length;i++)for(let j=0;j<4;j++){
  let b=idx(mul(G[i],hex[j])),e=sign[i]^([1,0,1,0][j])
  if(sign[b]===undefined)sign[b]=e
  assert.equal(sign[b],e)
}
const inner=G.filter(x=>sign[idx(x)]===0)
assert.equal(inner.length,6048)
const qmat=M=>M.slice(1,7).map(x=>(x>>1)&63)
const six=G.map(qmat)
assert.equal(new Set(six.map(key)).size,G.length)
console.log('Zorn automorphisms / parity kernel / faithful quotient',G.length,inner.length,six.length)
const U=close([A,B,C,D,E,L])
const W=close([s,r])
assert.equal(U.length,64);assert.equal(W.length,12)
const Syl=U.map(idx)
const cells=[]
for(let w of W){
  let S=new Set()
  for(let x of U)for(let y of U)S.add(idx(mul(x,mul(w,y))))
  cells.push(S)
}
assert.equal(new Set(cells.flatMap(S=>[...S])).size,12096)
assert.deepEqual(cells.map(S=>S.size/64),[1,2,2,4,4,8,8,16,16,32,32,64])
const longest=W[11],Um=new Set(U.map(u=>idx(conj(longest,u))))
assert.equal(ord(longest),2)
assert.equal(Syl.filter(g=>Um.has(g)).length,1)
for(const [gen,w] of [[A,s],[B,r]]){
  assert.equal(close([gen,w]).length,6)
  for(let i=0;i<12;i++){
    let j=W.findIndex(z=>key(z)===key(mul(W[i],w)))
    for(let g of cells[i])assert(cells[i].has(idx(mul(G[g],w)))||cells[j].has(idx(mul(G[g],w))))
    if(cells[j].size>cells[i].size){
      let iw=W.find(z=>idx(mul(W[i],z))===0)
      assert(Syl.includes(idx(mul(mul(W[i],gen),iw))))
      assert(Um.has(idx(mul(mul(W[i],conj(w,gen)),iw))))
    }
  }
}
for(let first=0;first<2;first++){
  let reps=[I],m=I
  for(let j=0;j<6;j++){
    let x=(first+j)%2?B:A,w=(first+j)%2?r:s
    reps=reps.flatMap(y=>[mul(y,w),mul(mul(y,x),w)])
    m=mul(m,w)
    let test=new Set(reps.flatMap(y=>U.map(u=>idx(mul(y,u)))))
    assert.deepEqual(test,cells[W.findIndex(h=>key(h)===key(m))])
    assert.equal(test.size,64*reps.length)
  }
}
console.log('Positive / Weyl / right coset counts',U.length,W.length,cells.map(S=>S.size/64).join(','))
const wedgePairs=[]
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)wedgePairs.push([i,j])
const wedge=(x,y)=>wedgePairs.reduce((v,[i,j],k)=>v|(((((x>>i)&(y>>j))^((x>>j)&(y>>i)))&1)<<k),0)
const omega=wedge(1,8)^wedge(2,16)^wedge(4,32)
const contract=z=>[wedge(1,8),wedge(2,16),wedge(4,32)].filter(v=>v&z).length%2
const rem=wedge(4,32)
const basis14=id(15).filter(v=>v!==rem).map(v=>contract(v)?v^rem:v)
assert.equal(wedge(4,32),1<<wedgePairs.findIndex(([i,j])=>i===2&&j===5))

const rep14=M=>{
  let a=wedgePairs.map(([i,j])=>wedge(M[i],M[j]))
  assert.equal(map(a,omega),omega)
  return basis14.map(x=>{
    let z=map(a,x)
    assert.equal(contract(z),0)
    return (z&(rem-1))|((z>>(1))&-rem)
  })
}
const gensD=[]
let subD=[I]
for(let g of inner)if(!subD.some(x=>key(x)===key(g))){
  gensD.push(g);subD=close(gensD)
}
assert.equal(subD.length,6048)
const p2=U.filter(x=>sign[idx(x)]===0)
function simpleTest(n,representation){
  let p=p2.map(representation),gens=gensD.map(representation),fixed=[]
  for(let x=1;x<1<<n;x++)if(p.every(a=>map(a,x)===x))fixed.push(x)
  assert.equal(fixed.length,1)
  console.log('Inner Sylow fixed vectors, dimension',n,fixed.join(','))
  for(let x of fixed){
    let v=[x]
    for(let i=0;i<v.length;i++)for(let a of gens){
      let y=map(a,v[i]);if(rank(v.concat(y))>v.length)v.push(y)
    }
    assert.equal(v.length,n)
  }
  // absolute endomorphisms are matrices commuting with every generator.
  let pivot=[],nullity=n*n
  for(let a of gens)for(let j=0;j<n;j++)for(let i=0;i<n;i++){
    let row=0n
    for(let h=0;h<n;h++){
      if(a[j]>>h&1)row^=1n<<BigInt(i*n+h)
      if(a[h]>>i&1)row^=1n<<BigInt(h*n+j)
    }
    while(row){
      let k=row.toString(2).length-1
      if(!pivot[k]){pivot[k]=row;nullity--;break}
      row^=pivot[k]
    }
  }
  assert.equal(nullity,1)
  assert.equal(rank(addKey(id(n),representation(L))),n===6?2:6)
  console.log('Spanning fixed vectors / commutant dimension / involution rank',fixed.length,nullity,rank(addKey(id(n),representation(L))))
}
simpleTest(6,qmat)
simpleTest(14,x=>rep14(qmat(x)))
const inv=G.filter((x,i)=>i>0&&ord(x)===2)
console.log('Involution totals inner / outer',inv.filter(x=>!sign[idx(x)]).length,inv.filter(x=>sign[idx(x)]).length)
for(let e of [0,1])console.log('involution ranks, sign',e,[...new Set(inv.filter(x=>sign[idx(x)]===e).map(x=>rank(addKey(qmat(x),id(6)))) )])
for(let x of inv)assert.equal(rank(addKey(qmat(x),id(6))),2+sign[idx(x)])
const elem=[new Set([0])],eKeys=new Set(['0'])
for(let i=0;i<elem.length;i++)for(let a of U){
  let g=idx(a)
  if(elem[i].has(g)||ord(a)!==2||![...elem[i]].every(h=>idx(mul(a,G[h]))===idx(mul(G[h],a))))continue
  let sub=new Set([...elem[i],...[...elem[i]].map(h=>idx(mul(G[h],a)))])
  let k=[...sub].sort((a,b)=>a-b).join(',')
  if(!eKeys.has(k)){eKeys.add(k);elem.push(sub)}
}
const off=[]
for(let e of elem.slice(1)){
  const d=[...e].map(i=>addKey(six[i],id(6)))
  let f=range(64).filter(v=>d.every(a=>map(a,v)===0))
  if(f.length*e.size<64)continue
  assert.equal(e.size,8);assert.equal(f.length,8);assert.equal(rank(d.flat()),3)
  assert(d.every(a=>a.every(x=>f.includes(x))))
  assert([...e].some(i=>sign[i]===1))
  assert.equal(G.filter(m=>f.every(x=>map(qmat(m),x)===x)).length,8)
  off.push(e)
  console.log('offender in positive group', [...e].join(','),'fixed',f.join(','),'displacement',rank(d.flat()),'centralizer',Syl.filter(g=>[...e].every(h=>idx(mul(G[h],G[g]))===idx(mul(G[g],G[h])))).length)
}
console.log('Elementary subgroups incl trivial / offenders',elem.length,off.length)
assert.equal(elem.length,81);assert.equal(off.length,3)

// Direct comparison with SU_3(3) on the antidiagonal Hermitian form.
const sq=(a,b)=>((a%3)*(b%3)+2*Math.floor(a/3)*Math.floor(b/3))%3+3*((a%3*Math.floor(b/3)+b%3*Math.floor(a/3))%3)
const plus=(a,b)=>(a%3+b%3)%3+3*((Math.floor(a/3)+Math.floor(b/3))%3)
const power=(a,n)=>{let t=1;for(let i=0;i<n;i++)t=sq(t,a);return t}
const mul9=(a,b)=>range(9).map(h=>range(3).reduce((z,j)=>plus(z,sq(a[3*Math.floor(h/3)+j],b[h%3+3*j])),0))
const i9=[1,0,0,0,1,0,0,0,1], t9=[2,0,0,0,1,0,0,0,2]
const pair=[176,48,94,24,181,8,14,49], y9=[4,8,4,3,3,0,8,0,0]
const unitary=g=>{
  const adj=range(9).map(i=>power(g[3*(2-i%3)+2-Math.floor(i/3)],3))
  const det=[[0,4,8],[1,5,6],[2,3,7],[2,4,6],[1,3,8],[0,5,7]]
    .reduce((z,[i,j,k],h)=>plus(z,sq(h<3?1:2,sq(g[i],sq(g[j],g[k])))),0)
  return key(mul9(g,adj))===key(i9)&&det===1
}
function verifyPair(x,y){
  assert(unitary(y)&&unitary(t9))
  assert.equal(sign[idx(x)],0);assert.equal(sign[idx(L)],0)
  assert.equal(ord(x),7);assert.equal(ord(y,mul9,i9),7)
  let v=[I],z=[i9],dic=new Map([[0,0]])
  for(let i=0;i<v.length;i++)for(let [g,h] of [[L,t9],[x,y]]){
    let b=mul(v[i],g),j=idx(b),a=mul9(z[i],h)
    if(dic.has(j))assert.equal(key(a),key(z[dic.get(j)]))
    else {dic.set(j,v.length);v.push(b);z.push(a)}
  }
  assert.equal(v.length,6048)
  assert.equal(new Set(z.map(key)).size,6048)
}
verifyPair(pair,y9)
console.log('Matched order-2 and order-7 generators in binary columns',L.join(','),pair.join(','))
console.log('Matched SU3 rows in F9',t9.join(','),y9.join(','))

// Cocycles of the parity kernel on the six-dimensional column.
// Each of the 12 binary choices on the two generators propagates linearly.
let constraints=[],expr=[]
for(let j=0;j<12;j++){
 let seen=new Map([[0,0]]),queue=[0],errors=[]
 for(let h of queue)for(let [g,bit] of [[L,j<6?1<<j:0],[pair,j>=6?1<<(j-6):0]]){
   let b=idx(mul(G[h],g)),z=seen.get(h)^map(six[h],bit)
   if(!seen.has(b)){seen.set(b,z);queue.push(b)}
   errors.push(z^seen.get(b))
 }
 assert.equal(queue.length,6048)
 expr.push(errors)
}
for(let i=0;i<expr[0].length;i++)for(let b=0;b<6;b++){
 let c=expr.reduce((r,row,j)=>r|((row[i]>>b&1)<<j),0)
 if(c)constraints.push(c)
}
console.log('Cocycle dimensions on the two generators',12-rank(constraints))
assert.equal(12-rank(constraints),7)
const seven=M=>[1,...M.slice(1,7).map(x=>x&127)]
for(let e of off){
 const v=[...e],du=v.map(x=>addKey(seven(G[x]),id(7)))
 const central=G.filter(m=>du.every(a=>a.every(x=>map(seven(m),x)===x)))
 const cc=G.filter(m=>v.every(x=>idx(mul(m,G[x]))===idx(mul(G[x],m))))
 assert.equal(central.length,8);assert.equal(cc.length,8)
 assert.equal(rank(du.flat()),4);assert.equal(range(128).filter(x=>du.every(a=>map(a,x)===0)).length,16)
 assert(du.every(a=>a.every(x=>du.every(b=>map(b,x)===0))))
 const attained=new Set(du.flatMap(m=>range(128).map(x=>map(m,x))))
 assert.equal(attained.size,15);assert(!attained.has(1))
 console.log('Seven-space single displacement values / omitted scalar',attained.size,1)
 console.log('Trace zero displacement / fixed size / pointwise stabilizer / centralizer',
 rank(du.flat()),range(128).filter(x=>du.every(a=>map(a,x)===0)).length,central.length,cc.length)
}
console.log('Joined offender group',close(off.flatMap(e=>[...e].map(x=>G[x]))).length)
assert.equal(close(off.flatMap(e=>[...e].map(x=>G[x]))).length,32)
// Mutations. The final one has the correct pair of orders but wrong transitions.
assert.throws(()=>verifyPair([pair[0]^1,...pair.slice(1)],y9))
assert.throws(()=>verifyPair(pair,[5,...y9.slice(1)]))
assert.throws(()=>verifyPair(pair,mul9(y9,y9)))
console.log('Verified all 12096 paired generator edges and rejected three mutations.')
