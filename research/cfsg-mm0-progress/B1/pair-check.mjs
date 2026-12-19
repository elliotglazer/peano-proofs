// Exact finite checks for paired-characters.md, support-characters.md
// and ordered-pair.md. Run with Node.js, without external packages.
import { strict as assert } from "node:assert";
const range = n => Array.from({length:n}, (_,i)=>i);
const mod=(x,n)=>((x%n)+n)%n;
const primes=range(258).filter(n=>n>=3 && !range(n-2).some(k=>n%(2+k)===0));
let primePairs=0, scalarCandidates=0, gridCosts=0, degreeTests=0;
for (const p of primes) for (const q of primes) if (p>q) {
  const P=BigInt(p), Q=BigInt(q), M=P**Q, N=Q**P;
  const m=(M-1n)/(P-1n), v=(N-1n)/(Q-1n);
  const U=m%(Q)===0n?m/Q:m;
  const num=(Q-2n)*(N/Q-1n), den=(Q-1n)*N/Q;
  const num1=(P-2n)*(M/P-1n), den1=(P-1n)*M/P;
  // Last fraction of the reciprocal character estimate, in both orientations.
  assert.equal((v*(N-v)-(N-1n))*den,N*v*num);
  assert.equal((m*(M-m)-(M-1n))*den1,M*m*num1);
  assert(Q*v>P*m && U>P && v>2n*P*Q*Q && v>4n*P*P);
  assert(p===5 || v>P*P*Q*Q);
  assert((m%Q===0n)===(p%q===1));
  assert(U>P*Q || (p===7 && q===3));
  if(U<=P*Q) assert((U**2n-1n)%(P*Q)!==0n);
  assert(2n*Q*Q<M);
  // Test every possible action-kernel size and denominator allowed by the
  // exact estimate in each orientation. Orders are odd and the scalar
  // quotient has order prime to the complement prime.
  for (const [r,s,k,l,n,d] of [[p,q,M,m,num,den],[q,p,N,v,num1,den1]]) {
    const R=BigInt(r), S=BigInt(s);
    const cap=Number((S*l*d-1n)/(n*(k/R)));
    assert(cap<3*s);
    for(let c=1;c<=cap;c+=2*s) for(let f=1;c*f<=cap;f+=2) {
      if(l%BigInt(f)!==0n || (l/BigInt(f))%S===0n) continue;
      ++scalarCandidates;
      if(r<s) assert(c===1 && f===1);
      else {
        assert(c===1 || (r===5 && s===3 && c===7));
        assert(f===(r%s===1?s:1));
      }
    }
    const split=((R-1n)/2n)**(S-1n);
    if(split*S*d>n*(k/R)) {
      assert(s===3 && r>s);
      assert(split*S*d<2n*n*(k/R));
      if(split%2n && split%3n) {
        assert.equal(r%12,11);
        assert(l<7n*split && split>R);
      }
    }
  }
  // Residual density estimate off the four supports in Proposition 5.2.
  assert(2n*(Q-1n)*U*v-2n*Q*U-2n*P*v>U*v);
  assert(U*M>2n*P*Q*Q);
  if(p===5) assert(((Q-1n)*v-Q)*U>P*Q*Q*v);
  ++primePairs;
  for(let a=-p;a<=p;a++) for(let b=-Math.floor(Math.sqrt(q+1)); b<=Math.floor(Math.sqrt(q+1)); b++) {
    const cost=1+(q-1)*a*a+(p-1)*b*b+(q-1)*(p-1)*(a+b+1)**2;
    if(cost<=q) assert(a===-1 && b===0);
    if(cost<=p && b%2) assert(a===0 && b===-1);
    if(cost<=p*q && a%2 && b%2) {
      assert.equal(cost,p*q);
      assert.equal(Math.abs(a)+Math.abs(b)+Math.abs(a+b+1),3);
    }
    ++gridCosts;
  }
  // The elementary proof bounds the nonlinear gap at e=q, including d=3.
  for(let d=3;d<=301;d+=2) {
    assert((q-1)*(d*d-1)+q>2*q*d);
    ++degreeTests;
  }
}
console.log("Ordered odd prime pairs through 257",primePairs);
console.log("Admissible scalar denominators and kernel orders",scalarCandidates);
console.log("Integral array costs and nonlinear inequalities",gridCosts,degreeTests);

// An independent small matrix model. In the field cases a companion
// matrix of full order p^q-1 is found by a single orbit on all nonzero
// vectors. This gives a logarithm table and the Frobenius permutation.
// In the split case enumerate all determinant-1 diagonal square matrices.
function action(p,q,u,c,split) {
  const M=p**q, V=range(M), v=V.map(x=>range(q).map(i=>Math.floor(x/p**i)%p));
  const code=a=>a.reduceRight((z,t)=>p*z+mod(t,p),0);
  const scale=(k,x)=>code(v[x].map(t=>k*t));
  const add=(x,y)=>code(v[x].map((t,i)=>t+v[y][i]));
  const dot=(a,x)=>v[a].reduce((s,t,i)=>s+t*v[x][i],0)%p;
  const id=Int32Array.from(V), compose=(a,b)=>b.map(x=>a[x]);
  const inv=a=>{let t=Int32Array.from(id);a.forEach((x,i)=>{t[x]=i;});return t;};
  const pow=(a,k)=>{let t=id; for(let i=0;i<k;i++) t=compose(t,a); return t;};
  const fixed=a=>V.filter(x=>a[x]===x);
  let D=[], F;
  if(split) {
    assert.equal(q,3);
    const squares=[...new Set(range(p-1).map(x=>(x+1)**2%p))].sort((a,b)=>a-b);
    for(const a of squares) for(const b of squares) {
      const d=squares.find(x=>a*b*x%p===1);
      assert(d);
      D.push(id.map(x=>code([a*v[x][0],b*v[x][1],d*v[x][2]])));
    }
    F=id.map(x=>code([v[x][1],v[x][2],v[x][0]]));
  } else {
    let exp=[], log;
    for(const relation of v) {
      const step=x=>code(range(q).map(i=>(i?v[x][i-1]:0)+v[x][q-1]*relation[i]));
      log=new Int32Array(M).fill(-1); exp=[];
      let x=1;
      while(x && log[x]===-1) {
        log[x]=exp.length; exp.push(x); x=step(x);
      }
      if(exp.length===M-1 && x===1) break;
    }
    assert.equal(exp.length,M-1);
    for(let k=0;k<u;k++) D.push(id.map(x=>x===0?0:exp[(log[x]+k*((M-1)/u))%(M-1)]));
    F=id.map(x=>x===0?0:exp[(log[x]*p)%(M-1)]);
  }
  assert.equal(D.length,u); assert.deepEqual(D[0],id);
  assert.deepEqual(pow(F,q),id); assert.equal(fixed(F).length,p);
  const basis=range(q).map(i=>p**i);
  const key=a=>basis.map(x=>a[x]).join(",");
  const Dmap=new Map(D.map((a,i)=>[key(a),i]));
  assert.equal(Dmap.size,u);
  const locate=a=>{const i=Dmap.get(key(a));assert.deepEqual(D[i],a);return i;};
  const mult=D.map(d=>D.map(e=>locate(compose(d,e))));
  const sigma=D.map(d=>locate(compose(compose(F,d),inv(F))));
  assert.equal(sigma.filter((x,i)=>i===x).length,1);
  const sc=range(c).find(k=>c===1 || (k>1 && k**q%c===1));
  assert(sc!==undefined);
  const dual=A=>id.map(a=>code(basis.map(x=>dot(a,A[x]))));
  const Fdual=dual(F);
  const s=fixed(F)[1], l=fixed(Fdual).find(a=>dot(a,s)===1);
  assert(l);
  const line=range(p-1).map(k=>scale(k+1,s));
  assert.equal(new Set(D.flatMap(d=>line.map(x=>d[x]))).size,(p-1)*u);
  const J=[];
  for(let k=0;k<q;k++) for(let i=0;i<u;i++) {
    const j=compose(D[i],pow(F,k));
    const ret=range(u).filter(a=>{
      let b=a;
      for(let z=0;z<k;z++) b=sigma[b];
      return mult[i][b]===a;
    });
    assert.equal(ret.length,k===0?(i===0?u:0):1);
    J.push({j,dual:dual(j),sc:sc**k%c,ret,k});
  }
  assert.equal(new Set(J.map(w=>key(w.j))).size,u*q);
  const special=range(p-1).map(j=>scale(j+1,l));
  const orbits=special.map(a=>new Set(J.map(w=>w.dual[a])));
  assert(orbits.every(o=>o.size===u));
  assert.equal(new Set(orbits.flatMap(o=>[...o])).size,u*(p-1));
  let regular=0;
  for(let a=1;a<M;a++) for(let z=0;z<c;z++) {
    let count=0;
    for(const w of J) if(w.dual[a]===a && w.sc*z%c===z) count++;
    if(count===1) regular++;
    if(!z && special.includes(a)) assert.equal(count,q);
  }
  assert.equal(regular===0,!split && c===1 && (p-1)*u===M-1);
  // For each fixed character, compute the values of Ind_FB^S on F
  // as exact polynomials in a primitive p-th root of unity.
  const values=special.map(a=>V.map(x=>{
    const poly=new Int32Array(p);
    for(const d of D) poly[dot(a,d[x])]++;
    poly[0]-=u;
    return poly;
  }));
  for(let a=0;a<special.length;a++) for(let b=0;b<special.length;b++) {
    const poly=new Int32Array(p);
    for(const x of V) for(let i=0;i<p;i++) for(let j=0;j<p;j++)
      poly[mod(i-j,p)]+=values[a][x][i]*values[b][x][j];
    assert(poly.slice(1).every(t=>t===poly[1]));
    assert.equal(poly[0]-poly[1],M*(u*u+(a===b?u:0)));
  }
  // Independently evaluate the power and the returning-coset formula at
  // every element outside PU. In the C=7 extension its norm coordinate
  // vanishes after q powers and the lambda_j ignore that coordinate.
  const Dinv=D.map(inv);
  let mixed=0;
  for(const w of J) if(w.k) {
    const a=w.ret[0];
    assert.equal(range(q).reduce((s,i)=>s+w.sc**i,0)%c,0);
    for(const x of V) {
      let N=0,t=x;
      for(let i=0;i<q;i++) { N=add(N,t); t=w.j[t]; }
      const residue=dot(l,Dinv[a][x]);
      assert.equal(N,D[a][scale(q*residue,s)]);
      if(residue) mixed+=c;
    }
  }
  assert.equal(mixed,(p-1)*(q-1)*M*c*u/p);
  console.log("Action", {p,q,u,c,split,regular,mixed});
}
for(const args of [[5,3,31,1,false],[5,3,31,7,false],[7,3,19,1,false],
                    [3,5,121,1,false],[11,3,25,1,true]]) action(...args);

// Finite exhaustive checks of the multiplicity bound used in (7).
let variance=0;
for(let n=2;n<=10;n++) for(let d=1;d*2<=n;d++)
  for(let a=-2;a<=2;a++) for(let b=-2;b<=2;b++) if(a!==b)
    for(let k=0;k<3**(n-2*d);k++) {
      const x=[...Array(d).fill(a),...Array(d).fill(b),
        ...range(n-2*d).map(i=>Math.floor(k/3**i)%3-1)];
      const V=n*x.reduce((s,v)=>s+v*v,0)-x.reduce((s,v)=>s+v,0)**2;
      let W=0;
      for(let i=0;i<n;i++) for(let j=0;j<i;j++) W+=(x[i]-x[j])**2;
      assert.equal(V,W);
      assert(V>=d*(n-d)); variance++;
    }
console.log("Multiplicity patterns",variance);

// Three singular lines in a split diagonal plane. Enumerate all the
// nonidentity unipotents in GL(2,r) and test the conjugation argument.
let unipotents=0;
for(const r of [5,7,11,13,17,19]) {
  let matrices=0;
  const line=(x,y)=>!mod(x,r)?r:range(r).find(t=>mod(x*t-y,r)===0);
  const singular=[0,r,r-1];
  for(let a=0;a<r;a++) for(let b=0;b<r;b++) for(let c=0;c<r;c++) {
    const d=mod(2-a,r);
    if(mod(a*d-b*c,r)!==1 || (a===1 && b===0 && c===0))continue;
    const perm=range(r+1).map(i=>i===r?line(b,d):line(a+b*i,c+d*i));
    assert.equal(new Set(perm).size,r+1);
    assert.equal(perm.filter((v,i)=>v===i).length,1);
    let hits=0, curr=singular;
    for(let k=1;k<r;k++) {
      curr=curr.map(i=>perm[i]);
      if(curr.some(i=>singular.includes(i))) hits++;
    }
    assert(hits>0); matrices++;
  }
  assert.equal(matrices,r*r-1);
  unipotents+=matrices;
}
console.log("Unipotent matrices on diagonal planes",unipotents);

// Class-two example for the scalar lemma. Work in F_343 with
// primitive x satisfying x^3=x^2+3. The group law on (a,z) adds
// the cocycle a*b^7 on multiplying by (b,w). The generator of E of
// order 57 acts by t,t^8. Its element of order 3 is scalar on the
// abelianization but acts by the square on the center.
{
  const exp=[],log=Array(343).fill(-1);
  let a=1;
  for(let i=0;i<342;i++) {
    assert.equal(log[a],-1);
    log[a]=i; exp.push(a);
    const h=Math.floor(a/49);
    a=(3*h)%7+7*(a%7)+49*((Math.floor(a/7)%7+h)%7);
  }
  assert.equal(a,1);
  const mul=(x,y)=>!x||!y?0:exp[(log[x]+log[y])%342];
  const pow=(x,k)=>!x?0:exp[log[x]*k%342];
  const add=(x,y)=>range(3).reduce((s,i)=>s+7**i*((Math.floor(x/7**i)+Math.floor(y/7**i))%7),0);
  const t=exp[6],omega=pow(t,19),w2=mul(omega,omega);
  assert(omega<7 && omega>1 && w2!==omega);
  for(let i=1;i<57;i++) assert(pow(t,i)!==1 && pow(t,8*i)!==1);
  const comm=new Set();
  let invariant=0;
  for(let x=0;x<343;x++) for(let y=0;y<343;y++) {
    const coc=mul(x,pow(y,7));
    comm.add(add(coc,mul(6,mul(y,pow(x,7)))));
    assert.equal(mul(pow(t,8),coc),mul(mul(x,t),pow(mul(y,t),7)));
    if(!x && !y) continue;
    // Exhaustively power (x,y) by the group law and test B-invariance.
    const xx=mul(omega,x),yy=mul(w2,y);
    let u=0,v=0;
    for(let k=1;k<=7;k++) {
      v=add(add(v,y),mul(u,pow(x,7))); u=add(u,x);
      if(u===xx && v===yy) {
        assert.equal(k,x?omega:w2);
        invariant++;
      }
    }
    assert(u===0 && v===0);
  }
  assert.equal(comm.size,343);
  assert.equal(invariant,2*342);
  console.log("Class-two kernel order",343**2,"B-invariant cyclic subgroups",invariant/6);
}
console.log("All paired character and order checks passed.");
