// Fixed matrix checks in SporadicLifts.md. Right conjugation x^g=g^{-1}xg.
import assert from 'node:assert/strict';
import {checked,key,range} from './actor-data.mjs';

// A pair of 4-tuples u,v asserts E(u) g = g E(v). Tuples run through
// the four outputs in their listed register order. No normalizer assumed.
const transports = {
  13: {
    17:'0010>1000 1000>0010 0101>0101',
    13:'0222>0100 0010>0010 1002>2001',
    19:'1000>1000 2120>0110 2002>0101'
  },
  15: {
    28:'2000>1000 1021>0021',
    35:'2000>1000 0110>0110',
    41:'2000>1000 0100>0100 2221>0010 0111>0001',
    46:'2000>1000 2011>0100 0010>0010 0200>0001'
  },
  16: {
    0:'1000>1220 0100>0100 0010>0210 0001>0101',
    1:'1000>1002 0100>0100 0010>0110 0001>0101'
  },
  17: {
    6:'0200>1000 1200>0100 1002>0010 1212>0001',
    12:'0200>1000 2202>0010 0101>0101',
    21:'1221>0100 1010>1010 2102>1001'
  },
  18: {
    11:'2000>1000 0020>0100 0200>0010 0002>0001',
    31:'2100>1000 0100>0100 2212>0010 0002>0001'
  },
  21: {
    26:'1100>1000 0200>0100 0001>0010 0010>0001',
    35:'2200>1000 0100>0100 2201>0010 2010>0001'
  },
  23: {
    0:'1000>1200 0100>0200 0010>0010 0001>0002',
    1:'1000>1102 0100>0021 0010>0221 0001>0002'
  }
};
const diff=(u,v)=>u.map((x,i)=>(x+2*v[i])%3);
const wedge=(u,v)=>u.flatMap((x,i)=>v.slice(i+1).map((y,j)=>
  (x*y+2*u[i+1+j]*v[i])%3));
const index=u=>u.reduceRight((s,t)=>s*3+t,0);
function rank(M) {
  const A=M.map(r=>r.slice());
  let k=0;
  for (let i=0;i<A[0].length;i++) {
    const l=A.findIndex((r,j)=>j>=k && r[i]);
    if (l<0) continue;
    [A[k],A[l]]=[A[l],A[k]];
    A[k]=A[k].map(x=>x*A[k][i]%3);
    for (let j=k+1;j<A.length;j++) A[j]=A[j].map((x,h)=>
      (x+2*A[j][i]*A[k][h])%3);
    k++;
  }
  return k;
}
for (const [t,cert] of Object.entries(transports)) {
  const {name,R,E,id,mul,pow,eq}=checked(Number(t));
  assert.equal(E.length,4);
  let T=[id];
  for (const x of E) {
    assert(eq(pow(x,3),id));
    for (const y of E) assert(eq(mul(x,y),mul(y,x)));
    const B=T.map(y=>mul(y,x));
    T=T.concat(B,B.map(y=>mul(y,x)));
  }
  assert.equal(new Set(T.map(key)).size,81);
  const exterior=[],linear=[];
  for (const [k,words] of Object.entries(cert)) {
    const g=R[k];
    const pairs=words.split(' ').map(s=>s.split('>').map(a=>{
      assert(/^[012]{4}$/.test(a)); return Array.from(a,Number);
    }));
    for (const [u,v] of pairs) {
      assert(eq(mul(T[index(u)],g),mul(g,T[index(v)])));
      linear.push(diff(u,v));
    }
    for (let j=0;j<pairs.length;j++) for (let i=0;i<j;i++) {
      const [u,v]=pairs[i], [x,y]=pairs[j];
      exterior.push(diff(wedge(u,x),wedge(v,y)));
    }
  }
  const r=rank(exterior), s=rank(linear);
  if (t==='16') {
    assert.equal(r,4); assert.equal(s,3);
    for (let j=3;j<6;j++)
      assert.equal(rank([...exterior,range(6).map(k=>Number(k===j))]),r);
    for (let j=1;j<4;j++)
      assert.equal(rank([...linear,range(4).map(k=>Number(k===j))]),s);
  } else assert.equal(r,6);
  console.log(t,name,'maps',linear.length,'wedge rows',exterior.length,
    'wedge rank',r,'linear rank',s);
}
