// Bounded numerical cross-checks for the subgroup algorithms in B6.
// The arithmetic tests use only data and routines already included in the papers.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {range,mul,inv,eq,chain,close,key,elementary} from '../../../B6/permutation.mjs';
import {strongOrder} from '../../../B6/strong-order.mjs';
import {checkedTuple} from '../../../B5/tuple.mjs';
const data=p=>JSON.parse(readFileSync(new URL('../../../'+p,import.meta.url),'utf8'));
const rows=data('Shared/catalogue_data/words.json').rows;
const tuple=data('B5/eights.json');
tuple.M11={perms:['3498705a162','758634921a0'].map(x=>[...x].map(c=>parseInt(c,16)))};
tuple.J2=data('B6/j2-data.json');
const fromWords=words=>words.map(w=>w.map(i=>String.fromCharCode((i&1?65:97)+(i>>1))).join(''));
function reject(label,test){
  assert.throws(test);
  console.log('rejected',label);
}
const expected={M11:7920,M12:95040,M22:443520,M23:10200960,M24:244823040,J2:604800};
for(const [name,size] of Object.entries(expected)){
  const row=rows.find(x=>x.name===name), words=fromWords(row.words);
  const {id,gens}=checkedTuple(name,tuple[name],{[name]:words});
  const low=chain(gens);
  const strong=strongOrder(gens,id,{id,mul,eq,inv,act:(g,x)=>g[x]});
  assert.equal(low.size,size);assert.equal(strong.size,size);
  console.log(name,'matching stabilizer orders',size);
  if(name==='M11'){
    assert.equal(close(gens,size).L.length,size);
    reject('altered relator',()=>checkedTuple(name,tuple[name],{[name]:[words[0]+'a',...words.slice(1)]}));
    const bad=structuredClone(tuple[name]);bad.perms[1][0]=bad.perms[1][1];
    reject('duplicate permutation entry',()=>checkedTuple(name,bad,{[name]:words}));
    reject('short base',()=>strongOrder(gens,[0],{id,mul,eq,inv,act:(g,x)=>g[x]}));
    const trans=range(id.length);[trans[1],trans[2]]=[trans[2],trans[1]];
    reject('odd permutation membership',()=>strongOrder(gens,id,{id,mul,eq,inv,act:(g,x)=>g[x]},100,[trans]));
    assert(!low.has(trans));
  }
}
// Independent all-subgroup check of the invariant-flag enumeration on D8 x C2.
const G=close([[1,2,3,0,4,5],[0,3,2,1,4,5],[0,1,2,3,5,4]],16);
assert.equal(G.L.length,16);
const labels=L=>L.map(key).sort().join('');
const normal=new Set();
const all=G.L.filter(x=>eq(mul(x,x),G.L[0]));
for(let i=1;i<2**all.length;i+=2){
  const A=all.filter((_,j)=>i&(1<<j)),set=new Set(A.map(key));
  if(!A.every(x=>A.every(y=>set.has(key(mul(x,y))))))continue;
  if(!G.L.every(g=>A.every(x=>set.has(key(mul(mul(g,x),inv(g)))))))continue;
  normal.add(labels(A));
}
assert.deepEqual(new Set(elementary(G).map(T=>labels(T.L))),normal);
console.log('D8 x C2 normal elementary groups, both methods',normal.size);
