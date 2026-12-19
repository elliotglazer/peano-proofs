import {fi23Action} from '../T11/subdiagram.mjs'
import {words as rows} from './binary.mjs'
import assert from 'node:assert/strict'
const F=fi23Action().slice(0,9)
const edge='ABCDEFGHI'
const letters=w=>Array.from(w,c=>edge.indexOf(c))
const spelling=w=>w.map(i=>edge[i]).join('')
const P=new Map([[11589,[]]]),L=[11589]
for(const x of L)for(let i=0;i<9;i++){
  const y=F[i][x]
  if(!P.has(y)){P.set(y,P.get(x).concat(i));L.push(y)}
}
assert.equal(L.length,3510)
const pos=new Map(L.map((x,i)=>[x,i]))
const T=F.map(g=>Uint16Array.from(L,x=>pos.get(g[x])))
const id=n=>Uint16Array.from({length:n},(_,i)=>i)
const mul=(X,Y)=>{let C=new Uint16Array(X.length);for(let j=0;j<X.length;j++)C[j]=Y[X[j]];return C}
const inv=X=>{let C=new Uint16Array(X.length);for(let j=0;j<X.length;j++)C[X[j]]=j;return C}
const value=(G,w)=>w.reduce((x,i)=>mul(x,G[i]),id(G[0].length))
const power=(g,k)=>!k?id(g.length):k===1?g:k%2?mul(g,power(g,k-1)):power(mul(g,g),k/2)
function check(g,k){
 for(let i=0;i<g.length;i++){
   let y=i;for(let j=0;j<k;j++)y=g[y]
   if(y!==i)return false
 }
 return true
}

function orbit(T,p){
 const L=[p],P=new Map([[p,[]]])
 for(const x of L)for(let i=0;i<T.length;i++){
   const y=T[i][x]
   if(!P.has(y)){P.set(y,P.get(x).concat(i));L.push(y)}
 }
 return {L,P}
}
function chain(T){
 let result=1,basis=[],factors=[]
 while(T.length){
   assert(basis.length<8)
   let p=T[0].findIndex((v,j)=>v!==j)
   if(p===-1)break
   let {L,P}=orbit(T,p)
   result*=L.length;basis.push(p);factors.push(L.length)
   let next=[]
   for(let j=1;j<=89;j++){
     const x=L[(108*j+19*j*j)%L.length],g=T[(j+1)%T.length],y=g[x]
     const h=mul(mul(value(T,P.get(x)),g),inv(value(T,P.get(y))))
     if(!check(h,1)&&!next.some(z=>h.every((t,k)=>z[k]===t)))next.push(h)
     if(next.length>=7)break
   }
   if(basis.length===1){
     const seen=new Set(),parts=[]
     for(let i=0;i<T[0].length;i++)if(!seen.has(i)){
       let Q=orbit(next,i).L
       parts.push([i,Q.length])
       for(const x of Q)seen.add(x)
     }
     assert.deepEqual(parts,[[0,2816],[1,1],[4,693]])
     assert(3510%694&&3510%2817)
     console.log(18,'stabilizer subgroup orbits 2816 1 693')
   }
   T=next
 }
 assert.deepEqual(basis,[1,0,3,5,8,9,13])
 assert.deepEqual(factors,[3510,2816,567,96,10,3,4])
 assert.equal(result,64561751654400)
 console.log(18,'base',...basis,'factors',...factors,'order',result)
}

const W='BCDEFGHDCBEFIHDCBAEDFAHGIEICIAGBAGBDBHFIHIFIBIFIHBAFDEABCDHIFEBCDHGFEDCB'
assert.equal(W.length,72)
const pairs='AB BC CD DE EF FG DH HI'.split(' ')
const adjacent=(x,y)=>pairs.includes(x+y)||pairs.includes(y+x)
const equal=(a,b)=>a.length===b.length&&a.every((v,i)=>b[i]===v)
const wt=(G,w)=>value(G,letters(w))
const Z='ABCDEFH',S='DCBDEFDHI',R='DHICEFG'
for(const g of F)assert(check(g,2))
for(let i=0;i<9;i++)for(let j=i+1;j<9;j++)
  assert(check(mul(F[i],F[j]),adjacent(edge[i],edge[j])?3:2))
assert(check(wt(F,Z),9)&&check(wt(F,S),10))
const r=power(wt(F,R),9)
assert(check(r,2)&&!check(r,1))
assert(F.every(g=>equal(mul(r,g),mul(g,r))))
assert(L.every(i=>r[i]===i))
const X=F[0],Y=wt(F,W)
assert(check(Y,13))
assert(check(mul(X,Y),11))
assert(equal(power(mul(X,power(Y,2)),21),r))
assert.equal(31671n*2n*64561751654400n,4089470473293004800n)
console.log(18,'nine letters, z=S=1 and R central order 2 on 31671')
console.log(18,'B^13=1, (AB)^11=1, (AB^2)^21=R on 31671')
const x=T[0],y=wt(T,W)
function literal(x,y){
 const G=[x,inv(x),y,inv(y)]
 assert(rows[18].name==='Fi22'&&rows[18].generators===2&&rows[18].words.length===13)
 for(const w of rows[18].words)assert(check(value(G,w),1))
}
literal(x,y)
assert(!equal(x,T[1])&&!check(x,1))
console.log(18,'all 13 literal words on 3510')
chain([x,y])
// Conjugacy class size is at least 3510. The image at the new point
// is the old conjugate by the indicated generator.
const vals=new Map([[0,x]])
for(const [p,g] of vals){
  for(const h of T){
    const k=h[p]
    if(!vals.has(k))vals.set(k,mul(mul(h,g),h))
    const v=vals.get(k)
    let j=0
    while(j<v.length&&v[j]===h[g[h[j]]])j++
    assert.equal(j,v.length)
  }
}
assert.equal(vals.size,3510)
assert(T.every(h=>[...vals.values()].some(v=>equal(h,v))))
assert.equal(new Set(Array.from(vals.values(),v=>String.fromCharCode(...v))).size,3510)
console.log(18,'distinct conjugates 3510')
// Conjugacy to the inverse of the base of z by cyclic shifts and swaps.
const target=Z.split('').reverse().join('')
const queue=new Map([[Z,0]])
for(const [w,d] of queue){
  const add=s=>{if(!queue.has(s))queue.set(s,d+1)}
  add(w.slice(1)+w[0])
  for(let j=1;j<w.length;j++)if(!adjacent(w[j-1],w[j]))
    add(w.slice(0,j-1)+w[j]+w[j-1]+w.slice(j+1))
  if(queue.has(target))break
}
assert(queue.has(target)&&queue.size<=5040)
console.log(18,'inverse path length',queue.get(target))
assert.throws(()=>literal(x,power(y,2)))
assert.throws(()=>literal(X,Y))
assert.throws(()=>literal(mul(X,r),Y))
console.log(18,'3 rejections')
