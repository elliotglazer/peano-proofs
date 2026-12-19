// Heisenberg examples for Three.md. Work in the group algebra over F_3.
// The automorphism has order three. Its matrix on the regular module
// is intentionally not quadratic. The proof shows that a quadratic
// matrix inducing this action would force a nonzero element to vanish.
import assert from "node:assert/strict";
const mod = (x,n) => ((x%n)+n)%n;
const unwanted = [[0,1],[0,2],[1,1],[2,2],[1,2]];

function test(r) {
  // (v,t)(w,s) = (v+w, t+s+det(v,w)). The matrix [[0,-1],[1,-1]]
  // has determinant one, order three and fixes the center pointwise.
  const encode = (a,b,t) => mod(a,r)+r*mod(b,r)+r*r*mod(t,r);
  const decode = x => [x%r,Math.floor(x/r)%r,Math.floor(x/(r*r))];
  const auto = x => { const [a,b,t]=decode(x); return encode(-b,a-b,t); };
  const mul = (x,y) => {
    const [a,b,t]=decode(x), [c,d,s]=decode(y);
    return encode(a+c,b+d,t+s+a*d-b*c);
  };
  const inverse = x => { const [a,b,t]=decode(x); return encode(-a,-b,-t); };
  const conj = (x,g) => mul(inverse(g),mul(x,g));
  const comm = (x,g) => mul(inverse(x),conj(x,g));
  const zpart = x => {
    assert.equal(x%(r*r),0);
    return Math.floor(x/(r*r));
  };
  const linear = (items) => {
    const out=new Map();
    for (const [g,a] of items) {
      const c=mod((out.get(g)??0)+a,3);
      if (c===0) out.delete(g);
      else out.set(g,c);
    }
    return out;
  };
  const project = (A,g,c) => linear([...A].flatMap(([h,a])=>
      [[conj(h,g),a],[mul(h,c),-a]]));
  const timesOneMinus = (A,z) => linear([...A].flatMap(([h,a])=>
      [[h,a],[mul(h,z),-a]]));
  const order=r**3;
  for (let x=0;x<order;++x) {
    assert.equal(mul(x,inverse(x)),0);
    assert.equal(auto(auto(auto(x))),x);
    for (const h of [1,r,r*r]) assert.equal(auto(mul(x,h)),mul(auto(x),auto(h)));
  }

  let choices=0, projected=0;
  // The central coordinate of t cancels in t^-1 t^x.
  for (let t=1;t<r*r;++t) {
    const y=mul(inverse(t),auto(t));
    assert(y%(r*r)!==0);
    const ys=[y,auto(y),auto(auto(y))];
    assert.equal(ys.reduce(mul,0),0);
    const terms=ys.flatMap(a=>ys.map(b=>[mul(a,b),1]));
    const square=linear(terms);
    const y2=mul(y,y);
    assert.equal(square.get(y2),1);

    // For each of the five ratios, find a witness for every nonidentity
    // central value. It suffices to test the s-axis and t-axis.
    const witnesses=unwanted.map(([i,j])=>{
      const result=Array(r);
      const monomial=mul(ys[i],ys[j]);
      for (let k=1;k<r;++k) {
        for (const g of [k,k*r]) {
          const c=comm(monomial,g), d=comm(y2,g);
          const b=zpart(mul(c,inverse(d)));
          result[b]=[g,c,d];
        }
      }
      for (let b=1;b<r;++b) assert(result[b]);
      return result;
    });
    for (let b=1;b<r;++b) {
      const z=encode(0,0,b);
      let A=square, base=y2;
      for (const list of witnesses) {
        const [g,c,d]=list[b];
        A=project(A,g,c);
        base=mul(base,d);
        ++projected;
      }
      let expected=new Map([[base,1]]);
      for (let i=0;i<5;++i) expected=timesOneMinus(expected,z);
      assert(expected.size>0);
      assert.deepEqual(A,expected);
      ++choices;
    }
  }
  assert.equal(choices,(r*r-1)*(r-1));
  console.log("Heisenberg",{r,order,choices,projected});
}
for (const r of [5,7,11,13,17,19,23]) test(r);
