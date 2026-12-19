import assert from 'node:assert/strict'
import {presentation,enumerate} from './cosets.mjs'
import {orbit,parts,apply,countSignatures} from './orbits.mjs'
const p=presentation(13)
assert.equal(p.names,'abcdefg')
const r=enumerate(p,'abde','',60,60)
const s=enumerate(p,'abcde','abde',17494,10080)
const t=enumerate(p,'abcdef','abcde',1396,416)
const T=enumerate(p,'abcdefg','abcdef',5923,1782,true)
const K=p.alphabet('abcde'),H=p.alphabet('abcdef'),M=p.alphabet('abcdefg')
assert.equal(orbit(T,0,M).L.length,1782)
assert(H.every(g=>T[g][0]===0))
assert.deepEqual(parts(T,H),[[0,1],[1,1365],[47,416]])
const A=orbit(T,47,H).L
assert(A.includes(995)&&K.every(g=>T[g][995]===995))
const index=new Map(A.map((x,i)=>[x,i]))
const W=K.map(g=>A.map(x=>index.get(T[g][x])))
const d=parts(W,K).map(t=>t[1]).sort((a,b)=>a-b)
assert.deepEqual(d,[1,100,315])
const L=orbit(T,47,K).L
assert.equal(L.length,100)
const pos=new Map(L.map((x,i)=>[x,i]))
const V=K.map(g=>L.map(x=>pos.get(T[g][x])))
const U=['dedcdcededcdedaba','ababedadebaba','abdedcbabdecdbcde',
         'edcbdcedcdecdbcde','c','adedcbadcdecdabcdeda','edcbdcedadecdbcde'].map(p.codes)
assert(U.every(w=>w.every(j=>K.includes(j))&&apply(V,0,w)===0))
const X=U.map(w=>L.map((_,j)=>apply(V,j,w)))
assert.deepEqual(parts(X,U.map((_,i)=>i)),[[0,1],[1,63],[3,36]])
assert.equal(countSignatures(V,U,4,6048),6048)
assert.equal(100*6048,r*s)
assert.equal(T[0].length*t*s*r,448345497600)
console.log(13,'nested orbits 1782 416 100, stabilizer signatures 6048, order',T[0].length*t*s*r)
for(const [n,x,y] of [[100,36,63],[416,100,315],[1782,416,1365]]){
  assert(n===1+x+y&&n%(1+x)&&n%(1+y))
}
const q={...p,rels:p.rels.concat([p.codes('ab')])}
assert.equal(enumerate(q,'abcde','',19,1),1)
assert.throws(()=>countSignatures(V,U,4,6047))
assert.throws(()=>enumerate(p,'abcde','abde',100,10080))
assert.throws(()=>assert.equal(apply(V,0,p.codes('a')),0))
console.log(13,'three primitive tests, 3 rejections')
