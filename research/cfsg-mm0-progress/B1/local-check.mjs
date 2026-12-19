// Finite checks for the local argument. No library of groups or fields is used.
import assert from 'node:assert/strict';

const integers = n => Array.from({length:n}, (_,i)=>i);
function prime(p) {
  if(p<2) return false;
  for(let d=2;d*d<=p;d++) if(p%d===0) return false;
  return true;
}
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
function finiteField(p,d) {
  // Search the relation T^d = c_0 + ... + c_{d-1} T^{d-1}.
  // If T visits every nonzero residue, each is a unit, so this is a field.
  assert(prime(p));
  const q=p**d, digits=integers(q).map(x=>integers(d).map(i=>Math.floor(x/p**i)%p));
  const values = new Uint32Array(q-1), log = new Int32Array(q);
  const encode = xs => xs.reduceRight((a,b)=>p*a+b,0);
  let c;
  outer: for(c=1;c<q;c++){
    if(c%p===0) continue;
    log.fill(-1);
    let x=1;
    for(let i=0;i<q-1;i++) {
      if(!x || log[x]>=0) continue outer;
      values[i]=x; log[x]=i;
      const top=digits[x][d-1];
      x=encode(digits[c].map((z,j)=>(top*z+(j?digits[x][j-1]:0))%p));
    }
    if(x===1) break;
  }
  assert(c<q);
  const table=new Uint32Array(q*q), neg=new Uint32Array(q);
  for(let a=0;a<q;a++){
    neg[a]=encode(digits[a].map(x=>(p-x)%p));
    for(let b=0;b<q;b++) table[a*q+b]=encode(digits[a].map((x,j)=>(x+digits[b][j])%p));
  }
  const add=(a,b)=>table[a*q+b];
  const pow=(a,n)=>a===0?(n===0?1:0):values[(log[a]*n)%(q-1)];
  const scale=(a,k)=>a===0?0:values[(log[a]+k)%(q-1)];
  for(let a=0;a<q;a++) {
    assert.equal(add(a,neg[a]),0);
    assert.equal(pow(a,q),a);
    if(a) assert.equal(scale(a,q-1-log[a]),1);
    for(let j=0;j<d;j++) {
      // The generator of the multiplicative group is additive on each basis shift.
      assert.equal(scale(add(a,p**j),1),add(scale(a,1),scale(p**j,1)));
    }
  }
  return {q,p,d,add,scale,neg,pow,c};
}
function generated(order,mul,gens) {
  const seen=new Uint8Array(order), elems=new Uint32Array(order);
  let count=1;
  seen[0]=1;
  for(let i=0;i<count;i++) for(const y of gens){
    const z=mul(elems[i],y);
    if(!seen[z]) { seen[z]=1; elems[count++]=z; }
  }
  return count;
}

// An actual nonnilpotent H=P semidirect V.
// P is the additive group of F_(11^3). V is the Heisenberg group over F_7.
// V acts through a cyclic quotient of order seven, so O_(11')(H) has order 49.
// A of order three acts by Frobenius on P and a free action on V.
function primeCoreExample() {
  const {q,add,scale,neg,pow,c}=finiteField(11,3);
  const r=7, m=r**3, ord=q*m;
  const pack=(x,y,z)=>x+r*(y+r*z);
  const a=integers(m).map(v=>v%r), b=integers(m).map(v=>Math.floor(v/r)%r),
    central=integers(m).map(v=>Math.floor(v/(r*r)));
  const vmul = new Uint32Array(m*m), inv=new Uint32Array(m);
  const act = new Uint32Array(m*q);
  for(let v=0;v<m;v++) {
    for(let w=0;w<m;w++){
      vmul[m*v+w]=pack((a[v]+a[w])%r,(b[v]+b[w])%r,
                          (central[v]+central[w]+a[v]*b[w])%r);
      if(vmul[m*v+w]===0) inv[v]=w;
    }
    for(let x=0;x<q;x++) act[v*q+x]=scale(x,(q-1)/r*a[v]);
  }
  const mul=(g,h)=>{
    const v=Math.floor(g/q),w=Math.floor(h/q);
    return add(g%q,act[v*q+(h%q)])+q*vmul[m*v+w];
  };
  const reciprocal=g=>{
    const v=inv[Math.floor(g/q)];
    return q*v+act[v*q+neg[g%q]];
  };
  const sigma=Uint32Array.from(integers(q),x=>pow(x,11));
  const tau=Uint32Array.from(integers(m),v=>pack(4*a[v]%7,4*b[v]%7,2*central[v]%7));
  const alpha=g=>sigma[g%q]+q*tau[Math.floor(g/q)];
  const gens=[1,11,121,q,7*q];
  assert.equal(generated(ord,mul,gens),ord);
  let normalPrimeToP=0, fixed=0;
  for(let g=0;g<ord;g++){
    if(g%q===0 && a[Math.floor(g/q)]===0) {
      normalPrimeToP++;
      assert.equal(mul(g,1),mul(1,g));
    }
    const h=alpha(g),k=alpha(h);
    assert.equal(alpha(k),g);
    assert.equal(g===h,g<11);
    assert.equal(g===k,g<11);
    if(g===h) fixed++;
    assert.equal(mul(g,reciprocal(g)),0);
    assert.equal(mul(reciprocal(g),g),0);
    for(const v of gens) assert.equal(alpha(mul(g,v)),mul(h,alpha(v)));
  }
  assert.equal(normalPrimeToP,49);
  assert.equal(fixed,11);
  const commutator=(x,y)=>mul(mul(reciprocal(x),reciprocal(y)),mul(x,y));
  assert.equal(commutator(q,7*q),49*q);
  assert.notEqual(commutator(1,q),0);
  for(let v=0;v<m;v++) for(let w=0;w<m;w++){
    const d=commutator(q*v,q*w);
    assert.equal(d%(q*49),0);
    for(const x of gens.slice(0,3)) assert.equal(mul(d,x),mul(x,d));
  }
  const moved=gens.map(x=>mul(reciprocal(x),alpha(x)));
  assert.equal(generated(ord,mul,moved),ord);
  console.log('Prime fixed subgroup |H|='+ord+', |P|='+q+', |V|=343, |O_p-prime|=49, |C_H(A)|='+fixed+
              ', [H,A]=H, V derived centralizes P, field relation code '+c);
}

// Two noncommuting primary factors and a faithful elementary abelian action of rank three.
// H=(F_(7^3) semidirect C19) x C7. Each plane supplies four line centralizers.
function signalizerExample(){
  const {q,scale,add,pow,c}=finiteField(7,3);
  const size=q*19*7;
  const mul=(g,h)=>{
    const a=Math.floor(g/q)%19,b=Math.floor(h/q)%19;
    const t=Math.floor(g/(q*19)),u=Math.floor(h/(q*19));
    return add(g%q,scale(h%q,a*(q-1)/19))+q*((a+b)%19+19*((t+u)%7));
  };
  const vectors=integers(27).map(i=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)]);
  const sum=(i,j)=>vectors[i].reduce((r,x,k)=>r+3**k*((x+vectors[j][k])%3),0);
  const lines=integers(27).filter(i=>i>0&&i<sum(i,i));
  const planes = new Map();
  for(const i of lines) for(const j of lines) if(i!==j){
    const span=new Set([0,i,j,sum(i,i),sum(j,j),sum(i,j),sum(sum(i,i),j),
     sum(i,sum(j,j)),sum(sum(i,i),sum(j,j))]);
    const ids=lines.filter(t=>span.has(t));
    assert.equal(ids.length,4);
    planes.set(ids.join(','),ids);
  }
  assert.equal(lines.length,13);
  assert.equal(planes.size,13);
  const perms=vectors.map(([f,s,w])=>{
    const v=integers(q).map(x=>add(x,x));
    function map(x){
      let u=pow(x,7**f);
      for(let j=0;j<s;j++)u=v[u];
      return u;
    }
    const action=Uint32Array.from(integers(q),map);
    const perm=new Uint32Array(size);
    for(let g=0;g<size;g++){
      const i=Math.floor(g/q)%19,j=Math.floor(g/(q*19));
      perm[g]=action[g%q]+q*((i*7**f)%19+19*((j*2**w)%7));
    }
    return perm;
  });
  const gs=[1,7,49,q,19*q];
  assert.equal(generated(size,mul,gs),size);
  const values=[];
  for(let i=0;i<27;i++){
    let fixed=[];
    for(let g=0;g<size;g++){
      const y=perms[i][g];
      if(y===g) fixed.push(g);
      for(const j of [1,3,9]) assert.equal(perms[j][y],perms[sum(i,j)][g]);
      for(const t of gs) assert.equal(perms[i][mul(g,t)],mul(y,perms[i][t]));
    }
    if(i) assert(fixed.length<size);
    values.push(fixed);
  }
  let balanced=0;
  for(let i=1;i<27;i++) for(let j=1;j<27;j++){
    const expected=new Set(values[j]);
    for(const g of values[i]) if(perms[j][g]===g) assert(expected.has(g));
    balanced++;
  }
  for(const ids of planes.values()){
    const fixed=values[ids[0]].filter(g=>ids.every(i=>perms[i][g]===g));
    const product=ids.reduce((u,i)=>u*BigInt(values[i].length),1n);
    assert.equal(product,BigInt(size)*BigInt(fixed.length)**3n);
    // Check generation with a greedy generating list, without using the order identity.
    const seen=new Uint8Array(size);
    let generators=[],count=1; seen[0]=1;
    for(const id of ids) for(const x of values[id]) if(!seen[x]){
      generators.push(x);
      const queue=[0];
      seen.fill(0); seen[0]=1;
      for(let j=0;j<queue.length;j++)for(const h of generators){
        const k=mul(queue[j],h);
        if(!seen[k]) {seen[k]=1;queue.push(k);}
      }
      count=queue.length;
    }
    assert.equal(count,size);
  }
  console.log('Odd-prime completion example |H|='+size+', '+balanced+' balance tests, '+planes.size+
              ' plane identities and generations, field relation code '+c);
}

function reflectionAndCounts(){
  let orbits=0, eigenspaces=0;
  for(let q=3;q<=257;q+=2) if(prime(q)){
    // Lines are the q finite slopes represented by (t,1), plus the infinity line (1,0).
    // X is (0,1). Nontrivial unipotents preserve infinity and are transitive off it.
    for(let c=1;c<q;c++){
      const seen=new Set();
      let t=0;
      for(let j=0;j<q;j++){ seen.add(t); t=(t+c)%q; }
      assert.equal(seen.size,q);
      assert.equal(t,0);
      orbits++;
    }
    for(let r=3;r<q;r+=2)if(prime(r)&&(q-1)%r===0){
      for(let a=2;a<q;a++){
        let p=1;
        for(let j=0;j<r;j++) p=p*a%q;
        if(p!==1)continue;
        // diag(a,1) fixes X pointwise and [L,Y] is precisely infinity.
        let fixed=0;
        for(let t=0;t<q;t++) if(t*a%q===t) fixed++;
        assert.equal(fixed,1);
        assert.equal(new Set(integers(q).map(t=>t*(a-1)%q)).size,q);
        eigenspaces++;
      }
    }
  }
  console.log('Reflection '+orbits+' unipotent line orbits, '+eigenspaces+' complementary eigenspaces');
  let lists=0,pairs=0;
  function test(parts,prod,start){
    const n=parts.length;
    if(n>=2) {
      const mixed=prod-1n-parts.reduce((a,b)=>a+b-1n,0n);
      // With |M_i|=3|Z|, packet sizes scaled by 3|Z| are 3|A_i|-1.
      const packets=parts.reduce((a,b)=>a+3n*b-1n,0n);
      assert.equal(3n*mixed+packets,3n*prod+2n*BigInt(n)-3n);
      assert(3n*mixed+packets>3n*prod);
      lists++;
      if(n===2) { assert(15n*mixed>=8n*prod);pairs++; }
    }
    if(n<7)for(let a=start;a<=39;a+=2) if(gcd(Number(prod%BigInt(a)),a)===1)
      test([...parts,BigInt(a)],prod*BigInt(a),a+2);
  }
  test([],1n,3);
  console.log('Packet density '+lists+' coprime lists, '+pairs+' reciprocal pairs');
}

primeCoreExample();
signalizerExample();
reflectionAndCounts();
