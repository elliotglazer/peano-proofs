// Replay the integral triality invariant using all coefficients, including absent triples.
import { readFileSync } from 'node:fs'
const source=readFileSync(new URL('../Triality-review/projection-direct.tex',import.meta.url),'utf8')
const C=[0,1,2,3].map(i=>[0,1,2,3].map(j=>i===j?2:i===2||j===2?-1:0))
const refl=(x,j)=>x.map((a,i)=>a-x[j]*C[j][i])
function orbit(j){
 let out=[C[j].map((_,i)=>+(i===j))], keys=new Set(out.map(String))
 for (const x of out) for (let i=0;i<4;++i){
  const y=refl(x,i)
  if(!keys.has(String(y))) {keys.add(String(y));out.push(y)}
 }
 return out
}
const W=[3,1,0].map(orbit)
const check=b=>{if(!b)throw Error("failed")}
function audit(src){
 const T=Array(512).fill(0)
 for(const m of src.matchAll(/^ ([0-7])&([+-][0-7]{2}&[+-][0-7]{2}&[+-][0-7]{2}&[+-][0-7]{2})/gm)){
   for(const p of m[2].split('&'))T[m[1]*64+p[1]*8+Number(p[2])]=p[0]==='+'?1:-1
 }
 let num=0,total=0
 for(let k=0;k<512;++k){
   const ii=[k>>6,(k>>3)%8,k%8]
   const X=W.map((l,j)=>l[ii[j]])
   check(Boolean(T[k])===C.every((_,j)=>X[0][j]+X[1][j]+X[2][j]===0))
   num+=Math.abs(T[k])
   for(let j=0;j<4;++j)for(const s of [1,-1]){
     const moves=X.map((x,i)=>x[j]===-s?(W[i].map(String).indexOf(String(refl(x,j)))-ii[i])*8**(2-i):null)
     const c=[0,0,0,0]
     for(let a=1;a<8;++a){
       const pick=moves.filter((_,i)=>a>>i&1)
       if(pick.includes(null)) continue
       c[pick.length]+=T[k+pick.reduce((x,y)=>x+y)]
     }
     check(c.every(x=>x===0));total++
   }
 }
 const masks=[1,2].map(i=>Array.from({length:8},(_,j)=>T.reduce((m,t,k)=>m|(t&&Math.floor(k/8**(2-i))%8===j?(1<<(k>>6)):0),0)))
 check(masks.every(a=>new Set(a).size===8))
 // Left and right vertices are numbered 0..7 and 8..15.
 const edges=T.flatMap((t,k)=>t?[[k>>3&7,8+k%8]]:[])
 const reached=new Set([0])
 for(const j of reached) for(const [u,v] of edges){
   if(j===u)reached.add(v)
   if(j===v)reached.add(u)
 }
 check(reached.size===16&&masks.flat().every(x=>x.toString(2).replaceAll('0','').length===4))
 const left=masks[0]
 check(left.every(m=>(m&142)!==0)&&left[0]===240)
 return [W.map(w=>w.length),num,total,masks]
}
console.log(JSON.stringify(audit(source)))
for (const [before,after] of [['+47&','-47&'],['+47&','+57&']]){
 let failed=false
 try{audit(source.replace(before,after))}catch(e){if(e.message!=='failed')throw e; failed=true}
 check(failed)
 console.log('rejected',before,after)
}
