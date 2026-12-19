// Literal row 21. Row compression adapted from ../T11/th-cosets.mjs.
// HaradaNorton.md describes the upper deduction, independent action,
// orbit-stabilizer and simplicity checks.
import assert from 'node:assert/strict'
import {presentation,enumerate} from './cosets.mjs'

const P=presentation(21)
const row=wordsPower(P)
function wordsPower(P){return P.rels.map(w=>w.map(i=>P.names[i]).join(''))}
assert.equal(P.names,'abcdeABCE')
assert.deepEqual(row,('aaaa abababaBBBabababaBBB abbabbabbabb adad AAababbbababbbababbb '+
 'AABaab ACac Aeaee babbbcbabbbcbabbbc bbbbbbb bCBCdcbcBcdcdcd BABCbabc '+
 'Bdbd ccaa CecEE dd dedede eeeee EBeb').split(' '))
enumerate(P,'ab','',13799,10080)
enumerate(P,'abcd','abc',523,352)
const q={...P,rels:P.rels.concat([P.codes('aa'),P.codes('babbb'.repeat(3))])}
enumerate(q,'ab','',153,1)
const N=504000,D=10080
const U=enumerate(P,'abc','ab',185,50,true)
// U action on 50 cosets, together with the scalar character.
const chi={a:3,b:1,c:2,A:2,B:1,C:3}
for(const w of row)if(/^[abcABC]+$/.test(w)){
 assert.equal([...w].reduce((t,c)=>t*chi[c]%5,1),1)
}
// A signature on positions 2,0,1,3,4,6 and the scalar suffices
// once 504000 distinct signatures have been reached by positive words.
const A=new Uint8Array(N*50),chars=new Uint8Array(N)
const pi=new Map(),ip=new Int32Array(N),slot=new Uint8Array(N)
function code(a,b,c,d,e,f,p){
 return (((((a*50+b)*50+c)*50+d)*50+e)*50+f)*5+p
}
function label(x){
 let i=50*x
 return code(A[i+2],A[i],A[i+1],A[i+3],A[i+4],A[i+6],chars[x])
}
function mu(x,y){
 if(!x||!y)return x+y
 let i=50*x,j=50*y
 const k=code(A[j+A[i+2]],A[j+A[i]],A[j+A[i+1]],A[j+A[i+3]],A[j+A[i+4]],A[j+A[i+6]],(chars[x]*chars[y])%5)
 const z=pi.get(k)
 if(z===undefined)throw Error('bad product')
 return z
}
function build(){
 let n=1
 for(let j=0;j<50;j++)A[j]=j
 chars[0]=1;pi.set(label(0),0)
 const tmp=new Uint8Array(50)
 for(let i=0;i<n;i++)for(let k=0;k<3;k++){
    const g=U[k]
    const p=chars[i]*[3,1,2][k]%5
    const j=50*i
    const v=code(g[A[j+2]],g[A[j]],g[A[j+1]],g[A[j+3]],g[A[j+4]],g[A[j+6]],p)
    if(!pi.has(v)){
      assert(n<N)
      for(let t=0;t<50;t++)A[50*n+t]=g[A[j+t]]
      chars[n]=p
      pi.set(v,n++)
    }
 }
 assert.equal(n,N)
 for(let i=0;i<N;i++){
    for(let k=0;k<50;k++)tmp[A[i*50+k]]=k
    slot[i]=tmp[0]
    const w=pi.get(code(tmp[2],tmp[0],tmp[1],tmp[3],tmp[4],tmp[6],[0,1,3,2,4][chars[i]]))
    if(w===undefined)throw Error("inverse")
    ip[i]=w
    assert(mu(i,w)===0)
 }
}
build()
const letter={a:1,b:2,c:3,A:ip[1],B:ip[2],C:ip[3]}
const val=w=>Array.from(w,c=>letter[c]).reduce(mu,0)
const powers=[0,1,3,2,4]
for(let w of row)if(/^[abcABC]+$/.test(w))assert.equal(val(w),0)
const V=[0],delta=new Int32Array(N).fill(-1)
delta[0]=0
for(let x of V)for(let j=1;j<=2;j++){
 const y=mu(x,j),v=mu(delta[x],j===1?ip[1]:2)
 if(delta[y]<0){delta[y]=v;V.push(y)}
 assert.equal(delta[y],v)
}
assert.equal(V.length,D)
const center=mu(1,1)
assert(center!==0 && mu(center,center)===0)
for(let j=1;j<=3;j++)assert.equal(mu(center,j),mu(j,center))
for(let x of V){
 assert.equal(slot[x],0)
 assert.equal(delta[delta[x]],x)
 assert.equal(chars[delta[x]],powers[chars[x]])
 assert.equal(delta[x],mu(x,[2,3].includes(chars[x])?center:0))
}
const reps=Array(50).fill(-1),twist=new Int32Array(N)
for(let x=0;x<N;x++){
 const i=slot[x]
 if(reps[i]===-1)reps[i]=x
 const y=mu(ip[reps[i]],x)
 assert(delta[y]>=0)
 twist[x]=delta[y]
}
console.log('sizes',N,V.length,reps.length)
// Rotate both orientations, conjugating the anchored d-edge by V.
const rels=[]
const rev=w=>[...w].reverse().map(c=>P.names[P.inv[P.names.indexOf(c)]]).join('')
const r=row.find(w=>w.split('d').length===5)
const seen=new Set()
for(let w of [r,rev(r)])for(let k=0;k<w.length;k++)if(w[k]==='d'){
 let X=(w.slice(k+1)+w.slice(0,k)).split('d').map(val)
 for(let y of V){
   let h=delta[y],path=[]
   for(let j=0;j<3;j++){
     let v=mu(h,X[j])
     path.push(reps[slot[v]])
     h=twist[v]
   }
   h=mu(mu(h,X[3]),ip[y])
   let key=path.join()+' '+h
   if(!seen.has(key)){seen.add(key);rels.push([path,ip[h]])}
 }
}
assert.equal(rels.length,168)
console.log('rules',rels.length)

// In slots q=0 stands for d, q=1,...,4 for t^q.
function compress(cap){
 const B=524288,M=B-1
 const target=new Float64Array((cap+1)*54),parent=new Float64Array(cap+1)
 const S=new Map([[1,{full:true,gens:[1,2,3],size:N}]]),pending=[],pairs=[]
 let rows=1,live=1,scans=0,links=0
 const line=x=>Math.floor(x/B),coef=x=>x&M
 function by(x,u){return !u?x:x-(x&M)+mu(x&M,u)}
 function root(x){
   while(parent[line(x)])x=by(parent[line(x)],coef(x))
   return x
 }
 function col(x,q){
   const c=coef(x)
   return 54*line(x)+(q===0?slot[c]:49+q*powers[chars[c]]%5)
 }
 function conflict(x,y){
   if(x!==y)pairs.push(x,y)
 }
 function link(x,q,y){
   x=root(x)
   const c=coef(x),i=col(x,q),w=by(y,ip[q===0?twist[c]:c])
   if(target[i])conflict(target[i],w)
   else{target[i]=w;pending.push(i);links++}
 }
 function pair(x,q,y){
   link(x,q,y);link(y,q===0?0:5-q,x)
 }
 function related(r,g,i){
   const k=i%54
   link(r*B+mu(g,k<50?reps[k]:0),k<50?0:k-49,target[i])
 }
 function stabilize(r,g){
   if(!g)return
   let st=S.get(r)
   if(!st){
     st={gens:[],set:new Set([0]),members:[0],size:1};S.set(r,st)
   }
   if(st.full||st.set.has(g))return
   st.gens.push(g)
   const h=st.members,old=h.length,cos=[0]
   for(let v of cos)for(let a of st.gens){
     const u=mu(v,a)
     if(st.set.has(u))continue
     cos.push(u)
     for(let j=0;j<old;j++){
       const t=mu(h[j],u)
       st.set.add(t);h.push(t)
     }
   }
   assert(h.length===st.set.size&&N%h.length===0)
   st.size=h.length
   if(h.length===N){st.full=true;st.members=null;st.set=null}
   for(let i=54*r;i<54*(r+1);i++)if(target[i])related(r,g,i)
 }
 function merge(x,y){
   x=root(x);y=root(y)
   if(x===y)return
   if(x<y){let u=x;x=y;y=u}
   const i=line(x),j=line(y),g=mu(coef(y),ip[coef(x)])
   if(i===j){stabilize(i,g);return}
   live--
   parent[i]=B*j+g
   for(let t=54*i;t<54*(i+1);t++)if(target[t])related(j,g,t)
   const b=S.get(i)
   if(b){
     for(let s of b.gens)stabilize(j,mu(mu(g,s),ip[g]))
     S.delete(i)
   }
 }
 function step(x,q){
   const i=col(x,q),u=coef(x)
   let t=target[i]
   if(!t)return 0
   if(parent[line(t)])t=target[i]=root(t)
   return by(t,q===0?twist[u]:u)
 }
 function scan(x,y,path,end){
   let a=y,i=0,j=path.length
   while(i<j){
     const t=step(by(a,path[i]),0)
     if(!t)break
     a=t;i++
   }
   let b=by(x,end)
   if(i===j){conflict(a,b);return}
   while(i+1<j){
     const u=step(b,0)
     if(!u)return
     b=by(u,ip[path[--j]])
   }
   pair(by(a,path[i]),0,b)
 }
 function simple(x,y,path){
   let a=y,i=0,j=path.length
   while(i<j){
     const t=step(a,path[i])
     if(!t)break
     a=t;i++
   }
   let b=x
   if(i===j){conflict(a,b);return}
   while(i+1<j){
     const q=path[--j],t=step(b,q?5-q:0)
     if(!t)return
     b=t
   }
   pair(a,path[i],b)
 }
 function drain(){
   while(pairs.length||pending.length){
     if(pairs.length){
       const y=pairs.pop(),x=pairs.pop()
       merge(x,y);continue
     }
     let i=pending.pop(),r=Math.floor(i/54),j=i%54
     if(parent[r])continue
     const q=j<50?0:j-49,x=r*B+(q?0:reps[j]),y=root(target[i])
     scans++
     const st=S.get(r)
     if(st)for(let g of st.gens)related(r,g,i)
     if(q===0){
       for(let k=1;k<5;k++)simple(by(x,k===2||k===3?center:0),y,[k,0,powers[k],0,k])
       for(let [path,e] of rels)scan(x,y,path,e)
     }else{
       simple(by(x,q===2||q===3?center:0),y,[0,powers[q],0,q,0])
       for(let k=1;k<5;k++)if((k+q)%5)simple(x,y,[k,5-(k+q)%5])
     }
   }
 }
 for(let j=0;j<50;j++)pair(B+reps[j],0,B)
 drain()
 function total(){
  let m=0
  for(let r=1;r<=rows;r++)if(!parent[r])m+=N/(S.get(r)?.size??1)
  return m
 }
 for(let r=1;r<=rows;r++)for(let k=0;k<54;k++){
   const j=k
   if(parent[r]||target[54*r+j])continue
   assert(rows<cap)
   const q=j<50?0:j-49,x=r*B+(q?0:reps[j])
   rows++;live++;pair(x,q,B*rows)
   drain()
 }
 assert.deepEqual([rows,live,scans,links,total()],[34,33,1783,1783,1539000])
 console.log('end',rows,live,scans,links,total())
 // From here on check the final data as an action independently of
 // whether the deductions above were exhaustive.
 const X=[]
 for(let i=1;i<=rows;i++)if(!parent[i]){
   for(let j=0;j<54;j++){
     assert(target[i*54+j])
     target[i*54+j]=root(target[i*54+j])
   }
   X.push(i)
 }
 const size=i=>N/(S.get(i)?.size??1)
 assert.equal(X.length,live)
 const seen=new Set(),parts=[]
 for(let i of X)if(!seen.has(i)){
   const C=new Set([i])
   for(let x of C)for(let j=0;j<50;j++)C.add(line(root(target[x*54+j])))
   assert([...C].every(x=>!seen.has(x)))
   parts.push([...C])
   for(let x of C)seen.add(x)
 }
 let degrees=[]
 for(let C of parts){
   const v=C.map(size),d=v.reduce((x,y)=>x+y,0)
   console.log('suborbit',C.join(','),'sizes',v.join(','),'degree',d)
   degrees.push(d)
 }
 let values=[1]
 for(let d of degrees.slice(1))values.push(...values.map(x=>x+d))
 assert.deepEqual(degrees,[1,1408,35200,2200,123200,354816,739200,277200,5775])
 const divisors=values.filter(x=>!(1539000%x))
 assert.deepEqual(divisors,[1,1539000])
 console.log('divisors',divisors.join(','))

 function same(x,y){
   const i=line(x)
   if(i!==line(y))return false
   const h=mu(coef(y),ip[coef(x)]),st=S.get(i)
   return h===0||!!(st&&(st.full||st.set.has(h)))
 }
 function check(x,y){assert(same(x,y))}
 let checks=0,wrong=0
 for(let r of X){
   const x=r*B,st=S.get(r)
   for(let g of st?.gens??[]){
     for(let u of reps)check(step(by(x,u),0),step(by(x,mu(g,u)),0))
     for(let k=1;k<=4;k++)check(step(x,k),step(by(x,g),k))
   }
   for(let u of reps){
     const y=by(x,u),z=step(y,0)
     check(step(z,0),y)
     for(const [path,end] of rels){
        let w=z
        for(let p of path)w=step(by(w,p),0)
        check(w,by(y,end));checks++
     }
     for(let k=1;k<5;k++){
        let w=z
        for(let j of [k,0,powers[k],0,k])w=step(w,j)
        check(w,by(y,k===2||k===3?center:0))
        if(k===2&&!same(w,y))wrong++
     }
   }
   for(let k=1;k<5;k++)for(let j=1;j<5;j++){
     const w=step(step(x,k),j)
     check(w,(k+j)%5?step(x,(k+j)%5):x)
   }
 }
 assert.equal(checks,277200)
 assert(wrong>0)
 console.log('full checks',checks,'reject missing central shift at',wrong,'positions')
 const st=S.get(27)
 assert.equal(st.size,2)
 const g=st.members[1]
 assert.equal(g,455345)
 assert.notEqual(mu(1,g),mu(g,1))
 assert.equal(S.get(1).size,N)
 for(let p of reps)check(step(by(B,p),0),B)
 assert(parts[1].includes(2))
 const h=degrees[1]*S.get(2).size
 assert.equal(h,N*352)
 console.log('S27',st.size,'noncentral',g,'H',h,'G',h*total())
 const reached=new Set([1])
 for(let i of reached)for(let j=0;j<54;j++)reached.add(line(target[54*i+j]))
 assert.equal(reached.size,X.length)
 console.log('transitive rows',reached.size)

}
compress(34)
