// Finite tests for Components.md and Blocks.md. Nothing is imported from a group library.
import assert from "node:assert/strict";
const range=n=>Array.from({length:n},(_,i)=>i);
function closure(one,mul,gens) {
  const set=new Set([one]);
  for(const x of set)for(const g of gens)set.add(mul(x,g));
  return [...set];
}
function table(n,mul,inv){
  const all=range(n);
  const prod=(...a)=>a.reduce(mul,0);
  const comm=(a,b)=>prod(inv(a),inv(b),a,b);
  const conj=(x,g)=>prod(inv(g),x,g);
  const center=gs=>all.filter(x=>gs.every(g=>mul(x,g)===mul(g,x)));
  const generate=gs=>closure(0,mul,gs);
  function normal(gs,under){
    const s=new Set(gs);
    for(const x of s)for(const g of under)s.add(conj(x,g));
    return [...s];
  }
  function derived(gs){
    const seed=[...new Set(gs.flatMap(a=>gs.map(b=>comm(a,b))))];
    return normal(seed,gs);
  }
  for(const i of all){
    assert.equal(mul(0,i),i); assert.equal(mul(i,0),i);
    assert.equal(mul(i,inv(i)),0); assert.equal(mul(inv(i),i),0);
  }
  return {n,all,mul,inv,prod,comm,conj,center,generate,normal,derived};
}
const mod=x=>(x%5+5)%5;
const matrices=[[1,0,0,1]];
for(const a of range(5))for(const b of range(5))for(const c of range(5))for(const d of range(5))
 if(mod(a*d-b*c)===1&&String([a,b,c,d])!=="1,0,0,1")matrices.push([a,b,c,d]);
assert.equal(matrices.length,120);
const index=new Map(matrices.map((x,i)=>[String(x),i]));
const encode=x=>{const r=index.get(String(x.map(mod)));assert(r!==undefined);return r;};
const product=matrices.map(([a,b,c,d])=>matrices.map(([e,f,g,h])=>encode([a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h])));
const invs=matrices.map(([a,b,c,d])=>encode([d,-b,-c,a]));
const K=table(120,(i,j)=>product[i][j],i=>invs[i]);
const generators=[encode([1,1,0,1]),encode([1,0,1,1])],z=encode([-1,0,0,-1]);
assert.equal(K.generate(generators).length,120);
assert.equal(K.generate(K.derived(generators)).length,120);
assert.deepEqual(K.center(generators),[0,z]);
for(const i of K.all)if(i!==0&&i!==z)
  assert.equal(K.generate(K.normal([i],generators)).length,120);
console.log("SL2(5) perfect, centre of order two, 118 noncentral normal closures checked");

const action=matrices.map(([a,b,c,d])=>range(25).map(v=>mod(a*(v%5)+b*Math.floor(v/5))+5*mod(c*(v%5)+d*Math.floor(v/5))));
for(const i of K.all)for(const j of K.all)for(const v of range(25))
 assert.equal(action[K.mul(i,j)][v],action[i][action[j][v]]);
// H = C2 x (V semidirect K), with V=C3 trivial or F5^2 natural.
// The quotient C2 x K has no normal odd subgroup by the closures and centre above.
for(const n of [3,25]){
  const add=n===3?(x,y)=>(x+y)%3:(x,y)=>mod(x%5+y%5)+5*mod(Math.floor(x/5)+Math.floor(y/5));
  const neg=n===3?x=>(3-x)%3:x=>mod(-x)+5*mod(-Math.floor(x/5));
  const act=(i,x)=>n===3?x:action[i][x];
  const pack=(t,i,x)=>n*(120*t+i)+x;
  const t=v=>Math.floor(v/(120*n)),i=v=>Math.floor(v/n)%120,v=x=>x%n;
  const H=table(240*n,
    (a,b)=>pack(t(a)^t(b),K.mul(i(a),i(b)),add(v(a),act(i(a),v(b)))),
    a=>pack(t(a),K.inv(i(a)),act(K.inv(i(a)),neg(v(a)))));
  const T=pack(1,0,0);assert(H.center([T]).length===H.n);
  const gs=generators.map(j=>pack(0,j,0)).concat(n===3?[1]:[1,5]);
  assert.equal(H.generate(gs).length,120*n);
  const d=H.generate(H.derived(gs));
  const kernel=d.filter(r=>i(r)===0);
  const central=kernel.every(a=>d.every(b=>H.comm(a,b)===0));
  assert.equal(new Set(d.map(i)).size,120);
  assert.equal(kernel.length,n===3?1:25); assert.equal(central,n===3);
  if(n===3)assert(d.every(r=>v(r)===0));  // the lifted copy is perfect
  else {
    assert.equal(d.length,H.generate(gs).length);  // already perfect
    for(const a of range(25).slice(1))assert.equal(new Set(K.all.map(k=>action[k][a])).size,24);
    assert.equal(new Set(action.map(a=>String(a))).size,120);
    assert.equal(H.n,2*120*25);
  }
  console.log("Centralizer model",H.n,"lift",d.length,"odd kernel",kernel.length,"central",central);
}

// Interchanging the two perfect factors, before and after identifying the involutions.
for(const glue of [false,true]){
  const pair=(a,b)=>120*a+b;
  const l=x=>Math.floor(x/120),r=x=>x%120;
  const pack=(a,b)=>glue?Math.min(pair(a,b),pair(K.mul(a,z),K.mul(b,z))):pair(a,b);
  const mul=(x,y)=>pack(K.mul(l(x),l(y)),K.mul(r(x),r(y)));
  const sw=x=>pack(r(x),l(x));
  const fixed=range(14400).filter(v=>sw(v)===v);
  const diag=K.all.map(a=>pack(a,a));
  const inv=x=>pack(K.inv(l(x)),K.inv(r(x)));
  const derived=closure(0,mul,[...new Set(fixed.flatMap(x=>fixed.map(y=>mul(mul(inv(x),inv(y)),mul(x,y)))))]);
  assert.equal(fixed.length,120);
  assert.equal(derived.length,glue?60:120);assert.deepEqual(new Set(derived),new Set(diag));
  for(const a of K.all)for(const b of K.all)assert.equal(diag[K.mul(a,b)],mul(diag[a],diag[b]));
  console.log("Swap: intersection",glue?2:1,"fixed",fixed.length,"diagonal",derived.length);
}

// The fixed-coset argument on an elementary abelian 2-group.
// Y of rank d adds its vector to the first d bits when the top bit is 1.
for(let d=1;d<=6;d++){
  const m=2**d,P=range(2*m),Y=range(m);
  const act=(y,w)=>w>=m?w^y:w;
  for(const y of Y.slice(1))assert.deepEqual(P.filter(x=>act(y,x)===x),Y);
  for(const w of P.slice(m))assert.equal(new Set(Y.map(y=>w^act(y,w))).size,m);
}
console.log("Fixed cosets: injective commutator maps in ranks 1 to 6");

// Two orbit-count examples in A4 and S4.
{
  const perms=xs=>!xs.length?[[]]:xs.flatMap(i=>perms(xs.filter(j=>j!==i)).map(t=>[i,...t]));
  const all=perms(range(4)),ix=new Map(all.map((x,i)=>[String(x),i]));
  const mul=(x,y)=>ix.get(String(all[y].map(j=>all[x][j])));
  const inv=x=>ix.get(String(range(4).map(i=>all[x].indexOf(i))));
  const G=table(24,mul,inv);
  const even=x=>all[x].reduce((s,v,i)=>s+all[x].slice(0,i).filter(t=>t>v).length,0)%2===0;
  const three=G.all.find(x=>x&&G.prod(x,x,x)===0);
  const R=G.generate([three]);
  const four=G.all.filter(x=>!x||even(x)&&mul(x,x)===0);
  const cyc=G.all.find(x=>mul(x,x)&&G.prod(x,x,x,x)===0);
  for(const P of [four,G.generate([...four,cyc])]){
    const S=P.length===4?G.all.filter(even):G.all;
    const action=(a,b)=>P.length===4?mul(a,b):even(a)===even(b)?0:mul(cyc,cyc);
    for(const a of P)for(const b of P)for(const g of P)
      assert.equal(G.conj(g,action(a,b)),g);
    const images=new Set(S.map(g=>String(R.map(r=>G.conj(r,g)).sort())));
    assert.equal(images.size,4);assert.equal(new Set(P.map(g=>String(R.map(r=>G.conj(r,g)).sort()))).size,4);
    const kernel=[];
    for(const a of P)for(const b of P){
      const h=action(a,b);
      if(P.every(g=>R.map(r=>G.conj(r,g)).every(x=>R.map(r=>G.conj(r,g)).includes(G.conj(x,h)))))kernel.push([a,b]);
    }
    const pairMul=([a,b],[c,d])=>[mul(a,c),mul(b,d)];
    const ii=kernel.filter(([a,b])=>(a||b)&&!mul(a,a)&&!mul(b,b));
    assert(ii.some(x=>ii.some(y=>x!==y&&String(pairMul(x,y))===String(pairMul(y,x)))));
    assert.equal(kernel.length,P.length===4?4:32);
    console.log("Sylow 3 orbit: K order",S.length,"orbit",images.size,"kernel",kernel.length);
  }
}

// Coprime generation on the Heisenberg group of order 27.
{
  const m=x=>(x%3+3)%3,x=i=>i%3,y=i=>Math.floor(i/3)%3,z=i=>Math.floor(i/9);
  const v=(a,b,c)=>m(a)+3*m(b)+9*m(c);
  const mul=(i,j)=>v(x(i)+x(j),y(i)+y(j),z(i)+z(j)+x(i)*y(j));
  const actions=[[1,-1],[-1,1],[-1,-1]];
  const cs=actions.map(([a,b])=>{
    const f=i=>v(a*x(i),b*y(i),a*b*z(i));
    for(const i of range(27))for(const j of range(27))assert.equal(f(mul(i,j)),mul(f(i),f(j)));
    return range(27).filter(i=>f(i)===i);
  });
  assert(cs.every(c=>c.length===3));assert.equal(closure(0,mul,cs.flat()).length,27);
  console.log("Odd Sylow generation: three centralizers of order three generate all 27 elements");
}
