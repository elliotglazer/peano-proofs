import assert from 'node:assert/strict'

export function orbit(T,point,U){
  const L=[point],paths=new Array(T[0].length)
  paths[point]=[]
  for(const x of L)for(const j of U){
    const y=T[j][x]
    if(!paths[y]){paths[y]=paths[x].concat(j);L.push(y)}
  }
  return {L,paths}
}
export function parts(T,U){
  const seen=new Uint8Array(T[0].length),out=[]
  for(let j=0;j<seen.length;j++)if(!seen[j]){
    const {L}=orbit(T,j,U)
    for(const x of L)seen[x]=1
    out.push([j,L.length])
  }
  return out
}
export function apply(T,x,w){for(const j of w)x=T[j][x];return x}
export function countSignatures(T,words,m,cap){
  const start=Array.from({length:m},(_,i)=>i),L=[start]
  const seen=new Set([start.join('.')])
  for(const x of L)for(const w of words){
    const y=x.map(i=>apply(T,i,w)),s=y.join('.')
    if(!seen.has(s)){assert(L.length<cap);seen.add(s);L.push(y)}
  }
  return L.length
}
