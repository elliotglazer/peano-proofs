/* A Sylow normalizer calculation on four signed v2 lists.
   Run from cfsg-transfer by node Work/T21/Nine.mjs. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {checkedTuple} from '../../B5/tuple.mjs';

const load = path => readFileSync(new URL('../../'+path,import.meta.url));
const bytes = load('Shared/catalogue_data/words.json');
const sha = createHash('sha256').update(bytes).digest('hex');
assert.equal(sha,'49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198');
const rows = JSON.parse(bytes).rows;
const tuples = JSON.parse(load('B5/eights.json'));
tuples.M11 = {perms:['3498705a162','758634921a0'].map(
  s => [...s].map(x=>parseInt(x,16)))};
const inverse = w => [...w].reverse().map(
  c=>String.fromCharCode(c.charCodeAt(0)^32)).join('');
const data = [
  [0,'M11','baaBBBabA','ABAB',1,''],
  [2,'M22','BabAba','BABABABAbA',1,'abbbabAABBAA'],
  [3,'M23','bbaba','abab',2,''],
  [9,'HS','abbaBababbab','Babbababa',2,'']
];
for (const [i,name,u,v,m,h] of data) {
  const row=rows[i];
  assert.equal(row.name,name);
  assert.equal(row.generators,2);
  const decode=j=>{
    assert(Number.isInteger(j)&&0<=j&&j<4);
    return 'aAbB'[j];
  };
  const rels=row.words.map(w=>w.map(decode).join(''));
  const tuple=checkedTuple(name,tuples[name],{[name]:rels});
  const {gens,id,mul,pow,eq,product,word}=tuple;
  assert.equal(gens.length,row.generators);

  const test=(u,v,m,h)=>{
    const conj = (x,w) => product(word(inverse(w)),x,word(w));
    const g=word(u), t=pow(g,h?2:4);
    assert(!eq(t,id)&&eq(mul(t,t),id));
    const a=pow(mul(t,conj(t,v)),m), b=conj(a,u);
    assert(eq(pow(a,3),id)&&eq(mul(a,b),mul(b,a)));
    const plane=[id,a,pow(a,2)].flatMap(x=>[x,mul(x,b),product(x,b,b)]);
    const idx=x=>plane.findIndex(y=>eq(x,y));
    assert(plane.every((x,j)=>idx(x)===j));
    const matrices=[u,...(h?[h]:[])].map(w=>{
      const f=plane.map(x=>idx(conj(x,w)));
      assert(f.every(j=>j>=0));
      return f;
    });
    const orbit=new Set([3]);
    for (let j of orbit) for (const f of matrices) orbit.add(f[j]);
    assert.equal(orbit.size,8);
    return matrices.map(f=>[f[3],f[1]]);
  };
  const action=test(u,v,m,h);
  assert.throws(()=>test(u,'',m,h),assert.AssertionError);
  if(h)assert.throws(()=>test(u,v,m,u),assert.AssertionError);
  assert.throws(()=>checkedTuple(name,tuples[name],{[name]:[...rels,'a']}),
    assert.AssertionError);
  console.log(name,'relators',rels.length,'images',JSON.stringify(action),
     'orbit 8, controls passed');
}
