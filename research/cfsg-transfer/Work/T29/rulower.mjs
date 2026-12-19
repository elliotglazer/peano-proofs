// Lower and simplicity from a single central involution and its conjugates.
import assert from 'node:assert/strict'
import {binary,words} from './binary.mjs'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const raw=readFileSync(new URL('../../B6/binary-data.json',import.meta.url))
assert.equal(createHash('sha256').update(raw).digest('hex'),
             '44948eff893b5b3675ed26cd65765f963c4ee8d8e90a0e731563495519930a7d')
const D=JSON.parse(raw).groups.Ru
const K=binary(28),G=D.generators,{base}=D,W=K.check(G,words[12])
const t=s=>K.text(W,s)
assert.deepEqual(base,[1,87581437,24181201,203366506,111403798])
assert.throws(()=>K.check(G,{generators:3,words:words[12].words.concat([[0,2]])}))

const {id,mul,eq,inv,act}=K
const regs=D.recovery.map(t)
for(const [i,j] of D.prog){assert(regs[i]&&regs[j]);regs.push(mul(regs[i],regs[j]))}
const Q=D.q.map(i=>regs[i])
const L=[id],seen=new Set([id.join()])
for(const x of L)for(const y of Q){
 const v=mul(x,y),k=v.join()
 if(!seen.has(k)){seen.add(k);L.push(v);assert(L.length<=16384)}
}
assert.equal(L.length,16384)
const Z=L.filter(x=>Q.every(y=>eq(mul(x,y),mul(y,x))))
assert.equal(Z.length,2)
function orbit(G,pt){
 const O=[pt],P=new Map([[pt,id]])
 for(const x of O)for(const g of G){
   const y=act(g,x)
   if(!P.has(y)){P.set(y,mul(g,P.get(x)));O.push(y);assert(O.length<=4060)}
 }
 return {O,P}
}
const A=[0,1,3,5,7,10,20,25,30,33,37,39].map(j=>mul(inv(regs[j]),mul(Z[1],regs[j])))
let group=A,sizes=[]
for(let p of base){
 const {O,P}=orbit(group,p)
 const U=[]
 for(let j=1;j<=89;j++){
   const x=O[(108*j+19*j*j)%O.length],g=group[(j+1)%group.length]
   const y=act(g,x)
   const h=mul(inv(P.get(y)),mul(g,P.get(x)))
   if(!eq(h,id)&&!U.some(v=>eq(v,h)))U.push(h)
   if(U.length===7)break
 }
 if(sizes.length===0){
   const X=new Set(),parts=[],R=new Map()
   for(let v of O){
     if(!X.has(v)){
       const l=orbit(U,v).O
       parts.push(l.length)
       for(const y of l)X.add(y)
     }
     while(v){
       const i=v&-v
       if(!R.has(i)){R.set(i,v);break}
       v^=R.get(i)
     }
   }
   assert.deepEqual(parts,[1,1755,2304])
   assert(4060%1756&&4060%2305)
   assert.equal(R.size,28)
   console.log(12,'Sylow order',L.length,'center',Z.length,'stabilizer orbits',...parts,'rank',R.size)
 }
 group=U
 sizes.push(O.length)
}
assert.deepEqual(sizes,[4060,2304,300,13,4])
const size=sizes.reduce((x,y)=>x*y)
assert.equal(size,145926144000)
assert((size/L.length)%2===1)
console.log(12,'normal closure factors',...sizes,'order',size)
