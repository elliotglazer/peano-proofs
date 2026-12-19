// Independent numerical checks for ClauseB.md and ClauseC.md.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
const mod=(n,p)=>(n%p+p)%p;
function scalarOrbits(p){
  const ns=list(p).slice(1).find(a=>!list(p).some(b=>b*b%p===a));
  const pair=(x,y)=>mod(x,p)+p*mod(y,p);
  const mul=(u,v)=>{
    const [a,b,c,d]=[u%p,Math.floor(u/p),v%p,Math.floor(v/p)];
    return pair(a*c+ns*b*d,a*d+b*c);
  };
  const units=list(p*p).slice(1);
  const squares=new Set(units.map(x=>mul(x,x)));
  assert.equal(squares.size,(p*p-1)/2);
  for(const v of units)assert.equal(new Set([...squares].map(x=>mul(x,v))).size,squares.size);
  let count=0;
  for(let a=2;;a=a*2%p){count++;if(a===1)break}
  const reps=new Set();
  for(let u=1;;u=u*2%p){
    for(const t of squares)reps.add(u*p*p+mul(u,t));
    if(u*2%p===1)break;
  }
  assert.equal(reps.size,squares.size*count);
  console.log("p",p,"scalar orbit budget",reps.size);
}
for(const p of [5,7,11,13,17,19])scalarOrbits(p);

function dualGroups(){
  const plus=(a,b)=>a.map((x,i)=>(x+b[i])%3);
  const neg=a=>a.map(x=>(3-x)%3);
  const tr=a=>[a[2],a[0],a[1]];
  const vectors=list(27,n=>[n%3,Math.floor(n/3)%3,Math.floor(n/9)]);
  const id=a=>a.join("");
  const ray=a=>[id(a),id(neg(a))].sort()[0];
  const act=(A,x)=>x.reduce((s,c,i)=>!c?s:plus(s,c===1?A[i]:neg(A[i])),[0,0,0]);
  const key=A=>A.map(id).join("");
  const roots=new Set(["1","2"].map(Number));
  // All cyclic weight orbits not vanishing on the central line give bases.
  for(const a of vectors)if(roots.has((a[0]+a[1]+a[2])%3)){
    const V=[a,tr(a),tr(tr(a))];
    assert.equal(new Set(vectors.map(x=>id(act(V,x)))).size,27);
  }
  const I=[[1,0,0],[0,1,0],[0,0,1]],sigma=[1,1,1],y=I.map(tr);
  const basis=I.map(ray),frame=basis.concat(ray(sigma));
  const subsets=[[],[]];let gl=0;
  for(const a of vectors.slice(1))for(const b of vectors.slice(1))for(const c of vectors.slice(1)){
    const A=[a,b,c];
    if(vectors.slice(1).some(x=>id(act(A,x))==="000"))continue;
    gl++;
    if(A.every(x=>basis.includes(ray(x))))subsets[0].push(A);
    if(A.concat([act(A,sigma)]).every(x=>frame.includes(ray(x))))subsets[1].push(A);
  }
  assert.equal(gl,11232);
  for(const G of subsets){
    assert.equal(G.length,48);
    const lookup=new Map(G.map((x,i)=>[key(x),i]));
    const find=A=>lookup.get(key(A));
    const t=G.map(X=>G.map(Y=>find(Y.map(v=>act(X,v)))));
    const Y=find(y),Yi=t[Y][Y],Z=find(I.map(neg)),one=find(I);
    const gen=gens=>{const H=new Set([one]);for(const a of H)for(const b of gens)H.add(t[a][b]);return H};
    const sub=[gen([Y])],hash=H=>[...H].sort((a,b)=>a-b).join("/");
    const seen=new Set(sub.map(hash));
    for(const H of sub)for(const i of list(G.length))if(!H.has(i)){
      const J=gen([...H,i]),keyJ=hash(J);
      if(!seen.has(keyJ)){seen.add(keyJ);sub.push(J)}
    }
    const target=sub.filter(H=>[...H].some(x=>t[x][Y]===t[Yi][x]));
    const orders=new Set();
    for(const H of target){
      const z=H.has(Z)?2:1,C=[...H].filter(x=>t[x][Y]===t[Y][x]);
      assert.equal(C.length,3*z);
      assert([6,24].includes(H.size/z));
      if(H.size===24&&z===1){
        const cls=[...H].filter(x=>{
          if(x===one||t[x][x]!==one)return false;
          return [...H].filter(g=>t[x][g]===t[g][x]).length===8;
        });
        assert.equal(cls.length,3);
        assert.equal(gen(cls).size,4);
        assert(vectors.slice(1).every(v=>cls.some(x=>id(act(G[x],v))!==id(v))));
      }
      orders.add(27*H.size);
    }
    assert.deepEqual([...orders].sort((a,b)=>a-b),[162,324,648,1296]);
    console.log("Weight stabilizer",G.length,"subgroups containing y",sub.length,
      "with inverter",target.length,"candidate solvable quotient orders",[...orders].sort((a,b)=>a-b));
  }
}
dualGroups();

function centralProduct(m){
  // Elements i^a j^b c^k, c of order 2^m, i^2=j^2=[i,j]=c^(2^(m-1)).
  const n=1<<m,t=n/2;
  const code=(a,b,k)=>a+2*b+4*mod(k,n);
  const mul=(x,y)=>{
    const [a,b,c,d]=[x&1,(x>>1)&1,y&1,(y>>1)&1];
    return code(a^c,b^d,(x>>2)+(y>>2)+t*(a*c+b*d+b*c));
  };
  const i=1,j=2,k=mul(i,j),z=x=>mul(mul(x&1?j:0,x&2?k:0),x&~3);
  const vals=list(n*4),cent=vals.filter(a=>vals.every(b=>mul(a,b)===mul(b,a)));
  for(const a of vals)for(const b of vals)assert.equal(z(mul(a,b)),mul(z(a),z(b)));
  assert.deepEqual(vals.filter(x=>z(x)===x),cent);assert.equal(cent.length,n);
  for(const a of vals)assert.equal(z(z(z(a))),a);
  const H=vals.filter(a=>a%4&&mul(a,a)===4*t).concat([0,4*t]);
  assert.equal(H.length,8);
  assert(H.every(a=>H.every(b=>H.includes(mul(a,b)))));
  assert.equal(H.filter(a=>mul(a,a)===0).length,2);
  console.log("Q8 * C"+n,"center",cent.length,"characteristic quaternion size",H.length);
}
for(let m=1;m<=6;m++)centralProduct(m);
