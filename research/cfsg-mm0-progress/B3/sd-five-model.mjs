// B3.20. Extra checks on the whole model, independent of the gluing filter.
import assert from 'node:assert/strict'
import {seq,sum,groupData,characters,sorted} from './table-check.mjs'
import {I,omega,y,translations,inverses,X,compose,inverse,probe,tags} from './sd-five-recognize.mjs'
const prefix=omega.map(a=>a===I?X[0]:compose(translations[a],y))
const iprefix=prefix.map(inverse)
const B=translations.flatMap(t=>X.map(x=>compose(t,x)))
const N=126000
const M=new Uint8Array(126*N)
for(let a=0;a<126;++a)for(let b=0;b<1000;++b) {
  const i=126*(1000*a+b),p=prefix[a],g=B[b]
  for(let j=0;j<126;++j)M[i+j]=p[g[j]]
}
function prod(i,j) {
  const u=126*i,v=126*j
  const a=M[u+M[v+I]],f=iprefix[a]
  const b=f[M[u+M[v]]]
  const c=tags[inverses[b][f[M[u+M[v+probe]]]]]
  return 1000*a+8*b+c
}
const one=125000,g1=one+8,g2=one+8*probe,g3=one+1,g4=0,z=one+4
const gens=[g1,g2,g3,g4]
for(let i=0;i<N;++i)for(const j of gens) {
  const k=prod(i,j)
  for(let t=0;t<126;++t)if(M[126*k+t]!==M[126*i+M[126*j+t]])throw Error('product mismatch')
}
const A=groupData(N,prod,one)
const {G,order,conj,closure,centralizer,normalizer}=A
assert.equal(closure(gens).length,N)
const H=centralizer([z]),P=closure([g1,g2,conj(g2,g3)]),U=closure([g1])
assert.deepEqual([H.length,P.length,U.length],[240,125,5])
assert.equal(closure([g1,g3,g4]).length,H.length)
assert.deepEqual(centralizer([z],P),U)
assert.deepEqual(centralizer(P,P),U)
assert.equal(centralizer(U).length,250)
assert.equal(normalizer(U).length,1000)
assert.equal(normalizer(P).length,1000)
assert(P.every(i=>order[i]===5||i===one))
const t=H.find(g=>order[g]===3)
assert.equal(centralizer([t]).length,36)
const special=new Set(G.map(g=>conj(g1,g)))
assert.equal(special.size,504)
const orders={}
for(const i of G)orders[order[i]]=(orders[order[i]]??0)+1
assert.deepEqual(orders,{1:1,2:525,3:3500,4:15750,5:15624,6:10500,7:36000,8:31500,10:12600})
const {rows,m,recip,lift}=characters(A),chars=rows(G)
const odd=G.filter(i=>order[i]%2)
const selected=chars.filter(c=>lift(m(sum(odd.map(c)))*recip(c.d))%2)
const degrees=sorted(selected.map(c=>c.d))
assert.deepEqual(degrees,[1,20,21,105,125,126,126,126])
const chi=selected.find(c=>c.d===20)
const target=[0,20,-4,2,0,0,2,-1,0,0,1]
for(const i of G)assert.equal(lift(chi(i)),special.has(i)?-5:target[order[i]])
console.log({N,degrees,orders,classes:chars.length})
