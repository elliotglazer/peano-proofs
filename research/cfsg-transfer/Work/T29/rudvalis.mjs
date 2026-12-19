// The seven involutions are conjugates of c by the two-letter subgroup.
import assert from 'node:assert/strict'
import {presentation,enumerate} from './cosets.mjs'
const P=presentation(12)
const alphabet=P.names
const e='0123456',a='1403265',b='3520416'
const mul=(x,y)=>[...x].map(i=>y[i]).join('')
const inv=x=>[...x].map((_,j)=>x.indexOf(String(j))).join('')
const Ky=[a,b,inv(a)],K=[e]
for(let x of K)for(let y of Ky){
 let z=mul(x,y)
 if(!K.includes(z))K.push(z)
}
assert.equal(K.length,168)
function raw(w){
 let X='',g=e
 for(let j of w){
   const c=alphabet[j]
   if(c==='c')X+=inv(g)[0]
   else g=mul(g,c==='a'?a:c==='A'?inv(a):b)
 }
 return [X,g]
}
const R0=P.rels.map(raw).filter(([x,y])=>x.length>2)
const sym=(x,p)=>[...x].map(i=>p[i]).join('')
const conj=(g,p)=>mul(mul(inv(p),g),p)
const rev=x=>x.split('').reverse().join('')
function variants(w,p,K){
 let S=new Set()
 for(let g of K){
   let t=conj(p,g),v=sym(w,g)
   for(let [u,y] of [[v,t],[rev(v),inv(t)]])for(let i=0;i<u.length;i++){
    const s=u.slice(i)+sym(u.slice(0,i),inv(y))
    S.add(s+' '+y)
   }
 }
 return [...S].map(s=>s.split(' '))
}

function table(S,K,R,cap){
 const m=K.length,n=S.length
 const actions=K.map(g=>Uint8Array.from(S,i=>S.indexOf(g[i])))
 const products=K.map(g=>Uint8Array.from(K,h=>K.indexOf(mul(g,h))))
 const index=g=>{const i=K.indexOf(g);assert(i>=0);return i}
 const select=K.map((g,i)=>i).slice(1)
 const G=[],seen=new Set([0])
 for(let i of select)if(!seen.has(i)){
   G.push(i)
   seen.clear();seen.add(0)
   for(let h of seen)for(let x of G)seen.add(products[h][x])
 }
 assert.equal(seen.size,m)
 const rules=Array.from(S,()=>[])
 for(let [w,t] of R){
   let r=Uint8Array.from(w,c=>S.indexOf(c))
   assert(r.every(i=>i<n))
   rules[r[0]].push([r.slice(1),index(inv(t))])
 }
 assert.equal(m,24)
 assert.deepEqual(rules.map(x=>x.length),[108,108,108,108])
 const parent=new Int32Array(cap),edge=new Int32Array(cap*n),todo=[],joins=[]
 let count=0,live=0,scans=0,links=0
 function find(x){
   while(parent[x]){let y=parent[x]-1;if(parent[y])parent[x]=parent[y];x=y}
   return x
 }
 function act(x,g){return x-x%m+products[x%m][g]}
 function block(){
   let x=count
   assert(x+m<=cap,'row cap')
   count+=m;live+=m
   return x
 }
 function slot(x,i,y){
   const k=n*x+i
   if(edge[k]){if(edge[k]!==y+1)joins.push(edge[k]-1,y)}
   else edge[k]=y+1
 }
 function pair(x,i,y){
   x=find(x);y=find(y)
   const z=edge[n*x+i]
   if(z){joins.push(z-1,y);return}
   for(let g=0;g<m;g++){
     const u=find(act(x,g)),v=find(act(y,g)),j=actions[g][i]
     slot(u,j,v);slot(v,j,u)
   }
   links++
   todo.push(x,i,y)
 }
 function settle(){
   while(joins.length){
     let x=find(joins.pop()),y=find(joins.pop())
     if(x===y)continue
     if(x>y){let t=x;x=y;y=t}
     parent[y]=x+1;live--
     for(let i=0;i<n;i++){
       const z=edge[n*y+i]
       if(z)slot(x,i,z-1)
     }
     for(let g of G)joins.push(act(x,g),act(y,g))
   }
 }
 function scan(x,y,w,g){
   let a=find(y),i=0,j=w.length
   while(i<j){
     let t=edge[n*a+w[i]]
     if(!t)break
     a=find(t-1);i++
   }
   let b=find(act(x,g))
   if(i===j){
     if(a!==b){joins.push(a,b);settle()}
     return
   }
   while(i+1<j){
     let t=edge[n*b+w[--j]]
     if(!t)return
     b=find(t-1)
   }
   pair(a,w[i],b)
   settle()
 }
 function drain(){
   settle()
   while(todo.length){
     const y=todo.pop(),i=todo.pop(),x=todo.pop()
     scans++
     for(let [w,g] of rules[i]){scan(x,y,w,g);scan(y,x,w,g)}
   }
 }
 block()
 for(let x=1;x<m;x++)joins.push(0,x)
 settle()
 drain()
 for(let x=0;x<count;x+=m){
   if(parent[x])continue
   for(let i=0;i<n;i++){
     if(parent[x]||edge[n*x+i])continue
     pair(x,i,block())
     drain()
   }
 }
 let check=0
 for(let x=0;x<count;x++){
   let u=find(x)
   for(let g of G)assert.equal(find(act(u,g)),find(act(x,g)))
   if(u!==x)continue
   check++
   for(let i=0;i<n;i++){
     assert(edge[n*x+i])
     const y=find(edge[n*x+i]-1)
     assert(edge[n*y+i]&&find(edge[n*y+i]-1)===x)
   }
 }
 assert.equal(check,live)
 console.log(12,'S4 blocks allocated',count/m,'labels',count,'live',live,'links',links)
 assert.equal(scans,links)
 assert.equal(scans,89981)
 return {count,live}
}
function subset(S,cap,rs=R0){
 const G=K.filter(g=>[...S].every(i=>S.includes(g[i])))
 const R=rs.flatMap(([w,g])=>variants(w,g,K)).filter(([w,g])=>[...w].every(i=>S.includes(i))&&G.includes(g))
 return table(S,G,R,cap)
}

assert.equal(alphabet,'abcA')
assert.equal(enumerate(P,'ab','',178,168),168)
const index=enumerate(P,'abc','ac',109762,8120)
for(const w of P.rels)if(!w.includes(2)){
  const [v,h]=raw(w)
  assert(v===''&&h===e)
}
const D=[e]
for(let g of D)for(let t of [mul(mul(b,a),b),mul(mul(inv(a),b),a)]){
 const h=mul(g,t)
 if(!D.includes(h))D.push(h)
}
assert.equal(D.length,24)
assert(D.every(g=>g[0]==='0'))
for(const w of ['cbAbcbab','cAbacAba'])assert(P.rels.some(z=>z.join()===P.codes(w).join()))
assert.deepEqual(R0,[
 ['4604604604604','6231054'],
 ['3656535656','4213056'],
 ['621216540405','4213056'],
 ['2410241024','4213056'],
 ['241241424104101410210201','2043165']])
assert([...('0124')].every(i=>'0124'.includes(a[i])))
assert.throws(()=>subset('0124',48),/row cap/)
const {live,count}=subset('0124',1394472)
assert.equal(live,748800)
assert.equal(count,1394472)
assert.equal(index*24*live,145926144000)
console.log(12,'upper',index*24*live)
