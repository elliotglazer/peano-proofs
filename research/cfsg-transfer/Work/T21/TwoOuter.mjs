/* Extra image checks on the groups in B6/Held.md and B6/BinaryActors.md.
   The group orders and the named generators are inherited from those tests.
   Run from cfsg-transfer by node Work/T21/TwoOuter.mjs. */
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const read=name=>JSON.parse(readFileSync(new URL('../../B6/'+name+'-data.json',import.meta.url)));
const range=n=>Array.from({length:n},(_,i)=>i);
const program=(seeds,steps,mul)=>{
  const r=seeds.slice();
  for(const [i,j] of steps){assert(r[i]&&r[j]); r.push(mul(r[i],r[j]));}
  return r;
};

function held(){
  const d=read('held');
  const seed=d.seeds.map(s=>Array.from(s,Number)), v0=Array.from(d.root,Number);
  const v=[v0], seen=new Map([[v0.join(''),0]]);
  const A=seed.map(()=>new Uint16Array(8330));
  for(const [i,x] of v.entries())for(const [k,M] of seed.entries()){
    const w=range(50).map(j=>x.reduce((s,b,h)=>s+M[50*j+h]*b,0)%7);
    const t=w.join('');
    if(!seen.has(t)){seen.set(t,v.length);v.push(w);assert(v.length<=8330);}
    A[k][i]=seen.get(t);
  }
  assert.equal(v.length,8330);
  const one=Uint16Array.from(range(8330));
  const mul=(a,b)=>{
    const c=new Uint16Array(8330);
    for(let i=0;i<8330;i++)c[i]=a[b[i]];
    return c;
  };
  const inv=a=>{
    const c=new Uint16Array(8330);
    for(let i=0;i<8330;i++)c[a[i]]=i;
    return c;
  };
  const reg=program(A,d.prog,mul);
  const pair=S=>{
    const build=(bits,y,m)=>{
      const g=[...bits].reduce((x,b)=>mul(x,A[Number(b)]),one);
      const v=mul(mul(mul(g,S[5]),inv(g)),y);
      let f=g;
      for(let h=1;h<m;h+=2)f=mul(v,f);
      return f;
    };
    const a=build(d.words[0],S[5],21);
    return [a,mul(build(d.words[1],S[449],7),a)];
  };
  return {name:'He',one,mul,inv,act:(g,i)=>g[i],A,pair,
      gen:d.q.map(i=>reg[i]),size:4030387200,order:1024,
      base:[0,1,3,4,2],orbits:8330,starts:[6,0]};
}
function rudvalis(){
  const d=read('binary').groups.Ru;
  const one=range(28).map(i=>1<<i);
  const mul=(a,b)=>a.map(x=>{
    let t=0;
    for(;x;x&=x-1)t^=b[31-Math.clz32(x&-x)];
    return t;
  });
  const inv=g=>{
    const m=g.slice(),h=one.slice();
    for(let i=0;i<28;i++){
      const k=m.findIndex((x,j)=>j>=i&&x>>i&1);
      assert(k>=i);
      for(const b of [m,h])[b[i],b[k]]=[b[k],b[i]];
      for(let j=0;j<28;j++)if(i!==j&&m[j]>>i&1){m[j]^=m[i];h[j]^=h[i];}
    }
    return h;
  };
  const act=(g,x)=>g.reduce((y,r,i)=>{
    let t=x&r;t^=t>>>16;t^=t>>>8;t^=t>>>4;
    return y|((0x6996>>>(t&15)&1)<<i);
  },0);
  const letters=d.generators.flatMap(x=>[x,inv(x)]);
  const A=d.recovery.map(s=>[...s].reduce((g,c)=>mul(g,letters['aAbBcC'.indexOf(c)]),one));
  const reg=program(A,d.prog,mul);
  return {name:'Ru',one,mul,inv,act,A,pair:()=>d.factors.map(i=>reg[i]),
      gen:d.q.map(i=>reg[i]),size:145926144000,order:16384,
      base:d.base,orbits:4060,starts:[1,1]};
}

function test({name,one,mul,inv,act,A,pair,gen,size,order,base,orbits,starts}){
  const key=g=>base.map(i=>act(g,i)).join(',');
  const eq=(x,y)=>key(x)===key(y);
  const S=[one], pos=new Map([[key(one),0]]), color=[0];
  for(const [j,x] of S.entries())for(const [i,y] of gen.entries()){
    const a=mul(x,y), k=key(a), v=color[j]^(1<<i);
    if(!pos.has(k)){
      pos.set(k,S.length);S.push(a);color.push(v);
      assert(S.length<=order);
    }
    assert.equal(v,color[pos.get(k)]);
  }
  assert.equal(S.length,order);
  assert.equal(new Set(color).size,1<<gen.length);
  const parityCheck=labels=>gen.every((g,i)=>labels[pos.get(key(g))]===(1<<i));
  assert(parityCheck(color));
  const corrupt=color.slice();
  corrupt[pos.get(key(gen[0]))]^=1;
  assert(!parityCheck(corrupt));
  const labels=range(1<<gen.length).map(()=>[0,0,0,0,0]);
  for(let [j,g] of S.entries()){
    let i=0;
    while(!eq(g,one)){g=mul(g,g);assert(++i<5);}
    labels[color[j]][i]++;
  }
  const fixed=range(labels.length).filter(i=>
    labels.filter(a=>String(a)===String(labels[i])).length<=2);
  const span=new Set([0]);
  for(const i of fixed)for(const u of span)span.add(i^u);
  assert(2*span.size>=labels.length);
  console.log(name,'Frattini quotient',labels.length,'fixed colors',fixed,'span',span.size);
  const Omega=new Set([base[0]]);
  for(const v of Omega)for(const g of A){Omega.add(act(g,v));assert(Omega.size<=orbits);}
  assert.equal(Omega.size,orbits);
  for(const [idx,g] of pair(S).entries()){
    const gi=inv(g);
    const D=S.filter(t=>pos.has(key(mul(mul(gi,t),g))));
    const b=starts[idx];
    assert(Omega.has(b));
    const C=S.filter(x=>D.every(t=>base.every(i=>act(x,act(t,i))===act(t,act(x,i)))));
    let reps=new Map();
    for(let t of D)reps.set(act(t,b),t);
    const points=[...reps.keys()].slice(0,32), ds=points.map(i=>reps.get(i));
    const fix=D.filter(t=>act(t,b)===b);
    const candidates=[...Omega].filter(y=>fix.every(t=>act(t,y)===y));
    console.log(name,idx,'D',D.length,'C_S(D)',C.length,'Db',reps.size,
      'fixed candidates',candidates.length);
    // Trees for representatives. A path acts by its successive left products.
    const work=A.slice();
    const chain=()=>{
      const generators=work.map(g=>[g,inv(g)]),levels=[];
      let total=1;
      for(const x of points){
        const T=new Map([[x,null]]);
        for(const [y,p] of T)for(const [g,h] of generators){
          const z=act(g,y);
          if(!T.has(z)){T.set(z,{p,g,h});assert(T.size<=orbits);}
        }
        levels.push(T); total*=T.size;assert(total<=size);
        for(let i=generators.length-1;i>=0;i--)
          if(act(generators[i][0],x)!==x)generators.splice(i,1);
      }
      return {levels,total};
    };
    let state=chain(),seed=314159;
    const next=()=>seed=seed*16807%2147483647;
    const letters=A.flatMap(x=>[x,inv(x)]);
    for(let j=0;j<80&&state.total<size;j++){
      let h=one;
      for(let i=0;i<57;i++)h=mul(letters[next()%letters.length],h);
      for(let i=0;i<points.length;i++){
        const v=act(h,points[i]),L=state.levels[i];
        if(!L.has(v)){work.push(h);state=chain();break;}
        for(let p=L.get(v);p;p=p.p)h=mul(p.h,h);
      }
    }
    const retained=candidates.filter(y=>{
      const images=ds.map(t=>act(t,y));
      for(let i=0;i<points.length;i++){
        const L=state.levels[i];
        if(!L.has(images[i]))return false;
        for(let p=L.get(images[i]);p;p=p.p)
          for(let j=i+1;j<points.length;j++)images[j]=act(p.h,images[j]);
      }
      return true;
    });
    console.log(name,idx,'tree sizes',state.levels.filter(L=>L.size>1).map(L=>L.size),
      'total',state.total,'retained',retained.length);
    const complete=counts=>counts.reduce((a,b)=>a*b,1)===size;
    const counts=state.levels.map(L=>L.size);
    assert(complete(counts)); counts[0]--; assert(!complete(counts));
    assert.equal(state.total,size);
    assert.equal(retained.length,C.length);
    assert.deepEqual(new Set(retained),new Set(C.map(h=>act(h,b))));
  }
}
test(held());
test(rudvalis());
console.log('He, Ru centralizers and negative controls passed');
