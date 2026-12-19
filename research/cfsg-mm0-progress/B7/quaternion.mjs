// Quaternion.md and Isolation.md. Exhaustively enumerate the local involutions.
// This code counts fixed vectors using the actual quaternion automorphisms.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
const pop=x=>{let r=0;for(;x;x>>=1)r+=x&1;return r};
const perm=(a,b)=>a.map((_,i)=>a[b[i]]);
const eq=(a,b)=>a.every((x,i)=>x===b[i]);
const permutations=A=>A.length?A.flatMap((x,i)=>permutations(A.filter((_,j)=>j!==i)).map(B=>[x,...B])):[[]];

// Q8 in normal form i^a j^b (-1)^c.
function mul(x,y){
  const a=x&1,b=(x>>1)&1,d=y&1,e=(y>>1)&1;
  return x^y^(((a*d+b*e+b*d)&1)<<2);
}
const q8=list(8),axes=q8.filter(x=>x&3),maps=[];
for(const i of axes)for(const j of axes)if((i&3)!==(j&3)){
  const A=q8.map(x=>mul((x&1)?i:0,(x&2)?j:0)^(x&4));
  for(const x of q8)for(const y of q8)assert.equal(A[mul(x,y)],mul(A[x],A[y]));
  maps.push(A);
}
assert.equal(maps.length,24);
const ids=list(24),find=a=>maps.findIndex(b=>eq(a,b)),I=find(q8);
const product=ids.map(i=>ids.map(j=>find(perm(maps[i],maps[j]))));
const inv=product.map(row=>row.indexOf(I));
const order2=ids.filter(i=>product[i][i]===I);
const order3=ids.filter(i=>i!==I&&product[i][product[i][i]]===I);
assert.equal(order2.length,10);assert.equal(order3.length,8);
const proj=maps.map(A=>list(4,x=>A[x]&3));
const exponent=proj.map(p=>eq(p,[0,2,3,1])?1:eq(p,[0,3,1,2])?2:eq(p,[0,1,2,3])?0:-1);
const inner=ids.filter(i=>exponent[i]===0);
assert.equal(inner.length,4);
for(const i of ids)if(inner.every(j=>product[i][j]===product[j][i]))assert(inner.includes(i));
for(const i of inner)assert(axes.some(a=>maps[i][a]===a));
const rot=[I,...order3],fixed=ids.map(i=>[0,1,2].map(a=>rot.some(r=>
  exponent[r]===a&&product[i][r]===product[r][i])));
const match=ids.map(i=>[0,1,2].map(a=>[0,1,2].map(b=>rot.some(r=>
  exponent[r]===a&&exponent[product[i][product[r][inv[i]]]]===b))));
assert.equal(order3.filter(i=>exponent[i]===1).length,4);

const tuples=h=>list(3**h,n=>list(h,i=>Math.floor(n/(3**i))%3));
const sum=a=>a.reduce((x,y)=>x+y,0)%3;
const tuples3=tuples(3),labels=tuples3.map(v=>v.join(""));
const weights=tuples3.filter(v=>v.filter(Boolean).length<=1||new Set(v).size===1);
assert.equal(weights.length,9);
let lines=0;
for(let i=0;i<weights.length;i++)for(let j=i+1;j<weights.length;j++)for(let k=j+1;k<weights.length;k++){
  const triple=[weights[i],weights[j],weights[k]];
  if([0,1,2].every(m=>!sum(triple.map(v=>v[m])))){
    lines++;assert(triple.some(v=>v.every(x=>x===0)));
  }
}
assert.equal(lines,4);
assert.equal(new Set(labels).size,27);
console.log("Aut(Q8)",maps.length,"involutions",order2.length-1,"rotations",order3.length,
  "affine weight lines",lines);

function checkActions(h){
  const vs=list(4**h),vec=vs.map(n=>list(h,i=>(n>>(2*i))&3));
  const support=vec.map(v=>v.reduce((s,a,i)=>s+(a?1<<i:0),0));
  const norm=support.map(m=>pop(m)&1);
  assert.equal(norm.filter(q=>!q).length,h===3?28:136);
  const R=tuples(h).filter(t=>t.some(Boolean)&&(h===3||!sum(t)));
  const z=R.filter(r=>r.slice(0,3).every(x=>x===r[0])&&(!r[3]));
  assert.equal(z.length,2);assert.equal(R.length,26);
  const stabil=m=>R.filter(t=>t.every((a,i)=>!(m&(1<<i))||a===0));
  for(const m of new Set(support)){
    if(pop(m)<=2)assert(stabil(m).length>0);
    if(pop(m)>=2)assert(R.some(t=>t.filter(Boolean).length===2&&t.every((a,i)=>!a||(m&(1<<i)))));
  }
  let count=0,admissible=0,diag=0,rank1=0,zero=0,swaps=0,zeroZ=0;
  const actions=(p,a)=>{
    count++;
    const signs=a.map(i=>exponent[i]===-1),common=signs.every(x=>x===signs[0]);
    if(h===4&&!common)return;
    admissible++;
    const ok=r=>p.every((j,i)=>i===j?fixed[a[i]][r[i]]:match[a[i]][r[i]][r[j]]);
    const eFixed=R.some(ok),zFixed=common&&z.some(ok);
    const swapped=p.filter((j,i)=>j!==i).length/2;
    if(h===3&&swapped||h===4&&swapped===2)assert(eFixed);
    if(h===3&&a.some((x,i)=>p[i]===i&&x===I))assert(eFixed);
    if(swapped)swaps++;
    // For the common-sign positive transposition at three, compute the
    // actual fixed lifts and their images when the centers are independent.
    let indFixed=0,oneFixed=0,wSing=false,wSize=0;
    const moved=new Set(),F=[],W=new Set();
    for(const x of vs){
      let y=0,s=0;
      for(let i=0;i<h;i++){
        const val=maps[a[i]][vec[x][i]];
        y|=(val&3)<<(2*p[i]);
        s|=(val>>2)<<p[i];
      }
      const w=x^y;
      W.add(w);
      if(w&&!norm[w])wSing=true;
      if(!w){
        F.push([x,pop(s)&1]);oneFixed+=pop(s)&1;
        // A central correction adds a coboundary to the sign tuple.
        if(p.every((j,i)=>j===i?!(s&(1<<i)):((s>>i)&1)===((s>>j)&1)))indFixed++;
      }else moved.add(w);
    }
    assert.equal(F.length*W.size,vs.length);
    wSize=W.size;
    const f=new Map(F);
    for(const w of W)assert.equal(f.get(w),norm[w]);
    if(!oneFixed){
      zero++;assert(eFixed);
      if(h===3&&common){assert(zFixed);zeroZ++}
    }
    if(h===3&&common&&!signs[0]&&swapped===1)assert(indFixed>=8);
    if(h===3&&a.every(i=>inner.includes(i))&&!swapped)assert(indFixed>=8);
    if(!moved.size)diag++;
    if(!wSing&&moved.size){
      assert.equal(wSize,2);rank1++;
      const A=F.filter(([x,l])=>!l).map(([x])=>x);
      assert.equal(A.length,2**(2*h-2));
      // At least one pair in the actual fixed space has nontrivial pairing.
      assert(A.some(x=>A.some(y=>norm[x^y]!== (norm[x]^norm[y]))));
    }
  };
  for(const p of permutations(list(h)).filter(p=>p.every((j,i)=>p[j]===i))){
    const a=[];
    const rec=i=>{
      if(i===h)return actions(p,a);
      if(p[i]<i)return rec(i+1);
      for(const g of p[i]===i?order2:ids){
        a[i]=g;a[p[i]]=inv[g];rec(i+1);
      }
    };
    rec(0);
  }
  assert.equal(count,h===3?1720:26128);
  assert.equal(diag,4**h);
  assert(zero&&swaps&&(! (h===3)||rank1&&zeroZ));
  console.log(h,"factors: involutory actions including identity",count,
    "tested",admissible,"with swaps",swaps,"zero functional",zero,
    "rank-one nonsingular",rank1);
}
checkActions(3);checkActions(4);

function checkProduct(h,independent){
  // Build the central quotient directly from all 8^h normal forms.
  const codes=list(8**h),mask=(1<<h)-1;
  const unpack=x=>list(h,i=>(x>>(3*i))&7);
  const pack=v=>v.reduce((s,x,i)=>s+(x<<(3*i)),0);
  const idx=x=>pack(unpack(x).map(a=>a&3));
  const equal=(x,y)=>{
    if(idx(x)!==idx(y))return false;
    const c=unpack(x^y).reduce((s,u,i)=>s|((u>>2)<<i),0);
    return independent?(!c||h===4&&c===mask):!(pop(c)&1);
  };
  const representatives=new Map(),nr=[];
  for(const x of codes){
    const v=idx(x);
    if(!representatives.has(v))representatives.set(v,[]);
    let cp=representatives.get(v).find(t=>equal(t,x));
    if(cp===undefined)representatives.get(v).push(cp=x);
    nr.push(cp);
  }
  const elts=[...new Set(nr)],prod=(x,y)=>nr[pack(unpack(x).map((a,i)=>mul(a,unpack(y)[i])))];
  const invQ=x=>nr[pack(unpack(x).map(a=>a^((a&3)?4:0)))];
  const cen=elts.filter(x=>idx(x)===0);
  const rot=maps[order3.find(i=>exponent[i]===1)];
  const z=x=>nr[pack(unpack(x).map((a,i)=>i<3?rot[a]:a))];
  const y=x=>{const [a,b,c,d]=unpack(x);return nr[pack(h===3?[c,a,b]:[c,a,b,rot[d]])]};
  assert.equal(cen.length,independent?8:2);
  assert.equal(elts.length,cen.length*4**h);
  const T=elts.filter(x=>y(x)===x);
  assert.equal(T.length,8);assert.equal(T.filter(x=>prod(x,x)===0).length,2);
  assert.equal(T.filter(x=>z(x)===x).length,2);
  const t=nr[pack(h===3?[4,4,4]:[4,4,4,0])];
  assert(t&&T.includes(t));
  if(h===4)assert.equal(t,nr[pack([0,0,0,4])]);
  const axes=elts.filter(x=>pop(idx(x))===1);
  const gens=axes.map(x=>prod(invQ(x),z(x)));
  const X=new Set([0]);for(const x of X)for(const a of gens)X.add(prod(x,a));
  assert.equal(X.size,64*cen.length);
  const fixed=elts.filter(x=>z(x)===x);
  assert.equal(X.size*fixed.length,elts.length*cen.length);
  for(const a of fixed)for(const b of gens)assert.equal(prod(a,b),prod(b,a));
  for(const x of elts){
    assert.equal(y(y(y(x))),x);assert.equal(z(z(z(x))),x);
    assert.equal(y(z(x)),z(y(x)));assert.equal(prod(x,invQ(x)),0);
    assert(X.has(prod(invQ(x),z(x))));
    const support=unpack(x).filter(a=>a&3).length;
    const sq=prod(x,x);
    assert.equal(!sq,independent?(!support||support===4):!(support&1));
    for(const b of axes){
      assert.equal(y(prod(x,b)),prod(y(x),y(b)));
      assert.equal(z(prod(x,b)),prod(z(x),z(b)));
    }
  }
  console.log(h,"factors, |Z|",cen.length,"|Y|",elts.length,
    "|[Y,z]|",X.size,"|C_Y(z)|",fixed.length,"|C_Y(y)|",T.length);
}
for(const h of [3,4])for(const ind of [false,true])checkProduct(h,ind);
