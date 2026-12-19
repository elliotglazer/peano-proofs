// Intersection examples and the numerical identities of RankTwoIntersection.md.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
function partitions(){
  // A15, p=5. Enumerate every unordered partition into three indistinct 5-sets.
  // A common 5-subgroup fixes each block, so its rank equals the number of
  // common 5-sets: only those cells of the intersection can support a cycle.
  const count=x=>{let n=0;while(x){x&=x-1;n++}return n};
  const blocks=n=>list(1<<n).filter(x=>count(x)===5);
  const first=blocks(15),all=(1<<15)-1,base=new Set([31,31<<5,31<<10]);
  const classes=[0,0,0,0];
  for(const a of first)if(a&1){
    const rest=all^a,least=rest&-rest;
    for(let b=rest;b;b=(b-1)&rest)if((b&least)&&count(b)===5){
      const c=rest^b;
      const j=Number(base.has(a))+Number(base.has(b))+Number(base.has(c));classes[j]++;
    }
  }
  assert.deepEqual(classes,[125750,375,0,1]);
  const pairs=blocks(10).filter(x=>x&1);
  assert.equal(pairs.length,126);
  for(const a of pairs)for(const b of pairs)if(a!==b)
    for(const x of [a,1023^a])for(const y of [b,1023^b])assert(count(x&y)<5);
  // Directly enumerate A10. Count the stabilizer of a bipartition and
  // every 5-element in the group, testing that all have a unique fixed pair.
  const perm=list(10);let order=0,stab=0,fives=0;
  function enumerate(i,odd){
    if(i===9){
      if(odd)return;
      order++;let b=0;
      for(let j=0;j<5;j++)b|=1<<perm[j];
      if(b===31||b===992)stab++;
      let moves=false;
      for(let j=0;j<10;j++){
        const k=perm[j];if(k===j)continue;moves=true;
        if(perm[perm[perm[perm[k]]]]!==j)return;
      }
      if(!moves)return;
      fives++;let fixed=0;
      for(const a of pairs){
        let y=0;for(let j=0;j<10;j++)if(a>>j&1)y|=1<<perm[j];
        if(y===a||y===(1023^a))fixed++;
      }
      assert.equal(fixed,1);return;
    }
    for(let k=i;k<10;k++){
      [perm[i],perm[k]]=[perm[k],perm[i]];
      enumerate(i+1,odd^(k!==i));
      [perm[i],perm[k]]=[perm[k],perm[i]];
    }
  }
  enumerate(0,0);
  assert.equal(order,1814400);assert.equal(stab,14400);
  assert.equal(fives,126*(25**2-1));
  console.log("A15 intersections by 5-rank",classes,"A10 order",order,
    "stabilizer",stab,"nonidentity 5-elements",fives);
}
function extraspecial(p){
  const mod=t=>(t%p+p)%p;
  // T = Heisenberg group extended by a transvection on the two coordinates.
  const mul=([x,y,z,k],[a,b,c,l])=>{
    const u=mod(a+k*b);
    return [mod(x+u),mod(y+b),mod(z+c+x*b-y*u),mod(k+l)];
  };
  const zero=[0,0,0,0],n=p**4;
  const eq=(x,y)=>x.every((t,i)=>t===y[i]);
  const el=list(n,i=>list(4,j=>Math.floor(i/p**j)%p));
  const power=(x,a)=>{let t=zero;for(let i=0;i<a;i++)t=mul(t,x);return t};
  const lines=list(p,i=>[i,1,0,0]).concat([[1,0,0,0]]);
  for(const x of el)assert(eq(power(x,p),zero));
  const norm=[],cent=[],T=el,ext=[];
  for(const l of lines){
    const vecIn=x=>!x[3]&&mod(x[0]*l[1]-x[1]*l[0])===0;
    const C=T.filter(x=>eq(mul(l,x),mul(x,l)));
    const N=T.filter(x=>vecIn(mul(mul(power(x,p-1),l),x)));
    assert.equal(T.filter(vecIn).length,p*p);
    norm.push(N.length);cent.push(C.length);ext.push(C.some(x=>!vecIn(x)));
  }
  assert.deepEqual(cent,list(p+1,i=>i<p?p*p:p**3));
  assert.deepEqual(norm,list(p+1,i=>i<p?p**3:p**4));
  assert.deepEqual(ext,list(p+1,i=>i===p));
  // Every lift of a standard transvection over Z/p^2Z.
  const mm=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h].map(x=>x%(p*p));
  for(const [a,b,c,d] of el){
    const B=[1+p*a,1+p*b,p*c,1+p*d];let z=[1,0,0,1];
    for(let i=0;i<p;i++)z=mm(z,B);
    assert.deepEqual(z,[1,p,0,1]);
  }
  console.log("p",p,"transvection lifts",n,"plane centralizer orders",cent,"normalizers",norm);
}
partitions();extraspecial(5);extraspecial(7);
