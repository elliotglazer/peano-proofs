import assert from 'node:assert/strict'
import {fi23Action} from '../T11/subdiagram.mjs'
import {presentation,enumerate} from './cosets.mjs'
import {conway} from './binary.mjs'
function matrixOrbit(G,x,n,act){
 const L=[x],pos=new Map([[x,0]])
 for(let v of L)for(let g of G){
   let y=act(g,v)
   if(!pos.has(y)){pos.set(y,L.length);L.push(y);assert(L.length<=n)}
 }
 assert.equal(L.length,n)
 return G.map(g=>Uint16Array.from(L,v=>pos.get(act(g,v))))
}
function model(i){
 if(i===13)return enumerate(presentation(13),'abcdefg','abcdef',5923,1782,true).map(g=>Uint16Array.from(g))
 if(i===17){
    const {G,act}=conway(17)
    return matrixOrbit(G,1,11178,act)
 }
 if(i===18)return matrixOrbit(fi23Action().slice(0,9),11589,3510,(g,v)=>g[v])
}
const id=n=>Uint16Array.from({length:n},(_,j)=>j)
const mul=(x,y)=>{let r=new Uint16Array(x.length);for(let j=0;j<r.length;j++)r[j]=y[x[j]];return r}
const inv=x=>{let r=new Uint16Array(x.length);for(let j=0;j<r.length;j++)r[x[j]]=j;return r}
const identity=x=>{for(let j=0;j<x.length;j++)if(x[j]!==j)return false;return true}
const equals=(x,y)=>{for(let j=0;j<x.length;j++)if(x[j]!==y[j])return false;return true}
const word=(G,w)=>w.reduce((x,k)=>mul(x,G[k]),id(G[0].length))
function orbit(G,b){
 const n=G[0].length,L=[b],P=Array(n);P[b]=[]
 for(let x of L)for(let i=0;i<G.length;i++){
   const y=G[i][x]
   if(!P[y]){P[y]=P[x].concat(i);L.push(y)}
 }
 return {L,P}
}
function stabilizer(G,b){
 const {L,P}=orbit(G,b),U=[]
 for(let j=1;j<=91;j++){
   const x=L[(108*j+19*j*j)%L.length],g=G[(j+1)%G.length]
   const t=mul(mul(word(G,P[x]),g),inv(word(G,P[g[x]])))
   if(!identity(t)&&!U.some(v=>equals(v,t)))U.push(t)
   if(U.length>=8)break
 }
 return U
}

function chain(G){
 let prod=1,X=G,base=[],factors=[]
 while(X.length){
   assert(base.length<10)
   const i=X[0].findIndex((v,j)=>v!==j)
   assert(i>=0)
   const {L}=orbit(X,i)
   base.push(i);factors.push(L.length);prod*=L.length
   X=stabilizer(X,i)
 }
 return {prod,base,factors}
}

function swapped(G,p,x){
 const Q=stabilizer(G,p),{P}=orbit(G,p),{P:U}=orbit(Q,x)
 const g=word(G,P[x]),h=inv(g)
 const s=mul(word(Q,U[h[p]]),g)
 assert(s[p]===x&&s[x]===p)
 return stabilizer(Q,x).concat([s])
}
const key=g=>String.fromCharCode(...g)
function unroll(G,w){
 let X=id(G[0].length)
 for(let j of w)X=mul(X,j<0?inv(G[~j]):G[j])
 return X
}

const candidates={
  13:[[6,-6],[8],[0,6,-6,-1],[3,2,-1],[3,3],[3,5]],
  17:[[2,-1],[4],[5],[8],[0,0,-4]],
  18:[[0],[2],[3],[4],[7,-2],[8],[5,4,-4,-6],[1,5,7]]
}
function info(G,base,size){
 const L=[base],idx=new Map([[key(base),0]]),v=[0],words=[[]]
 const d=G.length,R=Array(d).fill(0)
 function reduce(z){
   for(let i=d-1;i>=0;i--)if(z>>i&1)z^=R[i]
   return z
 }
 for(let i=0;i<L.length;i++){
   const x=L[i]
   for(let j=0;j<d;j++){
     const g=G[j],y=x.map(t=>g[t]),s=key(y),u=v[i]^(1<<j)
     if(!idx.has(s)){
       idx.set(s,L.length)
       L.push(y);v.push(u);words.push(words[i].concat(j))
       assert(L.length<=size)
     }else{
       const z=reduce(u^v[idx.get(s)])
       if(z)R[31-Math.clz32(z)]=z
     }
   }
 }
 assert.equal(L.length,size)
 const D=new Map()
 for(let i=0;i<L.length;i++){
   let x=L[i]
   for(const j of words[i]){const g=G[j];x=x.map(t=>g[t])}
   const r=reduce(v[i])
   if(!D.has(r))D.set(r,[0,0])
   D.get(r)[0]++
   if(i&&key(x)===key(base))D.get(r)[1]++
 }
 assert.equal(d-R.filter(Boolean).length,4)
 assert.equal(D.size,16)
 for(let [m] of D.values())assert.equal(m,size/16)
 return [...D].sort(([a],[b])=>a-b).map(([v,[,k]])=>[v,k])
}
function preserving(result){
 const counts=new Map(result)
 const V=result.map(([v])=>v),B=V.filter(v=>v&&!(v&(v-1)))
 assert.equal(B.length,4)
 const sum=mask=>B.reduce((s,x,i)=>(mask>>i&1)?s^x:s,0)
 assert(V.every((x,i)=>x===sum(i)))
 function extend(L,j){
   if(j===B.length)return 1
   let n=0
   for(const x of V){
     if(L.includes(x))continue
     if(L.every((y,i)=>counts.get(y^x)===counts.get(V[i]^B[j])))
        n+=extend(L.concat(L.map(y=>y^x)),j+1)
   }
   return n
 }
 return extend([0],0)
}
function test(i){
 const F=model(i),{prod,base,factors}=chain(F)
 const [n,m,k]=({13:[448345497600,8192,128],17:[495766656000,1024,40],
                 18:[64561751654400,131072,640]})[i]
 assert.equal(prod,n)
 assert((n/m)%2===1)
 console.log(i,'base',...base,'factors',...factors)
 const G=swapped(F,0,i===18?6:1),Q=candidates[i].map(w=>unroll(G,w))
 const result=info(Q,base,m)
 const unique=result.filter(([v,t])=>v&&t===k)
 assert.equal(unique.length,1)
 assert.throws(()=>info(Q,base,16))
 console.log(i,'involutions per coset',result.map(([v,k])=>v+'='+k).join(' '))
 console.log(i,'unique nonzero coset',...unique[0])
 const a=preserving(result)
 assert.equal(a,({13:24,17:1,18:8})[i])
 assert.equal(preserving(result.map(([v])=>[v,0])),20160)
 console.log(i,'profile stabilizer order',a)
}
for(let i of [13,17,18])test(i)
