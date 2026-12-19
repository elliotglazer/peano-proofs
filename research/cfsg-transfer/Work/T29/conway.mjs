// The two images on 22-dimensional binary columns.
import assert from 'node:assert/strict'
import {conway, words} from './binary.mjs'
import {strongOrder} from '../../B6/strong-order.mjs'
import {readFileSync} from 'node:fs'
for(const [i,base,sizes,expected] of [
  [16,[40,2102148,32776,3408435,1966084,36864],
      [2300,891,896,192,10,12],42305421312000],
  [17,[1,3736709,3652222,1000586,526080],
      [11178,4125,28,64,6],495766656000]
]){
  const K=conway(i),{G,W,mul,inv}=K
  const extra=JSON.parse(readFileSync(new URL('odd.json',import.meta.url),'ascii'))
  const members=i===16 ? [...extra[3].f,...extra[5].s,...extra[5].f]:[]
  assert.equal(members.length,i===16?8:0)
  for(const m of members)assert(m.length===22&&m.every(x=>Number.isInteger(x)&&x>=0&&x<2**22))
  const info=strongOrder(G,base,K,12000,members)
  assert.deepEqual(info.sizes,sizes)
  assert.equal(info.size,expected)
  console.log(i,'relations',words[i].words.length,'orbit lengths',...info.sizes,
              'extensions',info.rounds,'order',info.size)
  if(i===16){
    console.log(i,'verified members',members.length)
    assert.throws(()=>strongOrder(G,base,K,12000,[new Array(22).fill(0)]))
    const keys=new Set([G[0].join(',')])
    const elements=[G[0]]
    for(const x of elements)for(let j=0;j<G.length;j++){
      const v=mul(mul(G[j],x),W[2*j+1]),s=v.join(',')
      if(!keys.has(s)){
        assert(elements.length<56925)
        elements.push(v)
        keys.add(s)
      }
    }
    assert.equal(elements.length,56925)
    console.log(i,'first involution class',elements.length,'centralizer',info.size/elements.length)
  }
  assert.throws(()=>K.check(G,{generators:G.length,words:[[0]]}))
  assert.throws(()=>K.check(G.map(()=>K.id),words[i]))
  assert.throws(()=>inv([...K.id.slice(1),K.id[1]]))
  assert.throws(()=>strongOrder(G,[base[0]],K,12000))
  assert.throws(()=>strongOrder(G,base,K,10))
}
console.log('rejected 2 false relations, 2 trivial images, 2 singular matrices, 2 short bases, 2 orbit caps')
