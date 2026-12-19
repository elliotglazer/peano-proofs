/**
 * B2 reproducible finite checks. Requires only Node's standard library.
 * Run with node verify.mjs. No inputs, filesystem writes or network calls.
 */
import assert from 'node:assert/strict';

const range = n => Array.from({length:n}, (_,i) => i);
const key = row => String.fromCharCode(...row);
const unique = rows => new Set(rows.map(key));
const ident = n => range(n*n).map(i=>+(i%n===Math.floor(i/n)));
const anti = n => range(n*n).map(i=>+(i%n+Math.floor(i/n)===n-1));
const diag = v => range(v.length*v.length).map(i=>i%(v.length+1)===0?v[i%v.length]:0);
const swap23 = a => [0,1,3,2].flatMap(i=>[0,1,3,2].map(j=>a[4*i+j]));

function field(s) {
  const q = 2**s, all = range(q), nz = all.slice(1);
  const modulus = ({2:7,3:11,4:19,5:37,6:67,7:131,8:283})[s];
  assert.ok(modulus);
  function times(a,b) {
    let c=0;
    while (b) {
      if (b&1) c^=a;
      a<<=1; b>>=1;
      if (a&q) a^=modulus;
    }
    return c;
  }
  const m = all.map(a=>all.map(b=>times(a,b)));
  const pow = (a,b) => {
    let c=1;
    while(b) {
      if(b&1) c=m[c][a];
      a=m[a][a]; b>>=1;
    }
    return c;
  };
  const inv=all.map(a=>pow(a,q-2));
  for (const a of nz) {
    assert.equal(m[a][inv[a]],1);
    assert.equal(pow(a,q),a);
  }
  return {s,q,all,nz,m,pow,inv};
}

function matrices(F,n) {
  const {m}=F;
  const mul=(a,b)=>{
    const r=Array(n*n).fill(0);
    for(let i=0;i<n;i++) for(let k=0;k<n;k++) {
      const x=a[n*i+k];
      if (x) for(let j=0;j<n;j++) r[n*i+j]^=m[x][b[n*k+j]];
    }
    return r;
  };
  const transpose = a=>a.map((_,i)=>a[n*(i%n)+Math.floor(i/n)]);
  const apply = (a,v)=>range(n).map(i=>v.reduce((z,x,j)=>z^m[a[n*i+j]][x],0));
  return {mul,transpose,apply};
}

function closure(one,gens,mul,limit) {
  const elements=[one], seen=new Set([key(one)]);
  for(let i=0;i<elements.length;i++) for(const g of gens) {
    const x=mul(elements[i],g), k=key(x);
    if (seen.has(k)) continue;
    seen.add(k); elements.push(x);
    assert.ok(elements.length<=limit,'generated carrier exceeds expected order');
  }
  return elements;
}

function certifyGenerated(F,n,gens,order,contains) {
  const {mul}=matrices(F,n), one=ident(n);
  const G=closure(one,gens,mul,order);
  assert.equal(G.length,order);
  const center=G.filter(g=>gens.every(h=>key(mul(g,h))===key(mul(h,g))));
  for(const g of G) assert.ok(contains(g));
  // Every listed element is a commutator. If these alone generate G then G'=G.
  const inverse = gens.map(g=>G.find(x=>key(mul(g,x))===key(one)));
  assert.ok(inverse.every(Boolean));
  const comm=[];
  for(let i=0;i<gens.length;i++) for(let j=0;j<i;j++) {
    const c=mul(mul(gens[i],gens[j]),mul(inverse[i],inverse[j]));
    if(key(c)!==key(one)) comm.push(c);
  }
  const der=closure(one,comm,mul,order);
  assert.equal(der.length,order,'chosen commutators must generate all of G');
  return {G,center};
}

function checkLinear(k) {
  const F=field(k), {q,m,nz,all,inv}=F;
  const {mul}=matrices(F,2);
  const u=a=>[1,a,0,1], t=anti(2), d=x=>diag([x,inv[x]]);
  const onPoint=(g,a)=>{
    const x=a===q?g[0]:m[g[0]][a]^g[1];
    const y=a===q?g[2]:m[g[2]][a]^g[3];
    return y?m[x][inv[y]]:q;
  };
  const K=nz.map(x=>d(x));
  const T=K.map(g=>mul(g,t));
  const point=range(q+1);
  const fixed=T.map(g=>point.filter(x=>onPoint(g,x)===x));
  assert.ok(fixed.every(x=>x.length===1));
  assert.equal(new Set(fixed.flat()).size,q-1);
  assert.ok(T.every(s=>key(mul(s,s))===key(ident(2))));
  // Reconstruct multiplication on the additive group with e = 1.
  const byValue=Array(q);
  for(const h of K) byValue[onPoint(h,1)]=h;
  for(const a of nz) for(const b of all) assert.equal(onPoint(byValue[a],b),m[a][b]);
  for(const a of nz) assert.equal(onPoint(t,a),inv[a]);
  let order=q*(q*q-1);
  if(k<=4) {
    const {G,center}=certifyGenerated(F,2,[t,...range(k).map(i=>u(1<<i)),d(2)],
        order,g=>(m[g[0]][g[3]]^m[g[1]][g[2]])===1);
    assert.equal(center.length,1);
    if(q===4) {
      const perm=g=>point.map(a=>onPoint(g,a));
      const compose=(p,r)=>r.map(x=>p[x]);
      assert.equal(unique(G.map(perm)).size,60);
      for(const g of G) {
        const p=perm(g);
        let parity=0;
        for(let i=0;i<5;i++) for(let j=0;j<i;j++) parity^=+(p[j]>p[i]);
        assert.equal(parity,0);
        for(const h of G) assert.deepEqual(perm(mul(g,h)),compose(p,perm(h)));
      }
    }
  }
  console.log('PSL2 q='+q+' | recovered field products='+q*(q-1)+(k<=4?' | full group='+order:'')+
    (q===4?' | A5 products=3600':''));
}

function checkUnitary(k) {
  const F=field(2*k), {q:q2,m,nz,all,inv,pow}=F, q=2**k;
  const {mul,transpose,apply}=matrices(F,3);
  const bar=all.map(a=>pow(a,q)), J=anti(3);
  const det=g=>m[g[0]][m[g[4]][g[8]]^m[g[5]][g[7]]]^
                 m[g[1]][m[g[3]][g[8]]^m[g[5]][g[6]]]^
                 m[g[2]][m[g[3]][g[7]]^m[g[4]][g[6]]];
  const fixed=g=>det(g)===1&&key(mul(mul(transpose(g.map(a=>bar[a])),J),g))===key(J);
  const roots=[], D=nz.map(x=>diag([x,m[bar[x]][inv[x]],inv[bar[x]]]));
  const scalars=D.filter(g=>g[0]===g[4]&&g[4]===g[8]);
  for (const a of all) for (const b of all) if((b^bar[b])===m[a][bar[a]])
    roots.push([1,bar[a],b,0,1,a,0,0,1]);
  assert.equal(roots.length,q**3);
  assert.equal(unique(roots.map(g=>apply(g,[0,0,1]))).size,q**3);
  assert.equal(scalars.length,(q+1)%3===0?3:1);
  assert.ok([J,...D,...roots].every(fixed));
  // Independent count of isotropic lines after normalizing the first nonzero coordinate.
  const isotropic=v=>(m[bar[v[0]]][v[2]]^m[bar[v[1]]][v[1]]^m[bar[v[2]]][v[0]])===0;
  let lines=+isotropic([0,0,1]);
  for(const a of all) {
    lines+=+isotropic([0,1,a]);
    for(const b of all) lines+=+isotropic([1,a,b]);
  }
  assert.equal(lines,q**3+1);
  let full='';
  if(q===4) {
    const gens=[J,...range(2*k).map(i=>roots.find(g=>g[5]===(1<<i))),
      roots.find(g=>g[5]===0&&g[2]===1), D[1]];
    const {G,center}=certifyGenerated(F,3,gens,lines*q**3*(q2-1),fixed);
    assert.equal(center.length,1);
    full=' | full group='+G.length;
  }
  console.log('PSU3 q='+q+' | roots='+roots.length+' | lines='+lines+' | scalars='+scalars.length+full);
}

function checkSuzuki(mExp) {
  const F=field(2*mExp+1), {q,m,nz,all,inv,pow}=F;
  const {mul,transpose,apply}=matrices(F,4);
  const theta=2**(mExp+1), rho=2**mExp, th=all.map(x=>pow(x,theta));
  const J=anti(4);
  const originalForm=swap23(J);
  // Original Peano Proofs C2 chart coordinates. No reordering within the minor test.
  const pairs=[[0,1],[0,3],[2,3],[1,2]];
  function fixedOriginal(g) {
    if(key(mul(mul(transpose(g),originalForm),g))!==key(originalForm)) return false;
    for(let i=0;i<4;i++) for(let j=0;j<4;j++) {
      const [a,b]=pairs[i], [c,d]=pairs[j];
      const minor=m[g[4*a+c]][g[4*b+d]]^m[g[4*a+d]][g[4*b+c]];
      if(minor!==th[g[4*i+j]]) return false;
    }
    return true;
  }
  const fixed=g=>fixedOriginal(swap23(g));
  const U=(a,b)=>[1,a,b,pow(a,theta+2)^m[a][b]^th[b],
                 0,1,th[a],pow(a,theta+1)^b,
                 0,0,1,a,
                 0,0,0,1];
  const D=nz.map(x=>diag([pow(x,rho+1),pow(x,rho),pow(inv[x],rho),pow(inv[x],rho+1)]));
  const roots=all.flatMap(a=>all.map(b=>U(a,b)));
  assert.ok([J,...D,...roots].every(fixed));
  const lines=roots.map(g=>apply(g,[0,0,0,1]));
  assert.equal(unique(lines).size,q*q);
  assert.ok(lines.every(([u,c,a,e])=>e===1&&u===(th[c]^m[a][c]^pow(a,2+theta))));
  const wrong=ident(4); wrong[3]=1;
  assert.ok(!fixed(wrong),'central symplectic shear should fail the Suzuki twist');
  let full='';
  if(q===8) {
    const gens=[J,D[1],U(0,1),U(1,0),U(2,0)];
    const {G,center}=certifyGenerated(F,4,gens,(1+q*q)*q*q*(q-1),fixed);
    assert.equal(center.length,1);
    const converted=unique(G.map(swap23));
    // Enumerate all symplectic frames in the original order with early pruning
    // solely by the required pairings and the original selected minors.
    const vectors=range(q**4).map(a=>range(4).map(i=>(a>>(3*i))&7));
    const pair=(a,b)=>m[a[0]][b[2]]^m[a[2]][b[0]]^m[a[1]][b[3]]^m[a[3]][b[1]];
    const minors=(a,b,c)=>
        (m[a[0]][b[1]]^m[a[1]][b[0]])===th[c[0]]&&
        (m[a[0]][b[3]]^m[a[3]][b[0]])===th[c[1]]&&
        (m[a[2]][b[3]]^m[a[3]][b[2]])===th[c[2]]&&
        (m[a[1]][b[2]]^m[a[2]][b[1]])===th[c[3]];
    let firstPairs=0,triples=0,count=0;
    for(let i=1;i<vectors.length;i++) {
      const a=vectors[i];
      for(const b of vectors) {
        if(pair(a,b)!==0||!minors(a,b,a)) continue;
        firstPairs++;
        for(const d of vectors) {
          if(pair(a,d)!==0||pair(b,d)!==1||!minors(a,d,b)) continue;
          triples++;
          for(const c of vectors) {
            if(pair(a,c)!==1||pair(b,c)!==0||pair(c,d)!==0||
               !minors(c,d,c)||!minors(b,c,d)) continue;
            const g=transpose([...a,...b,...c,...d]);
            assert.ok(fixedOriginal(g));
            assert.ok(converted.delete(key(g)));
            count++;
          }
        }
      }
    }
    assert.equal(converted.size,0);
    assert.equal(count,G.length);
    full=' | pairs='+firstPairs+' | triples='+triples+' | full fixed group='+count;
  }
  console.log('Suzuki q='+q+' | roots='+roots.length+' | torus='+D.length+full);
}

for(const k of [2,3,4,5,6]) checkLinear(k);
for(const k of [2,3,4]) checkUnitary(k);
for(const mExp of [1,2,3]) checkSuzuki(mExp);

// normal.md section 4. Use the matrix algebra F_q[x] itself as the extension
// field. Take all elements of its norm-one group and check the actual equations.
function checkInvertedTorus(n,s) {
  const F=field(s), {q,m,pow}=F;
  const {mul,transpose}=matrices(F,n);
  const one=ident(n), J=anti(n);
  const u=n===2?[1,1,0,1]:
      [1,0,1,1, 0,1,0,1, 0,0,1,0, 0,0,0,1];
  const x=mul(u,J), f=n+1;
  const matrixPower=(a,b)=>{
    let y=one;
    while(b){if(b%2)y=mul(y,a);a=mul(a,a);b=Math.floor(b/2);}
    return y;
  };
  const eq=(a,b)=>key(a)===key(b);
  assert.ok(eq(mul(u,u),one)&&!eq(x,one)&&eq(matrixPower(x,f),one));
  const d=q**(n/2)+1;
  const primes=range(d+1).filter(p=>p>=2&&d%p===0&&
    !range(Math.floor(Math.sqrt(p))+1).some(r=>r>=2&&p%r===0));
  const basis=range(n).map(i=>matrixPower(x,i));
  let gen;
  // Try sparse coefficient lists first. Index j codes the coefficients in base q.
  for(let j=q;j<q**n&&!gen;j++){
    const a=one.map((_,i)=>basis.reduce((z,g,k)=>z^m[Math.floor(j/q**k)%q][g[i]],0));
    const b=matrixPower(a,d-2);
    if(eq(matrixPower(b,d),one)&&primes.every(r=>!eq(matrixPower(b,d/r),one)))gen=b;
  }
  assert.ok(gen);
  const theta=2**((s+1)/2);
  const e=n===2?0:([1,-1].find(t=>(theta-t*(1+q))%5===0));
  const order=q+1-e*theta;
  assert.equal(d%order,0);
  const pairs=[[0,1],[0,2],[1,3],[2,3]];
  const twist=g=>n===2||g.every((v,i)=>{
    const [a,b]=pairs[Math.floor(i/4)], [c,h]=pairs[i%4];
    return (m[g[4*a+c]][g[4*b+h]]^m[g[4*a+h]][g[4*b+c]])===pow(v,theta);
  });
  let seen=false,count=0,g=one;
  for(let i=0;i<d;i++){
    assert.ok(eq(mul(mul(transpose(g),J),g),J));
    assert.ok(eq(mul(g,x),mul(x,g)));
    assert.ok(eq(mul(mul(u,g),mul(u,g)),one));
    assert.equal(twist(g),i%(d/order)===0);
    if(twist(g)){count++;if(eq(g,x))seen=true;}
    g=mul(g,gen);
  }
  assert.ok(seen&&eq(g,one));
  assert.equal(count,order);
  if(s>=7){assert.ok(order>f);assert.equal(order%f,0);assert.notEqual(order%(f*f),0);}
  console.log('Inverted torus n='+n+' q='+q+' | norm-one elements='+d+' | equation count='+count+' | product order='+f);
}
for(const s of [3,5,7])for(const n of [2,4])checkInvertedTorus(n,s);
