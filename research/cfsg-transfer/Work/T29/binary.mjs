import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const read=(path,digest)=>{
  const raw=readFileSync(new URL('../../'+path,import.meta.url))
  if(digest) assert.equal(createHash('sha256').update(raw).digest('hex'),digest)
  return JSON.parse(raw)
}
export const words=read('Shared/catalogue_data/words.json','49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198').rows

export function binary(n){
  assert(Number.isInteger(n)&&n>0&&n<31)
  const id=Array.from({length:n},(_,j)=>1<<j)
  function row(x,A){
    let y=0
    while(x){const b=x&-x; y^=A[31-Math.clz32(b)];x^=b}
    return y
  }
  const mul=(A,B)=>A.map(x=>row(x,B))
  const eq=(A,B)=>A.every((x,i)=>x===B[i])
  function inv(A){
    const X=A.slice(),Y=id.slice()
    for(let j=0;j<n;j++){
      let k=j
      while(k<n&&!(X[k]&id[j]))k++
      assert(k<n)
      for(const M of [X,Y])[M[k],M[j]]=[M[j],M[k]]
      for(let i=0;i<n;i++)if(i!==j&&X[i]&id[j]){X[i]^=X[j];Y[i]^=Y[j]}
    }
    assert(eq(X,id)&&eq(mul(Y,A),id)&&eq(mul(A,Y),id))
    return Y
  }
  function act(A,v){
    let w=0
    for(let j=0;j<n;j++){
      let x=A[j]&v
      x^=x>>>16;x^=x>>>8;x^=x>>>4
      w|=((0x6996>>>(x&15))&1)<<j
    }
    return w
  }
  const signed=G=>G.flatMap(x=>[x,inv(x)])
  const word=(W,w)=>Array.from(w).reduce((x,j)=>{assert(W[j]);return mul(x,W[j])},id)
  const text=(W,w)=>word(W,Array.from(w,c=>'aAbBcCdDeEfFgGhH'.indexOf(c)))
  function check(G,entry){
    assert.equal(G.length,entry.generators)
    for(const g of G)assert(g.length===n&&g.every(x=>Number.isInteger(x)&&x>=0&&x<2**n))
    const W=signed(G)
    assert(!eq(mul(G[0],G[1]),mul(G[1],G[0])))
    for(const w of entry.words)assert(eq(word(W,w),id))
    return W
  }
  function packed(d){
    assert(d.p===2&&d.n===n)
    return d.out.map(s=>{
      const B=Buffer.from(s,'base64')
      assert(B.length===Math.ceil(n*n/8)&&B.toString('base64')===s)
      const A=new Array(n).fill(0)
      for(let j=0;j<B.length*8;j++)if(B[j>>3]&(1<<(j&7))){
        assert(j<n*n)
        A[Math.floor(j/n)]|=1<<(j%n)
      }
      return A
    })
  }
  return {n,id,row,mul,inv,act,eq,signed,word,text,check,packed}
}
export function conway(i){
  assert(i===16||i===17)
  const K=binary(22)
  let G
  if(i===16){
    const c=read('B7/data/sporadic.json','72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75').Co2
    assert.deepEqual(c.words,words[16].words)
    G=c.seeds.map(M=>M.map(s=>{
      assert(/^[01]{22}$/.test(s))
      return parseInt(Array.from(s).reverse().join(''),2)
    }))
  }else G=K.packed(read('B6/rank-data.json','dbcfd6ae9155a36900767df33b5a40d34851183703c76390785a647efbe5727d').groups.Co3)
  return {...K,G,W:K.check(G,words[i])}
}
