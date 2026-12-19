// Numerical verification of the quotient graph and the Laurent torus identity.
// The input is the half certificate cited by the v2 paper, §23.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const cert=read('half-certificate.json'), extract=read('../../../B6/half-data.json');
assert.equal(cert.revision,'8da081f38942c3b2b4930ac863f772106d6ef9d8');
assert.equal(cert.revision,extract.revision);
const range=n=>Array.from({length:n},(_,i)=>i);
const spec={C2:[4,2,5,[2,1]],G2:[7,3,14,[3,1]],F4:[26,2,52,[1,1,2,2]]};

function test(name,data){
  const {n,p,basis,roots,exponents,weights}=data;
  assert.deepEqual([n,p,basis.length,exponents],spec[name]);
  const r=exponents.length,N=range(n),J=range(basis.length);
  const blank=(width=n)=>Array.from({length:n},()=>Array(width).fill(0));
  function from(list,width=n){
    const M=blank(width);
    for(const [i,j,c] of list){
      assert(Number.isInteger(i)&&i>=0&&i<n&&Number.isInteger(j)&&j>=0&&j<width);
      assert(Number.isInteger(c)&&c!==0&&Math.abs(c)<9);
      assert.equal(M[i][j],0);
      M[i][j]=c;
    }
    return M;
  }
  function add(A,B,c=1){
    for(const i of N)for(let j=0;j<A[i].length;j++)A[i][j]+=c*B[i][j];
    return A;
  }
  function mul(A,B){
    const C=blank(B[0].length);
    for(const i of N)for(const k of N)if(A[i][k])
      for(let j=0;j<B[k].length;j++)C[i][j]+=A[i][k]*B[k][j];
    return C;
  }
  const tr=A=>A.map((_,i)=>A.map(row=>row[i]));
  function congruent(A,B){
    assert.equal(A.length,B.length);
    A.forEach((row,i)=>{
      assert.equal(row.length,B[i].length);
      row.forEach((x,j)=>{
        const y=B[i][j];
        assert(Number.isSafeInteger(x)&&Number.isSafeInteger(y));
        assert(Math.abs(x)<2**30&&Math.abs(y)<2**30);
        assert((x-y)%p===0);
      });
    });
  }
  const I=N.map(i=>N.map(j=>+(i===j)));
  const letters=new Map();
  assert.equal(roots.length,2*r);
  for(const [s,i,...terms] of roots){
    assert([-1,1].includes(s)&&range(r).includes(i)&&terms.length===3);
    const key=s*(i+1);assert(!letters.has(key));
    const [e,a,b]=terms.map(t=>from(t));
    assert.deepEqual(e,I);
    assert.deepEqual(mul(a,a),add(blank(),b,2));
    for(const [A,B] of [[a,b],[b,a],[b,b]])assert.deepEqual(mul(A,B),blank());
    letters.set(key,[e,a,b]);
  }
  const A=basis.map(x=>from(x[0])),v=basis.map(x=>from(x[1],1));
  const piv=J.map(j=>{
    for(const i of N)for(const t of N)
      if(A[j][i][t]===1&&J.every(k=>j===k||A[k][i][t]===0))return [i,t];
    assert.fail('No pivot');
  });
  for(const i of N)assert(v.some(z=>N.every(k=>z[k][0]===+(k===i))));
  let count=0;
  for(const [key,X] of letters){
    const i=Math.abs(key)-1, e=exponents[i];
    const Y=letters.get(Math.sign(key)*(r-i));
    assert.equal(e*exponents[r-1-i],p);
    if(key>0){
      const Z=letters.get(-key);
      const co=range(7).map(()=>blank());
      for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)
        add(co[a-b+c+2],mul(mul(X[a],Z[b]),X[c]),(-1)**b);
      const w=co.reduce((s,t)=>add(s,t),blank());
      const wi=co.reduce((s,t,k)=>add(s,t,(-1)**k),blank());
      assert.deepEqual(mul(w,wi),I);
      assert.deepEqual(mul(w,w),I.map((row,j)=>row.map(x=>x?(-1)**weights[j][i]:0)));
      co.forEach((M,k)=>assert.deepEqual(M,w.map((row,j)=>weights[j][i]===k-2?row:Array(n).fill(0))));
    }
    for(const j of J)for(let degree=1;degree<=Math.max(4,2*e);degree++){
      const lhs=blank();
      for(let a=0;a<3;a++){
        const b=degree-a;
        if(b<0||b>2)continue;
        const dual=name==='F4'?X[b]:tr(X[b]);
        add(lhs,mul(mul(X[a],A[j]),dual),name==='F4'?(-1)**b:1);
      }
      const expanded=blank(),projected=blank(1);
      piv.forEach(([u,w],k)=>{
        const coeff=lhs[u][w];
        if(coeff){add(expanded,A[k],coeff);add(projected,v[k],coeff);}
      });
      congruent(lhs,expanded);
      const rhs=degree%e===0&&degree/e<3?mul(Y[degree/e],v[j]):blank(1);
      congruent(projected,rhs);count++;
    }
  }
  return count;
}
let tests=0;
for(const name of Object.keys(spec)){
  const {basis,...small}=cert[name];assert.deepEqual(small,extract[name]);
  const count=test(name,cert[name]);tests+=count;
  console.log(name,'graph coefficient checks',count,'signed letters',small.roots.length);
}
console.log('graph total',tests);
function negative(name,label,alter){
  const bad=structuredClone(cert[name]);alter(bad);
  assert.throws(()=>test(name,bad),assert.AssertionError);
  console.log('rejected',label);
}
negative('C2','wrong letter entry',x=>x.roots[0][3][0][2]*=-1);
negative('G2','wrong exponents',x=>x.exponents.reverse());
negative('F4','wrong pivot graph',x=>{
  const a=x.basis.find(b=>b[1].length===0);
  a[1]=[[0,0,1]];
});
negative('F4','wrong torus weight',x=>x.weights[0][0]++);
