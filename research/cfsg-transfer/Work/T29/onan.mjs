import assert from 'node:assert/strict'
import {presentation,enumerate} from './cosets.mjs'

import {orbit,parts,apply,countSignatures} from './orbits.mjs'


function primitiveProof(T,C,U){
  const sizes=[]
  for(const [i] of C.slice(1)){
    const n=T[0].length,d=Uint32Array.from({length:n},(_,k)=>k)
    function find(j){while(d[j]!==j)j=d[j]=d[d[j]];return j}
    const L=[[0,i]]
    let m=n
    for(let [s,t] of L){
      s=find(s);t=find(t);if(s===t)continue
      d[s]=t
      if(--m===1)break
      for(const j of U)L.push([T[j][s],T[j][t]])
    }
    sizes.push(m)
  }
  assert(sizes.length===23&&sizes.every(x=>x===1))
}
function order(T,w){
  const m=T[0].length,d=Array.from({length:m},(_,i)=>apply(T,i,w)),seen=new Uint8Array(m)
  function gcd(a,b){return b?gcd(b,a%b):a}
  let e=1
  for(let i=0;i<m;i++)if(!seen[i]){
    let k=0,j=i
    do{seen[j]=1;k++;j=d[j]}while(j!==i)
    e=e/gcd(k,e)*k
  }
  return e
}

const p=presentation(14)
assert.equal(p.names,'abcdefgG')
assert.deepEqual(p.inv,[0,1,2,3,4,5,7,6])
const V=enumerate(p,'abc','',24,24)
const W=enumerate(p,'abcdf','abc',28,28)
const H=enumerate(p,'abcdef','abcdf',5594,5586,true)
const T=enumerate(p,'abcdefg','abcdef',228122,122760,true)
const h=V*W*H[0].length,n=h*T[0].length
assert.equal(h,3753792)
assert.equal(n,460815505920)
const U=p.alphabet('abcdef'),A=p.alphabet('abcdefg')
assert.equal(orbit(T,0,A).L.length,122760)
assert(U.every(j=>T[j][0]===0))
const C=parts(T,U)
assert.deepEqual(C,[[0,1],[1,58653],[10,52136],[15,5586],[32,6384]])
let sums=[1]
for(const [,m] of C.slice(1))sums.push(...sums.map(x=>x+m))
assert.deepEqual(sums.filter(x=>122760%x===0),[1,122760])
console.log(14,'point stabilizer orbits',...C.map(t=>t[1]))
const words=['bacbaedcbdcedfbdefecdbcdebcab','bdcedcbfedcbadcdcdbcdefbcdecdab',
             'bacbadcbdedcbadcbedcdededcdeabcdcdbcdedcdbcab',
             'cdedcbadcbefefeabcdabcded','bdedcbadcdedcbdcbdecfedbcdefcdbcdedbcab'].map(p.codes)
for(const w of words){
  assert(w.every(j=>U.includes(j)))
  for(const i of [0,1])assert.equal(apply(T,i,w),i)
}
assert.equal(countSignatures(T,words,10,64),64)
assert.equal(122760*58653*64,n)
assert.equal(2**3*3**2*5*11*31,122760)
console.log(14,'pair stabilizer signatures 64, order',n)
const S=p.alphabet('abcdf')
assert.equal(orbit(H,0,U).L.length,5586)
assert(S.every(j=>H[j][0]===0))
const D=parts(H,S)
assert.equal(D.length,24)
assert.equal(Math.max(...D.map(t=>t[1])),672)
assert.equal(5586*672,h)
primitiveProof(H,D,U)
console.log(14,'H order',h,'primitive tests',D.length-1)
assert.equal(order(H,p.codes('abcdef')),19)
const q={...p,rels:p.rels.concat([p.codes('abcdef')])}
assert.equal(enumerate(q,'abcdef','',32,2),2)
const signs=1<<7
const even=u=>p.rels.every(w=>!(w.reduce((s,j)=>s^((u>>(j===7?6:j))&1),0)))
assert.deepEqual(Array.from({length:signs},(_,i)=>i).filter(even),[0])
assert.throws(()=>countSignatures(T,words,10,63))
assert.throws(()=>assert.equal(order(H,p.codes('abcdf')),19))
assert.throws(()=>enumerate(p,'abcdefg','abcdef',100,122760))
console.log(14,'order 19, perfect, 3 rejections')
