// Finite coset consequences. Queue and merge steps adapted from B8/co1_checks.mjs.
import assert from 'node:assert/strict'
import {words as rows} from './binary.mjs'

export function presentation(i){
  const {words,generators}=rows[i]
  const letters='abcdefgh'.slice(0,generators)
  const signs=[...letters].map((c,j)=>words.some(w=>w.length===2&&w[0]===2*j&&w[1]===2*j))
  const names=letters+[...letters].map((c,j)=>signs[j]?'':c.toUpperCase()).join('')
  assert(names.length<=16)
  const inv=[...names].map((c,j)=>signs[j]?j:names.indexOf(c===c.toLowerCase()?c.toUpperCase():c.toLowerCase()))
  const numeric=Array.from({length:2*generators},(_,j)=>j%2?inv[j>>1]:j>>1)
  const rels=words.map(w=>w.map(j=>numeric[j]))
  assert(rels.every(w=>w.length&&w.every(j=>0<=j&&j<names.length)))
  assert(inv.every((k,j)=>inv[k]===j))
  const codes=s=>Array.from(s,c=>{const j=names.indexOf(c); assert(j>=0);return j})
  const alphabet=s=>[...new Set(codes(s).flatMap(j=>[j,inv[j]]))]
  return {names,inv,letters,signs,rels,codes,alphabet}
}
export function rotations(rels,idx,inv){
  const R=Array.from(inv,()=>[]),seen=new Set()
  for(const w of rels)if(w.every(a=>idx.includes(a))){
    if(w.length===2&&inv[w[0]]===w[1])continue
    for(let i=0;i<w.length;i++){
      const v=w.slice(i).concat(w.slice(0,i))
      const s=v.join(',')
      if(!seen.has(s)){R[v[0]].push(v.slice(1));seen.add(s)}
    }
  }
  return R
}
export function enumerate(P,alpha,sub,capacity,expected,full=false){
  const {inv,codes,alphabet,rels}=P,idx=alphabet(alpha),h=alphabet(sub)
  assert(h.every(j=>idx.includes(j)))
  const R=rotations(rels,idx,inv)
  const bits=inv.length<=8?3:4,mask=(1<<bits)-1
  assert(capacity>0&&capacity<2**(30-bits))
  const edges=new Uint32Array((capacity+1)<<bits),rep=new Uint32Array(capacity+1)
  let count=1,live=1
  rep[1]=1
  function find(x){
    while(rep[x]!==x){rep[x]=rep[rep[x]];x=rep[x]}
    return x
  }
  const pending=[],conflicts=[]
  function merge(x,y){
    conflicts.push(x,y)
    while(conflicts.length){
      let b=find(conflicts.pop()),a=find(conflicts.pop())
      if(a===b)continue
      if(a>b){let u=a;a=b;b=u}
      rep[b]=a
      live--
      for(const j of idx){
        const v=edges[(b<<bits)+j]
        if(!v)continue
        const t=(a<<bits)+j,w=edges[t]
        if(w){if(w!==v)conflicts.push(v,w)}
        else{edges[t]=v;pending.push(t)}
      }
    }
  }
  function link(x,j,y){
    x=find(x);y=find(y)
    const e=(x<<bits)+j,f=(y<<bits)+inv[j],s=edges[e],t=edges[f]
    if(s)merge(s,y)
    else if(t)merge(t,x)
    else{edges[e]=y;edges[f]=x;pending.push(e)}
  }
  function scan(x,y,w){
    x=find(x);y=find(y)
    let i=0,j=w.length
    for(;i<j;i++){
      const t=edges[(x<<bits)+w[i]]
      if(!t)break
      x=find(t)
    }
    if(i===j){if(x!==y)merge(x,y);return}
    while(i+1<j){
      const t=edges[(y<<bits)+inv[w[--j]]]
      if(!t)return
      y=find(t)
    }
    link(x,w[i],y)
  }
  function drain(){
    while(pending.length){
      const z=pending.pop(),j=z&mask,x=z>>>bits,y=edges[z]
      for(const w of R[j])scan(y,x,w)
      if(x!==y||j!==inv[j])for(const w of R[inv[j]])scan(x,y,w)
    }
  }
  for(const j of codes(sub))link(1,j,1)
  drain()
  for(let x=1;x<=count;x++)for(const j of idx){
    if(rep[x]!==x||edges[(x<<bits)+j])continue
    if(count===capacity)throw Error(JSON.stringify({alpha,sub,x,live,count}))
    count++;live++;rep[count]=count
    link(x,j,count)
    drain()
  }
  const rank=new Uint32Array(count+1)
  let n=0
  for(let x=1;x<=count;x++)if(rep[x]===x){
    for(const j of idx){
      const y=find(edges[(x<<bits)+j])
      assert(y&&find(edges[(y<<bits)+inv[j]])===x)
    }
    rank[x]=++n
  }
  assert.equal(live,n)
  if(expected!==null)assert.equal(live,expected)
  console.log(alpha,sub||'1','live',live,'allocated',count)
  if(!full)return n
  const perms=Array.from(inv,()=>new Uint32Array(n))
  for(let x=1;x<=count;x++)if(rank[x]){
    for(const j of idx)perms[j][rank[x]-1]=rank[find(edges[(x<<bits)+j])]-1
  }
  for(const w of rels)if(w.every(a=>idx.includes(a))){
    for(let t=0;t<n;t++){
      let y=t
      for(const j of w)y=perms[j][y]
      assert.equal(y,t)
    }
  }
  return perms
}
