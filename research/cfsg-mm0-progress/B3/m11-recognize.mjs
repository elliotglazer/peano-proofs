/**
 * B3.18, recognition at the 7,920-element outcome.
 * Reconstruct the native M11, then test all 8! ways to extend one
 * specified triple permutation. No group library or database is used.
 */
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,i)=>i)
const one=seq(11),key=g=>g.reduce((s,y)=>11*s+y,0)
const mul=(g,h)=>h.map(v=>g[v])
const inv=g=>g.map((_,i)=>g.indexOf(i))
const conj=(g,h)=>mul(inv(h),mul(g,h))
const order=g=>{
  let x=one
  for(let i=1;i<=120;++i) {
    x=mul(x,g)
    if(key(x)===key(one))return i
  }
  throw Error('permutation order')
}
function closure(gens,cap=7920) {
  const A=new Map([[key(one),one]])
  for(const x of A.values())for(const g of gens) {
    const y=mul(x,g)
    A.set(key(y),y)
    if(A.size>cap)return null
  }
  return A
}
const cycles=(...cs)=>{
  const g=[...one]
  for(const c of cs)for(let j=0;j<c.length;++j)g[c[j]]=c[(j+1)%c.length]
  return g
}
const native=closure([
  cycles([1,9],[3,10],[4,6],[7,8]),
  cycles([0,3,2,7],[1,4,5,8])
])
assert.equal(native.size,7920)
const N=[...native.values()].filter(g=>g[9]>=9&&g[10]>=9)
const P=N.filter(g=>[1,3].includes(order(g)))
const S=N.filter(g=>g[0]===0)
const Q=S.filter(g=>g[9]===9)
assert.deepEqual([N.length,P.length,S.length,Q.length],[144,9,16,8])
assert.equal(closure(P).size,9)
assert.equal(new Set(P.map(g=>g[0])).size,9)
assert.equal(new Set(S.map(g=>g[1])).size,8)
assert.equal(new Set(S.map(g=>g.slice(0,9).join(','))).size,16)
assert(S.some(g=>order(g)===8))
assert.deepEqual(Q.map(order).sort(),[1,2,4,4,4,4,4,4])
const Pset=new Set(P.map(key)),Qset=new Set(Q.map(key))
assert(N.every(g=>P.every(x=>Pset.has(key(conj(x,g))))))
assert(S.every(g=>Q.every(x=>Qset.has(key(conj(x,g))))))
const gens=[]
let H=closure(gens)
for(const x of N)if(!H.has(key(x))) {
  gens.push(x)
  H=closure(gens)
}
assert.equal(H.size,N.length)
const sw=cycles([9,10])
const mate=new Set([...native.values()].map(x=>key(conj(x,sw))))
assert([...native.keys()].some(x=>!mate.has(x)))
const words=new Set()
let tried=0,even=0,normalize=0,original=0,swapped=0
function visit(part,rest,sign) {
  if(rest.length) {
    for(let i=0;i<rest.length;++i)visit([...part,rest[i]],rest.filter((_,j)=>j!==i),sign^(i&1))
    return
  }
  ++tried
  if(sign)return
  ++even
  const g=[10,...part,9,0]
  if(!Q.every(x=>Qset.has(key(conj(x,g)))))return
  ++normalize
  const A=closure([...gens,g])
  if(!A)return
  assert.equal(A.size,7920)
  if([...A.keys()].every(x=>native.has(x)))++original
  else {
    assert([...A.keys()].every(x=>mate.has(x)))
    ++swapped
  }
  words.add(g.map(v=>v.toString(16)).join(''))
}
visit([],seq(8).map(x=>x+1),1)
assert.deepEqual([tried,even,normalize,original,swapped],[40320,20160,96,8,8])
console.log({tried,even,normalize,original,swapped,
  baseGenerators:gens.map(g=>g.map(v=>v.toString(16)).join('')),
  accepted:[...words]})
