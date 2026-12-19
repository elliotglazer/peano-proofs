// Binary compatibility of the two native short modules with adjoint root formulas.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const {F4}=JSON.parse(readFileSync(new URL('../../../B6/half-data.json',import.meta.url)));
const indices=[0,1,2,3],unit=indices.map(i=>indices.map(j=>+(i===j)));
const key=v=>v.join(','),equal=(v,w)=>v.every((a,i)=>a===w[i]);
const mul=(A,B)=>A.map(x=>{
  let v=0;while(x){const b=x&-x;v^=B[31-Math.clz32(b)];x-=b;}return v;
});
const sum=(A,B)=>A.map((x,i)=>x^B[i]);
const row=(w,i,z)=>w.map((x,j)=>x+z*+(i===j));
const choose=(n,r)=>r===0?1:choose(n-1,r-1)*n/r;
const close=(start,shift,limit)=>{
  const all=new Map(start.map(v=>[key(v),v]));
  for(const v of all.values())for(const i of indices){
    const b=shift(v,i);all.set(key(b),b);assert(all.size<=limit);
  }
  return [...all.values()];
};
function independent(vectors){
  const pivots=new Map();
  for(const A of vectors){
    let w=A;while(w.some(Boolean)){
      const i=w.findIndex(Boolean),b=31-Math.clz32(w[i]),k=i*32+b;
      if(!pivots.has(k)){pivots.set(k,w);break;}
      w=sum(w,pivots.get(k));
    }
    if(!w.some(Boolean))return false;
  }
  return true;
}
function verify(type,C,mut=''){
  const half=type==='F4';
  const weightReflection=(v,i)=>v.map((x,j)=>x-v[i]*C[i][j]);
  const reflection=(v,i)=>row(v,i,-v.reduce((s,x,j)=>s+x*C[j][i],0));
  const roots=close(unit,reflection,48),known=new Set(roots.map(key));
  const weights=half?F4.weights:close([unit[3],unit[1],unit[0]],weightReflection,24);
  assert.equal(roots.length,half?48:24);
  const n=weights.length;assert.equal(n,half?26:24);
  const I=weights.map((_,i)=>1<<i),Z=I.map(()=>0);
  const H=indices.map(j=>weights.map((v,i)=>(v[j]&1)<<i));
  const fromTriples=terms=>{const A=Z.slice();for(const [i,j,c] of terms)A[i]^=(c&1)<<j;return A};
  function letter(i,d){
    if(half)return F4.roots.find(([s,j])=>s===d&&i===j).slice(2).map(fromTriples);
    const A=Z.slice();
    for(const [j,v] of weights.entries())if(v[i]===-d){
      const w=weightReflection(v,i),k=weights.findIndex(x=>equal(x,w));
      assert(k>=0);A[k]^=1<<j;
    }
    return [I,A];
  }
  const atOne=(i,s)=>letter(i,s).reduce(sum);
  const W=indices.map(i=>mul(mul(atOne(i,1),atOne(i,-1)),atOne(i,1)));
  const D=new Map(unit.map((v,i)=>[key(v),{v,A:letter(i,1)[1]}]));
  for(const {v,A} of D.values())for(const i of indices){
    const w=reflection(v,i),k=key(w),B=mul(mul(W[i],A),W[i]);
    if(D.has(k))assert(equal(D.get(k).A,B));else D.set(k,{v:w,A:B});
    assert(D.size<=roots.length);
  }
  const root=v=>D.get(key(v)).A;
  const basis=H.concat(roots.map(root));
  assert(independent(basis));
  assert(!independent(basis.concat([H[0]])));
  let count=0;
  for(const i of indices)for(const d of [1,-1]){
    const X=letter(i,d),a=unit[i].map(x=>d*x),b=unit[i].map(x=>-d*x);
    assert(equal(root(a),X[1]));
    for(const [j,A] of basis.entries()){
      const expected=[A,Z,Z,Z,Z];
      if(j<4){if((mut==='transpose'?C[j][i]:C[i][j])&1)expected[1]=root(a);}
      else{
        const v=roots[j-4];
        if(equal(v,b)){expected[1]=H[i];if(mut!=='delete')expected[2]=root(a);}
        else if(!equal(v,a)){
          let down=0;
          while(known.has(key(row(v,i,-d*(down+1)))))down++;
          for(let m=1;known.has(key(row(v,i,d*m)));m++){
            assert(m<=2);if(choose(down+m,m)%2!==0)expected[m]=root(row(v,i,d*m));
          }
        }
      }
      const actual=[Z,Z,Z,Z,Z];
      for(const [u,B] of X.entries())for(const [v,M] of X.entries())
        actual[u+v]=sum(actual[u+v],mul(mul(B,A),M));
      for(let m=0;m<=4;m++){assert(equal(actual[m],expected[m]));count++;}
    }
  }
  console.log(type,'native',n,'basis',basis.length,'coefficient matrices',count);
}
const D=[[2,0,-1,0],[0,2,-1,0],[-1,-1,2,-1],[0,0,-1,2]];
const F=[[2,-1,0,0],[-1,2,-2,0],[0,-1,2,-1],[0,0,-1,2]];
verify('D4',D);verify('F4',F);
assert.throws(()=>verify('D4',D,'delete'));
assert.throws(()=>verify('F4',F,'delete'));
assert.throws(()=>verify('F4',F,'transpose'));
console.log('rejected three formula mutations and duplicate basis vectors');
