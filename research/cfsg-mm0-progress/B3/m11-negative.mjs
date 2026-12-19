// Corrupt the proof in memory. The original file stays unchanged.
import {verify} from './m11-verify.mjs'
import {readFileSync} from 'node:fs'
import {strict as assert} from 'node:assert'

const data=readFileSync(new URL('m11-proof.json',import.meta.url))
function reject(name,change) {
  const proof=JSON.parse(data)
  change(proof)
  assert.throws(()=>verify(Buffer.from(JSON.stringify(proof))),{code:'ERR_ASSERTION'})
  console.log('rejected',name)
}
reject('first letter outside alphabet',p=>{p.events[0]=[0,-5]})
reject('undefined starting row',p=>{p.events[0]=[1,-1]})
reject('cyclic scan before premises',p=>{p.events[0]=[0,0]})
reject('truncated proof',p=>{p.events.length=10000})
reject('generator images exchanged',p=>{p.images.reverse()})
reject('trivial image satisfying both relators',p=>{p.images.fill('0123456789a')})
