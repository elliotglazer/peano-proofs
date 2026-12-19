import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {range,mul,key,inv,eq,close,chain,central,elementary,stabilizer} from './permutation.mjs';
import {checkedTuple} from '../B5/tuple.mjs';
const data=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const tuples=data('../B5/eights.json'),words=data('../Shared/catalogue_data/words.json').rows;
const tests=data('./mathieu-data.json');
tests.J2=tuples.J2=data('./j2-data.json');
const fromWords=W=>W.map(w=>w.map(j=>String.fromCharCode((j%2?65:97)+(j>>1))).join(''));
const expected={M12:95040,M22:443520,M23:10200960,M24:244823040,J2:604800};
for(const name of Object.keys(expected)){
  const d=tests[name],row=words.find(r=>r.name===name);
  const {gens}=checkedTuple(name,tuples[name],{[name]:fromWords(row.words)});
  assert.equal(row.generators,gens.length);
  const G=chain(gens);
  assert.equal(G.size,expected[name]);
  for(const x of [...d.U,...(d.g??[])]){
    assert.deepEqual(x.slice().sort((a,b)=>a-b),G.id);
    assert(G.has(x));
  }
  const v=G.size&-G.size,U=close(d.U,v);
  assert.equal(U.L.length,v);
  if(d.g){
    const Z=central(U,U.gens),Phi=close(U.L.map(x=>mul(x,x)),v);
    const Y=central(name==='M12'?U:Phi,Phi.L);
    assert.equal(Z.length,2);
    assert.equal(Y.length,16);
    const normals=name==='M12'?[Y,Z]:[Z,Y];
    for(const [i,g] of d.g.entries()){
      const gi=inv(g),D=new Set(normals[i].map(key));
      for(const x of normals[i])assert(D.has(key(mul(mul(g,x),gi))));
    }
    const orders=d.g.map(x=>chain(U.gens.concat([x])).size);
    assert.equal(chain(U.gens.concat(d.g)).size,G.size);
    console.log(name,'order, Sylow, Phi, Z, Y, two overgroups',G.size,v,Phi.L.length,Z.length,Y.length,orders);
  }else{
    const E=elementary(U),selected=E.filter(t=>name==='J2'?t.L.length>1:t.L.length===16);
    assert.deepEqual(E.map(t=>t.L.length),name==='J2'?[1,2,4]:[1,2,4,8,8,16,16]);
    const normalizers=selected.map(T=>{
      const act=(g,L)=>{const b=inv(g);return L.map(t=>mul(mul(g,t),b));};
      const label=L=>L.map(key).sort().join('');
      const N=stabilizer(gens,T.L,act,label,2000);
      assert(N);assert.equal(chain(N.gens).size*N.orbit.length,G.size);
      for(const g of N.gens)assert.equal(label(act(g,T.L)),label(T.L));
      return N;
    });
    const orders=normalizers.map(N=>G.size/N.orbit.length).sort((a,b)=>a-b);
    assert.deepEqual(orders,name==='M22'?[1920,5760]:name==='J2'?[1152,1920]:[5760,40320]);
    assert.equal(chain(normalizers.flatMap(N=>N.gens)).size,G.size);
    console.log(name,'order, Sylow, normal elementary sizes, normalizer orders',G.size,v,E.map(t=>t.L.length),orders);
  }
}
